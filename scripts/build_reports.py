#!/usr/bin/env python3
"""Render the Markdown case reports into styled HTML pages.

Usage:
    pip install markdown
    python scripts/build_reports.py
"""

import pathlib

import markdown

ROOT = pathlib.Path(__file__).resolve().parents[1]

TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · bess1lie studio</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="../../assets/style.css">
</head>
<body>
<header class="masthead masthead--compact">
  <div class="wrap">
    <div class="topline mono">
      <a href="../../index.html">← All cases</a>
      <span class="stamp">Public · no client data</span>
    </div>
  </div>
</header>
<main class="wrap report">
{body}
</main>
<footer>
  <div class="wrap footer-inner">
    <p class="mono">bess1lie studio · Almaty · UTC+5</p>
    <p><a href="https://t.me/bessiliehh">Telegram</a> · <a href="https://github.com/bess1lie">GitHub</a></p>
  </div>
</footer>
</body>
</html>
"""

CASES = [
    (
        "cases/01-api-security-review/sample-report.md",
        "cases/01-api-security-review/report.html",
        "API Security Review — apihunter lab",
        "Manual triage of a scanner run against a deliberately vulnerable API lab: confirmed, unproven and rejected findings.",
    ),
    (
        "cases/01-api-security-review/evidence.md",
        "cases/01-api-security-review/evidence.html",
        "Evidence — API Security Review",
        "Request and response evidence for each confirmed finding, plus the signals that were not proven.",
    ),
    (
        "cases/02-graphql-dvga/report.md",
        "cases/02-graphql-dvga/report.html",
        "GraphQL Schema Report — DVGA",
        "GraphQL discovery and risk classification against Damn Vulnerable GraphQL Application.",
    ),
    (
        "cases/02-graphql-dvga/evidence.md",
        "cases/02-graphql-dvga/evidence.html",
        "Evidence — GraphQL Review",
        "Introspection output, the unauthenticated user listing, and the heuristic findings that were not confirmed.",
    ),
]


def main() -> None:
    for source, output, title, desc in CASES:
        text = (ROOT / source).read_text(encoding="utf-8")
        body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
        page = TEMPLATE.format(title=title, desc=desc, body=body)
        (ROOT / output).write_text(page, encoding="utf-8")
        print("wrote", output)


if __name__ == "__main__":
    main()
