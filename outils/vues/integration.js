// Une étude s’ouvre seule, ou comme feuille dans l’atlas au repère demandé.
const dansAtlas = window.parent !== window && window.name.startsWith("aincrad/");
const cibleInitiale = () => (dansAtlas ? window.name.slice("aincrad/".length) : location.hash.slice(1));
if (dansAtlas) {
  const fermer = () => window.parent.postMessage("aincrad:retour", "*");
  const retour = document.getElementById("carte");
  retour.textContent = "← Retour carte";
  retour.href = "#";
  retour.removeAttribute("target");
  retour.addEventListener("click", (e) => {
    e.preventDefault();
    fermer();
  });
  window.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && !document.querySelector("dialog[open]")) {
      e.preventDefault();
      fermer();
    }
  });
}
