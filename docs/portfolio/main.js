"use strict";

const root = document.documentElement;
const themeButton = document.querySelector("#theme");
const menuButton = document.querySelector("#menu");
const nav = document.querySelector("#nav");
const backToTop = document.querySelector("#back-top");

function themeIcon(name) {
  const drawing = name === "sun"
    ? '<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l2 2m10 10 2 2M5 19l2-2M17 7l2-2"/>'
    : '<path d="M20 13A8 8 0 0 1 11 4a8 8 0 1 0 9 9Z"/>';
  return `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor"
    stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"
    aria-hidden="true">${drawing}</svg>`;
}

function setTheme(value) {
  root.dataset.theme = value;
  themeButton.innerHTML = themeIcon(value === "dark" ? "sun" : "moon");
  themeButton.setAttribute(
    "aria-label",
    value === "dark" ? "Switch to light theme" : "Switch to dark theme"
  );
  try {
    localStorage.setItem("hospital-case-theme", value);
  } catch {
    // The page remains usable when storage is unavailable.
  }
}

setTheme(root.dataset.theme);
themeButton.addEventListener("click", () => {
  setTheme(root.dataset.theme === "dark" ? "light" : "dark");
});

function menuIcon(open) {
  const path = open
    ? '<path d="M5 5l14 14M19 5L5 19"/>'
    : '<path d="M3 6h18M3 12h18M3 18h18"/>';
  return `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor"
    stroke-width="2.5" stroke-linecap="round" aria-hidden="true">${path}</svg>`;
}

function setMenu(open) {
  nav.classList.toggle("open", open);
  menuButton.innerHTML = menuIcon(open);
  menuButton.setAttribute("aria-expanded", String(open));
  menuButton.setAttribute("aria-label", open ? "Close menu" : "Open menu");
}

setMenu(false);
menuButton.addEventListener("click", () => {
  setMenu(menuButton.getAttribute("aria-expanded") !== "true");
});
nav.addEventListener("click", event => {
  if (event.target.closest("a")) setMenu(false);
});
document.addEventListener("keydown", event => {
  if (event.key === "Escape" && nav.classList.contains("open")) setMenu(false);
});

const navLinks = [...nav.querySelectorAll("a")];
const sections = navLinks
  .map(link => document.querySelector(link.hash))
  .filter(Boolean);

function updateNavigation() {
  let active = sections[0];
  for (const section of sections) {
    if (section.getBoundingClientRect().top <= 155) active = section;
  }
  if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 8) {
    active = sections.at(-1);
  }
  for (const link of navLinks) {
    const current = link.hash === `#${active.id}`;
    link.classList.toggle("active", current);
    if (current) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  }
  backToTop.hidden = scrollY < 550;
}

window.addEventListener("scroll", updateNavigation, { passive: true });
updateNavigation();
backToTop.addEventListener("click", () => {
  scrollTo({ top: 0, behavior: "smooth" });
});

document.querySelectorAll(".scroll, pre").forEach((area, index) => {
  if (!area.id) area.id = `scroll-${index}`;
  const control = document.createElement("div");
  control.className = "scroll-control";
  control.innerHTML = `<span>Scroll horizontally</span>
    <input type="range" min="0" max="1000" value="0"
      aria-label="Horizontal scroll for ${area.id}">`;
  area.after(control);

  const slider = control.querySelector("input");
  function refresh() {
    const maximum = area.scrollWidth - area.clientWidth;
    control.hidden = maximum <= 1;
    slider.value = maximum
      ? String(Math.round(area.scrollLeft * 1000 / maximum))
      : "0";
  }
  slider.addEventListener("input", () => {
    area.scrollLeft =
      (area.scrollWidth - area.clientWidth) * Number(slider.value) / 1000;
  });
  area.addEventListener("scroll", refresh, { passive: true });
  window.addEventListener("resize", refresh);
  refresh();
});

const figures = JSON.parse(document.querySelector("#figure-data").textContent);
const cards = [...document.querySelectorAll(".gallery figure")];
const search = document.querySelector("#search");
const category = document.querySelector("#category");
const count = document.querySelector("#count");
const empty = document.querySelector("#empty");
let visible = [];

function filterFigures() {
  const term = search.value.trim().toLowerCase();
  visible = [];
  cards.forEach((card, index) => {
    const figure = figures[index];
    const text = `${figure.title} ${figure.caption} ${figure.source}`;
    const matches =
      (category.value === "All" || category.value === figure.category) &&
      text.toLowerCase().includes(term);
    card.hidden = !matches;
    if (matches) visible.push(index);
  });
  count.textContent = `${visible.length} of ${figures.length} figures`;
  empty.hidden = visible.length > 0;
}

search.addEventListener("input", filterFigures);
category.addEventListener("change", filterFigures);
filterFigures();

const viewer = document.querySelector("#viewer");
const viewerImage = document.querySelector("#viewer-image");
const viewerTitle = document.querySelector("#viewer-title");
const viewerCaption = document.querySelector("#viewer-caption");
const fullLink = document.querySelector("#full");
const zoomButton = document.querySelector("#zoom");
let selected = 0;
let lastTrigger = null;

function showFigure(index) {
  selected = index;
  const figure = figures[index];
  viewerImage.src = figure.full;
  viewerImage.alt = figure.title;
  viewerTitle.textContent = figure.title;
  viewerCaption.textContent = figure.caption;
  fullLink.href = figure.full;
  viewerImage.parentElement.classList.remove("zoomed");
  zoomButton.setAttribute("aria-pressed", "false");
}

function moveFigure(step) {
  if (!visible.length) return;
  const position = visible.indexOf(selected);
  const next = (position + step + visible.length) % visible.length;
  showFigure(visible[next]);
}

document.querySelector(".gallery").addEventListener("click", event => {
  const button = event.target.closest(".capture");
  if (!button) return;
  lastTrigger = button;
  showFigure(Number(button.dataset.index));
  viewer.showModal();
});

document.querySelector("#close").addEventListener("click", () => viewer.close());
document.querySelector("#next").addEventListener("click", () => moveFigure(1));
document.querySelector("#previous").addEventListener("click", () => moveFigure(-1));
viewer.addEventListener("close", () => lastTrigger?.focus());

zoomButton.addEventListener("click", () => {
  const active = viewerImage.parentElement.classList.toggle("zoomed");
  zoomButton.setAttribute("aria-pressed", String(active));
});

viewer.addEventListener("keydown", event => {
  if (event.key === "ArrowRight" || event.key === "ArrowLeft") {
    event.preventDefault();
    moveFigure(event.key === "ArrowRight" ? 1 : -1);
  }
});

let touchX = 0;
let touchY = 0;
viewerImage.addEventListener("touchstart", event => {
  touchX = event.changedTouches[0].clientX;
  touchY = event.changedTouches[0].clientY;
}, { passive: true });
viewerImage.addEventListener("touchend", event => {
  if (zoomButton.getAttribute("aria-pressed") === "true") return;
  const deltaX = event.changedTouches[0].clientX - touchX;
  const deltaY = event.changedTouches[0].clientY - touchY;
  if (Math.abs(deltaX) > 60 && Math.abs(deltaX) > Math.abs(deltaY)) {
    moveFigure(deltaX < 0 ? 1 : -1);
  }
}, { passive: true });
