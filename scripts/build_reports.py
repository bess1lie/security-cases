"""Build the bilingual static catalog, reports and optional evidence sheets."""
import json
import re
from datetime import date
from html import escape, unescape
from html.parser import HTMLParser
from pathlib import Path

import markdown
from jinja2 import Environment, FileSystemLoader, StrictUndefined
from markupsafe import Markup

ROOT = Path(__file__).resolve().parents[1]
LANGS = ("ru", "en")
ENV = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=True,
                  undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True)
HEAD = re.compile(r'<h([1-6]) id="([^"]+)">(.*?)</h\1>', re.S)


def load(name):
    return json.loads((ROOT / "content" / f"{name}.json").read_text(encoding="utf-8"))


def require(data, fields):
    for field in fields:
        if not isinstance(data.get(field), str) or not data[field].strip():
            raise ValueError(f"Missing text field: {field}")


def source(case, name):
    directory = ROOT / "cases" / case["slug"]
    path = directory / name
    if (not re.fullmatch(r"[\w./-]+", name) or ".." in Path(name).parts
            or name.startswith("/") or not path.is_file()
            or not path.resolve().is_relative_to(directory.resolve())):
        raise ValueError(f"Missing or invalid case file: {path}")
    return path


def catalog():
    cases, slugs, numbers = [], set(), set()
    for case in load("cases"):
        require(case, ("slug", "number", "type", "date"))
        slug = case["slug"]
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug) or slug in slugs:
            raise ValueError(f"Invalid or duplicate slug: {slug}")
        if not case["number"].isdigit() or int(case["number"]) in numbers:
            raise ValueError(f"Invalid or duplicate case number: {slug}")
        slugs.add(slug)
        numbers.add(int(case["number"]))
        if not isinstance(case.get("published"), bool):
            raise ValueError(f"Set published to true or false for {slug}")
        if not case["published"]:
            continue
        date.fromisoformat(case["date"])
        for lang in LANGS:
            require(case[lang], ("title", "task", "result", "advice"))
        for key in ("note", "report_label", "image_alt"):
            if any(key in case[lang] for lang in LANGS) or (key == "image_alt" and case.get("image")):
                for lang in LANGS:
                    require(case[lang], (key,))
        for item in case.get("materials", []):
            require(item, (*LANGS, "path"))
            source(case, item["path"])
        if case.get("image"):
            source(case, case["image"])
        cases.append(case)
    return sorted(cases, key=lambda c: (-date.fromisoformat(c["date"]).toordinal(), c["slug"]))


def render_markdown(path, lang, ui):
    """Keep Python-Markdown's original heading IDs, including the old H1."""
    html = markdown.markdown(path.read_text(encoding="utf-8"),
                             extensions=["tables", "fenced_code", "sane_lists", "toc"])
    toc, title_ids = [], []

    def heading(match):
        level, key, inner = match.groups()
        anchor = f"{lang}-{key}"
        if level == "1":
            title_ids.append(anchor)
            return ""
        link = ""
        if level in ("2", "3"):
            label = unescape(re.sub(r"<[^>]+>", "", inner)).strip()
            toc.append((level, anchor, label))
            link = (f'<a class="anchor" href="#{anchor}" '
                    f'aria-label="{escape(ui["permalink"] + " · " + label)}">#</a>')
        return f'<h{level} id="{anchor}">{inner}{link}</h{level}>'

    body = HEAD.sub(heading, html)
    if len(title_ids) != 1:
        raise ValueError(f"Expected a single Markdown H1 in {path}")
    return {"body": Markup(body), "toc": toc, "heading": title_ids[0]}


class PageLinks(HTMLParser):
    def __init__(self, path, html):
        super().__init__()
        self.ids = set()
        self.path = path
        self.fragments = []
        self.feed(html)
        self.close()
        for name in self.fragments:
            if name not in self.ids:
                raise ValueError(f"Missing anchor #{name} in {path}")

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        name = attributes.get("id")
        if name:
            if name in self.ids:
                raise ValueError(f"Duplicate anchor #{name} in {self.path}")
            self.ids.add(name)
        link = attributes.get("href") or ""
        if link.startswith("#") and len(link) > 1:
            self.fragments.append(link[1:])


def main():
    ui = {lang: load(lang) for lang in LANGS}
    if ui["ru"].keys() != ui["en"].keys():
        raise ValueError("Interface translations do not match")
    cases = catalog()
    types = list(dict.fromkeys(case["type"] for case in cases))
    common = dict(langs=LANGS, ui=ui, telegram="https://t.me/bessiliehh")
    pages = {ROOT / "index.html": ENV.get_template("catalog.html").render(
        **common, base="", cases=cases, types=types, page="catalog")}
    for case in cases:
        for page in ("report", "evidence"):
            if page == "evidence" and not case.get(page):
                continue
            require(case[page], LANGS)
            docs = {lang: render_markdown(source(case, case[page][lang]), lang, ui[lang])
                    for lang in LANGS}
            output = ROOT / "cases" / case["slug"] / f"{page}.html"
            pages[output] = ENV.get_template("report.html").render(
                **common, base="../../", case=case, page=page, docs=docs)
    # Validate all sources and render every page before replacing build output.
    for path, html in pages.items():
        PageLinks(path, html)
    for path, html in pages.items():
        path.write_text(html.rstrip() + "\n", encoding="utf-8")
        print("wrote", path.relative_to(ROOT))


if __name__ == "__main__":
    main()
