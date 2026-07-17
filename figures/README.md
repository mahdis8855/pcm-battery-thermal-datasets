# Figure scripts

One standalone Python script per figure in the Data Descriptor. Each script reads only the released
files under `data/`, writes its figure to `figures/output/`, and runs on its own.

```bash
pip install -r ../requirements.txt
python figure_02_coverage.py
```

| Script | Figure |
|---|---|
| `figure_01_workflow.py` | Construction workflow |
| `figure_02_coverage.py` | Coverage of operating conditions and design parameters |
| `figure_03_consistency.py` | Physical-consistency checks |
| `figure_04_mixing_rules.py` | Engineered effective properties against their mixing rules |
| `figure_05_fin_controlled.py` | Fin enhancement under controlled comparison |
| `figure_06_dimensionless.py` | Dimensionless characterization of the case space |
| `figure_07_correlation.py` | Spearman correlation structure |
| `figure_08_sensitivity.py` | Sensitivity of the peak temperature rise to design inputs |
| `figure_09_liquid_fraction.py` | Liquid fraction as a second response |
| `figure_10_generalization.py` | Cross-study generalization, leave-one-study-out |

Colour convention: dark blue `#1f4e79` for the nanoparticle set, dark red `#a4303a` for the fin set.

`figures/output/` is not tracked. The scripts create it on first run.
