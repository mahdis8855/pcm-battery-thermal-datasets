# Codebook

Field definitions for every file in `data/`. Units are SI unless stated. `case_id` is the primary
key within a dataset and links a row in any file to its case in any other file.

Empty cells mean the quantity was not reported by the source. They are not zeros. The one exception
is `h (W/m2k)`, where a value of 0 marks an adiabatic outer wall rather than missing data.

---

## 1. Identifiers and responses

Present in the time-series files and, except for `Time_s`, in the per-case feature files.

| Field | Type | Unit | Description |
|---|---|---|---|
| `case_id` | integer | - | Unique case identifier. Primary key. |
| `Time_s` | float | s | Elapsed time from the start of discharge. |
| `T_k` | float | K | Cell temperature. The primary response. |
| `liquid_fraction` | float | - | Share of the PCM that has melted, 0 to 1. Empty where the source does not report it. |

## 2. Operating conditions

| Field | Type | Unit | Description |
|---|---|---|---|
| `C rate` | float | C | Discharge rate as a multiple of nominal capacity. |
| `h (W/m2k)` | float | W m⁻² K⁻¹ | Surface convection coefficient. 0 denotes an adiabatic outer boundary. |
| `T_ambient_K` | float | K | Ambient temperature, also the initial temperature. |

## 3. Cell descriptors

| Field | Type | Unit | Description |
|---|---|---|---|
| `Capacity (Ah)` | float | Ah | Nominal cell capacity. See `qc_capacity_suspect`. |
| `cell_length_mm` | float | mm | Cell in-plane length. |
| `cell_width_mm` | float | mm | Cell in-plane width. |
| `cell_cp_J/kgK` | float | J kg⁻¹ K⁻¹ | Cell specific heat. |
| `cell_k_W/mK` | float | W m⁻¹ K⁻¹ | Cell thermal conductivity. |
| `V` | float | V | Cell nominal or open-circuit voltage. |

## 4. PCM descriptors

The two datasets name the base PCM properties differently. The quantities are the same. Rename
before concatenating the sets.

| Nanoparticle set | Fin set | Type | Unit | Description |
|---|---|---|---|---|
| `PCM type` | `PCM type` | category | - | PCM label, controlled vocabulary. Lowercase for the *n*-alkanes, for example `n-octadecane`. |
| `cp_J/kgK` | `PCM_cp_J/kgK` | float | J kg⁻¹ K⁻¹ | Base PCM specific heat as reported by the source. |
| `k_W/mK` | `PCM_k_W/mK` | float | W m⁻¹ K⁻¹ | Base PCM thermal conductivity as reported by the source. |
| `latent_heat_J_kg` | `PCM_latent_heat_J_kg` | float | J kg⁻¹ | Latent heat of fusion. |
| `ρ_PCM_kg/m3` | `ρ_PCM_kg/m3` | float | kg m⁻³ | Base PCM density. Note the Greek rho in the column name. |
| `PCM thickness (mm)` | `PCM thickness (mm)` | float | mm | PCM layer thickness. Length scale for the dimensionless groups. |
| `T_melting` | (not present) | float | K | PCM melting temperature. |

## 5. Enhancement descriptors

### Nanoparticle set

| Field | Type | Unit | Description |
|---|---|---|---|
| `Graphene_loading_vol%` | float | vol% | Graphene loading. |
| `CuO_loading_vol%` | float | vol% | Copper oxide loading. |
| `Al_loading_vol%` | float | vol% | Aluminum loading. |
| `Cu_loading_vol%` | float | vol% | Copper loading. |
| `total_np_loading_vol%` | float | vol% | Sum of the four loadings. 0 marks a pure-PCM baseline. |

### Fin set

| Field | Type | Unit | Description |
|---|---|---|---|
| `Fin present (Y/N)` | category | - | `Y` or `N`. |
| `Fin count per side` | float | - | Number of fins on each side of the cell. |
| `Fin thicknes_mm` | float | mm | Fin thickness. Column name carries the original spelling. |
| `fin_spacing_mm` | float | mm | Centre-to-centre fin spacing. |
| `Fin material` | category | - | Fin metal, title case, for example `Copper`. |
| `Inclination ° ` | float | deg | Fin inclination. Column name carries a degree sign and a trailing space. |
| `fin_k_W_mK` | float | W m⁻¹ K⁻¹ | Thermal conductivity of the fin metal. |
| `fin_metal_width_fraction` | float | - | Fraction of the cell width filled with fin metal. |
| `fin_conductance_ratio` | float | - | Ratio of fin to PCM thermal conductivity. |

## 6. Harmonized effective properties

Computed from the base properties and the loadings, the same way for every case, not taken from the
source studies. Conductivity uses a Maxwell relation with a shape factor of 3 for spherical
particles. For copper-aluminum mixes the conductivity is built in two steps, base with copper first,
then the result with aluminum. Density and volumetric heat capacity are volume-weighted averages.
The fin set has no nanoparticles, so its effective properties equal the base properties.

