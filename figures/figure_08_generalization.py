"""Figure 8. Prediction of the peak temperature rise for a study left out of training."""
from style import *

e = pd.read_csv(ROOT / "validation/cross_study_errors.csv").set_index("held_out_study"); p = pd.read_csv(ROOT / "validation/cross_study_predictions.csv"); k = pd.read_csv(ROOT / "validation/cross_study_fewshot.csv")
fig = plt.figure(figsize=(6.5, 5.9)); gs = fig.add_gridspec(2, 2, height_ratios=[1.15, 1], left=0.085, right=0.985, top=0.96, bottom=0.075, hspace=0.32, wspace=0.27)
a = fig.add_subplot(gs[0, :]); src = SOURCE_ORDER[::-1] ; rnd = e.random_split["All cases"]; rows = src + ["All cases"]; yy = {s: i + 1 for i, s in enumerate(src)}; yy["All cases"] = 0
for s in rows:
    v = e.loc[s]; y = yy[s]; a.plot([min(v.training_mean, v.all_inputs, v.without_ambient), max(v.training_mean, v.all_inputs, v.without_ambient)], [y, y], color="#c3c9d1", lw=1.6, zorder=1)
    for c, col, mk in (("training_mean", GREY, "|"), ("all_inputs", NANO, "o"), ("without_ambient", FIN, "D")): a.scatter(v[c], y, color=col, marker=mk, s=70 if mk == "|" else 28, lw=1.8 if mk == "|" else 0, zorder=3)
a.axhline(0.5, color=MUTED, lw=0.7); a.axvline(rnd, color=INK, lw=1, ls=(0, (4, 2))); a.text(rnd + 0.4, 10.62, f"random 80/20 split, {rnd:.1f} K", fontsize=7.5, va="center")
for c, col, mk, l in (("", GREY, "|", "Mean of the training cases"), ("", NANO, "o", "Trees, all inputs"), ("", FIN, "D", "Trees, without ambient temperature")): a.scatter([], [], color=col, marker=mk, s=60 if mk == "|" else 28, lw=1.8 if mk == "|" else 0, label=l)
a.set(yticks=[yy[s] for s in rows], yticklabels=[f"{SOURCE_LABEL.get(s, s)} ({int(e.cases[s])})" for s in rows], xlabel="RMSE for the study left out (K)", xlim=(0, 41), ylim=(-0.6, 11.1)); a.grid(axis="y", visible=False); a.tick_params(axis="y", length=0); a.legend(loc="center right", bbox_to_anchor=(1.0, 0.42)); panel(a, "a", x=0.0)
b = fig.add_subplot(gs[1, 0]); st = {"This work": (NANO, "o"), "Kumar2025": (FIN, "s"), "Huynh2021": (OCHRE, "^"), "Taghilou2022": (GREY, "v"), "Ismail2025": (TEAL, "D")}
o = ~p.source.isin(st); b.scatter(p.dT_max_K[o], p.without_ambient[o], s=16, facecolor="white", edgecolor=MUTED, lw=0.8, label="Other studies")
for s, (col, mk) in st.items(): m = p.source == s; b.scatter(p.dT_max_K[m], p.without_ambient[m], s=18, color=col, marker=mk, alpha=0.8, lw=0, label=SOURCE_LABEL[s])
b.plot([0, 63], [0, 63], color=INK, lw=0.8); b.set(xlabel="Reported peak rise (K)", ylabel="Predicted peak rise (K)", xlim=(0, 63), ylim=(0, 63)); b.legend(loc="upper left", labelspacing=0.2, handletextpad=0.1, borderaxespad=0.1); panel(b, "b")
c = fig.add_subplot(gs[1, 1]); st2 = {**st, "Yang2023a": (INK, "P"), "Yang2023b": ("#8a6fb0", "X")}
for s, g in k.groupby("held_out_study"): c.plot(g.cases_added, g.rmse_K, color=st2[s][0], marker=st2[s][1], ms=4.5, lw=1.2, label=SOURCE_LABEL[s], mew=0)
c.set(xlabel="Cases of the held-out study added to training", ylabel="RMSE for its other cases (K)", xticks=[0, 1, 2, 3, 5], ylim=(0, 29)); c.legend(loc="upper right", labelspacing=0.2, borderaxespad=0.1); panel(c, "c")
fig.axes[0].set_position([0.2, 0.545, 0.785, 0.415])
save(fig, "figure_08_generalization")
