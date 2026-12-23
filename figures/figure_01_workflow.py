"""Figure 1. How the records were identified, digitized, checked and released."""
from style import *
from matplotlib.patches import FancyBboxPatch

c = load_cases()
d = c[c.record_role == "primary"]
n_rows = sum(len(pd.read_parquet(ROOT / f"data/{p}")) for p in ("nanoparticle/nano_timeseries.parquet", "fin/fin_timeseries.parquet"))
own = int((d.source == "This work").sum())
fig, ax = plt.subplots(figsize=(6.5, 5.1))
ax.set(xlim=(0, 100), ylim=(0, 80)); ax.axis("off")


def box(x, y, w, h, head, body, edge=NANO, face="white"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.2", fc=face, ec=edge, lw=1.1))
    ax.text(x + 2, y + h - 2.4, head, fontweight="bold", va="top", fontsize=8.8)
    ax.text(x + 2, y + h - 6.6, body, va="top", fontsize=7.8, linespacing=1.4)


def arrow(x0, y0, x1, y1):
    ax.annotate("", (x1, y1), (x0, y0), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=1.1, shrinkA=1, shrinkB=1, mutation_scale=10))


box(1, 62, 47, 17, "Published studies (9 papers)", f"{len(d) - own} distinct cases\nCurves digitized from figures;\ntabulated values transcribed")
box(52, 62, 47, 17, "Authors' own simulations", f"{own} distinct cases, RT-25 with Cu and Al\nNTGK cell model with enthalpy-porosity PCM model;\nexported directly, not digitized")
box(1, 40, 47, 17, "Digitization and audit", "Vector paths or color tracing;\nuncertainty from axis, line width and residual;\ncheck against values printed in the sources")
box(52, 40, 47, 17, "Common schema", "One set of names and SI-based units;\ncontrolled vocabulary for PCM, fin metal,\nenhancement, load profile and record type")
box(1, 18, 47, 17, "Record linking", f"{len(d)} distinct cases identified;\n{int((c.record_role == 'copy').sum())} copies and {int((c.record_role == 'repeat').sum())} repeat readings linked\nto their primary record")
box(52, 18, 47, 17, "Derived quantities", "Effective properties (Maxwell, volume average);\nBiot and Fourier numbers; peak rise from the\ninitial temperature; melt onset and end values")
a, b = (c.set == "nano").sum(), (c.set == "fin").sum()
box(1, 1, 98, 12.5, "Released files", f"Nanoparticle dataset: {a} records.  Fin dataset: {b} records.  {n_rows:,} time-series rows in total.\nTime series, case features, standardized table, source mapping, validation tables, codebook.", edge=FIN)
arrow(24.5, 62, 24.5, 57); arrow(75.5, 62, 75.5, 57); arrow(48, 48.5, 52, 48.5)
arrow(75.5, 40, 75.5, 35); arrow(24.5, 40, 24.5, 35)
arrow(48, 26.5, 52, 26.5); arrow(24.5, 18, 24.5, 13.5); arrow(75.5, 18, 75.5, 13.5)
fig.subplots_adjust(0.01, 0.01, 0.99, 0.99)
save(fig, "figure_01_workflow")
