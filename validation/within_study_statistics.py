"""One-factor series inside each study against pooled rank correlations.

A series is a group of distinct cases from one study in which every recorded descriptor except the
factor of interest is equal. Output: within_study_series.csv and within_study_summary.csv
"""
import numpy as np
import pandas as pd
from scipy.stats import spearmanr
from common import ROOT, distinct_cases

P = distinct_cases()
P = P[P.has_T].copy()
Y = "dT_max_K"
FACTORS = {
    "Discharge rate": "C_rate",
    "PCM thickness": "pcm_thickness_mm",
    "Nanoparticle loading": "np_total_vol_pct",
    "Fin-metal width fraction": "fin_metal_width_fraction",
    "Convection coefficient": "h_W_m2K",
}
DESC = [
    "C_rate", "pcm_thickness_mm", "np_total_vol_pct", "fin_metal_width_fraction", "h_W_m2K",
    "T_ambient_K", "pcm_type", "capacity_Ah", "cell_length_mm", "enhancement", "strip_width_mm",
    "strip_orientation_deg", "format_scale", "fin_inclination_deg", "fin_thickness_mm",
    "fin_count_per_side", "CuO_vol_pct", "Cu_vol_pct", "Al_vol_pct", "graphene_vol_pct",
    "load_profile", "temperature_quantity",
]
LINKED = {  # descriptors that change together with the factor
    "np_total_vol_pct": ["enhancement", "CuO_vol_pct", "Cu_vol_pct", "Al_vol_pct", "graphene_vol_pct"],
    "fin_metal_width_fraction": ["enhancement", "fin_inclination_deg", "fin_thickness_mm", "fin_count_per_side"],
}


def subset(x):
    keep = {"np_total_vol_pct": ["none", "nanoparticle"], "fin_metal_width_fraction": ["none", "metal_fin"]}.get(x)
    return P if keep is None else P[P.enhancement.isin(keep)]


def series(x):
    q = subset(x).copy()
    k = [c for c in DESC if c != x and c not in LINKED.get(x, [])]
    q["series"] = q.source + "|" + q[k].astype(object).where(q[k].notna(), "-").astype(str).agg("|".join, axis=1)
    return q[q.groupby("series")[x].transform("nunique") > 1]


def pooled_within(q, x):
    r = q.groupby("series")[[x, Y]].rank()
    g = r.groupby(q.series)
    r = ((r - g.transform("mean")) / g.transform("std")).dropna()
    return np.corrcoef(r[x], r[Y])[0, 1] if len(r) > 3 else np.nan


rng = np.random.default_rng(3)
summary, rows = [], []
for name, x in FACTORS.items():
    q = series(x)
    groups = [g for _, g in q.groupby("series")]
    boot = [pooled_within(pd.concat([groups[i].assign(series=str(j)) for j, i in
            enumerate(rng.integers(0, len(groups), len(groups)))]), x) for _ in range(2000)]
    p = subset(x)
    studies = p.source.unique()
    parts = {s: p[p.source == s] for s in studies}
    pboot = []
    for _ in range(2000):
        z = pd.concat([parts[s] for s in rng.choice(studies, len(studies))])
        pboot.append(spearmanr(z[x], z[Y])[0] if z[x].nunique() > 1 else np.nan)
    summary.append(dict(
        factor=name, field=x, pooled_rho=spearmanr(p[x], p[Y])[0],
        pooled_lo=np.nanpercentile(pboot, 2.5), pooled_hi=np.nanpercentile(pboot, 97.5), pooled_cases=len(p),
        within_rho=pooled_within(q, x), within_lo=np.nanpercentile(boot, 2.5),
        within_hi=np.nanpercentile(boot, 97.5), within_cases=len(q), series=len(groups),
        studies=q.source.nunique()))
    for i, g in enumerate(groups):
        for _, r in g.sort_values(x).iterrows():
            rows.append(dict(factor=name, series=f"{x}-{i + 1:02d}", source=r.source, physical_case_id=r.physical_case_id,
                             value=r[x], dT_max_K=r[Y], C_rate=r.C_rate, pcm_type=r.pcm_type,
                             pcm_thickness_mm=r.pcm_thickness_mm, format_scale=r.format_scale))
summary = pd.DataFrame(summary)
rows = pd.DataFrame(rows)
summary.round(4).to_csv(ROOT / "validation/within_study_summary.csv", index=False)
rows.round(5).to_csv(ROOT / "validation/within_study_series.csv", index=False)
print(summary.round(2).to_string(index=False))

# share of the variance of ln(peak rise) that lies between studies
ln = np.log(P[Y])
share = ((ln.groupby(P.source).transform("mean") - ln.mean()) ** 2).sum() / ((ln - ln.mean()) ** 2).sum()
pd.DataFrame([dict(quantity="between-study share of the variance of ln(dT_max_K)", value=round(share, 4), cases=len(P))]).to_csv(
    ROOT / "validation/between_study_variance.csv", index=False)
print(f"between-study share of variance: {share:.2f}")
