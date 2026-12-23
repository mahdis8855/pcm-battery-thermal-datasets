# Figure scripts

One script per figure of the Data Descriptor. Each reads only released files and writes a PNG (400 dpi) and a PDF to `figures/output/`. Run the two scripts in `validation/` first if the tables there are missing.

| Script | Figure |
|---|---|
| `figure_01_workflow.py` | Construction workflow |
| `figure_02_file_tree.py` | File tree |
| `figure_03_coverage.py` | Coverage by study |
| `figure_04_digitization.py` | Digitization uncertainty and checks |
| `figure_05_properties.py` | Effective properties and dimensionless groups |
| `figure_06_within_study.py` | One factor varied inside single studies |
| `figure_07_statistics.py` | Pooled and within-study correlation; liquid fraction |
| `figure_08_generalization.py` | Leave-one-study-out test |

`style.py` holds the shared fonts and colors.
