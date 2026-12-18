# Cold Fold Signatures

**Cold Fold Signatures** is a preregistered observational test by James Paul Stanley Jr. (ORCID 0000-0003-1898-6907, Hydrogenesi). It asks whether three signatures predicted by the Cold Fold framework appear in galaxy survey data at a level that survey-matched ΛCDM mocks do not reproduce. A pre-submission snapshot was frozen on 18 December 2026.

## Contents

1. Scope
2. Signatures
3. Data
4. Null model
5. Statistics and blinding
6. Status
7. See also

## Scope

The study tests observable signatures only. The framework's causal chain (Cold Fold → seam → seal → vacuum → Absolute Dynamo → universe) and its origin sequence are background, not registered claims. The stage-placement test (Test S) has its own, second registration.

## Signatures

| Signature | Statistic | Null | Tail | Smallest effect |
|---|---|---|---|---|
| H, handedness | (N_R − N_L)/(N_R + N_L) | E[H] = 0 | two-sided | \|H\| ≥ 0.01 |
| B, boundary | min_r d ln n_gal / d ln r | mock mean | lower | ≥ 0.2 below mock mean |
| Q_s, secretion | tr Σ_mock / tr Σ_obs over (log M, λ_spin, e, c) | Q_s = 1 | upper | Q_s ≥ 1.10 |

## Data

- **Primary:** Galaxy Zoo DESI v1.0.1 [1] on Legacy Surveys images [3], DESI DR1 redshifts [2], 0.02 ≤ z < 0.10 in four bins.
- **Replication:** SDSS DR17 [4] spirals from Galaxy Zoo 2 [5]; winding from Galaxy Zoo 1 [6, 7], corrected for volunteer S-wise bias [8].
- **Q_s shapes:** e = √(1 − q²) from PSF-corrected adaptive moments [14, 15], R_e, and c = r₉₀/r₅₀, measured raw from DR9 r-band images by one frozen pipeline. Mock galaxies are injected into the same images. No catalogue shape values are used.

## Null model

10,000 FastPM [11] mocks at AbacusSummit [10] cosmology c000 (Planck 2018 [9]), master seed 20261203. They are calibrated on phases ph000–ph019 and validated on held-out ph020–ph024 against criteria V1–V9. Galaxy stellar masses come from UniverseMachine [12]; mock shapes come from IllustrisTNG [13] galaxies.

## Statistics and blinding

Family-wise α = 0.01 with Holm correction [17]. Each test ends in one class: Supported, Not supported, or Underpowered/Not evaluable. The pipeline is frozen on mocks. Survey runs before unblinding use scrambled inputs, and the real statistic is computed once.

## Status

| Item | State |
|---|---|
| Pre-submission snapshot | Frozen 18 Dec 2026 |
| OSF registration | Waits on the pipeline commit hash |
| Catalogue record (B01) | Drafted; 3 details open |
| Q_s mass catalogue (CIGALE [16]) | Approved |
| Mock validation V1–V9 | Adopted as written |
| Fallback phase split | Approved |
| Lockfile, shape pipeline, commit hash | Open |
| 8 pending suggestions | Accepted 18 Dec 2026 |

## See also

- [[Cold Fold Math, Version 1|Cold_Fold_Math_Version_1]]
- References: 03_References.md in this pack (numbers in brackets above).
