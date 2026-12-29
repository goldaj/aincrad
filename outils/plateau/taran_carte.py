"""Voies et accès piétons de Taran, en mètres locaux (X est, Z sud) depuis Urbus.

Les emprises et rues restent celles du 002 V1. Les accès, le dégagement
des seuils et la répartition des réverbères sont proposés pour la promenade.
Dijkstra sur les tronçons scindés aux carrefours, avec retour par les mêmes
arêtes (https://www.redblobgames.com/pathfinding/a-star/implementation.html).
"""

import csv
import json
from cmath import rect
from heapq import heappop, heappush
from itertools import combinations, pairwise
from math import radians
from pathlib import Path

DOSSIER = Path(__file__).resolve().parents[2] / "docs/cartes/002-v1/donnees"
CENTRE = 1160 + 7880j
PLACE = 1194 + 7880j
CHAMBRE = 1167 + 7922.75j


def _xy(p):
    return [round(p.real, 6), round(p.imag, 6)]


def _local(x, z):
    return complex(float(x) + 1000, float(z) + 3950)


def _lire(dossier):
    batiments, arbres = [], []
    with (dossier / "implantations.csv").open(encoding="utf-8-sig", newline="") as f:
        for t in csv.DictReader(f):
            p = _local(t["x_est_m"], t["y_sud_m"])
            if abs(p - CENTRE) >= 95:
                continue
            ligne = [
                t["type"],
                *_xy(p),
                float(t["largeur_m"]),
                float(t["profondeur_m"]),
                radians(float(t["angle_horaire_deg"])),
            ]
            (arbres if t["type"] == "arbre" else batiments).append(ligne)
    traces = json.loads((dossier / "traces.json").read_text(encoding="utf-8-sig"))
    rues = [t for t in traces["rues"] if t["bourg"] == "taran"]
    axes = [t for t in traces["pistes"] if t["id"] in {"taran", "t-est"}]
    if (len(rues), len(axes), len(batiments), len(arbres)) != (6, 2, 47, 18):
        raise ValueError("Édition de Taran à vérifier")
    if [t[0] for t in batiments] != ["fenetre", "taverne", "loges"] + [
        "taran-maison"
    ] * 44:
        raise ValueError("Ordre des emprises de Taran à vérifier")
    voies = [([_local(*p) for p in t["points"]], t["width"]) for t in rues + axes]
    return batiments, arbres, voies


def _libre(a, b, obstacles, marge=1.0, ignorer=None):
    """Séparation exacte d'un segment et des rectangles élargis, y compris les coins."""
    milieu, demi = (a + b) * 0.5, (b - a) * 0.5
    for i, (p, rotation, w, h) in enumerate(obstacles):
        if i == ignorer:
            continue
        c, v = (milieu - p) * rotation, demi * rotation
        x, z = w + marge, h + marge
        if abs(c.real) > x + abs(v.real) or abs(c.imag) > z + abs(v.imag):
            continue
        if abs((c * v.conjugate()).imag) <= x * abs(v.imag) + z * abs(v.real):
            return False
    return True


def _projection(cible, a, b):
    t = max(0.0, min(1.0, ((cible - a) / (b - a)).real))
    return a + t * (b - a)


def _raccords(voies):
    # Quatre bouts de ruelle s'arrêtent à moins de 3 m du tour de ville.
    # Achever leur jonction évite de contourner tout un quartier à pied.
    tour = voies[0][0]
    for i, j in ((2, 0), (3, 0), (4, -1), (5, -1)):
        p = voies[i][0][j]
        q = min(
            (_projection(p, a, b) for a, b in pairwise(tour)), key=lambda v: abs(p - v)
        )
        if not 0 < abs(p - q) < 3:
            raise ValueError(f"Vérifier le raccord de la ruelle {i} à Taran")
        voies.append(([p, q], voies[i][1]))


