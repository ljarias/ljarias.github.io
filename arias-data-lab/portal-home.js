const menu = document.querySelector(".mobile");
menu?.addEventListener("click", (event) => {
  const link = event.target.closest("nav a");
  if (!link) return;
  const target = document.getElementById(link.hash.slice(1));
  menu.open = false;
  if (!target) return;
  target.tabIndex = -1;
  target.focus({ preventScroll: true });
});
menu?.addEventListener("keydown", (event) => {
  if (event.key !== "Escape" || !menu.open) return;
  menu.open = false;
  menu.querySelector("summary").focus();
});

function openSection() {
  const hash = location.hash.slice(1);
  const target = document.getElementById(hash);
  const disclosure = target?.closest(".profile");
  if (disclosure) {
    disclosure.open = true;
    target.scrollIntoView();
  }
}
window.addEventListener("hashchange", openSection);
openSection();