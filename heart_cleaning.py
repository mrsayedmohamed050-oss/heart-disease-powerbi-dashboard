"""
Heart disease dataset cleaning (Kaggle heart.csv -> heart_clean.csv)
Put this file in the same folder as heart.csv, then run:  python heart_cleaning.py
"""
import pandas as pd
import numpy as np

df = pd.read_csv("heart.csv")

# 1. Remove the single record with RestingBP = 0 (physiologically impossible)
df = df[df.RestingBP > 0].reset_index(drop=True)
df.insert(0, "PatientID", range(1, len(df) + 1))

# 2. Cholesterol = 0 is a missing value, not a real measurement.
#    Flag it, then turn the zero into a blank (no imputation).
df["Chol_Recorded"] = np.where(df.Cholesterol > 0, "Recorded", "Not Recorded")
df["Cholesterol"] = df.Cholesterol.replace(0, np.nan)

# 3. Clinical groupings used in the dashboard (+ order columns for sorting in Power BI)
df["Chol_Group"] = (pd.cut(df.Cholesterol, [0, 199, 239, 1000], labels=["<200", "200-239", "240+"])
                    .astype("object").fillna("Not Recorded"))
df["Chol_Order"] = df.Chol_Group.map({"<200": 1, "200-239": 2, "240+": 3, "Not Recorded": 4})

df["Age_Group"] = pd.cut(df.Age, [0, 39, 49, 59, 120], labels=["<40", "40-49", "50-59", "60+"]).astype("object")
df["Age_Order"] = df.Age_Group.map({"<40": 1, "40-49": 2, "50-59": 3, "60+": 4})

bp_labels = ["Normal (<120)", "Elevated (120-129)", "Stage 1 (130-139)", "Stage 2 (140+)"]
df["BP_Group"] = pd.cut(df.RestingBP, [0, 119, 129, 139, 300], labels=bp_labels).astype("object")
df["BP_Order"] = df.BP_Group.map({label: i + 1 for i, label in enumerate(bp_labels)})

# 4. Readable labels
df["ChestPain_Label"] = df.ChestPainType.map({"ASY": "Asymptomatic", "NAP": "Non-Anginal Pain",
                                              "ATA": "Atypical Angina", "TA": "Typical Angina"})
df["Disease_Status"] = df.HeartDisease.map({1: "Heart Disease", 0: "No Heart Disease"})

df.to_csv("heart_clean.csv", index=False)
print(f"Saved heart_clean.csv: {len(df)} patients, {df.Cholesterol.isna().sum()} cholesterol values not recorded")
