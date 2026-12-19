# County health atlas | Power BI Desktop

Author: Chitrang

Open [the saved report](Published/County.pbix) to explore without refreshing. SHA-256: `a611335dc538b1bc02ed70a4766c0e5bb6a1519fc7ed5f859d5afd862f2b66c5`.

## Rebuild

Open [the editable project](Published/County.pbip). On a different machine change File.Contents in the TMDL partitions or Power Query to the local `Published/csv` folder before refreshing. Import Activity and each Axis CSV. Use the data types in Published/County.SemanticModel/definition/tables. Create single-direction one-to-many relationships as follows:

- `Axis1[Region]` → `Activity[Region]`
- `Axis2[Size]` → `Activity[Size]`
- `Axis3[State]` → `Activity[State]`

There is no daily time axis in this snapshot. Do not infer one.

Use [the measure definitions](measures.dax) and [palette](theme.json). Source facts are in `csv/fact.csv`; do not load both fact copies.

## Pages

All pages have dropdowns for Region, Size, State and a title and footer. Filters are page-local. Native chart tooltips show the dimension and measure. Select a mark to cross-filter or use the eraser to clear a slicer. Standard page tabs provide navigation; no bookmark is required. For a reset bookmark, clear all selections and capture the Data state on each page.

- Executive Summary: cards for Mean diabetes, Mean obesity, Mean hypertension, Mean inactivity; column chart of Mean diabetes by Region; horizontal bars of Mean obesity by Size.
- Deep Dive: bars of Mean hypertension by State; columns of Mean inactivity by Region; table by Size and State with Mean diabetes, Mean obesity, Mean hypertension, Mean inactivity, Counties, Resident count.
- Details: sortable Activity table with FIPS, State, Size, Region, County, Diabetes, Obesity, Hypertension, Inactivity, Residents.

## Verification

After refresh and again after reopening the saved PBIX, compare [these DAX queries](Published/checks.json) with the expected values. Each row returns the measures in file order, starting at m0. 48 comparisons per run. All three page views were checked after reopening.
