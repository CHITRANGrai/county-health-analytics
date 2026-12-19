# Data dictionary

2023 · 11,832 source rows in the extract · 2,956 counties after preparation.

Select 2023 age-adjusted adult estimates for four measures. Exclude the US aggregate and require all four estimates per county. Loving County, Texas has suppressed values and is excluded. Keep FIPS as text and retain the diabetes confidence limits. These are modeled estimates, not diagnoses in a patient registry. County means are unweighted. This snapshot has no previous year, so comparisons use the median county.

## Raw Data

- **Year** (int64, 0 missing): Estimate year
- **StateAbbr** (str, 0 missing): Two-letter state or district code
- **LocationName** (str, 4 missing): County or county-equivalent name
- **Data_Value** (float64, 4 missing): Age-adjusted percentage
- **Low_Confidence_Limit** (float64, 4 missing): Lower 95% limit, percent
- **High_Confidence_Limit** (float64, 4 missing): Upper 95% limit, percent
- **TotalPopulation** (str, 0 missing): Total resident population; not a case count
- **LocationID** (str, 0 missing): Five-digit county code; read as text, including leading zeros
- **MeasureId** (str, 0 missing): Indicator code
- **DataValueTypeID** (str, 0 missing): Age adjustment code

## Cleaned Data

- **FIPS** (str, 0 missing): Five-digit county code; read as text, including leading zeros
- **State** (str, 0 missing): Two-letter state or district code
- **Size** (str, 0 missing): Population band using all residents, not the adult denominator
- **Region** (str, 0 missing): US geographic region from state code
- **County** (str, 0 missing): County or county-equivalent name
- **Diabetes** (float64, 0 missing): Diagnosed diabetes among adults, age-adjusted fraction
- **Obesity** (float64, 0 missing): Obesity among adults, age-adjusted fraction
- **Hypertension** (float64, 0 missing): High blood pressure among adults, age-adjusted fraction
- **Inactivity** (float64, 0 missing): No leisure-time physical activity among adults, age-adjusted fraction
- **Residents** (int64, 0 missing): Total resident population; not a case count
- **Lower** (float64, 0 missing): Diabetes 95% confidence interval, lower bound as fraction
- **Upper** (float64, 0 missing): Diabetes 95% confidence interval, upper bound as fraction
- **Width** (float64, 0 missing): Diabetes interval width, fraction
