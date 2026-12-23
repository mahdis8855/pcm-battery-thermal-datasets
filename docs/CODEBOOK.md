# Codebook

Every field of the released files. Empty cells mean that the source does not report the quantity. Units follow the field name.

## Identity

| Field | Type | Unit | Definition |
|---|---|---|---|
| `case_id` | integer | - | Record number inside one dataset. Primary key that links the files of that dataset. |
| `physical_case_id` | text | - | Identifier of the physical case (P001 to P139). The same value in two records means the same published curve or run. Use it to join the two datasets without counting a case twice. |
| `record_role` | category | - | primary: the reference record of a physical case. copy: the same record repeated in the fin dataset as a no-fin baseline. repeat: a second, separate reading of the same published curve. |
| `linked_record` | text | - | For copy and repeat records, the dataset and case_id of the primary record, for example nano:16. Empty for primary records. |
| `record_class` | category | - | transient T + LF: at least 10 samples of both temperature and liquid fraction. transient T: at least 10 temperature samples and at most one liquid-fraction value. endpoint: a single reported value, no time history. |
| `enhancement` | category | - | none, nanoparticle, metal_fin or pcm_strip (strips of PCM on the cell face, no metal). |

## Provenance

| Field | Type | Unit | Definition |
|---|---|---|---|
| `source` | category | - | Study the record comes from. Grouping variable for study-level splits. |
| `source_doi` | text | - | DOI of the source study. Empty for the authors' own simulations. |
| `source_figure` | text | - | Figure or table of the source and the curve or row read from it. For own simulations, "baseline + nano DOE" (design-of-experiments run). |
| `origin` | category | - | literature or own_simulation. |
| `reading` | category | - | raster: traced from an image. vector: read from the vector paths of the figure in the PDF. transcribed: printed number copied from a table, label or text. simulation: exported from the solver. |
| `curve_status` | category | - | Change with respect to the original release: unchanged, re-digitized, completed, corrected, split from merged record. |

## Operating condition

| Field | Type | Unit | Definition |
|---|---|---|---|
| `load_profile` | category | - | constant-rate discharge, constant heat flux (capric acid case of Kumar2025) or charge-discharge cycling (Taghilou2022). |
| `temperature_quantity` | category | - | Which cell temperature the source plots: maximum cell temperature, maximum surface temperature, cell centre temperature or lumped cell temperature. |
| `C_rate` | number | 1/h | Discharge rate as a multiple of the nominal capacity. |
| `h_W_m2K` | number | W m-2 K-1 | Convection coefficient at the outer surface. 0 means an adiabatic outer boundary, not a missing value. |
| `T_ambient_K` | number | K | Ambient temperature. |
| `T_initial_K` | number | K | Initial temperature of the cell and the PCM. Equal to T_ambient_K except for Taghilou2022, where it is 298.15 K in every case. |

## Uncertainty

| Field | Type | Unit | Definition |
|---|---|---|---|
| `u_T_K` | number | K | Standard uncertainty (k = 1) of the digitized temperature. 0 for simulations. Covers the reading of the figure only, not the error of the source model. |
| `u_LF` | number | 1 | Standard uncertainty (k = 1) of the digitized liquid fraction. 0 for simulations. |

## Cell

| Field | Type | Unit | Definition |
|---|---|---|---|
| `capacity_Ah` | number | Ah | Nominal cell capacity. |
| `voltage_V` | number | V | Nominal cell voltage. |
| `cell_length_mm` | number | mm | In-plane length of the cooled face of the cell. |
| `cell_width_mm` | number | mm | In-plane width of the cooled face of the cell. |
| `cell_cp_J_kgK` | number | J kg-1 K-1 | Specific heat of the cell. |
| `cell_k_W_mK` | number | W m-1 K-1 | Thermal conductivity of the cell as listed by the source; the in-plane value where the source gives direction-dependent values. |

## PCM

