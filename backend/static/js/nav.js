// Barre de navigation : menu sur petit écran et menus déroulants (ex. « éditions » sur Blue OS).
(() => {
  "use strict";
  const nav = document.querySelector(".navbar");
  if (!nav) return;

  // Menu replié (petit écran)
  const toggle = nav.querySelector(".navbar__toggle");
  const setMenu = (open) => {
    nav.classList.toggle("is-open", open);
    if (toggle) toggle.setAttribute("aria-expanded", String(open));
  };
  if (toggle) {
    toggle.addEventListener("click", () => setMenu(!nav.classList.contains("is-open")));
  }

  // Menus déroulants : ouverture au clic, fermeture au clic ailleurs ou avec Échap
  const dropdowns = [...nav.querySelectorAll(".navbar__dropdown")];
  const setDropdown = (dd, open) => {
    dd.classList.toggle("is-open", open);
    dd.querySelector("button").setAttribute("aria-expanded", String(open));
  };
  for (const dd of dropdowns) {
    dd.querySelector("button").addEventListener("click", () => {
      const open = !dd.classList.contains("is-open");
      dropdowns.forEach((other) => setDropdown(other, false));
      setDropdown(dd, open);
    });
  }
  document.addEventListener("click", (e) => {
    for (const dd of dropdowns) if (!dd.contains(e.target)) setDropdown(dd, false);
  });

  document.addEventListener("keydown", (e) => {
    if (e.key !== "Escape") return;
    const openDropdown = dropdowns.find((dd) => dd.classList.contains("is-open"));
    if (openDropdown) {
      setDropdown(openDropdown, false);
      openDropdown.querySelector("button").focus();
    } else if (nav.classList.contains("is-open")) {
      setMenu(false);
      toggle.focus();
    }
  });
})();
