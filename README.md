# Transient thermal-response data for nanoparticle-enhanced and fin-enhanced PCM battery cooling

[![License: CC BY 4.0](https://img.shields.io/badge/Data%20license-CC%20BY%204.0-blue.svg)](LICENSE)
[![License: MIT](https://img.shields.io/badge/Code%20license-MIT-green.svg)](LICENSE-CODE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)
[![Data version](https://img.shields.io/badge/data-v3.0.0-lightgrey.svg)](CHANGELOG.md)

Two curated datasets describing how a lithium-ion cell heats up over time when it is cooled by a
melting phase change material (PCM), with no pump or fan. One dataset covers PCM enhanced with
conductive nanoparticles, the other covers PCM enhanced with metal fins. Cases were collected from
nine published studies and from simulations run by the authors, then converted to one set of units,
one vocabulary, and one schema so that they can be analysed together.

This repository holds the data and code for the Data Descriptor:

> Nasiri, M., Amini, E. & Hadim, H. Transient thermal-response data for nanoparticle-enhanced and
> fin-enhanced phase change material battery cooling. Manuscript under review at *Scientific Data*.

---

## Contents

- [At a glance](#at-a-glance)
- [Repository layout](#repository-layout)
- [Quick start](#quick-start)
- [The files](#the-files)
- [Key fields](#key-fields)
- [Flags and how to use them](#flags-and-how-to-use-them)
- [Source studies](#source-studies)
- [Reproducing the figures](#reproducing-the-figures)
- [Known limits](#known-limits)
- [Citation](#citation)
- [License](#license)
- [Contact](#contact)

---

## At a glance

| | Nanoparticle set | Fin set |
|---|---|---|
| Cases | 91 | 151 |
| Time-series rows | 34,644 | 12,844 |
| Source studies | 5 (incl. own simulations) | 9 |
| Enhancement | graphene, CuO, Al, Cu loadings up to 10 vol% | straight metal fins (count, thickness, spacing, inclination) |
| PCM types | RT-25, RT-42, n-octadecane, capric acid, n-eicosane | n-octadecane, RT-42, n-docosane, n-pentacosane, n-tetracosane, capric acid, n-eicosane |
| Discharge rate | 1C to 8C | 1C to 8C |
| Cell format | pouch | pouch |
| Outputs | cell temperature `T_k` (K), liquid fraction `liquid_fraction` (0 to 1) | same |

Every case carries its operating conditions, cell and material descriptors, harmonized effective
properties, dimensionless groups computed the same way across all cases, and the study and figure it
came from. Fifty-five pure-PCM baseline cases appear in both sets, which gives a built-in
cross-check between them.

## Repository layout

```
.
├── data/
│   ├── nanoparticle/
│   │   ├── nano_timeseries.csv        # 34,644 rows, full transients
│   │   ├── nano_timeseries.parquet    # same content, compact binary
│   │   ├── nano_case_features.csv     # 91 rows, one per case
│   │   ├── nano_standardized.csv      # long format, common time grid
│   │   └── nano_case_mapping.csv      # case to source study and figure
│   ├── fin/
│   │   ├── fin_timeseries.csv         # 12,844 rows, full transients
│   │   ├── fin_timeseries.parquet
│   │   ├── fin_case_features.csv      # 151 rows, one per case
│   │   ├── fin_standardized.csv
│   │   └── fin_case_mapping.csv
│   └── CHECKSUMS.sha256               # SHA-256 of every released data file
├── docs/
│   ├── CODEBOOK.md                    # every field, type, unit, meaning
│   └── SOURCES.md                     # source studies and what each contributes
├── figures/                           # one script per manuscript figure
├── examples/
│   └── load_data.py                   # loading, joining, flags, study-level split
├── CHANGELOG.md
├── CITATION.cff
├── requirements.txt
├── LICENSE                            # CC BY 4.0, applies to data/
└── LICENSE-CODE                       # MIT, applies to figures/ and examples/
```

The files under `data/nanoparticle/` and `data/fin/` are the released records described in the Data
Records section of the Data Descriptor. Nothing else in `data/` is needed to reproduce the paper.
The cleaning steps that produced them are recorded in [CHANGELOG.md](CHANGELOG.md).

## Quick start

```bash
git clone https://github.com/mahdis8855/pcm-battery-thermal-datasets.git
cd pcm-battery-thermal-datasets
pip install -r requirements.txt
```

Load a full set of transients and a per-case table:

```python
import pandas as pd

ts = pd.read_parquet("data/nanoparticle/nano_timeseries.parquet")   # 34,644 rows
cases = pd.read_csv("data/nanoparticle/nano_case_features.csv")     # 91 rows

# one transient
c0 = ts[ts.case_id == 0].sort_values("Time_s")
print(c0[["Time_s", "T_k", "liquid_fraction"]].head())

# peak temperature rise against nanoparticle loading
print(cases.groupby("total_np_loading_vol%")["dT_max_K"].mean())
```

Build a training table with a fixed input layout:

```python
long = pd.read_csv("data/nanoparticle/nano_standardized.csv")  # case_id, time_s, T_K, liquid_fraction
long = long.merge(cases.drop(columns=["source_paper", "origin"]), on="case_id")
```

Hold out a whole study rather than random cases, which is the honest way to test how far a model
carries over:

```python
groups = cases["source_paper"]            # or ts["source_paper"] at row level
train = cases[groups != "Kumar2025"]
test = cases[groups == "Kumar2025"]
```

`examples/load_data.py` runs all of the above end to end.

## The files

`case_id` is the primary key. It links a row in any file to its case in any other file, within a
dataset.

| File | Rows (nano / fin) | What it holds |
|---|---|---|
| `*_timeseries.csv` / `.parquet` | 34,644 / 12,844 | One row per output sample. Elapsed time, cell temperature, liquid fraction, with all case descriptors, effective properties, dimensionless groups, source fields, and flags repeated on every row, so a row stands on its own. |
| `*_case_features.csv` | 91 / 151 | One row per case. The same descriptors and features, plus per-case summaries: peak temperature, peak rise above ambient, temperature and liquid fraction at 60, 120, 300, and 600 s, terminal liquid fraction, melt onset time, and time to half melt. |
| `*_standardized.csv` | 364 / 604 | A compact long table of `case_id`, `time_s`, `T_K`, and `liquid_fraction` read at the same four elapsed times (60, 120, 300, 600 s) for every case. The most convenient form for fitting and comparing models. |
| `*_case_mapping.csv` | 91 / 151 | Where each case came from: source study, source figure, record type, and the raw descriptors used to rebuild case identity. |

CSV files open in any spreadsheet or data tool. Parquet holds the same content in a compact binary
form that loads faster in pandas or pyarrow.

## Key fields

Full definitions are in [docs/CODEBOOK.md](docs/CODEBOOK.md). The fields that need a word here:

| Field | Meaning |
|---|---|
| `T_k` | Cell temperature in kelvin. The primary response. Present for almost every case. |
| `liquid_fraction` | Share of the PCM that has melted, 0 (solid) to 1 (fully liquid). A second response that records how much latent capacity is left. Reported for a smaller subset, so treat it as secondary. |
| `C rate` | Discharge rate as a multiple of nominal capacity. Higher means faster discharge and more heat. |
| `h (W/m2k)` | Surface convection coefficient. A value of 0 is not missing data; it marks an adiabatic outer wall used by some studies. |
| `k_eff_W_mK`, `rho_eff_kg_m3`, `cp_eff_J_kgK` | Harmonized effective properties of the enhanced mix, computed the same way for every case. Conductivity uses a Maxwell relation with a shape factor of 3. They are not values reported by the sources. |
| `Biot`, `Fourier` | Dimensionless groups on the PCM thickness `Lc_m`. `Fourier` varies with time along a transient; `Biot` is fixed per case. |
| `fin_metal_width_fraction` | Fraction of the cell width filled with fin metal. The compact measure of fin enhancement. |
| `origin` | `own_simulation` or `literature`. |

One naming difference between the two sets is worth knowing before a merge: the nanoparticle files
name the base PCM properties `cp_J/kgK`, `k_W/mK`, and `latent_heat_J_kg`, while the fin files name
the same quantities `PCM_cp_J/kgK`, `PCM_k_W/mK`, and `PCM_latent_heat_J_kg`. The values mean the
same thing. Rename before concatenating the two sets.

## Flags and how to use them

| Flag | What it marks | Suggested use |
|---|---|---|
| `is_cross_reference_baseline` | Pure-PCM rows carried from the nanoparticle studies into the fin set. | Drop them when a comparison is meant to isolate the effect of fins. Keep them when cross-checking the two sets against each other. |
| `qc_capacity_suspect` | Reserved for cases whose stated capacity is too small for their size, which would point to a copying slip in the source. The value is `False` for every case in v3.0.0, so no case is currently marked. Rows are never overwritten on this basis. | Nothing to filter in v3.0.0. |
| `origin` | Authors' simulations, which carry exact conditions, against digitized literature cases, which carry extraction noise. | Use as a weight or a stratifying variable when noise matters. |
| `has_T`, `has_LF` | Whether a case reports temperature or liquid fraction at all. | Filter before training a model on either response. |

Two more points on careful use:

- **Split by study, not at random.** Cases from one study share a geometry and a modeling approach.
  A random case-level split puts near-identical cases on both sides and reports an error far below
  what the model would meet on a new configuration. Held-out error in the Data Descriptor ranges
  from about 2 K to about 34 K across studies.
- **Marginal correlations across pooled studies can mislead.** In the fin set, `fin_metal_width_fraction`
  correlates positively with peak temperature rise across all cases, because the cases with more fin
  metal come mostly from high-rate, large-format studies. Within a study at a fixed discharge rate,
  more fin metal lowers the peak. Compare within a study, or control for rate and size.

## Source studies

Nine published studies and one set of simulations by the authors. Counts, PCMs, enhancement types,
discharge rates, and full references are in [docs/SOURCES.md](docs/SOURCES.md).

| Source | Enhancement | Nano cases | Fin cases | C-rate |
|---|---|---:|---:|---|
| Huynh 2021 | nanoparticle, fin, pure PCM | 6 | 6 | 3-5 |
| Ismail 2025 | fin, pure PCM | 0 | 16 | 5 |
| Javani 2014 | pure PCM | 4 | 4 | 2 |
| J. Yang 2023 | fin, pure PCM | 0 | 7 | 8 |
| Kumar 2025 | nanoparticle, fin, pure PCM | 36 | 86 | 1-7 |
| Paciolla 2024 | fin, pure PCM | 0 | 5 | 1-2 |
| Ping 2018 | fin, pure PCM | 0 | 10 | 2-3 |
| Taghilou 2022 | nanoparticle, pure PCM | 11 | 8 | 8 |
| Yang 2023 | fin, pure PCM | 0 | 9 | 4 |
| This work (own CFD) | nanoparticle, pure PCM | 34 | 0 | 1-5 |
| **Total** | | **91** | **151** | **1-8** |

Most sources report their transients only as figures. Those curves were digitized and sampled along
the time axis. Where a study tabulated endpoint values, those were transcribed directly and marked
by `data_type`. The exact figure or table behind each case is stored in `source_figure`.

## Reproducing the figures

The `figures/` directory holds one standalone Python script per figure in the Data Descriptor. Each
script reads only the released files under `data/` and writes its figure to `figures/output/`.

```bash
pip install -r requirements.txt
python figures/figure_02_coverage.py
```

## Known limits

These follow from how the collection was built and should guide how much weight to put on any
single case.

- Most cases were recovered by digitizing published figures, which adds sampling noise and the
  occasional small backward step in a melting curve. These are kept and flagged, not smoothed.
- Liquid fraction is sparse next to temperature.
- Effective properties are harmonized estimates from a single mixing model with a spherical-particle
  assumption. They may differ from the internal values of a given source study, and they do not
  capture particle clumping or interface resistance.
- The authors' own simulations cover one base paraffin with copper and aluminum, so that part of the
  space is dense but narrow.
- For the fin set, the source is resolved at the study level rather than the figure level.
- A Stefan number is not included as a field. The information needed to form one is in the records;
  use the ambient temperature as the reference, as described in the Methods of the Data Descriptor.

## Citation

If you use these data, please cite the Data Descriptor:

```bibtex
@article{nasiri2026pcmdata,
  author  = {Nasiri, Mahdieh and Amini, Erfan and Hadim, Hamid},
  title   = {Transient thermal-response data for nanoparticle-enhanced and fin-enhanced
             phase change material battery cooling},
  journal = {Scientific Data},
  year    = {2026},
  note    = {Manuscript under review}
}
```

The volume, pages, and DOI will be added here on publication.

When a result rests on a single source study, cite that study as well. The source is given per case
in `source_paper` and the full references are in [docs/SOURCES.md](docs/SOURCES.md).

Machine-readable metadata is in [CITATION.cff](CITATION.cff).

## License

Data under `data/` are released under [CC BY 4.0](LICENSE). Code under `figures/` and `examples/` is
released under the [MIT License](LICENSE-CODE). Reuse of either requires attribution to the Data
Descriptor above. The original source studies hold copyright over their own figures; this
collection redistributes values read from those figures, not the figures themselves. Cite the
original study, given per case in `source_paper`, when a result rests on a single source.

## Contact

Mahdieh Nasiri, Department of Mechanical Engineering, Stevens Institute of Technology,
Hoboken, New Jersey, USA. mnasiri@stevens.edu

Questions about the data are best raised as a GitHub issue so that the answer stays with the
repository.