| Field | Type | Unit | Definition |
|---|---|---|---|
| `pcm_type` | category | - | PCM name in the controlled vocabulary: RT-25, RT-42, n-octadecane, n-eicosane, n-docosane, n-tetracosane, n-pentacosane, capric acid. |
| `pcm_thickness_mm` | number | mm | Thickness of the PCM layer. Length scale of the Biot and Fourier numbers. |
| `pcm_rho_kg_m3` | number | kg m-3 | Density of the base PCM, solid phase, as tabulated by the source. |
| `pcm_cp_J_kgK` | number | J kg-1 K-1 | Specific heat of the base PCM, solid phase, as tabulated by the source. |
| `pcm_k_W_mK` | number | W m-1 K-1 | Thermal conductivity of the base PCM, solid phase, as tabulated by the source. |
| `pcm_k_liquid_W_mK` | number | W m-1 K-1 | Thermal conductivity of the base PCM, liquid phase, where the source gives one. |
| `pcm_latent_heat_J_kg` | number | J kg-1 | Latent heat of fusion of the base PCM. Not reduced for the nanoparticle content. |
| `T_solidus_K` | number | K | Solidus temperature, or the melting point where the source gives a single value. |
| `T_liquidus_K` | number | K | Liquidus temperature. Empty where the source gives a single melting point. |

## Enhancement

| Field | Type | Unit | Definition |
|---|---|---|---|
| `graphene_vol_pct` | number | vol% | Graphene loading (nanoparticle dataset). |
| `CuO_vol_pct` | number | vol% | Copper oxide loading (nanoparticle dataset). |
| `Al_vol_pct` | number | vol% | Aluminum loading (nanoparticle dataset). |
| `Cu_vol_pct` | number | vol% | Copper loading (nanoparticle dataset). |
| `np_total_vol_pct` | number | vol% | Sum of the four loadings (nanoparticle dataset). |
| `fin_count_per_side` | number | - | Number of metal fins on one side of the cell (fin dataset). |
| `fin_thickness_mm` | number | mm | Fin thickness (fin dataset). |
| `fin_spacing_mm` | number | mm | Clear distance between neighboring fins, where reported (fin dataset). |
| `fin_inclination_deg` | number | degree | Fin angle from the horizontal: 0 horizontal, 90 vertical, 15 V-shaped, -15 A-shaped (fin dataset). |
| `fin_material` | category | - | Copper or Aluminum (fin dataset). |
| `fin_k_W_mK` | number | W m-1 K-1 | Thermal conductivity of the fin metal (fin dataset). |
| `fin_metal_width_fraction` | number | 1 | Fin count times fin thickness divided by the cell width (fin dataset). |
| `fin_conductance_ratio` | number | 1 | Fin-metal conductivity divided by the solid-phase PCM conductivity (fin dataset). |
| `strip_count_per_side` | number | - | Number of PCM strips on one side of the cell (fin dataset, Kumar2025 Models 2 to 5). |
| `strip_width_mm` | number | mm | Width of a PCM strip. |
| `strip_gap_mm` | number | mm | Gap between PCM strips. |
| `strip_orientation_deg` | number | degree | Orientation of the PCM strips: 0 horizontal, 90 vertical. |
| `format_scale` | category | - | small (0.3 Ah) or large (300 Ah) for the two cell formats of Ismail2025; empty otherwise (fin dataset). |

## Derived

| Field | Type | Unit | Definition |
|---|---|---|---|
| `k_eff_W_mK` | number | W m-1 K-1 | Effective thermal conductivity from the Maxwell relation, shape factor 3. Equals pcm_k_W_mK without particles. |
| `rho_eff_kg_m3` | number | kg m-3 | Volume-weighted effective density. |
| `cp_eff_J_kgK` | number | J kg-1 K-1 | Effective specific heat, rhocp_eff divided by rho_eff. |
| `rhocp_eff_J_m3K` | number | J m-3 K-1 | Volume-weighted effective volumetric heat capacity. |
| `alpha_eff_m2_s` | number | m2 s-1 | Effective thermal diffusivity, k_eff divided by rhocp_eff. |
| `Lc_m` | number | m | Length scale of the dimensionless groups, the PCM thickness. |
| `Biot` | number | 1 | h Lc / k_eff. |

