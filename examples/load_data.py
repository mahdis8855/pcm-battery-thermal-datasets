"""Load both datasets, keep one record per physical case, join the time series, split by study."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1] / "data"
features, series = [], []
for name, folder in (("nano", "nanoparticle"), ("fin", "fin")):
    features.append(pd.read_csv(ROOT / folder / f"{name}_case_features.csv").assign(dataset=name))
    ts = pd.read_parquet(ROOT / folder / f"{name}_timeseries.parquet", columns=["physical_case_id", "record_role", "time_s", "T_K", "liquid_fraction"])
    series.append(ts.assign(dataset=name))
cases = pd.concat(features, ignore_index=True)
series = pd.concat(series, ignore_index=True)

cases = cases[cases.record_role == "primary"]
series = series[series.record_role == "primary"]
print(f"{len(cases)} distinct cases, {len(series):,} time-series rows")
print(cases.record_class.value_counts().to_string())

one = series[series.physical_case_id == cases.physical_case_id.iloc[0]]
print(one[["time_s", "T_K", "liquid_fraction"]].head().to_string(index=False))

held_out = "Kumar2025"
train, test = cases[cases.source != held_out], cases[cases.source == held_out]
print(f"study-level split: {len(train)} training cases, {len(test)} test cases ({held_out})")
