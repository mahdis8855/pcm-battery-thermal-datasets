"""Figure 2. File tree of the repository."""
from style import *

L = lambda f: f"{len(pd.read_csv(ROOT / f, low_memory=False)):,} rows"
T = [
    (0, "pcm-battery-thermal-datasets/", "", 1),
    (1, "data/", "released records", 1),
    (2, "nanoparticle/", "", 1),
    (3, "nano_timeseries.csv, .parquet", L("data/nanoparticle/nano_timeseries.csv") + ", full transients", 0),
    (3, "nano_case_features.csv", L("data/nanoparticle/nano_case_features.csv") + ", one per record", 0),
    (3, "nano_standardized.csv", L("data/nanoparticle/nano_standardized.csv") + ", values at 60, 120, 300, 600 s", 0),
    (3, "nano_case_mapping.csv", L("data/nanoparticle/nano_case_mapping.csv") + ", source, figure, record role", 0),
    (2, "fin/", "", 1),
    (3, "fin_timeseries.csv, .parquet", L("data/fin/fin_timeseries.csv") + ", full transients", 0),
    (3, "fin_case_features.csv", L("data/fin/fin_case_features.csv") + ", one per record", 0),
    (3, "fin_standardized.csv", L("data/fin/fin_standardized.csv") + ", values at 60, 120, 300, 600 s", 0),
    (3, "fin_case_mapping.csv", L("data/fin/fin_case_mapping.csv") + ", source, figure, record role", 0),
    (2, "CHECKSUMS.sha256", "SHA-256 of each data file", 0),
    (1, "validation/", "digitization uncertainty, checks and test results, with scripts", 1),
    (1, "docs/", "CODEBOOK.md (every field) and SOURCES.md (every source)", 1),
    (1, "figures/", "one Python script per figure", 1),
    (1, "examples/", "load_data.py", 1),
    (1, "README.md, CHANGELOG.md, CITATION.cff, requirements.txt", "", 0),
    (1, "LICENSE (data, CC BY 4.0), LICENSE-CODE (code, MIT)", "", 0),
]
fig, ax = plt.subplots(figsize=(6.5, 4.5)); n = len(T)
ax.set(xlim=(0, 100), ylim=(-n + 0.4, 0.8)); ax.axis("off")
step = 4.2
for i, (lv, name, note, is_dir) in enumerate(T):
    x = 1 + lv * step
    ax.text(x, -i, name, va="center", family=["DejaVu Sans Mono"], fontsize=7.4, fontweight="bold" if is_dir else "normal", color=NANO if is_dir else INK)
    if note:
        ax.text(52 if lv else 40, -i, note, va="center", fontsize=7.6, color=MUTED)
    if lv:
        px = x - step + 1.0
        ax.plot([px, x - 0.6], [-i, -i], color="#aab1ba", lw=0.8)
        last = max(j for j in range(i) if T[j][0] < lv or T[j][0] == lv)
        ax.plot([px, px], [-last - (0.45 if T[last][0] < lv else 0), -i], color="#aab1ba", lw=0.8)
fig.subplots_adjust(0.01, 0.01, 0.99, 0.99)
save(fig, "figure_02_file_tree")