def _graphe(voies):
    """Découper aux croisements réels, même au milieu d'une rue V1."""
    segments = [(a, b) for ligne, _ in voies for a, b in pairwise(ligne)]
    coupes = [{a, b} for a, b in segments]
    for i, j in combinations(range(len(segments)), 2):
        a, b = segments[i]
        c, d = segments[j]
        u, v = b - a, d - c
        det = (u.conjugate() * v).imag
        if abs(det) < 1e-8:
            continue
        f = ((c - a).conjugate() * v).imag / det
        g = ((c - a).conjugate() * u).imag / det
        if -1e-8 <= f <= 1 + 1e-8 and -1e-8 <= g <= 1 + 1e-8:
            p = next(
                (p for p in (a, b, c, d) if abs(p - (a + f * u)) < 1e-7), a + f * u
            )
            coupes[i].add(p)
            coupes[j].add(p)
    graphe = {}
    for (a, _), points in zip(segments, coupes):
        for p, q in pairwise(sorted(points, key=lambda x: abs(x - a))):
            graphe.setdefault(p, set()).add(q)
            graphe.setdefault(q, set()).add(p)
    file, cout, precedent = [(0.0, *_xy(PLACE))], {PLACE: 0.0}, {}
    while file:
        total, x, z = heappop(file)
        p = complex(x, z)
        if total > cout[p]:
            continue
        for q in graphe[p]:
            longueur = total + abs(p - q)
            if longueur < cout.get(q, float("inf")):
                cout[q] = longueur
                precedent[q] = p
                heappush(file, (longueur, q.real, q.imag))
    if len(cout) != len(graphe):
        raise ValueError("Rue de Taran sans raccord à la place")

    def rejoindre(cible):
        options = []
        for a, voisins in graphe.items():
            for b in voisins:
                p = _projection(cible, a, b)
                if cout[a] + abs(a - p) <= cout[b] + abs(b - p):
                    options.append(
                        (round(abs(cible - p), 6), cout[a] + abs(p - a), a, p)
                    )
        for d, _, a, p in sorted(options, key=lambda t: t[:2]):
            ligne = [p] if abs(a - p) > 1e-5 else []
            while a != PLACE:
                ligne.append(a)
                a = precedent[a]
            trajet = [PLACE]
            for p in reversed(ligne):
                if (
                    len(trajet) > 1
                    and abs(_projection(trajet[-1], trajet[-2], p) - trajet[-1]) < 1e-7
                ):
                    trajet.pop()
                trajet.append(p)
            yield d, trajet

    return rejoindre


def _porte(i, batiment, obstacles, rejoindre):
    nom, x, z, _, profondeur, angle = batiment
    # Les façades de l'anneau regardent la place. La taverne donne sur l'eau.
    forcer = nom in {"taverne", "loges"} or abs(complex(x, z) - PLACE) < 34
    choix = []
    for sens in [1] if forcer else [1, -1]:
        n = sens * rect(1, angle) * 1j
        seuil = complex(x, z) + n * profondeur / 2
        approche = seuil + n * 1.45
        if not _libre(seuil, approche, obstacles, ignorer=i):
            continue
        if forcer and nom != "taverne":
            # Éviter le tapis et les fûts par une inflexion sur la place libre.
            candidats = [[PLACE]] + [
                [PLACE, PLACE + rect(15, radians(a))] for a in range(0, 360, 10)
            ]
            for p in candidats:
                trajet = [*p, approche]
                if all(_libre(a, b, obstacles) for a, b in pairwise(trajet)):
                    choix.append(
                        (
                            sum(abs(a - b) for a, b in pairwise(trajet)),
                            sens,
                            seuil,
                            trajet,
                        )
                    )
        else:
            for distance, trajet in rejoindre(approche):
                if _libre(trajet[-1], approche, obstacles):
                    choix.append((distance, sens, seuil, [*trajet, approche]))
                    break
    if not choix:
        raise ValueError(f"Accès du bâtiment {i} à revoir à Taran")
    _, sens, seuil, trajet = min(choix, key=lambda t: t[0])
    return dict(
        index=i,
        sens=sens,
        seuil=_xy(seuil),
        approche=_xy(trajet[-1]),
        trajet=list(map(_xy, trajet)),
    )