## Response

| Field | Type | Unit | Definition |
|---|---|---|---|
| `time_s` | number | s | Elapsed time from the start of the load (time-series and standardized files). |
| `T_K` | number | K | Cell temperature, as defined by temperature_quantity (time-series and standardized files). Empty where not reported. |
| `liquid_fraction` | number | 1 | Fraction of the PCM that has melted, 0 to 1 (time-series and standardized files). Empty where not reported. |
| `Fourier` | number | 1 | alpha_eff t / Lc^2 (time-series files). |

## Case summary

| Field | Type | Unit | Definition |
|---|---|---|---|
| `n_T_points` | integer | - | Number of temperature samples (case-feature files). |
| `n_LF_points` | integer | - | Number of liquid-fraction samples (case-feature files). |
| `has_T` | boolean | - | True if the record holds any temperature value (case-feature files). |
| `has_LF` | boolean | - | True if the record holds any liquid-fraction value (case-feature files). |
| `t_max_s` | number | s | Last reported time. For endpoint records, the nominal end of discharge, 3600 s divided by the C-rate, or the end time given by the source (case-feature files). |
| `T_peak_K` | number | K | Highest temperature of the record (case-feature files). |
| `dT_max_K` | number | K | T_peak_K minus T_initial_K. The original release used the ambient temperature as reference (case-feature files). |
| `T_60s_K` | number | K | Temperature at 60 s, linear interpolation. Empty outside the reported time span (case-feature files). |
| `LF_60s` | number | 1 | Liquid fraction at 60 s, linear interpolation. Empty outside the reported time span (case-feature files). |
| `T_120s_K` | number | K | Temperature at 120 s, linear interpolation. Empty outside the reported time span (case-feature files). |
| `LF_120s` | number | 1 | Liquid fraction at 120 s, linear interpolation. Empty outside the reported time span (case-feature files). |
| `T_300s_K` | number | K | Temperature at 300 s, linear interpolation. Empty outside the reported time span (case-feature files). |
| `LF_300s` | number | 1 | Liquid fraction at 300 s, linear interpolation. Empty outside the reported time span (case-feature files). |
| `T_600s_K` | number | K | Temperature at 600 s, linear interpolation. Empty outside the reported time span (case-feature files). |
| `LF_600s` | number | 1 | Liquid fraction at 600 s, linear interpolation. Empty outside the reported time span (case-feature files). |
| `LF_terminal` | number | 1 | Last reported liquid fraction (case-feature files). |
| `t_onset_melt_s` | number | s | First sample time with liquid fraction above 0.01 (case-feature files). |
| `t_melt50_s` | number | s | First sample time with liquid fraction of 0.5 or more (case-feature files). |

## Validation tables

| File | Content |
|---|---|
| `digitization_uncertainty.csv` | One row per source figure and variable: axis scale per pixel (raster) or per point (vector), line width, RMS trace residual, standard and expanded (k = 2) uncertainty. |
| `repeat_digitization.csv` | Mean, RMS and maximum difference between two readings of the same published curve. |
| `published_value_checks.csv` | Released values against numbers printed in, or plotted in another figure of, the same source. |
| `corrections.csv` | Every record changed since the original release, with the change and the reason. |
| `within_study_series.csv`, `within_study_summary.csv` | One-factor series inside single studies and their rank correlations. |
| `between_study_variance.csv` | Share of the variance of ln(peak rise) that lies between studies. |
| `cross_study_errors.csv`, `cross_study_predictions.csv`, `cross_study_fewshot.csv` | Leave-one-study-out and random-split tests. |
