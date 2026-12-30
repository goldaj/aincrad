"""Le même quartier à travers les vitrages du tilleul et des trois moulins."""

from math import atan2
from fenetres_eau import terrain, ponts
from fenetres_logis import cour


def vue_vallee(d, g, taille=1.0, *, exceptions=(), moulin=None):
    cour(
        d,
        g,
        rayon=328.0,
        proche=69.0,
        banques=("vallee", "fontainiers", "theatre", "commun"),
        exceptions=exceptions,
        niveau=1,
    )
    a = d.plan["abords"]
    a["voiles"] = {k: v for k, v in a["lots"]["bati-vallee"].items() if k.startswith("Eolienne")}
    if moulin is not None:
        a["voiles"]["Eolienne" + str(moulin) + "_0"] = [list(g[:12])]
    if sum(map(len, a["voiles"].values())) != 3:
        raise ValueError(f"{d.plan['nom']} · les trois moulins doivent être restitués")
    a.update(arbres=363.0, relief=True, panorama=True, plancher=0.0, pres=39.0)
    ponts(a["lots"], "Tolbana")
    # Projection simplifiée de l'ombre des bâtiments les plus voisins.
    h = []
    for banque, dans in a["lots"].items():
        if banque not in ("bati-vallee", "bati-fontainiers"):
            continue
        for nom, poses in dans.items():
            if not nom.startswith(("Tol", "Eolienne", "PainChaud", "Cantons", "LogisTerrasse")):
                continue
            for t in poses:
                h.append(((t[3] - g[3]) ** 2 + (t[11] - g[11]) ** 2, [t[3], t[11], 5.091 * t[5], 4.471 * t[5]]))
    a["ombres"] = [[g[3], g[11], 5.371 * taille, 5.634 * taille]] + [v for _, v in sorted(h)[:7]]
    # Reconstituer le terrain derrière toutes les croisées dans le repère du seuil.
    x, z = d.plan["seuil"]
    cap_rue = atan2(*d.plan["dehors"])
    m = d.lot("Perspective", "Abords")
    with m.repere(a=cap_rue):
        terrain(
            m,
            (x, g[7], z),
            bornes=(x - 715, x + 715, z - 641, z + 713),
            proche=(min(x - 58, 2992), max(x + 58, 3114), min(z - 58, -3367), max(z + 58, -3246)),
            pas=9,
            sol_bourg=True,
        )
    return m