def reseau(dossier=DOSSIER):
    """Trajets X,Z depuis la place, à inverser pour le retour.

    Chaque porte référence son bâtiment par index dans l'ordre des emprises
    V1, hors arbres. Sa normale sortante vaut sens × (-sin(a), cos(a)).
    Le trajet s'arrête à 1,45 m du seuil, au milieu de la façade. La pièce
    haute a seulement une approche au sol dans lieux["chambre"].
    """
    batiments, arbres, voies = _lire(Path(dossier))
    angles = (11.25, 45, 78.75, 123.75, 168.75, 191.25, 254, 281.25, 315, 348.75)
    lanternes = [PLACE + rect(abs(15 + 15j), radians(a)) for a in angles]
    obstacles = [
        (complex(x, z), rect(1, -a), w / 2, h / 2)
        for _, x, z, w, h, a in batiments + arbres
    ]
    obstacles.extend((p, 1, 0.6, 0.6) for p in lanternes)
    # Réserves au sol de la source, du tapis et de l'accès à la pièce haute.
    obstacles.extend(
        [
            (1132 + 7856j, 1, 3.5, 3.5),
            (1182 + 7866j, 1, 3.2, 3.2),
            (1167 + 7914.5j, 1, 1.2, 6.5),
        ]
    )
    # C031, de la fenêtre au tapis. Conserver une trouée pour le regard.
    if any(abs(p - _projection(p, 1171 + 7903j, 1182 + 7866j)) < 3 for p in lanternes):
        raise ValueError("Une lanterne masque l'atelier depuis la fenêtre")
    _raccords(voies)
    # Le dernier point de la venelle reste sur le bord sec de la source.
    voies.append(([1160 + 7855j, 1141 + 7855j, 1136.8 + 7856j], 2.2))
    for ligne, largeur in voies:
        for a, b in pairwise(ligne):
            if not _libre(a, b, obstacles, largeur / 2):
                raise ValueError(f"Voie de Taran obstruée de {_xy(a)} à {_xy(b)}")
    rejoindre = _graphe(voies)
    portes = [
        _porte(i, t, obstacles, rejoindre)
        for i, t in enumerate(batiments)
        if t[0] != "fenetre"
    ]
    lieux = {}
    for nom, point in (
        ("taran", CENTRE),
        ("porte-t", 1160 + 7785j),
        ("sortie-t", 1255 + 7880j),
        ("chambre", CHAMBRE),
        ("eau-t", voies[-1][0][-1]),
    ):
        ecart, ligne = next(rejoindre(point))
        if ecart > 1e-5:
            raise ValueError(f"Accès de Taran hors rue à {nom}")
        lieux[nom] = list(map(_xy, ligne))
    for nom, point in (("tapis", 1187 + 7869j), ("lanternes", 1207 + 7893j)):
        if not _libre(PLACE, point, obstacles):
            raise ValueError(f"Visite de {nom} obstruée à Taran")
        lieux[nom] = [_xy(PLACE), _xy(point)]
    for porte in portes:
        nom = batiments[porte["index"]][0]
        if nom in ("taverne", "loges"):
            lieux[nom] = porte["trajet"]
    # Refaire le contrôle sur les coordonnées livrées, après arrondi et
    # simplification. Un segment libre l'est dans les deux sens.
    for ligne in [p["trajet"] for p in portes] + list(lieux.values()):
        for a, b in pairwise(ligne):
            if a == b or not _libre(complex(*a), complex(*b), obstacles, marge=0.99):
                raise ValueError(f"Trajet de Taran à reprendre entre {a} et {b}")
    return dict(
        batiments=batiments,
        arbres=arbres,
        portes=portes,
        lieux=lieux,
        lanternes=list(map(_xy, lanternes)),
        rues=[list(map(_xy, v)) for v, _ in voies[:6]],
        voies=[(list(map(_xy, v)), w) for v, w in voies[:6] + voies[8:]],
    )


def circulation(r=None):
    """Rues, venelle et abords des seuils. Les deux axes sont déjà dans les sillons."""
    r = reseau() if r is None else r
    lignes = list(r["voies"])
    for porte in r["portes"]:
        lignes.append(([porte["trajet"][-2], porte["approche"], porte["seuil"]], 1.6))
    return lignes


if __name__ == "__main__":
    r = reseau()
    print(
        f"Taran · {len(r['rues'])} ruelles, {len(r['portes'])} portes, "
        f"{len(r['lieux'])} lieux et {len(circulation(r))} tracés au sol vérifiés"
    )
