// Les planches s’ouvrent au-dessus du lecteur. Aucun déplacement de la caméra en arrière-plan.
window.atelierAincrad = function (btn, ouvrirFiche) {
  "use strict";
  const panneaux = document.createElement("dialog");
  panneaux.id = "atelier";
  panneaux.setAttribute("aria-label", "Étude des volumes");
  document.body.append(panneaux);
  const titres = {
    terrain: "Relief du plateau",
    horunka: "Maquette d’Horunka",
    tour: "Vue éclatée de la tour",
  };
  const maisons = new Set(["horunka", "restaurant", "logement", "auberge-h", "armes-h", "objets-h", "etable"]);
  const tour = { tour: "tour-01", "seuil-tour": "tour-01", "salle-tour": "tour-20", spirale: "tour-20" };
  const action = (titre, id, classe = "") => btn("atelier", titre, "volume", id, classe);
  const menu = () =>
    '<div class="actions workshop">' +
    action("Horunka en 3D", "horunka") +
    action("Tour éclatée", "tour-01") +
    action("Relief du plateau en 3D", "terrain-plateau", "wide") +
    "</div>";
  function profil(id) {
    if (maisons.has(id))
      return (
        '<div class="actions workshop">' +
        action(id === "horunka" ? "Explorer Horunka en 3D" : "Voir le bâtiment en 3D", id, "wide") +
        "</div>"
      );
    if (Object.hasOwn(tour, id)) return niveau(tour[id]);
    return "";
  }
  function niveau(k) {
    return '<div class="actions workshop">' + action("Vue éclatée des 20 niveaux", k, "wide") + "</div>";
  }
  function ouvrir(cible) {
    const type = /^terrain-[a-z0-9-]+$/.test(cible)
      ? "terrain"
      : maisons.has(cible)
        ? "horunka"
        : /^tour-(0[1-9]|1\d|20)$/.test(cible)
          ? "tour"
          : null;
    if (!type || panneaux.open) return;
    const vue = document.createElement("iframe");
    vue.name = "aincrad/" + cible;
    vue.title = titres[type];
    if (window.ETUDES_VOLUME) vue.srcdoc = window.ETUDES_VOLUME[type];
    else vue.src = "../../atelier/001/" + type + ".html";
    panneaux.append(vue);
    panneaux.showModal();
    vue.focus();
  }
  window.addEventListener("message", (e) => {
    if (!panneaux.open || e.source !== panneaux.firstElementChild?.contentWindow) return;
    if (e.data === "aincrad:retour") panneaux.close();
    if (e.data?.type === "aincrad:fiche" && typeof e.data.id === "string") {
      panneaux.close();
      ouvrirFiche(e.data.id);
    }
  });
  panneaux.addEventListener("close", () => panneaux.replaceChildren());
  return { menu, profil, niveau, ouvrir, actif: () => panneaux.open };
};
