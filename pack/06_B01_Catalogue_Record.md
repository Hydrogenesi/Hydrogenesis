# B01 — Catalogue record (drafted 18 Dec 2026)

Written into the prereg as amendment A7. Checksums are the providers' published values; confirm on download.

| Role | Release | File | HDU / format | Columns used | Source |
|---|---|---|---|---|---|
| Morphology (H sample) | Galaxy Zoo DESI v1.0.1, Zenodo doi:10.5281/zenodo.8360385, 19 Sep 2023, CC BY 4.0 | gz_desi_deep_learning_catalog_friendly.parquet (658.8 MB, MD5 114785d00c4d4f2208185bee73dd08b8) | Parquet | {question}-dr8_{answer}_fraction, e.g. has-spiral-arms-dr8_yes_fraction, disk-edge-on-dr8_yes_fraction; ID/coordinate names to confirm | [Zenodo](https://zenodo.org/records/8360385), [HF schema](https://huggingface.co/datasets/mwalmsley/gz_desi/blame/main/README.md) |
| Morphology redshifts | same record | external_catalog.parquet (1.6 GB, MD5 1d8ed3b5660487b5bae58cfee3e4cf0e) | Parquet | redshift | [Zenodo](https://zenodo.org/records/8360385) |
| Redshifts | DESI DR1 (iron), zcatalog v1 | spectro/redux/iron/zcatalog/v1/zall-pix-iron.fits | ZCATALOG | TARGETID, Z, ZERR, ZWARN, SPECTYPE, ZCAT_PRIMARY, TARGET_RA, TARGET_DEC, BGS_TARGET (main survey only) | [DESI data model](https://desidatamodel.readthedocs.io/en/latest/DESI_SPECTRO_REDUX/SPECPROD/zcatalog/v1/zpix-SURVEY-PROGRAM.html) |
| Groups (B) | DESI DR1 BGS Galaxy Groups, SelfCalGroupFinder v1.0 | bgs-groups-dr1-v1.0.fits | GALAXIES | IGRP, M_HALO (M_sun/h, whole group), N_SAT (excl. central), IS_SAT, P_SAT, L_TOT | [DESI DR1 VAC](https://data.desi.lbl.gov/doc/releases/dr1/vac/bgs-groups/) |
| Stellar mass (B02, proposed) | DESI DR1 Stellar Mass and Emission Line v1.0 | dr1_galaxy_stellarmass_lineinfo_v1.0.fits | EMLINES_MASS | MASS_CG (CIGALE, M_sun); sample SPECTYPE==GALAXY, ZWARN==0 | [DESI DR1 VAC](https://data.desi.lbl.gov/doc/releases/dr1/vac/stellar-mass-emline/) |

Facts found:
- GZ DESI has no handedness column; R and L come only from the frozen classifier.
- A second DR1 group catalogue exists (Gfinder, Yang et al., GRP_LOGM, RICH). The prereg names the SelfCalGroupFinder one; keep that.
- The prereg's old line listing DR8 sweep shape columns (SHAPEEXP_*, FRACDEV) was replaced with the DR9 r-band raw shapes.

Still open in B01:
1. Exact ID and coordinate column names in the friendly parquet. Zenodo is blocked from this workspace, so its header couldn't be read.
2. GZ DESI → DESI cross-match rule and radius.
3. Halo-mass overdensity: the prereg says 200× mean density; the provider page doesn't state it.
4. Confirm the published MD5s, and record SHA-256, on download.
