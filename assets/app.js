/* bess1lie studio — language and theme switches.
   Russian and light are the defaults; both choices persist in localStorage. */
(function () {
  "use strict";

  var root = document.documentElement;
  var themeBtn = document.getElementById("themeToggle");
  var langGroup = document.querySelector(".seg");

  var EN = {
    "topline.brand": "bess1lie studio / public case files",
    "topline.stamp": "Public · no client data",
    "hero.title": "Two audits: what I tested and what I found.",
    "hero.dek": "API and GraphQL. Raw tool output, manual checks, and the findings that did not hold up. Nothing was tested without permission.",
    "stat.cases": "cases",
    "stat.confirmed": "confirmed",
    "stat.leads": "unproven",
    "summary.note": "Every finding has a request and a response. The unproven ones are listed separately.",
    "rail.type": "Type",
    "rail.target": "Target",
    "rail.date": "Date",
    "rail.output": "Output",
    "case01.no": "Case 01",
    "case01.type": "API review",
    "case01.target": "apihunter lab",
    "case01.output": "Report · SARIF",
    "case01.title": "<a href=\"cases/01-api-security-review/report.html\">An anonymous request returned admin data.</a>",
    "case01.desc": "15 scanner findings became 8 issues after manual triage: 4 confirmed, 2 unproven. No authentication on admin and user endpoints, CORS with credentials, and a debug traceback.",
    "case01.s1": "4 confirmed",
    "case01.s2": "2 unproven",
    "case01.s3": "15 raw",
    "case01.s4": "SARIF",
    "case02.no": "Case 02",
    "case02.type": "GraphQL review",
    "case02.target": "DVGA",
    "case02.output": "Report · SARIF",
    "case02.title": "<a href=\"cases/02-graphql-dvga/report.html\">An anonymous GraphQL query returned the user list.</a>",
    "case02.desc": "Introspection is open. The users query returned admin and operator with no Authorization header. The scanner's 8 IDOR candidates are untested until run with two accounts.",
    "case02.s1": "1 confirmed",
    "case02.s2": "8 heuristic",
    "case02.s3": "Introspection open",
    "case02.s4": "21 app types",
    "link.report": "Read the report",
    "link.evidence": "Evidence",
    "link.raw": "Raw tool output",
    "link.sarif": "SARIF",
    "legend.title": "How to read a status",
    "legend.confirmed": "Confirmed",
    "legend.confirmed.desc": "Reproduced by hand, with the request and response included.",
    "legend.context": "Unproven",
    "legend.context.desc": "Looks like a problem, but without a second account, role or access it is not proven.",
    "legend.info": "Informational",
    "legend.info.desc": "A fact with limited impact on its own. Listed, not inflated.",
    "footer.loc": "bess1lie studio · Almaty · UTC+5"
  };

  var RU_TITLE = "Кейсы по безопасности · bess1lie studio";
  var EN_TITLE = "Security cases · bess1lie studio";
  var RU_DESC = "Публичные кейсы по безопасности: scope, доказательства, триаж и исправления. Без данных клиентов и без тестирования без разрешения.";
  var EN_DESC = "Public security case studies: scope, evidence, triage and fixes. No client data, no unauthorized testing.";

  var nodes = Array.prototype.slice.call(document.querySelectorAll("[data-i18n]"));
  var RU = {};
  nodes.forEach(function (el) {
    RU[el.getAttribute("data-i18n")] = el.innerHTML;
  });

  var isReport = document.querySelector(".report-body") !== null;

  function applyLang(lang) {
    nodes.forEach(function (el) {
      var key = el.getAttribute("data-i18n");
      var text = lang === "en" ? EN[key] : RU[key];
      if (text != null) el.innerHTML = text;
    });

    root.setAttribute("data-lang", lang);
    root.lang = lang;

    if (!isReport) {
      document.title = lang === "en" ? EN_TITLE : RU_TITLE;

      var meta = document.querySelector('meta[name="description"]');
      if (meta) meta.setAttribute("content", lang === "en" ? EN_DESC : RU_DESC);
    }

    document.querySelectorAll("[data-lang-btn]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", String(btn.getAttribute("data-lang-btn") === lang));
    });
    if (langGroup) langGroup.setAttribute("aria-label", lang === "en" ? "Language" : "Язык");
    if (themeBtn) themeBtn.setAttribute("aria-label", lang === "en" ? "Toggle theme" : "Переключить тему");

    try { localStorage.setItem("bess-lang", lang); } catch (e) { /* storage can be disabled */ }
  }

  document.querySelectorAll("[data-lang-btn]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      applyLang(btn.getAttribute("data-lang-btn"));
    });
  });

  function isDark() { return root.getAttribute("data-theme") === "dark"; }

  function syncTheme() {
    if (themeBtn) themeBtn.setAttribute("aria-pressed", String(isDark()));
  }

  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      if (isDark()) root.removeAttribute("data-theme");
      else root.setAttribute("data-theme", "dark");
      try { localStorage.setItem("bess-theme", isDark() ? "dark" : "light"); } catch (e) { /* ignore */ }
      syncTheme();
    });
  }
  syncTheme();

  var hasLangSwitch = document.querySelector("[data-lang-btn]") !== null;
  var stored = null;
  try { stored = localStorage.getItem("bess-lang"); } catch (e) { /* ignore */ }
  if (hasLangSwitch && stored === "en") applyLang("en");
  else if (hasLangSwitch && stored === "ru") applyLang("ru");
})();
