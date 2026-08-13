# Coastal Erosion Vulnerability Mapping — Suffolk Coast (Benacre to Thorpeness)

Mapping relative coastal erosion vulnerability along the east Suffolk coast using
**publicly available geospatial data only**, in a reproducible Python pipeline that
combines GIS spatial overlay with a machine-learning audit.

## Overview
A Coastal Vulnerability Index (CVI) is built for 33 NCERM frontages between Benacre
and Thorpeness (Shoreline Management Plan 7). Four open-data indicators — coastal
retreat, elevation, slope, and geomorphology — are normalised, weighted, and combined
into absolute and relative vulnerability classifications, then validated against
independently published field retreat rates (Brooks & Spencer, 2010).

## Open data sources (not redistributed here — download from source)
- **NCERM National 2024** — coastal erosion projections — Environment Agency (OGL v3.0)
- **OS Terrain 50** — 50 m elevation model — Ordnance Survey (OGL v3.0)
- **BGS Geology 625k (superficial)** — geomorphology — British Geological Survey (OGL v3.0)
- **Brooks & Spencer (2010)** — validation retreat rates — published literature

## Pipeline (scripts/, run in order)
| Script | Purpose |
|--------|---------|
| 01_inspect_ncerm.py | Inspect NCERM layers |
| 02b_smp7_frontages.py | Filter to SMP7 frontages |
| 03_clip_frontage.py | Clip to Benacre–Thorpeness; derive retreat rate |
| 05_build_dem.py | Mosaic OS Terrain 50; compute elevation & slope |
| 06_segment_table.py | Zonal stats → segment indicator table |
| 07_get_geology.py / 08_join_geology.py | BGS geology indicator |
| 09_classify.py / 10_classify_relative.py | Normalise, weight, classify |
| 11_validate.py | Validate vs Brooks & Spencer (2010) |
| 12_rf_audit.py | Random Forest audit of indicator weighting |
| f01–f11_*.py | Generate figures |
| t01–t09_*.py | Generate tables |

## Key results
- North–south erosion gradient reproduced from open data (Covehithe/Benacre high;
  Dunwich/Minsmere low).
- Classification robust across three weighting scenarios.
- Random Forest audit: retreat rate dominates; geomorphology near-constant hence
  statistically uninformative on this uniformly soft coast.
- Validation: 100% high/low concordance, Spearman rho = 0.667, vs published field rates.

## Requirements
Python 3, with: geopandas, rasterio, rasterstats, scikit-learn, scipy, matplotlib, pandas.

## Licence
Analysis code: for academic dissertation use. Source datasets under their own licences (OGL v3.0).
