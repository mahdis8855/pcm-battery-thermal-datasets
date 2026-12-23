"""Shared figure style. Every script in this folder reads only released files."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/output"
NANO, FIN, OCHRE, TEAL, GREY = "#1f4e79", "#a4303a", "#b5790f", "#2b8a7e", "#7a828c"
INK, MUTED, GRID = "#1b1f24", "#565d66", "#e3e6ea"
SOURCE_ORDER = ["This work", "Huynh2021", "Ismail2025", "Javani2014", "Kumar2025", "Paciolla2024",
                "Ping2018", "Taghilou2022", "Yang2023a", "Yang2023b"]
SOURCE_LABEL = {"This work": "This work", "Huynh2021": "Huynh 2021", "Ismail2025": "Ismail 2025",
                "Javani2014": "Javani 2014", "Kumar2025": "Kumar 2025", "Paciolla2024": "Paciolla 2024",
                "Ping2018": "Ping 2018", "Taghilou2022": "Taghilou 2022", "Yang2023a": "Yang 2023a",
                "Yang2023b": "Yang 2023b"}
plt.rcParams.update({
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "Liberation Sans", "DejaVu Sans"],
    "font.size": 8.5, "axes.labelsize": 8.5, "axes.titlesize": 8.5, "xtick.labelsize": 8, "ytick.labelsize": 8,
    "legend.fontsize": 7.5, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "text.color": INK,
    "xtick.color": MUTED, "ytick.color": MUTED, "xtick.labelcolor": INK, "ytick.labelcolor": INK,
    "axes.linewidth": 0.7, "xtick.major.width": 0.7, "ytick.major.width": 0.7, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
    "axes.axisbelow": True, "figure.facecolor": "white", "axes.facecolor": "white", "savefig.facecolor": "white",
    "legend.frameon": False, "mathtext.default": "regular", "lines.linewidth": 1.5,
})


def panel(ax, letter, title=None, x=0.0):
    ax.set_title(title or "", loc="left", pad=6, x=x + 0.0)
    ax.annotate(letter, xy=(x, 1), xycoords="axes fraction", xytext=(-4, 6), textcoords="offset points",
                ha="right", va="baseline", fontweight="bold", fontsize=10)


def load_cases():
    nano = pd.read_csv(ROOT / "data/nanoparticle/nano_case_features.csv")
    fin = pd.read_csv(ROOT / "data/fin/fin_case_features.csv")
    return pd.concat([nano.assign(set="nano"), fin.assign(set="fin")], ignore_index=True)


def distinct():
    c = load_cases()
    return c[c.record_role == "primary"].reset_index(drop=True)


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.png", dpi=400)
    fig.savefig(OUT / f"{name}.pdf")
    plt.close(fig)
