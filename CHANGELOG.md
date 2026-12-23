# Changelog

## Revised release (December 2026)

Prepared during peer review of the Data Descriptor. It replaces the original release. Every changed record is listed in `validation/corrections.csv`.

### Counts

| | Original | Revised |
|---|---:|---:|
| Nanoparticle records | 91 | 94 |
| Fin records | 151 | 136 |
| Distinct physical cases | not stated | 139 |
| Time-series rows, nanoparticle | 34,644 | 35,981 |
| Time-series rows, fin | 12,844 | 13,269 |

### Corrections

- **Duplicates linked.** The fin files held 55 copies of nanoparticle-file cases and further second readings of the same published curves. `physical_case_id`, `record_role` and `linked_record` now identify them. Fifteen fin records were withdrawn: 8 copies of Taghilou2022 cases that contain CuO and are not pure-PCM baselines, 1 Ping2018 record that belongs to another system, and 6 superseded readings of Ismail2025.
- **Reference of the temperature rise.** `dT_max_K` is now the rise from the initial temperature. The original release used the ambient temperature, which gave rises of 80.8 K and 61.1 K for two Taghilou2022 cases that start at 25 °C in colder air. The corrected values are 33.9 K and 34.6 K.
- **Taghilou2022.** All curves re-digitized. The base case of the source contains 5 vol% CuO, so eight records labelled pure PCM are now nanoparticle cases. The particle-free case was added.
- **Yang2023b.** The original release stored one common curve shape scaled to nine end temperatures. The nine published curves replace it.
- **Huynh2021, Yang2023a, Ping2018.** Curves replaced by the vector paths of the published figures.
- **Ismail2025.** Temperature curves of the small format re-digitized (bias of about 0.5 K); boundary condition, fin thickness and inclination set to the values of the source.
- **Kumar2025.** Sixteen "PCM-fin" records are strips of PCM without metal and are now `pcm_strip`. Nine peak temperatures re-read.
- **Own simulations.** Record 48 held three runs under one label and is split into records 48, 91 and 92 (3, 7 and 10 vol% Cu at 5C). Three fin records labelled Kumar2025 are own simulations.
- **PCM and fin properties.** Set to the values tabulated by each source (solid phase for the PCM). The original release used one generic conductivity per fin metal. Melting range, liquid-phase conductivity and initial temperature added for every record.
- **Uncertainty.** `u_T_K` and `u_LF` added, with the audit behind them in `validation/`.
- **Provenance.** `source_figure` now holds the figure or table for every record. The original release gave a generic label to 98 fin records.

### Field names

The two datasets now share one set of names.

| Original | Revised |
|---|---|
| `C rate` | `C_rate` |
| `Capacity (Ah)` | `capacity_Ah` |
| `cell_cp_J/kgK` | `cell_cp_J_kgK` |
| `cell_k_W/mK` | `cell_k_W_mK` |
| `V` | `voltage_V` |
| `h (W/m2k)` | `h_W_m2K` |
| `PCM type` | `pcm_type` |
| `PCM thickness (mm)` | `pcm_thickness_mm` |
| `Graphene_loading_vol%` | `graphene_vol_pct` |
| `CuO_loading_vol%` | `CuO_vol_pct` |
| `Al_loading_vol%` | `Al_vol_pct` |
| `Cu_loading_vol%` | `Cu_vol_pct` |
| `total_np_loading_vol%` | `np_total_vol_pct` |
| `Fin count per side` | `fin_count_per_side` |
| `Fin thicknes_mm` | `fin_thickness_mm` |
| `Inclination ° ` | `fin_inclination_deg` |
| `Fin material` | `fin_material` |
| `Time_s` | `time_s` |
| `T_k` | `T_K` |
| `source_paper` | source (labels shortened) |
| `data_type` | reading and record_class |
| `cp_J/kgK, PCM_cp_J/kgK` | `pcm_cp_J_kgK` |
| `k_W/mK, PCM_k_W/mK` | `pcm_k_W_mK` |
| `rho_PCM_kg/m3` | `pcm_rho_kg_m3` |
| `latent_heat_J_kg, PCM_latent_heat_J_kg` | `pcm_latent_heat_J_kg` |
| `T_melting` | `T_solidus_K` |
| `is_cross_reference_baseline` | record_role = copy |
| `qc_capacity_suspect` | dropped (was False for every case) |
| `Fin present (Y/N)` | `enhancement` |

## Original release (July 2026)

The release described in the first submission of the Data Descriptor.

### Nanoparticle dataset

| Step | Change | Effect |
|---|---|---|
| N1 | PCM type normalized: `n-Octadecane` to `n-octadecane` | 2,097 rows changed |
| N2 | Voltage backfilled to 3.7 V for the Javani 2014 cases | 168 rows backfilled |
| N3 | Temperature missing at intermediate times left as missing, no interpolation | 995 rows remain empty |
| N4 | Per-case summary built with derived metrics and engineered features | 91 cases summarized |

### Fin dataset

| Step | Change | Effect |
|---|---|---|
| F1 | Fin material normalized: `copper` to `Copper` | 434 rows changed |
| F2a | Capacity backfilled to 14.6 Ah for the Javani 2014 cases (146 x 194 mm) | 366 rows backfilled |
| F2b | `Fin present` backfilled from empty to `N` for no-fin baseline rows | 6,242 rows backfilled |
| F2c | PCM type backfilled from the nanoparticle cross-link on a seven-key match | 6,242 rows backfilled |
| F2d | PCM type normalized: `n-Octadecane` to `n-octadecane`, for consistency with the nanoparticle set | 3,830 rows changed |
| F3 | n-octadecane thermal conductivity corrected from 0.358 to 0.20 W/mK, the reported value being physically unreasonable | 1,078 rows corrected |
| F4 | Voltage backfilled to 3.7 V for the Javani 2014 fin cases | 366 rows backfilled |
| F5 | `pcm_property_source` added to tag n-octadecane property variants | 5,806 rows tagged |
| F6 | Temperature missing at intermediate times left as missing, no interpolation | 3,065 rows remain empty |
| F7 | Per-case summary built with derived metrics and engineered features | 142 cases summarized |

### Both datasets

- Effective properties, dimensionless groups, and per-case response summaries added.
- Case identity rebuilt from descriptor signatures. Source study and figure attached to every case.
- Quality flags added: `is_cross_reference_baseline`, `qc_capacity_suspect`.
- Records released as CSV, Parquet, per-case feature, long-format, and case-to-source mapping files.

### Notes on the released records

- `qc_capacity_suspect` is present as a column and is `False` for every case. The check was defined
  but no case met it in this version.
- `pcm_property_source`, added at step F5 during curation, is not carried into the released fin
  files. The PCM property values it tags are in the released records; the tag itself is not.
