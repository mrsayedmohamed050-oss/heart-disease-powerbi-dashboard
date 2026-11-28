# Heart Disease Risk Analysis Dashboard (Power BI)

An interactive 3-page Power BI dashboard built on a public Kaggle clinical dataset of heart patients, with data cleaning done in Python.

## Files

| File | What it is |
|---|---|
| `heart.csv` | Original dataset from Kaggle (918 patients, 12 columns) |
| `heart_cleaning.py` | Python (pandas) script that cleans the data |
| `heart_clean.csv` | Cleaned data used by the dashboard (917 patients, 22 columns) |
| `Heart_Disease_Dashboard.pbix` | Power BI report (open with the free Power BI Desktop) |
| `Heart_Disease_Dashboard.pdf` | PDF export of the dashboard, for viewing without Power BI |

## Data cleaning

- No empty cells, but zeros were hiding missing values.
- **Cholesterol = 0** in 171 patients (18.6%). This is physiologically impossible, so it was treated as missing. These patients had a very high disease rate (88% vs 55% overall), so deleting or averaging them would have distorted the results. Instead the zeros became blanks, with a `Chol_Recorded` flag ("Recorded" / "Not Recorded"), and they stay visible in the dashboard.
- **RestingBP = 0** in 1 patient. Removed (918 -> 917 patients).
- Added clinical groups for age, blood pressure and cholesterol, plus readable labels.

## Dashboard pages

1. **Overview** - key numbers, disease split, disease rate by age group and sex
2. **Risk Factors** - disease rate by age, cholesterol, blood pressure, chest pain type, exercise-induced angina and ST slope
3. **Clinical Profile** - age vs max heart rate, cholesterol and Oldpeak distributions

## Key findings

- Disease rate rises with age: 32% under 40 -> 73% at 60+.
- Asymptomatic chest pain: 79% disease rate vs 14% for atypical angina.
- Exercise-induced angina: 85% vs 35% without it.
- ST slope "Up": 20% vs 83% for "Flat".
- Blood pressure shows a weaker association than the other factors.

## Limitations

- Women are only 21% of the sample, so results for women are less reliable.
- Cholesterol is not recorded for 19% of patients.
- Observational data: these are associations, not causes.

## Tools

Python (pandas, numpy) · Power BI Desktop (DAX, slicers) 

## Data source

Kaggle heart disease dataset (918 patients). Please check the dataset page on Kaggle for its license and original sources.
