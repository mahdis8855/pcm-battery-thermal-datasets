"""Shared loader for the validation scripts. Reads only the released files."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def distinct_cases():
    """One row per distinct physical case, taken from both datasets."""
    nano = pd.read_csv(ROOT / "data/nanoparticle/nano_case_features.csv")
    fin = pd.read_csv(ROOT / "data/fin/fin_case_features.csv")
    cases = pd.concat([nano.assign(set="nano"), fin.assign(set="fin")], ignore_index=True)
    cases = cases[cases.record_role == "primary"].reset_index(drop=True)
    for c in ("np_total_vol_pct", "fin_metal_width_fraction"):
        cases[c] = cases[c].fillna(0.0)
    cases["pcm_strip"] = (cases.enhancement == "pcm_strip").astype(float)
    cases["footprint_m2"] = cases.cell_length_mm * cases.cell_width_mm / 1e6
    # latent heat of the PCM layer per unit of charge stored in the cell, J per coulomb
    cases["latent_per_charge"] = (
        cases.pcm_rho_kg_m3 * cases.pcm_latent_heat_J_kg * cases.pcm_thickness_mm / 1000
        / (cases.capacity_Ah * 3600 / cases.footprint_m2)
    )
    return cases


def rmse(a, b):
    return float(np.sqrt(np.mean((np.asarray(a) - np.asarray(b)) ** 2)))
