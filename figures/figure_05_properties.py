"""Figure 5. Effective properties against their mixing rules, and the dimensionless groups."""
from style import *

d = distinct(); n = d[d.enhancement == "nanoparticle"]
hc = lambda kf, kp, phi, m: kf * (kp + (m - 1) * kf - (m - 1) * phi * (kf - kp)) / (kp + (m - 1) * kf + phi * (kf - kp))


def nan_platelet(km, kp, phi, p):
    """Randomly oriented platelets of aspect ratio p = thickness / diameter, no interface resistance (Nan et al. 1997)."""
    l11 = p**2 / (2 * (p**2 - 1)) + p / (2 * (1 - p**2) ** 1.5) * np.arccos(p); l33 = 1 - 2 * l11
    b = lambda l: (kp - km) / (km + l * (kp - km))
    return km * (3 + phi * (2 * b(l11) * (1 - l11) + b(l33) * (1 - l33))) / (3 - phi * (2 * b(l11) * l11 + b(l33) * l33))


fig, ax = plt.subplots(2, 2, figsize=(6.5, 5.6)); x = np.linspace(0, 0.1, 101)
a = ax[0, 0]
a.plot(100 * x, hc(0.195, 387.6, x, 3) / 0.195, color=INK, lw=1.2, label="Maxwell, Cu, Al (RT-25)")
a.plot(100 * x, hc(0.149, 18.0, x, 3) / 0.149, color=MUTED, lw=1.2, ls=(0, (4, 2)), label="Maxwell, CuO (n-octadecane)")
kinds = {"Cu": (n.Cu_vol_pct > 0) & (n.Al_vol_pct == 0), "Al": (n.Al_vol_pct > 0) & (n.Cu_vol_pct == 0), "Cu + Al": (n.Al_vol_pct > 0) & (n.Cu_vol_pct > 0), "CuO": n.CuO_vol_pct > 0, "Graphene": n.graphene_vol_pct > 0}
sty = {"Cu": ("o", OCHRE), "Al": ("s", GREY), "Cu + Al": ("D", NANO), "CuO": ("^", TEAL), "Graphene": ("P", FIN)}
for k, m in kinds.items():
    q = n[m]; a.scatter(q.np_total_vol_pct, q.k_eff_W_mK / q.pcm_k_W_mK, marker=sty[k][0], s=22, color=sty[k][1], lw=0.4, edgecolor="white", label=k, zorder=3)
a.set(xlabel="Nanoparticle loading (vol%)", ylabel="$k_{eff}$ / $k_{PCM}$", ylim=(0.98, 1.4), xlim=(0, 10.6)); a.legend(loc="upper left", ncol=1, labelspacing=0.25, handlelength=1.6, borderaxespad=0.1); panel(a, "a")
b = ax[0, 1]; km, kp = 0.358, 5000.0
for f, c, ls, t in ((lambda p: hc(km, kp, p, 3), INK, "-", "Maxwell, sphere"), (lambda p: hc(km, kp, p, 6), GREY, (0, (4, 2)), "Hamilton-Crosser, n = 6"),
                    (lambda p: nan_platelet(km, kp, p, 1 / 10), "#e0a3a8", "-", "Platelet, 10:1"), (lambda p: nan_platelet(km, kp, p, 1 / 50), "#c56970", "-", "Platelet, 50:1"), (lambda p: nan_platelet(km, kp, p, 1 / 100), FIN, "-", "Platelet, 100:1")):
    b.plot(100 * x[:61], f(x[:61]) / km, color=c, ls=ls, label=t)
g = n[n.graphene_vol_pct > 0]; b.scatter(g.np_total_vol_pct, g.k_eff_W_mK / g.pcm_k_W_mK, marker="P", s=34, color=INK, zorder=4, label="Stored value")
b.set(xlabel="Graphene loading (vol%)", ylabel="$k_{eff}$ / $k_{PCM}$", xlim=(0, 6.3), ylim=(0.8, 7)); b.legend(loc="upper left", labelspacing=0.25, handlelength=1.6, borderaxespad=0.1); panel(b, "b")
c = ax[1, 0]; rho = {"Cu": (8900, OCHRE), "CuO": (6500, TEAL), "Al": (2700, GREY)}; base = {"Cu": 780, "Al": 780, "CuO": 777}
for k, (r, col) in rho.items():
    c.plot(100 * x, ((1 - x) * base[k] + x * r) / base[k], color=col, lw=1.2); c.text(10.15, ((0.9) * base[k] + 0.1 * r) / base[k], k, va="center", fontsize=8)
for k, m in kinds.items():
    q = n[m]; c.scatter(q.np_total_vol_pct, q.rho_eff_kg_m3 / q.pcm_rho_kg_m3, marker=sty[k][0], s=22, color=sty[k][1], lw=0.4, edgecolor="white", zorder=3)
c.set(xlabel="Nanoparticle loading (vol%)", ylabel=r"$\rho_{eff}$ / $\rho_{PCM}$", xlim=(0, 11.6)); c.set_xticks([0, 2, 4, 6, 8, 10]); panel(c, "c")
e = ax[1, 1]; q = d[d.Biot > 0]; fo = q.alpha_eff_m2_s * 600 / q.Lc_m**2
for s, col, mk, l in (("nano", NANO, "o", "Nanoparticle dataset"), ("fin", FIN, "s", "Fin dataset")):
    m = q.set == s; e.scatter(q.Biot[m], fo[m], s=20, color=col, marker=mk, alpha=0.75, lw=0, label=l)
e.set(xscale="log", yscale="log", xlabel="Biot number", ylabel="Fourier number at 600 s"); e.axvline(0.1, color=GREY, lw=0.9, ls=(0, (4, 2))); e.text(0.108, 300, "Bi = 0.1", fontsize=7.5, color=MUTED); e.legend(loc="lower left", borderaxespad=0.1, handletextpad=0.1); panel(e, "d")
fig.subplots_adjust(left=0.085, right=0.985, top=0.955, bottom=0.08, wspace=0.27, hspace=0.36)
save(fig, "figure_05_properties")
