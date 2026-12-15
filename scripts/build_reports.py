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
<link rel="icon" href="../../assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="../../assets/fonts/JetBrainsMono-Regular.otf" as="font" type="font/otf" crossorigin>
<script>
(function () {{
  try {{
    if (localStorage.getItem("bess-theme") === "dark") document.documentElement.setAttribute("data-theme", "dark");
  }} catch (e) {{ /* storage can be disabled */ }}
}})();
</script>
<link rel="stylesheet" href="../../assets/style.css">
<script src="../../assets/app.js" defer></script>
</head>
<body>
<header class="masthead masthead--compact">
  <div class="wrap">
    <div class="topline mono">
      <a href="../../index.html">← All cases</a>
      <div class="topline-right">
        <span class="stamp">Public · no client data</span>
        <div class="controls">
          <button type="button" class="theme-toggle" id="themeToggle" aria-label="Toggle theme" aria-pressed="false" title="Theme">
            <svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8Z"/></svg>
            <svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.9 4.9l1.4 1.4m11.4 11.4 1.4 1.4M2 12h2m16 0h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>
          </button>
        </div>
      </div>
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
