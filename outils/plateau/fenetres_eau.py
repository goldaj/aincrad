"""Vue de l'îlot depuis la loge. Relief échantillonné dans le maillage du plateau actif."""

import json
from math import cos, sin
import zlib
import numpy as np

from maillage import BLOC, PLEIN
from fenetres_logis import ICI, cour


def terrain(m, origine, *, bornes, proche, pas=4, sol_bourg=False):
    """Coordonnées absolues du jeu. Resserrement aux rives, sans pli entre deux résolutions."""
    ox, oy, oz = origine
    grille = np.frombuffer(zlib.decompress((ICI / "plateau_sol.bin").read_bytes()), "<f4").reshape((4097, 4097))

    def axe(x0, x1, u0, u1, base):
        indices = [round((q + base) / 2.5) for q in (x0, u0, u1, x1)]
        a, b, c, d = indices
        if not (0 <= a < b < c < d <= 4096):
            raise ValueError(f"Emprise incorrecte pour la grille du 001 {indices}")
        return [*range(a, b, pas), *range(b, c), *range(c, d, pas), d]

    est = axe(*bornes[:2], *proche[:2], 2240)
    sud = axe(*bornes[2:], *proche[2:], 5280)
    haut = []
    for k, j in enumerate(sud):
        courant = [(i * 2.5 - 2240 - ox, float(grille[j, i]) - oy, j * 2.5 - 5280 - oz) for i in est]
        if k:
            for a, b, c, d in zip(haut, haut[1:], courant, courant[1:]):

                def p(v):
                    return (v[0] * 0.37, v[2] * 0.37)

                def triangle(u, v, w):
                    m.face([u, v, w], "c2b092", BLOC, [p(u), p(v), p(w)], vent=19.0 if sol_bourg else 0.0)

                triangle(a, c, b)
                triangle(c, d, b)
        haut = courant


def ponts(abords, prefixe):
    """Même base que ouvrages.gd. Le tablier est relatif au premier point de son profil."""
    elements = json.loads((ICI / "ouvrages.json").read_text(encoding="utf-8"))["tabliers"]
    for ligne in elements:
        if not ligne["nom"].startswith(prefixe):
            continue
        a = ligne["a"]
        pose = [
            cos(a),
            0.0,
            -sin(a),
            ligne["x"],
            0.0,
            1.0,
            0.0,
            ligne["profil"][0],
            sin(a),
            0.0,
            cos(a),
            ligne["z"],
        ]
        nom = ligne["nom"]
        abords.setdefault("ouvrages/" + ligne["genre"], {})[nom] = [pose]


def paysage(d, g, logis):
    cour(d, g, rayon=459.0, banques=("ville", "logettes"), niveau=2)
    a = d.plan["abords"]
    a.update(sol=g[7] + logis, arbres=432.0, relief=True, panorama=True, plancher=logis)
    ponts(a["lots"], "Nenuphars")
    if len(a["lots"].get("ouvrages/jardin", {})) != 3:
        raise ValueError("Le bassin ne présente pas ses trois passerelles")
    x, z = d.plan["seuil"]
    m = d.lot("Perspective", "Abords")
    terrain(m, (x, a["sol"], z), bornes=(2240, 3230, 3400, 4290), proche=(2608, 3055, 3739, 3942), pas=7)
    # La nappe se découpe au contact exact des rives. Le bassin de l'horloge partage
    # la même matière, ses jets et l'impact local restent près du centre de la salle.
    m = d.lot("EauLogis", "Abords")
    y = -1.285 - a["sol"]
    m.face(
        [(i - x, y, j - z) for i, j in ((2629.0, 3751.0), (2629.0, 3933.0), (3039.0, 3933.0), (3039.0, 3751.0))],
        "408e99",
        PLEIN,
    )
