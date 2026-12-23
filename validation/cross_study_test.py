"""Leave-one-study-out and random-split tests of the peak temperature rise.

Gradient-boosted regression trees with the scikit-learn default settings (100 trees, depth 3,
learning rate 0.1). Output: cross_study_errors.csv, cross_study_predictions.csv, cross_study_fewshot.csv
"""
import numpy as np
import pandas as pd
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.model_selection import ShuffleSplit
from common import ROOT, distinct_cases, rmse

P = distinct_cases()
P = P[P.has_T].reset_index(drop=True)
y = P.dT_max_K
STUDIES = list(P.source.unique())
FULL = ["C_rate", "np_total_vol_pct", "fin_metal_width_fraction", "pcm_strip", "h_W_m2K",
        "pcm_thickness_mm", "T_ambient_K", "capacity_Ah", "footprint_m2"]
NO_T = [c for c in FULL if c != "T_ambient_K"]
SEEDS = 20


def held_out(features):
    errors, total = [], np.zeros(len(P))
    for seed in range(SEEDS):
        pred = np.zeros(len(P))
        for s in STUDIES:
            k = (P.source == s).values
            pred[k] = GradientBoostingRegressor(random_state=seed).fit(P.loc[~k, features], y[~k]).predict(P.loc[k, features])
        errors.append([rmse(y[P.source == s], pred[(P.source == s).values]) for s in STUDIES] + [rmse(y, pred)])
        total += pred / SEEDS
    return np.mean(errors, 0), np.std(errors, 0), total


e_full, s_full, p_full = held_out(FULL)
e_not, s_not, p_not = held_out(NO_T)
p_mean = np.array([y[P.source != s].mean() for s in P.source])
e_mean = [rmse(y[P.source == s], p_mean[(P.source == s).values]) for s in STUDIES] + [rmse(y, p_mean)]
errors = pd.DataFrame(dict(held_out_study=STUDIES + ["All cases"], cases=[int((P.source == s).sum()) for s in STUDIES] + [len(P)],
                           dT_min_K=[y[P.source == s].min() for s in STUDIES] + [y.min()], dT_max_K=[y[P.source == s].max() for s in STUDIES] + [y.max()],
                           training_mean=e_mean, all_inputs=e_full, all_inputs_sd=s_full,
                           without_ambient=e_not, without_ambient_sd=s_not))
rnd = []
for i, (a, b) in enumerate(ShuffleSplit(100, test_size=0.2, random_state=1).split(P)):
    rnd.append(rmse(y[b], GradientBoostingRegressor(random_state=i).fit(P.loc[a, FULL], y[a]).predict(P.loc[b, FULL])))
errors["random_split"] = [np.nan] * len(STUDIES) + [np.mean(rnd)]
errors["random_split_sd"] = [np.nan] * len(STUDIES) + [np.std(rnd)]
errors.round(4).to_csv(ROOT / "validation/cross_study_errors.csv", index=False)
P[["physical_case_id", "set", "source", "dT_max_K"]].assign(all_inputs=p_full, without_ambient=p_not, training_mean=p_mean).round(4).to_csv(
    ROOT / "validation/cross_study_predictions.csv", index=False)
print(errors.round(2).to_string(index=False))

rng = np.random.default_rng(0)
few = []
for s in STUDIES:
    idx = np.where(P.source == s)[0]
    if len(idx) < 7:
        continue
    for k in (0, 1, 2, 3, 5):
        e = []
        for rep in range(50 if k else 20):
            add = rng.choice(idx, k, replace=False)
            test, train = np.setdiff1d(idx, add), np.r_[np.where(P.source != s)[0], add]
            e.append(rmse(y[test], GradientBoostingRegressor(random_state=rep).fit(P.loc[train, FULL], y[train]).predict(P.loc[test, FULL])))
        few.append(dict(held_out_study=s, cases_added=k, rmse_K=np.mean(e), sd_K=np.std(e)))
few = pd.DataFrame(few)
few.round(4).to_csv(ROOT / "validation/cross_study_fewshot.csv", index=False)
print(few.pivot(index="held_out_study", columns="cases_added", values="rmse_K").round(2).to_string())
