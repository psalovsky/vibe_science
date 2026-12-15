(() => {
  const TITLES = { en: "Talaris — experiment journal", ru: "Talaris — журнал экспериментов" };
  const buttons = document.querySelectorAll("[data-lang]");
  const apply = (lang) => {
    document.documentElement.lang = lang;
    document.title = TITLES[lang];
    buttons.forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.lang === lang)));
  };
  // English is the default for everyone; only an explicit earlier choice changes it.
  let saved = null;
  try { saved = localStorage.getItem("lang"); } catch {}
  apply(saved === "ru" ? "ru" : "en");
  buttons.forEach((b) => b.addEventListener("click", () => {
    apply(b.dataset.lang);
    try { localStorage.setItem("lang", b.dataset.lang); } catch {}
  }));
})();
