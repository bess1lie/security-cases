// The HTML already contains both translations. Fragments also work without JS.
const root = document.documentElement;
const theme = document.getElementById("themeToggle");
const languages = document.querySelector(".controls nav");

function remember(key, value) {
  try { localStorage.setItem(key, value); } catch { /* Optional preference */ }
}

function selectLanguage() {
  const lang = (location.hash === "#legend-title" ? "ru" : location.hash.match(/^#(ru|en)(?:-|$)/)?.[1]) || root.lang;
  root.lang = lang;
  const edition = document.getElementById(lang);
  document.title = edition.dataset.title;
  document.querySelector('meta[name="description"]').content = edition.dataset.description;
  for (const control of [languages, theme]) {
    control.setAttribute("aria-label", control.dataset[lang]);
  }
  for (const link of languages.querySelectorAll("a")) {
    link.setAttribute("aria-current", String(link.lang === lang));
  }
  remember("bess-lang", lang);
}

selectLanguage();
window.addEventListener("hashchange", selectLanguage);

function syncTheme() {
  theme.setAttribute("aria-pressed", String(root.dataset.theme === "dark"));
}
theme.addEventListener("click", () => {
  root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
  remember("bess-theme", root.dataset.theme);
  syncTheme();
});
syncTheme();
theme.hidden = false;

for (const filters of document.querySelectorAll(".filters")) {
  filters.hidden = false;
  const catalog = filters.closest(".catalog");
  const cards = catalog.querySelectorAll(".case");
  for (const button of filters.querySelectorAll("button")) {
    button.addEventListener("click", () => {
      const type = button.dataset.filter;
      let count = 0;
      for (const card of cards) {
        card.hidden = Boolean(type && card.dataset.type !== type);
        if (!card.hidden) count++;
      }
      for (const option of filters.querySelectorAll("button")) {
        option.setAttribute("aria-pressed", String(option === button));
      }
      catalog.querySelector(".count").textContent = String(count).padStart(2, "0");
    });
  }
}
