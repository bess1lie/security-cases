#!/usr/bin/env python3
"""Render the Markdown case reports into styled bilingual HTML pages.

Each case has a Russian and an English source. The page contains both
rendered bodies; the RU/EN switch toggles them with CSS and localStorage.

Usage:
    pip install markdown
    python scripts/build_reports.py
"""

import pathlib
import re

import markdown

ROOT = pathlib.Path(__file__).resolve().parents[1]

TEMPLATE = """<!doctype html>
<html lang="ru">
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
    if (localStorage.getItem("bess-lang") === "en") document.documentElement.setAttribute("data-lang", "en");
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
          <div class="seg" role="group" aria-label="Language">
            <button type="button" data-lang-btn="ru" aria-pressed="true">RU</button>
            <button type="button" data-lang-btn="en" aria-pressed="false">EN</button>
          </div>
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
{bodies}
  <p class="report-back"><a href="../../index.html">← All cases</a></p>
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
    {
        "case": "Case 01",
        "kind": "API review",
        "target": "apihunter lab",
        "date": "2026-12-15",
        "output": "cases/01-api-security-review/report.html",
        "sources": {
            "ru": "cases/01-api-security-review/sample-report.md",
            "en": "cases/01-api-security-review/sample-report.en.md",
        },
        "desc": "Manual triage of a scanner run against a deliberately vulnerable API lab: confirmed, unproven and rejected findings.",
        "stamps": [("stamp--red", "4 confirmed"), ("stamp--dashed", "2 unproven"), ("stamp--info", "15 raw")],
        "links": [("evidence.html", "Evidence"), ("raw/report.html", "Raw tool output"), ("raw/report.sarif", "SARIF")],
    },
    {
        "case": "Case 01",
        "kind": "Evidence",
        "target": "apihunter lab",
        "date": "2026-12-15",
        "output": "cases/01-api-security-review/evidence.html",
        "sources": {
            "ru": "cases/01-api-security-review/evidence.ru.md",
            "en": "cases/01-api-security-review/evidence.md",
        },
        "desc": "Request and response evidence for each confirmed finding, plus the signals that were not proven.",
        "stamps": [("stamp--red", "4 confirmed"), ("stamp--dashed", "2 unproven")],
        "links": [("report.html", "Report"), ("raw/evidence.txt", "Raw log")],
    },
    {
        "case": "Case 02",
        "kind": "GraphQL review",
        "target": "DVGA",
        "date": "2026-12-15",
        "output": "cases/02-graphql-dvga/report.html",
        "sources": {
            "ru": "cases/02-graphql-dvga/report.ru.md",
            "en": "cases/02-graphql-dvga/report.md",
        },
        "desc": "GraphQL discovery and risk classification against Damn Vulnerable GraphQL Application.",
        "stamps": [("stamp--red", "1 confirmed"), ("stamp--dashed", "8 heuristic"), ("stamp--info", "Introspection open")],
        "links": [("evidence.html", "Evidence"), ("raw/gqlhunter.sarif", "SARIF")],
    },
    {
        "case": "Case 02",
        "kind": "Evidence",
        "target": "DVGA",
        "date": "2026-12-15",
        "output": "cases/02-graphql-dvga/evidence.html",
        "sources": {
            "ru": "cases/02-graphql-dvga/evidence.ru.md",
            "en": "cases/02-graphql-dvga/evidence.md",
        },
        "desc": "Introspection output, the unauthenticated user listing, and the heuristic findings that were not confirmed.",
        "stamps": [("stamp--red", "1 confirmed"), ("stamp--dashed", "8 heuristic")],
        "links": [("report.html", "Report"), ("raw/gqlhunter.sarif", "SARIF")],
    },
]

HEAD_RE = re.compile(r"<h([1-6]) id=\"([^\"]+)\">(.*?)</h\1>", re.S)


def plain(html: str) -> str:
    return re.sub(r"<[^>]+>", "", html).strip()


def render_body(text: str, lang: str) -> tuple[str, str]:
    body = markdown.markdown(
        text, extensions=["tables", "fenced_code", "sane_lists", "toc"]
    )
    heads = HEAD_RE.findall(body)
    toc_items = [
        f'<li class="toc-h{level}"><a href="#{lang}-{hid}">{plain(inner)}</a></li>'
        for level, hid, inner in heads
        if level in ("2", "3")
    ]
    toc = ""
    if toc_items:
        toc = (
            '<nav class="toc" aria-label="Contents">'
            '<p class="mono toc-title">Index</p>'
            f"<ol>{''.join(toc_items)}</ol></nav>"
        )

    def repl(m: re.Match) -> str:
        level, hid, inner = m.group(1), lang + "-" + m.group(2), m.group(3)
        anchor = ""
        if level in ("2", "3"):
            anchor = f'<a class="anchor" href="#{hid}" aria-label="Link to section">#</a>'
        return f'<h{level} id="{hid}">{inner}{anchor}</h{level}>'

    return HEAD_RE.sub(repl, body), toc


def meta_block(case: dict) -> str:
    stamps = "".join(
        f'<li class="stamp {cls}">{label}</li>' for cls, label in case["stamps"]
    )
    links = "".join(f'<a href="{href}">{label}</a>' for href, label in case["links"])
    return (
        '<dl class="report-meta mono">'
        f'<div><dt>Target</dt><dd>{case["target"]}</dd></div>'
        f'<div><dt>Date</dt><dd>{case["date"]}</dd></div>'
        "<div><dt>Languages</dt><dd>RU · EN</dd></div>"
        "<div><dt>Contact</dt><dd>t.me/bessiliehh</dd></div>"
        "</dl>"
        f'<ul class="stamps">{stamps}</ul>'
        f'<p class="report-links">{links}</p>'
    )


def render(case: dict) -> None:
    meta = meta_block(case)
    blocks = []
    title = case["kind"]
    for lang in ("ru", "en"):
        source = (ROOT / case["sources"][lang]).read_text(encoding="utf-8")
        body, toc = render_body(source, lang)
        if lang == "ru":
            h1 = re.search(r"<h1[^>]*>(.*?)</h1>", body, flags=re.S)
            if h1:
                title = plain(h1.group(1))
        split = re.search(r"</h1>", body)
        if split:
            body = body[: split.end()] + "\n" + meta + "\n" + toc + "\n" + body[split.end():]
        else:
            body = meta + "\n" + toc + "\n" + body
        blocks.append(
            f'<div class="report-body" lang="{lang}">\n'
            f'<p class="mono report-kicker">{case["case"]} · {case["kind"]}</p>\n'
            f"{body}\n</div>"
        )

    page = TEMPLATE.format(title=title, desc=case["desc"], bodies="\n".join(blocks))
    (ROOT / case["output"]).write_text(page, encoding="utf-8")
    print("wrote", case["output"])


def main() -> None:
    for case in CASES:
        render(case)


if __name__ == "__main__":
    main()
