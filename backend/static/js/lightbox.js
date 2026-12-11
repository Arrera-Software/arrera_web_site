// Visionneuse des captures : un clic sur une image l'ouvre en grand dans un <dialog>.
(() => {
  "use strict";
  const dialog = document.getElementById("lightbox");
  if (!dialog || typeof dialog.showModal !== "function") return;
  const image = dialog.querySelector(".lightbox__image");
  const caption = dialog.querySelector(".lightbox__caption");

  document.addEventListener("click", (e) => {
    const trigger = e.target.closest("[data-lightbox]");
    if (!trigger) return;
    image.src = trigger.dataset.lightbox;
    image.alt = trigger.querySelector("img")?.alt || "";
    caption.textContent = trigger.dataset.caption || "";
    dialog.showModal();
  });

  // Clic sur le fond (en dehors de l'image) : fermeture
  dialog.addEventListener("click", (e) => {
    if (e.target === dialog) dialog.close();
  });
})();
