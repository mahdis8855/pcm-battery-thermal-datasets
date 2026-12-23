# Transient thermal-response data for nanoparticle- and fin-enhanced PCM battery cooling

Data license: CC BY 4.0. Code license: MIT. Revised release, December 2026.

Two datasets of the transient thermal response of lithium-ion cells cooled by phase change material (PCM), with no pump or fan. One covers PCM with nanoparticles, the other PCM with metal fins. The records come from nine published studies and from simulations by the authors, converted to one schema.

This repository accompanies:

> Nasiri, M., Amini, E. & Hadim, H. Transient thermal-response data for nanoparticle- and fin-enhanced phase change material battery cooling. Manuscript under review at *Scientific Data*.

## At a glance

| | Nanoparticle dataset | Fin dataset |
|---|---:|---:|
| Records | 94 | 136 |
| of these, primary / copy / repeat | 93 / 0 / 1 | 46 / 47 / 43 |
| Time-series rows | 35,981 | 13,269 |

Together the two datasets hold **139 distinct physical cases**: 56 with pure PCM, 45 with nanoparticles, 30 with metal fins and 8 with PCM strips. Of these, 69 have full transients of temperature and liquid fraction, 48 have a temperature transient only, and 22 are single endpoint values.

## Layout

```
data/nanoparticle/   nano_timeseries (.csv, .parquet), nano_case_features, nano_standardized, nano_case_mapping
data/fin/            the same four tables for the fin dataset
data/CHECKSUMS.sha256
validation/          digitization uncertainty, checks, test results, and the scripts that made them
docs/                CODEBOOK.md (every field), SOURCES.md (every source and its license)
figures/             one script per figure of the Data Descriptor
examples/            load_data.py
```

## Quick start

```python
import pandas as pd

nano = pd.read_csv("data/nanoparticle/nano_case_features.csv")
fin = pd.read_csv("data/fin/fin_case_features.csv")

# one row per distinct physical case
cases = pd.concat([nano, fin], ignore_index=True)
cases = cases[cases.record_role == "primary"]          # 139 rows

# full transients only
full = cases[cases.record_class != "endpoint"]         # 117 rows

# hold out a whole study
train = cases[cases.source != "Kumar2025"]
test = cases[cases.source == "Kumar2025"]
```

`examples/load_data.py` runs these steps and joins the time series.

## Points to know before use

- **Filter on `record_role`.** Copies and repeat readings are kept for the no-fin baselines and for the reproducibility check. Leaving them in puts the same case on both sides of a random split.
- **Check `record_class`.** Endpoint records carry one value and no time history.
- **`dT_max_K` is the rise from the initial temperature.** The original release used the ambient temperature.
- **Split by `source`, not at random.** A random split gives an error of about 2.5 K for the peak rise; leaving a whole study out gives 4 to 38 K with the same model.
- **Ambient temperature nearly identifies the study** (eight of ten sources use a single value). Models can use it as a label.
- **`temperature_quantity`** states which cell temperature a source plots.
- **Effective properties are harmonized estimates.** The Maxwell relation for spheres is a lower bound for graphene platelets.
- `h_W_m2K = 0` marks an adiabatic outer boundary.

## Reproducing the figures and tests

```bash
pip install -r requirements.txt
python validation/within_study_statistics.py
python validation/cross_study_test.py
python figures/figure_03_coverage.py
```

## Citation and license

Cite the Data Descriptor and, when a result rests on one source, the original study given in `source_doi`. Data under `data/` and `validation/` are released under CC BY 4.0, code under the MIT License. The original publishers hold the rights to their figures; only numeric values are redistributed here.

Contact: Mahdieh Nasiri, Department of Mechanical Engineering, Stevens Institute of Technology, mnasiri@stevens.edu
