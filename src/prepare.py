"""Prepare paired, age-adjusted county estimates. Author: Chitrang."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
fields = {
    "FIPS": "Five-digit county code; read as text, including leading zeros",
    "State": "Two-letter state or district code",
    "Size": "Population band using all residents, not the adult denominator",
    "Region": "US geographic region from state code",
    "County": "County or county-equivalent name",
    "Diabetes": "Diagnosed diabetes among adults, age-adjusted fraction",
    "Obesity": "Obesity among adults, age-adjusted fraction",
    "Hypertension": "High blood pressure among adults, age-adjusted fraction",
    "Inactivity": "No leisure-time physical activity among adults, age-adjusted fraction",
    "Residents": "Total resident population; not a case count",
    "Lower": "Diabetes 95% confidence interval, lower bound as fraction",
    "Upper": "Diabetes 95% confidence interval, upper bound as fraction",
    "Width": "Diabetes interval width, fraction",
}
raw_fields = dict(LocationID=fields["FIPS"], StateAbbr=fields["State"], LocationName=fields["County"],
                  TotalPopulation=fields["Residents"], MeasureId="Indicator code", Data_Value="Age-adjusted percentage",
                  Low_Confidence_Limit="Lower 95% limit, percent", High_Confidence_Limit="Upper 95% limit, percent",
                  Year="Estimate year", DataValueTypeID="Age adjustment code")


def prepare():
    raw = pd.read_csv(ROOT / "data/raw/estimates.csv.gz", dtype={"LocationID": str})
    keep = raw.query("Year == 2023 and DataValueTypeID == 'AgeAdjPrv' and StateAbbr != 'US'")
    assert not keep.duplicated(["LocationID", "MeasureId"]).any()
    values = keep.pivot(index="LocationID", columns="MeasureId", values="Data_Value").dropna() / 100
    values = values.rename(columns=dict(DIABETES="Diabetes", OBESITY="Obesity", BPHIGH="Hypertension", LPA="Inactivity"))
    meta = keep.query("MeasureId == 'DIABETES'").set_index("LocationID").loc[values.index]
    values["Residents"] = meta.TotalPopulation.str.replace(",", "", regex=False).astype(int)
    values["State"], values["County"] = meta.StateAbbr, meta.LocationName
    values["Size"] = pd.cut(values.Residents, [0, 25000, 100000, 500000, float("inf")],
                            right=False, labels=["Under 25k", "25k–99k", "100k–499k", "500k+"]).astype(str)
    regions = {"Northeast": "CT ME MA NH RI VT NJ NY PA", "Midwest": "IL IN MI OH WI IA KS MN MO NE ND SD",
               "South": "DE FL GA MD NC SC VA DC WV AL KY MS TN AR LA OK TX",
               "West": "AZ CO ID NM MT UT NV WY AK CA HI OR WA"}
    values["Region"] = values.State.map({s: r for r, states in regions.items() for s in states.split()})
    values["Lower"] = meta.Low_Confidence_Limit / 100
    values["Upper"] = meta.High_Confidence_Limit / 100
    values["Width"] = (values.Upper - values.Lower).round(4)
    assert values.Diabetes.between(values.Lower, values.Upper).all()
    data = values.rename_axis("FIPS").reset_index()[list(fields)]
    assert data.FIPS.str.fullmatch("[0-9]{5}").all() and not data.isna().any().any()
    return raw, data


def findings(data):
    regions = data.groupby("Region").Diabetes.mean().sort_values()
    bands = data.groupby("Size").Diabetes.mean()
    return [
        f"Across {len(data):,} counties, mean estimated diabetes prevalence was {data.Diabetes.mean():.2%}. Each county has equal weight.",
        f"The {regions.index[-1]} averaged {regions.iloc[-1]:.2%} for diabetes versus {regions.iloc[0]:.2%} in the {regions.index[0]}.",
        f"Counties under 25,000 residents averaged {bands['Under 25k']:.2%} versus {bands['500k+']:.2%} in counties of 500,000 or more.",
        f"The median diabetes confidence interval spans {100 * data.Width.median():.1f} percentage points. Small ranking differences can be misleading.",
    ]


if __name__ == "__main__":
    source, clean = prepare()
    clean.to_csv(ROOT / "data/clean/records.csv", index=False)
    print(*findings(clean), sep="\n")
