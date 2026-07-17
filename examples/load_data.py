"""
Worked example for the PCM battery cooling datasets.

Covers loading, joining, the flags that matter, and why a study-level split is the honest way to
test how far a model carries over. Run from the repository root:

    python examples/load_data.py
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
NANO = ROOT / "data" / "nanoparticle"
FIN = ROOT / "data" / "fin"


def load_nano():
    """Full transients and the per-case table for the nanoparticle set."""
    ts = pd.read_parquet(NANO / "nano_timeseries.parquet")
    cases = pd.read_csv(NANO / "nano_case_features.csv")
    return ts, cases


def load_fin():
    """Full transients and the per-case table for the fin set."""
    ts = pd.read_parquet(FIN / "fin_timeseries.parquet")
    cases = pd.read_csv(FIN / "fin_case_features.csv")
    return ts, cases


def single_transient(ts, case_id=0):
    """One case, sorted along its time axis."""
    return (
        ts.loc[ts["case_id"] == case_id, ["Time_s", "T_k", "liquid_fraction"]]
        .sort_values("Time_s")
        .reset_index(drop=True)
    )


def training_table(dataset="nano"):
    """
    Long format on the common time grid (60, 120, 300, 600 s), joined to the case descriptors.

    This is the convenient form for fitting: a fixed input layout, no irregular sampling.
    """
    folder, prefix = (NANO, "nano") if dataset == "nano" else (FIN, "fin")
    long = pd.read_csv(folder / f"{prefix}_standardized.csv")
    cases = pd.read_csv(folder / f"{prefix}_case_features.csv")
    drop = [c for c in ("source_paper", "origin") if c in long.columns]
    return long.merge(cases.drop(columns=drop, errors="ignore"), on="case_id")


def fin_cases_only(cases):
    """
    Fin cases with the pure-PCM cross-reference baselines removed.

    Those baselines are carried over from the nanoparticle studies and have no fin descriptors by
    design, so leave them out when the comparison is meant to isolate the effect of fins.
    """
    return cases[~cases["is_cross_reference_baseline"].astype(bool)]


def study_split(cases, held_out):
    """
    Hold out one whole source study.

    Cases from one study share a geometry and a modeling approach. A random case-level split puts
    near-identical cases on both sides and reports an error far below what the model would meet on a
    configuration it has not seen.
    """
    mask = cases["source_paper"] == held_out
    return cases[~mask], cases[mask]


def main():
    nano_ts, nano_cases = load_nano()
    fin_ts, fin_cases = load_fin()

    print("Nanoparticle set: {:,} rows, {} cases".format(len(nano_ts), nano_cases["case_id"].nunique()))
    print("Fin set:          {:,} rows, {} cases".format(len(fin_ts), fin_cases["case_id"].nunique()))

    print("\nOne transient, nanoparticle case 0")
    print(single_transient(nano_ts, 0).head())

    print("\nPeak temperature rise by total nanoparticle loading (vol%)")
    print(nano_cases.groupby("total_np_loading_vol%")["dT_max_K"].mean().round(2))

    print("\nResponse coverage")
    for name, cases in (("nano", nano_cases), ("fin", fin_cases)):
        n_t = int(cases["has_T"].astype(bool).sum())
        n_lf = int(cases["has_LF"].astype(bool).sum())
        print(f"  {name}: temperature in {n_t} cases, liquid fraction in {n_lf} cases")

    print("\nFlags in the fin set")
    print("  cross-reference baselines:", int(fin_cases["is_cross_reference_baseline"].astype(bool).sum()))
    print("  suspect capacity:         ", int(fin_cases["qc_capacity_suspect"].astype(bool).sum()))
    print("  fin cases after filtering:", len(fin_cases_only(fin_cases)))

    print("\nTraining table on the common time grid")
    tab = training_table("nano")
    print("  shape:", tab.shape)
    print("  columns:", ", ".join(list(tab.columns[:6])), "...")

    print("\nStudy-level split, nanoparticle set")
    for study in nano_cases["source_paper"].unique():
        train, test = study_split(nano_cases, study)
        print(f"  hold out {study:<22} train {len(train):>3}  test {len(test):>3}")


if __name__ == "__main__":
    main()