| Field | Type | Unit | Description |
|---|---|---|---|
| `k_eff_W_mK` | float | W m⁻¹ K⁻¹ | Effective thermal conductivity. |
| `rho_eff_kg_m3` | float | kg m⁻³ | Effective density. |
| `cp_eff_J_kgK` | float | J kg⁻¹ K⁻¹ | Effective specific heat. |
| `rhocp_eff_J_m3K` | float | J m⁻³ K⁻¹ | Effective volumetric heat capacity. |
| `alpha_eff_m2_s` | float | m² s⁻¹ | Effective thermal diffusivity. |

Reference properties used in these relations:

| Material | Role | ρ (kg m⁻³) | c_p (J kg⁻¹ K⁻¹) | k (W m⁻¹ K⁻¹) | L (kJ kg⁻¹) |
|---|---|---:|---:|---:|---:|
| RT-25 (paraffin) | PCM base | 780 | 2100 | 0.195 | 232.0 |
| Copper (Cu) | nanoparticle / fin | 8900 | 385 | 387.6 | - |
| Aluminum (Al) | nanoparticle / fin | 2700 | 903 | 237.0 | - |
| Graphene | nanoparticle | 2250 | 643 | 5000.0 | - |
| Copper oxide (CuO) | nanoparticle | 6500 | 540 | 18.0 | - |

Properties of the other PCM bases (RT-42, n-octadecane, n-eicosane, capric acid, n-docosane,
n-pentacosane, n-tetracosane) are stored per case as reported by each source rather than as a single
reference value.

## 7. Dimensionless groups

| Field | Type | Unit | Description |
|---|---|---|---|
| `Lc_m` | float | m | Length scale. The PCM thickness. |
| `Biot` | float | - | Surface convection against conduction through the PCM layer, from `h (W/m2k)`, `Lc_m`, and `k_eff_W_mK`. Fixed per case. |
| `Fourier` | float | - | Elapsed time in diffusive units, from `alpha_eff_m2_s`, `Time_s`, and `Lc_m`. Grows along each transient, so it appears in the time-series files only. |

A Stefan number is not included. Across the sources the PCM melting temperature lies within about
13 K of the reference and ambient temperatures, and a check showed that using the ambient
temperature as the reference is adequate here. The fields needed to form one are in the records.

## 8. Provenance and flags

| Field | Type | Unit | Description |
|---|---|---|---|
| `source_paper` | category | - | Source study, or `USER (own CFD)` for the authors' simulations. Use this as the grouping variable for study-level splits. |
| `source_figure` | category | - | The exact figure or table the case was read from. Figure level for the nanoparticle set, study level for the fin set. |
| `data_type` | category | - | Whether the case holds a full transient or an endpoint value. |
| `origin` | category | - | `literature` or `own_simulation`. |
| `is_cross_reference_baseline` | boolean | - | Marks pure-PCM rows carried from the nanoparticle studies into the fin set. `True` for 55 of the 151 fin cases, `False` throughout the nanoparticle set. |
| `qc_capacity_suspect` | boolean | - | Reserved for cases whose stated capacity is too small for their size. `False` for every case in v3.0.0. Capacity values are never overwritten on this basis. |

## 9. Per-case summary fields

In `*_case_features.csv` only, in addition to every field above except `Time_s` and `Fourier`.

| Field | Type | Unit | Description |
|---|---|---|---|
| `n_T_points` | integer | - | Number of temperature samples in the case. |
| `n_LF_points` | integer | - | Number of liquid-fraction samples in the case. |
| `has_T` | boolean | - | Whether the case reports any temperature. |
| `has_LF` | boolean | - | Whether the case reports any liquid fraction. |
| `t_max_s` | float | s | Last reported time. |
| `T_peak_K` | float | K | Maximum cell temperature over the case. |
| `dT_max_K` | float | K | Peak temperature rise above ambient. The usual target variable. |
| `T_60s_K`, `T_120s_K`, `T_300s_K`, `T_600s_K` | float | K | Cell temperature at four common elapsed times. Empty where the time lies outside the coverage of the case. |
| `LF_60s`, `LF_120s`, `LF_300s`, `LF_600s` | float | - | Liquid fraction at the same times. |
| `LF_terminal` | float | - | Last reported liquid fraction. |
| `t_onset_melt_s` | float | s | Time at which the liquid fraction first passes 0.01. |
| `t_melt50_s` | float | s | Time at which the liquid fraction reaches 0.5. |

## 10. Long-format files

`*_standardized.csv` holds four rows per case, one for each of the common elapsed times.

| Field | Type | Unit | Description |
|---|---|---|---|
| `case_id` | integer | - | Case identifier. |
| `source_paper` | category | - | Source study. |
| `origin` | category | - | `literature` or `own_simulation`. |
| `time_s` | integer | s | One of 60, 120, 300, 600. |
| `T_K` | float | K | Cell temperature at that time. Empty where outside coverage. |
| `liquid_fraction` | float | - | Liquid fraction at that time. Empty where outside coverage. |

## 11. Mapping files

`*_case_mapping.csv` holds one row per case: `case_id`, the raw descriptors used to rebuild case
identity, `n_steps` and `t_max` for the case, and the provenance fields `source_paper`,
`source_figure`, and `data_type`. The fin mapping file adds a free-text `note` field recording any
judgement made while attaching a source.
