"""Figure 4. Digitization uncertainty and independent checks."""
from style import *

chk = pd.read_csv(ROOT / "validation/published_value_checks.csv"); chk = chk[chk.variable == "T"]
rep = pd.read_csv(ROOT / "validation/repeat_digitization.csv"); u = pd.read_csv(ROOT / "validation/digitization_uncertainty.csv", dtype={"figure": str})
fig = plt.figure(figsize=(6.5, 6.6)); gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.75], width_ratios=[1.25, 1], left=0.17, right=0.98, top=0.95, bottom=0.075, hspace=0.34, wspace=0.5)
a = fig.add_subplot(gs[0, 0]); src = [s for s in SOURCE_ORDER if s in set(chk.source)][::-1]; rng = np.random.default_rng(1)
for i, s in enumerate(src):
    v = chk[chk.source == s].difference; a.scatter(v, i + rng.uniform(-0.18, 0.18, len(v)), s=18, color=NANO, alpha=0.8, lw=0)
a.axvline(0, color=INK, lw=0.8); a.set(yticks=range(len(src)), yticklabels=[SOURCE_LABEL[s] for s in src], xlabel="Released minus published temperature (K)", xlim=(-0.6, 0.2)); a.grid(axis="y", visible=False); a.tick_params(axis="y", length=0)
panel(a, "a")
b = fig.add_subplot(gs[0, 1]); t = rep[rep.variable == "T"].rms_difference; l = rep[rep.variable == "LF"].rms_difference
b.hist(t, bins=np.arange(0.03, 0.161, 0.01), color=NANO, edgecolor="white", linewidth=0.9)
b.set(xlabel="RMS difference between two\nreadings of one curve (K)", ylabel="Curves"); b.grid(axis="x", visible=False); b.set_yticks([0, 2, 4, 6, 8]); panel(b, "b")
for col, var, let, unit, colr in ((0, "T", "c", "Temperature uncertainty, k = 2 (K)", NANO), (1, "LF", "d", "Liquid-fraction uncertainty, k = 2", FIN)):
    ax = fig.add_subplot(gs[1, col]); q = u[u.variable == var].copy(); q["lab"] = q.source.map(SOURCE_LABEL) + ", Fig. " + q.figure
    q["o"] = q.source.map({s: i for i, s in enumerate(SOURCE_ORDER)}); q["f"] = q.figure.str.extract(r"(\d+)")[0].astype(int); q = q.sort_values(["o", "f", "figure"], ascending=False).reset_index(drop=True)
    ax.hlines(q.index, 0, q.expanded_uncertainty_k2, color="#c3c9d1", lw=1.6); m = q.reading == "vector"
    ax.scatter(q.expanded_uncertainty_k2[~m], q.index[~m], s=24, color=colr, zorder=3, label="Image figure"); ax.scatter(q.expanded_uncertainty_k2[m], q.index[m], s=24, facecolor="white", edgecolor=colr, lw=1.3, zorder=3, label="Vector figure")
    ax.set(yticks=q.index, yticklabels=q.lab, xlabel=unit, ylim=(-0.7, len(q) - 0.3)); ax.set_xlim(left=0); ax.grid(axis="y", visible=False); ax.tick_params(axis="y", length=0, labelsize=7.3); panel(ax, let)
    if col == 0: ax.legend(loc="center right", bbox_to_anchor=(1.0, 0.62), handletextpad=0.2)
save(fig, "figure_04_digitization")
