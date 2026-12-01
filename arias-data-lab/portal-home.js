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