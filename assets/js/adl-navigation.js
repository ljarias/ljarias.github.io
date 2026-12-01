const globalNavigation = document.querySelector(".adl-global");
const globalMenu = globalNavigation?.querySelector(".adl-global-menu");

globalMenu?.addEventListener("keydown", (event) => {
  if (event.key !== "Escape" || !globalMenu.open) return;
  globalMenu.open = false;
  globalMenu.querySelector("summary").focus();
});

if (globalNavigation?.dataset.adlSection === "inicio") {
  const links = [...globalNavigation.querySelectorAll("[data-adl-link]")];
  function activeSection() {
    const target = document.getElementById(location.hash.slice(1));
    const section = links.find(({ hash }) => hash && target?.closest(hash));
    const key = section?.dataset.adlLink ?? "inicio";
    for (const link of links) {
      if (link.dataset.adlLink === key) {
        link.setAttribute("aria-current", key === "inicio" ? "page" : "location");
      } else {
        link.removeAttribute("aria-current");
      }
    }
  }
  window.addEventListener("hashchange", activeSection);
  activeSection();
  globalMenu?.addEventListener("click", (event) => {
    const link = event.target.closest("a[data-adl-link]");
    if (!link?.hash) return;
    globalMenu.open = false;
    document.getElementById(link.hash.slice(1))?.focus({ preventScroll: true });
  });
}
