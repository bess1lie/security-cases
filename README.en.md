# security-cases

[Русский](README.md) · **English**

Two REST API and GraphQL security reviews for developers and security practitioners. The Russian and English reports illustrate how to describe review scope, substantiate observations and make recommendations.

**Status:** public training catalogue with two bilingual cases.

[Open the case catalogue](https://bess1lie.github.io/security-cases/)

- **REST API** — a review of access controls for administrative data.
- **GraphQL** — a review of data visibility without signing in.

Each report covers the scope, observations and recommendations. Both cases use training applications. The material illustrates the method and conclusions within those environments. Conduct similar checks only on your own systems or with the owner's permission. Contact [@bessiliehh](https://t.me/bessiliehh).

The repository code is licensed under [MIT](LICENSE).

## Build and view

Python 3.10 or later is required. Run the documented commands from the repository root.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/build_reports.py
.venv/bin/python -m http.server 8000 --bind 127.0.0.1
```

Open the [local catalogue](http://127.0.0.1:8000/) or the generated `index.html` directly from disk. Viewing makes no requests to a data server.

- `content/cases.json` has one record per case and supplies the title, result and summary.
- `content/ru.json` and `content/en.json` supply shared text.
- `templates/` contains the Jinja2 templates. The builder generates `index.html`, `cases/<slug>/report.html` and, when an appendix is supplied, `cases/<slug>/evidence.html`. Edit the sources instead of the generated pages.
- `assets/` contains shared styles, artwork, fonts and controls. The styling and animation apply to all cards.

## Add a training case

1. Create `cases/03-example/` and add `report.ru.md` and `report.en.md`. Each language has one top-level heading. The English report can use this structure.

   ```markdown
   # Report title

   ## Review scope

   Which materials the review covers.

   ## Results

   Confirmed observations and limitations.

   ## Recommendations

   What to address first.
   ```

2. Add one object to the array in `content/cases.json`. Replace the sample date, titles and copy before rebuilding.

   ```json
   {
     "slug": "03-example",
     "number": "03",
     "type": "REST API",
     "date": "2026-12-16",
     "published": true,
     "ru": {
       "title": "Название кейса",
       "task": "Что проверяли и на каком учебном приложении.",
       "result": "Краткий проверенный итог для карточки и страницы кейса.",
       "advice": "Рекомендация для владельца."
     },
     "en": {
       "title": "Case title",
       "task": "What the review covered and which training app was used.",
       "result": "A short, verified result for the card and case page.",
       "advice": "Recommendation for the owner."
     },
     "report": {"ru": "report.ru.md", "en": "report.en.md"}
   }
   ```

3. Run `.venv/bin/python scripts/build_reports.py` again. Check the catalogue, case link and both report languages. This example requires no illustration, additional material or evidence page.

### Catalogue rules

- `slug` is a unique, stable folder name made of lowercase Latin letters, digits and hyphens. `number` is a unique case number stored as a string. Cases are sorted by date, newest first, with the folder name breaking ties. Filters appear when there are at least six cases across two types.
- For an illustration, set `image` to a path relative to the case folder and set `image_alt` in both languages. The template leaves no empty image slot when an illustration is absent.
- For a bilingual appendix, add `"evidence": {"ru":"evidence.ru.md","en":"evidence.en.md"}`. For standalone files, add `"materials": [{"path":"raw/report.html","ru":"Отчёт программы","en":"Tool report"}]`. The builder checks that those files exist. Optional `note` and `report_label` fields provide context and the technical section title in both languages.
- Preserve published folder names, paths and Markdown headings. Existing anchors use the `ru-` and `en-` prefixes. The Python-Markdown version is pinned for stability. Avoid headings that generate the reserved `technical` identifier used by the summary link.
- Use reviewed public Markdown. The builder accepts embedded HTML. Setting `published: false` excludes the entry from future builds, while existing files remain accessible. Keep private material outside the repository.

### Before publishing

Check widths of 320, 390, 768 and 1440 px, RU/EN, both themes, keyboard controls, reduced motion and JavaScript disabled. Without JavaScript, the catalogue shows all cards and language links remain available. Check existing direct links and appendices, including files in `raw/`. Building does not publish changes.
