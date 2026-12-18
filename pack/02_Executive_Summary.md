# Executive summary

**Cold Fold Signatures: preregistered observational test · frozen 18 Dec 2026**

## The question

Do three signatures predicted by the Cold Fold framework appear in galaxy survey data at a level that survey-matched ΛCDM mocks do not reproduce? The framework itself is background, not the thing tested.

## The three tests

| Signature | Statistic | Null | Tail | Smallest effect |
|---|---|---|---|---|
| H, handedness | (N_R − N_L)/(N_R + N_L) | E[H] = 0 | two-sided | \|H\| ≥ 0.01 |
| B, boundary | min_r d ln n_gal / d ln r | mock mean | lower | ≥ 0.2 below mock mean |
| Q_s, secretion | tr Σ_mock / tr Σ_obs over (log M, λ_spin, e, c) | Q_s = 1 | upper | Q_s ≥ 1.10 |

## Design

- **Data:** Galaxy Zoo DESI v1.0.1 on Legacy Surveys DR8 images with DESI DR1 redshifts at 0.02 ≤ z < 0.10 (primary). SDSS DR17 with Galaxy Zoo 2 and 1 (replication).
- **Shapes for Q_s:** e = √(1 − q²) from PSF-corrected adaptive moments, R_e, and c = r₉₀/r₅₀, all measured raw from DR9 r-band images by one frozen pipeline. Mock galaxies are injected into the same images and measured the same way. No catalogue shape values.
- **Null:** 10,000 FastPM mocks at AbacusSummit c000, master seed 20261203, calibrated on phases ph000–ph019 and validated on held-out ph020–ph024 (criteria V1–V9).
- **Statistics:** family-wise α = 0.01, Holm correction. Each result ends in one class: Supported, Not supported, or Underpowered/Not evaluable.
- **Blinding:** the pipeline is frozen on mocks; survey runs before unblinding use scrambled inputs; the real statistic is computed once.

## Status

- **Frozen:** the pre-submission snapshot, 18 Dec 2026 (Prereg_Freeze_2026-12-18.zip, SHA-256 1ce0c0adaa7da274a4cb9fb9bc4ce1184162568fd8afb73fec568b7f1841a393).
- **Not yet registered on OSF.** Blockers, 18 Dec 2026:
  - Approved: Q_s mass catalogue (B02), V1–V9 adopted as written (B03), fallback phase split (B04); all 8 suggestions accepted.
  - Drafted: catalogue record (B01), with three details still open.
  - Open: requirements.txt lockfile (B05), shape pipeline built and tested on mocks (B06), pipeline commit hash (B07, the final gate).
- **Separate registration:** the stage-placement test (Test S) has its own, second registration.

## Integrity at freeze

| Check | Result |
|---|---|
| Phoenix-2.0-Apex-Edition tests (ce02783) | 266 passed, 9 expected failures documenting known bugs |
| Phoenix-2.0-Apex-Edition audit | 38 / 38 |
| phoenix_archive tests (23a0e84) | 429 passed |
| Operator audit (30 operators) | 0 failed, 30 pending |
| Cold Fold Math, Version 1 seal | 4 / 4 SHA-256 match |

## Author

James Paul Stanley Jr. · Independent researcher · ORCID 0000-0003-1898-6907 · github.com/Hydrogenesi
