# Cold Fold · HYDROGENESIS

**James Paul Stanley Jr. · IM_ME · ORCID [0000-0003-1898-6907](https://orcid.org/0000-0003-1898-6907) · Hydrogenesi**

Sealed and frozen 18 December 2026. ▱ ⟐ ⟒ ∞□

This repository holds:

- **Cold Fold Math, Version 1:** *Origin to Elliptical*, with Appendix A.
- **Cold Fold Signatures:** the OSF preregistration, as a frozen pre-submission snapshot.
- **The CERN pack:** abstract, executive summary, references, wiki pages and sign-off sheets.

## Bootstrap

```
python bootstrap.py          # any system with Python 3
./bootstrap.sh               # macOS / Linux
.\bootstrap.ps1              # Windows PowerShell
```

The bootstrap:

1. Checks every file against `SHA256SUMS.txt`.
2. Checks the seal's master hash.
3. Unpacks the frozen preregistration into `unpacked/` and checks it against its own hash list.

It ends with `ONE · HYDROGENESIS` when everything is intact. Exit code 0 means sealed and intact.

## Layout

| Path | Contents |
|---|---|
| `HYDROGENESIS_SEAL.md` | The seal: sigils, statement, master hash, package hashes |
| `math/` | Cold Fold Math, Version 1: sources, sealed docx, its own seal record |
| `frozen/` | `Prereg_Freeze_2026-12-18.zip`, the frozen preregistration package |
| `pack/` | Abstract, executive summary, references, prereg PDF, B01 record, test report, wiki, sign-off sheets |
| `CITATION.cff`, `.zenodo.json` | Citation and Zenodo metadata |
| `SHA256SUMS.txt` | SHA-256 of every file above |

## Status

The preregistration is **frozen but not submitted**. OSF submission waits on the analysis pipeline's Git commit hash (blocker B07). That is the pipeline repository's commit, not this repository's. The other open blockers are:

- B01: three catalogue details;
- B05: the lockfile;
- B06: the shape pipeline.

B02–B04 are approved.

*One path. One nucleus. One. · ONE · HYDROGENESIS*
