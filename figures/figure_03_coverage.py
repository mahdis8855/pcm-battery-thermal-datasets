"""Figure 3. What each study contributes and the range of each design parameter."""
from style import *
from matplotlib.ticker import FixedLocator, FixedFormatter, NullLocator

d = distinct(); src = SOURCE_ORDER; Y = {s: i for i, s in enumerate(src[::-1])}
fig, ax = plt.subplots(2, 4, figsize=(6.5, 6.1), sharey=True); rng = np.random.default_rng(2)


def stack(a, col, keys, colors, labels):
    left = np.zeros(len(src))
    for k, c, l in zip(keys, colors, labels):
        v = np.array([((d.source == s) & (d[col] == k)).sum() for s in src[::-1]])
        a.barh(range(len(src)), v, left=left, color=c, height=0.62, edgecolor="white", linewidth=0.9, label=l); left += v
    for y, v in enumerate(left):
        a.text(v + 1, y, f"{int(v)}", va="center", fontsize=7.5)
    a.set(xlim=(0, 54), xlabel="Distinct cases"); a.grid(axis="y", visible=False)


stack(ax[0, 0], "record_class", ["transient T + LF", "transient T", "endpoint"], [NANO, "#86a9c9", "#c9ced6"],
      ["Transient, T and LF", "Transient, T only", "Endpoint value"])
stack(ax[1, 0], "enhancement", ["none", "nanoparticle", "metal_fin", "pcm_strip"], ["#b9bfc7", NANO, FIN, OCHRE],
      ["Pure PCM", "Nanoparticle", "Metal fin", "PCM strips"])
for a, k in ((ax[0, 0], 1), (ax[1, 0], 1)):
    a.legend(loc="upper left", bbox_to_anchor=(-0.05, -0.25), ncol=1, handlelength=1, borderaxespad=0, labelspacing=0.3)


def strip(a, v, xlabel, ticks=None, log=False):
    for s in src:
        q = d[d.source == s]; x = v(q); y = Y[s]; k = x.notna(); q, x = q[k], x[k]
        a.plot([x.min(), x.max()], [y, y], color="#c3c9d1", lw=3.2, solid_capstyle="round", zorder=1)
        c = np.where(q.set == "nano", NANO, FIN)
        a.scatter(x, y + rng.uniform(-0.2, 0.2, len(x)) * (len(x) > 1), s=11, c=c, alpha=0.75, lw=0, zorder=2)
    a.set_xlabel(xlabel); a.grid(axis="y", visible=False)
    if log: a.set_xscale("log")
    if ticks is not None:
        a.xaxis.set_major_locator(FixedLocator(ticks)); a.xaxis.set_major_formatter(FixedFormatter([f"{t:g}" for t in ticks])); a.xaxis.set_minor_locator(NullLocator())


strip(ax[0, 1], lambda q: q.C_rate, "Discharge rate (C)", [1, 3, 5, 7])
strip(ax[0, 2], lambda q: q.pcm_thickness_mm, "PCM thickness (mm)", [0.5, 2, 8, 30], True)
strip(ax[0, 3], lambda q: q.capacity_Ah, "Cell capacity (Ah)", [0.3, 5, 50, 300], True)
strip(ax[1, 1], lambda q: q.T_ambient_K - 273.15, "Ambient temperature (°C)", [-20, 0, 25, 50])
strip(ax[1, 2], lambda q: q.h_W_m2K, "h (W m$^{-2}$ K$^{-1}$)", [0, 5, 10, 20])
strip(ax[1, 3], lambda q: q.dT_max_K, "Peak rise (K)", [0, 20, 40, 60])
for a in ax[:, 0]:
    a.set_yticks(range(len(src))); a.set_yticklabels([SOURCE_LABEL[s] for s in src[::-1]])
for a in ax.ravel(): a.tick_params(axis="y", length=0); a.set_ylim(-0.6, len(src) - 0.4)
for a, l in zip(ax.ravel(), "abcdefgh"): panel(a, l, x=0.04)
h = [plt.Line2D([], [], marker="o", ls="", color=c, ms=4.5, label=l) for c, l in ((NANO, "Nanoparticle dataset"), (FIN, "Fin dataset"))]
fig.legend(handles=h, loc="lower right", bbox_to_anchor=(0.99, 0.015), ncol=2)
fig.subplots_adjust(left=0.135, right=0.975, top=0.955, bottom=0.215, wspace=0.17, hspace=0.74)
save(fig, "figure_03_coverage")
