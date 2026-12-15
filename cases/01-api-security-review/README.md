# Case 01 — API Security Review

Target: deliberately vulnerable API lab from the apihunter repository (`workspace-research/github-portfolio/pass-1/apihunter/lab`).
Tool: apihunter-bess1lie 1.2.1.
Date: 2026-12-15.

## Result

15 raw scanner findings → 8 issues after triage:

- 4 confirmed (missing auth, CORS wildcard with credentials, debug leak, missing headers / server disclosure)
- 2 need context (possible BOLA, possible SQL injection)
- 1 informational (rate limiting)
- 1 not applicable to production (cleartext HTTP in the lab spec)

## Files

- `sample-report.md` — the human-written report: scope, methodology, findings, fixes, retest.
- `raw/report.md`, `raw/report.html`, `raw/report.sarif` — unedited tool output.
- `raw/evidence.txt` — manual curl verification of each finding.

## Reproduce

```bash
cd apihunter
python3 lab/app.py            # serves http://127.0.0.1:8001
apihunter discover http://127.0.0.1:8001 --scope lab/scope.yaml --db apihunter.db
apihunter scan http://127.0.0.1:8001 --scope lab/scope.yaml --db apihunter.db --allow-private --profile balanced
apihunter report 1 --db apihunter.db --format markdown -o report.md
```
