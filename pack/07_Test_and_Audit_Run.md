# Test and audit run — 18 Dec 2026

| Check | Result |
|---|---|
| Phoenix-2.0-Apex-Edition pytest (ce02783) | 266 passed, 9 xfailed, 0 failed |
| Phoenix-2.0-Apex-Edition tools/apex-audit.sh | 38 / 38 passed |
| phoenix_archive pytest (23a0e84) | 429 passed, 0 failed |
| phoenix_archive validate_structure.sh | all passed |
| phoenix_archive validate_substrate.sh | 1 error: CODEX-INDEX.md has no "Substrate" section; 1 warning: no Sovereign Kernel reference |
| phoenix_archive integration_validator.py | 19 / 20: TheThird/README.md missing |
| phoenix-quantumonix | no tests in repo |
| Operator audit (30-row matrix) | PASS 0 · PENDING 30 · FAIL 0. All 30 canonical files + SHA-256 verified; 9 runtime, 5 test files verified; 6 pairings resolve both ways. Pending: execution evidence (30), plate_id (30) |
| Version 1 seal (SHA-256) | 4 / 4 OK: Sealed.docx, Origin_to_Elliptical_Revised.md, Appendix_A_Final.md, seal_block.md |

Evidence: operator_audit/evidence/pytest_apex_full_2026-12-18.xml, pytest_archive_full_2026-12-18.xml, operator_audit/audit-report.json.

Fixes the archive needs (two files, in the repo, not done here): add TheThird/README.md; add a Substrate section to CODEX-INDEX.md that names the Sovereign Kernel.
