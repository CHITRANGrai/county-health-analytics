# County health atlas

Author: Chitrang

[Interactive dashboard](https://county-health-analytics.vercel.app) · [Excel workbook](https://github.com/CHITRANGrai/county-health-analytics/raw/refs/heads/main/excel/county-health-analytics.xlsx) · [Power BI report](https://github.com/CHITRANGrai/county-health-analytics/raw/refs/heads/main/powerbi/Published/County.pbix) · [Executed notebook](notebooks/analysis.ipynb)

## Decision

Which counties merit a closer look at diabetes prevention, and how much uncertainty surrounds the estimates?

![Overview](docs/screenshots/overview.png)

## Key insights

- Across 2,956 counties, mean estimated diabetes prevalence was 11.17%. Each county has equal weight.
- The South averaged 12.66% for diabetes versus 8.76% in the Northeast.
- Counties under 25,000 residents averaged 11.49% versus 10.32% in counties of 500,000 or more.
- The median diabetes confidence interval spans 3.2 percentage points. Small ranking differences can be misleading.

## Business impact

Review high estimates alongside interval width and local access data before prioritizing outreach. A high rate in a small county does not necessarily imply the largest service volume. Do not infer individual risk from these area-level estimates.

## Methodology

2023. The [source extract](data/raw/estimates.csv.gz) has 11,832 rows. The [analysis file](data/clean/records.csv) contains 2,956 counties. Select 2023 age-adjusted adult estimates for four measures. Exclude the US aggregate and require all four estimates per county. Loving County, Texas has suppressed values and is excluded. Keep FIPS as text and retain the diabetes confidence limits. These are modeled estimates, not diagnoses in a patient registry. County means are unweighted. This snapshot has no previous year, so comparisons use the median county.

[Data dictionary](docs/data_dictionary.md) · [Breakdown](docs/screenshots/breakdown.png) · [Record browser](docs/screenshots/records.png) · [Mobile layout](docs/screenshots/mobile.png)

## Working with the files

- Excel: change the gold selector on Dashboard. Microsoft Excel recalculated the workbook and all four figures matched independent calculations for every dropdown selection. The source table supports adding pivot tables and slicers manually.
- Power BI Desktop: open the PBIX with embedded data. All three pages and 12 measures were tested after reopening. [Editable source](powerbi/Published/County.pbip) · [Rebuild and verification](powerbi/BUILD_GUIDE.md).
- Web: choose a segment or select a chart mark. Use Records to sort, search and export the selection. The key insights describe the full sample. Built with Apache ECharts and JavaScript. The included dashboard and workbook are snapshots.

## Reproduce the analysis

From the repository root, use Python 3.12 and pandas. The preparation script writes the clean CSV. Run the notebook with a Python kernel to review the calculations. Serve the dashboard locally:

```bash
python -m pip install -r requirements.txt
python src/prepare.py
python -m http.server 8800 --directory dashboard
```

Open http://localhost:8800. For browser checks and screenshots run `python -m playwright install chromium` and `python docs/capture.py`.

Data source: PLACES county estimates, CDC, https://data.cdc.gov/d/swc5-untb (US government public data; indicator extract).
