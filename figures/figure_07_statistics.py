"""Figure 7. Pooled against within-study rank correlation, and liquid fraction as a second response."""
from style import *

s = pd.read_csv(ROOT / "validation/within_study_summary.csv"); fig, ax = plt.subplots(1, 2, figsize=(6.5, 3.4), gridspec_kw=dict(width_ratios=[1.15, 1]))
a = ax[0]; y = np.arange(len(s))[::-1]
for off, k, col, mk, l in ((0.16, "pooled", GREY, "o", "Pooled over all studies"), (-0.16, "within", NANO, "D", "Within one-factor series")):
    v = s[f"{k}_rho"]; a.hlines(y + off, s[f"{k}_lo"], s[f"{k}_hi"], color=col, lw=1.6, alpha=0.6); a.scatter(v, y + off, color=col, marker=mk, s=28, zorder=3, label=l)
lab = [f"{f}\n{int(c)} cases, {int(n)} series" for f, c, n in zip(s.factor.replace({"Fin-metal width fraction": "Fin-metal fraction"}), s.within_cases, s.series)]
a.axvline(0, color=INK, lw=0.7); a.set(yticks=y, yticklabels=lab, xlim=(-1.08, 1.08), ylim=(-0.6, len(s) + 0.35), xlabel=r"Spearman $\rho$ with peak temperature rise"); a.grid(axis="y", visible=False); a.tick_params(axis="y", length=0, labelsize=7.5)
a.legend(loc="upper left", bbox_to_anchor=(-0.02, 1.01), labelspacing=0.25, handletextpad=0.1, borderaxespad=0, frameon=True, facecolor="white", edgecolor="none", framealpha=1); panel(a, "a")
b = ax[1]; d = distinct(); q = d[d.LF_terminal.notna() & d.dT_max_K.notna()]
for src, col, mk in (("This work", NANO, "o"), ("Kumar2025", FIN, "s"), ("Taghilou2022", GREY, "v"), ("Ismail2025", OCHRE, "^"), ("Ping2018", TEAL, "D"), ("Paciolla2024", INK, "P")):
    m = q.source == src; b.scatter(q.dT_max_K[m], q.LF_terminal[m], s=20, color=col, marker=mk, alpha=0.85, lw=0, label=SOURCE_LABEL[src])
b.set(xlabel="Peak temperature rise (K)", ylabel="Final liquid fraction", ylim=(-0.03, 1.04), xlim=(0, 42)); b.legend(loc="lower right", labelspacing=0.2, borderaxespad=0.1, handletextpad=0.1); panel(b, "b")
fig.subplots_adjust(left=0.215, right=0.985, top=0.92, bottom=0.15, wspace=0.27)
save(fig, "figure_07_statistics")
