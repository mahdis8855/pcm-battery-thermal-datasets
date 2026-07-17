# Changelog

Version 3.0.0 is the release described in the Data Descriptor. Earlier versions were internal
curation rounds and are not published.

## v3.0.0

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
