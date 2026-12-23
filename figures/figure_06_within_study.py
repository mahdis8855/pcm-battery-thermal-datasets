"""Figure 6. One factor varied at a time inside single studies."""
from style import *
from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator

d = distinct(); w = pd.read_csv(ROOT / "validation/within_study_series.csv")
S = {"This work": (NANO, "o"), "Kumar2025": (FIN, "s"), "Huynh2021": (OCHRE, "^"), "Javani2014": (TEAL, "D"), "Taghilou2022": (GREY, "v")}
fig, ax = plt.subplots(2, 2, figsize=(6.5, 5.9))


def lines(a, factor):
    seen = set()
    for _, g in w[w.factor == factor].groupby("series"):
        s = g.source.iloc[0]; g = g.groupby("value").dT_max_K.mean()
        a.plot(g.index, g.values, color=S[s][0], marker=S[s][1], ms=3.8, lw=1.0, alpha=0.85, mew=0, label=None if s in seen else SOURCE_LABEL[s]); seen.add(s)


def ticks(axis, t):
    axis.set_major_locator(FixedLocator(t)); axis.set_major_formatter(FixedFormatter([f"{v:g}" for v in t])); axis.set_minor_locator(NullLocator())


a = ax[0, 0]; lines(a, "Discharge rate"); a.set(xscale="log", yscale="log", xlabel="Discharge rate (C)", ylabel="Peak temperature rise (K)", ylim=(0.4, 90)); ticks(a.xaxis, [1, 2, 3, 5, 7]); ticks(a.yaxis, [0.5, 1, 2, 5, 10, 20, 50])
r = np.array([1.0, 2.6]); a.plot(r, 9 * r, color=INK, lw=1, ls=(0, (4, 2))); a.text(1.02, 13.5, "slope 1", fontsize=7.5, color=MUTED, rotation=24); a.legend(loc="lower right", labelspacing=0.25, borderaxespad=0.1); panel(a, "a")
b = ax[0, 1]; lines(b, "PCM thickness"); b.set(xscale="log", yscale="log", xlabel="PCM thickness (mm)", ylabel="Peak temperature rise (K)", ylim=(1.8, 90)); ticks(b.xaxis, [0.5, 1, 2, 3, 6, 12, 20]); ticks(b.yaxis, [2, 5, 10, 20, 50]); b.legend(loc="lower right", labelspacing=0.25, borderaxespad=0.1); panel(b, "b")
c = ax[1, 0]; n = d[(d.set == "nano") & (d.pcm_strip if "pcm_strip" in d else True)]
own = n[n.source == "This work"]
for C, col, mk in ((1, "#86a9c9", "o"), (3, "#4f7ea8", "s"), (5, NANO, "D")):
    q = own[own.C_rate == C].copy(); q["z"] = 100 * (q.dT_max_K / q[q.np_total_vol_pct == 0].dT_max_K.iloc[0] - 1)
    for m, ls in ((q.Al_vol_pct == 0, "-"), (q.Cu_vol_pct == 0, (0, (3, 1.6)))):
        g = q[m].sort_values("np_total_vol_pct"); c.plot(g.np_total_vol_pct, g.z, color=col, ls=ls, marker=mk, ms=3.6, lw=1.1, mew=0)
        c.text(10.2, g.z.iloc[-1] + {(1, "-"): 0.4}.get((C, ls), 0) if isinstance(ls, str) else g.z.iloc[-1] + {1: -0.9, 5: 0.3}.get(C, 0.6), f"{C}C " + ("Cu" if isinstance(ls, str) else "Al"), va="center", fontsize=7.3)
    h = q[(q.Cu_vol_pct > 0) & (q.Al_vol_pct > 0)]; c.scatter(h.np_total_vol_pct, h.z, s=9, facecolor="white", edgecolor=col, lw=0.7, zorder=3)
q = n[(n.source == "Taghilou2022") & (n.T_ambient_K == 298.15) & (n.pcm_thickness_mm == 15)].sort_values("np_total_vol_pct"); c.plot(q.np_total_vol_pct, 100 * (q.dT_max_K / q.dT_max_K.iloc[0] - 1), color=GREY, marker="v", ms=4, lw=1.1, label="Taghilou 2022, CuO, 8C")
q = n[(n.source == "Kumar2025") & (n.C_rate == 7) & (n.pcm_type == "n-octadecane") & (n.pcm_thickness_mm == 1)].sort_values("np_total_vol_pct"); c.plot(q.np_total_vol_pct, 100 * (q.dT_max_K / q.dT_max_K.iloc[0] - 1), color=FIN, marker="s", ms=4, lw=1.1, label="Kumar 2025, graphene, 7C")
c.plot([], [], color=NANO, marker="D", ms=4, lw=1.1, label="This work, Cu (solid) and Al (dashed)")
c.scatter([], [], s=9, facecolor="white", edgecolor=NANO, lw=0.7, label="This work, Cu + Al, 5C")
c.axhline(0, color=INK, lw=0.7); c.set(xlabel="Nanoparticle loading (vol%)", ylabel="Change in peak rise from pure PCM (%)", xlim=(0, 11.9), ylim=(-40, 7)); c.set_xticks([0, 2, 4, 6, 8, 10]); c.legend(loc="lower left", labelspacing=0.25, borderaxespad=0.1); panel(c, "c")
e = ax[1, 1]; f = d[(d.set == "fin") & d.enhancement.isin(["none", "metal_fin"]) & d.has_T].copy(); f["fin_metal_width_fraction"] = f.fin_metal_width_fraction.fillna(0)
for s, sc, col, mk, l in (("Yang2023a", None, NANO, "o", "Yang 2023a, number of fins"), ("Yang2023b", None, OCHRE, "^", "Yang 2023b, spacing and thickness"), ("Paciolla2024", None, TEAL, "D", "Paciolla 2024"), ("Ismail2025", "large", FIN, "s", "Ismail 2025, 300 Ah"), ("Ismail2025", "small", GREY, "v", "Ismail 2025, 0.3 Ah")):
    q = f[(f.source == s) & ((f.format_scale == sc) if sc else (f.C_rate > 1))].sort_values("fin_metal_width_fraction"); ref = q[q.fin_metal_width_fraction == 0].dT_max_K.iloc[0]
    e.plot(q.fin_metal_width_fraction, 100 * (q.dT_max_K / ref - 1), color=col, marker=mk, ms=4.2, lw=1.0 if s.startswith("Yang2023a") else 0, label=l, mew=0)
e.axhline(0, color=INK, lw=0.7); e.set(xlabel="Fin-metal width fraction", ylabel="Change in peak rise from no fins (%)", ylim=(-45, 125), xlim=(-0.01, 0.53)); e.legend(loc="upper right", labelspacing=0.25, borderaxespad=0.1, handletextpad=0.3); panel(e, "d")
fig.subplots_adjust(left=0.085, right=0.985, top=0.955, bottom=0.08, wspace=0.27, hspace=0.34)
save(fig, "figure_06_within_study")
