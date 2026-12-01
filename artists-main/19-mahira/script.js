const menu = document.querySelector(".menu"),
  nav = document.querySelector(".navlinks");
menu.addEventListener("click", () => {
  const open = nav.classList.toggle("open");
  menu.setAttribute("aria-expanded", open);
});
nav.querySelectorAll("a").forEach((a) =>
  a.addEventListener("click", () => {
    nav.classList.remove("open");
    menu.setAttribute("aria-expanded", "false");
  }),
);
const filters = [...document.querySelectorAll(".filters button")],
  works = [...document.querySelectorAll(".work")];
function filter(y) {
  filters.forEach((b) =>
    b.setAttribute("aria-pressed", String(b.dataset.year === y)),
  );
  works.forEach((w) => (w.hidden = y !== "all" && w.dataset.year !== y));
  document.querySelector("#count").textContent =
    works.filter((w) => !w.hidden).length + " works";
}
filters.forEach((b) =>
  b.addEventListener("click", () => filter(b.dataset.year)),
);
document
  .querySelectorAll(".catalogue a")
  .forEach((a) => a.addEventListener("click", () => filter("all")));
const d = document.querySelector("dialog");
let group = [],
  index = 0,
  last;
function show() {
  const b = group[index];
  d.querySelector("img").src = b.dataset.src;
  d.querySelector("img").alt = b.dataset.title;
  d.querySelector("h3").textContent = b.dataset.title;
  d.querySelector("p").textContent = b.dataset.meta;
  d.querySelector(".prev").disabled = index === 0;
  d.querySelector(".next").disabled = index === group.length - 1;
}
document.querySelectorAll(".zoom").forEach((b) =>
  b.addEventListener("click", () => {
    last = b;
    group = [...b.closest(".gallery,.certs").querySelectorAll(".zoom")].filter(
      (x) => !x.closest("figure").hidden,
    );
    index = group.indexOf(b);
    show();
    d.showModal();
  }),
);
function move(n) {
  if (index + n >= 0 && index + n < group.length) {
    index += n;
    show();
  }
}
d.querySelector(".prev").onclick = () => move(-1);
d.querySelector(".next").onclick = () => move(1);
d.querySelector(".close").onclick = () => d.close();
d.addEventListener("keydown", (e) => {
  if (e.key === "ArrowLeft") move(-1);
  if (e.key === "ArrowRight") move(1);
});
d.addEventListener("click", (e) => {
  if (e.target === d) d.close();
});
d.addEventListener("close", () => last?.focus());
