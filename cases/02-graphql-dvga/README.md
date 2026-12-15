# Case 02 — GraphQL Review

Target: [Damn Vulnerable GraphQL Application](https://github.com/dolevf/Damn-Vulnerable-GraphQL-Application), run locally in Docker.
Tool: gqlhunter.
Date: 2026-12-15.

## Result

- Introspection enabled (HTTP 200)
- 8 risk findings
- Schema stored: 21 types, 12 queries, 7 mutations

## Files

- `report.md` — gqlhunter Markdown report.
- `raw/report.html` — HTML report.
- `raw/gqlhunter.sarif` — SARIF 2.1.0 export.

## Reproduce

```bash
git clone https://github.com/dolevf/Damn-Vulnerable-GraphQL-Application
cd Damn-Vulnerable-GraphQL-Application
# On this machine the upstream Dockerfile needed a minimal fix:
# python:3.10-slim, apt-get update before install, pip install -r requirements.txt.
docker build -t dvga .
docker run -d --name dvga -p 127.0.0.1:5013:5013 -e WEB_HOST=0.0.0.0 dvga

printf 'targets:\n  - "127.0.0.1"\n  - "localhost"\n' > scope.yaml
gqlhunter discover http://127.0.0.1:5013/graphql --scope scope.yaml
gqlhunter scan http://127.0.0.1:5013/graphql --scope scope.yaml
gqlhunter report --db <scan>.db --format markdown -o report.md
```
