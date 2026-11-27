// Project filters on the home page
(function () {
  const chips = document.querySelectorAll(".chip[data-filter]");
  const cards = document.querySelectorAll(".card[data-tags]");
  chips.forEach((chip) => {
    chip.addEventListener("click", () => {
      const f = chip.dataset.filter;
      chips.forEach((c) => c.classList.toggle("is-active", c === chip));
      cards.forEach((card) => {
        card.hidden = f !== "all" && !card.dataset.tags.split(" ").includes(f);
      });
    });
  });
})();

// Screenshot lightbox on case study pages
(function () {
  const box = document.querySelector(".lightbox");
  if (!box) return;
  const img = box.querySelector("img");
  const close = () => { box.hidden = true; img.removeAttribute("src"); };
  document.querySelectorAll("a[data-lightbox]").forEach((a) => {
    a.addEventListener("click", (ev) => {
      ev.preventDefault();
      img.src = a.href;
      img.alt = a.querySelector("img")?.alt || "";
      box.hidden = false;
      box.querySelector("button").focus();
    });
  });
  box.addEventListener("click", (ev) => { if (ev.target !== img) close(); });
  document.addEventListener("keydown", (ev) => { if (ev.key === "Escape" && !box.hidden) close(); });
})();
