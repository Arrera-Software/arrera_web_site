// Menu de la barre de navigation sur petit écran.
(() => {
  "use strict";
  const nav = document.querySelector(".navbar");
  const toggle = nav && nav.querySelector(".navbar__toggle");
  if (!toggle) return;

  const set = (open) => {
    nav.classList.toggle("is-open", open);
    toggle.setAttribute("aria-expanded", String(open));
  };

  toggle.addEventListener("click", () => set(!nav.classList.contains("is-open")));
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && nav.classList.contains("is-open")) {
      set(false);
      toggle.focus();
    }
  });
})();
