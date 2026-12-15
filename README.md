# security-cases

Public security case studies: scope, evidence, triage and fixes. Each case includes the raw tool output, so the conclusions can be checked instead of trusted.

## Cases

| Case | Target | Tool | Result |
|---|---|---|---|
| [01 — API Security Review](cases/01-api-security-review/sample-report.md) | apihunter vulnerable lab | apihunter 1.2.1 | 15 raw findings → 8 issues → 4 confirmed, 2 need context |
| [02 — GraphQL Review](cases/02-graphql-dvga/report.md) | Damn Vulnerable GraphQL Application | gqlhunter | Introspection enabled, 8 risk findings, 21 types |

## View

- https://bess1lie.github.io/security-cases/
- Or open `index.html` locally.

Reports are rendered from Markdown to styled HTML with `scripts/build_reports.py`:

```bash
pip install markdown
python scripts/build_reports.py
```

## Disclaimer

All targets are deliberately vulnerable labs or systems I own. Nothing here was tested without written permission. No client data is published.

## Contact

Telegram: [@bessiliehh](https://t.me/bessiliehh) · GitHub: [bess1lie](https://github.com/bess1lie)
