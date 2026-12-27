"""Raccords des chemins locaux avec les itinéraires enregistrés de l’atlas."""

import math
import re


def quadratique(a, b, c, n=8):
    for i in range(n + 1):
        q = i / n
        yield [(1 - q) ** 2 * x + 2 * q * (1 - q) * y + q * q * z for x, y, z in zip(a, b, c)]


def courbe(points, t=0.21):
    """Même arrondi quadratique local que le pinceau de la carte."""
    resultat = [points[0]]
    for a, b, c in zip(points, points[1:], points[2:]):
        u = [round(y + (x - y) * t, 2) for x, y in zip(a, b)]
        v = [round(y + (x - y) * t, 2) for x, y in zip(c, b)]
        resultat.extend(quadratique(u, b, v))
    resultat.append(points[-1])
    return resultat


def polyline(d, centre):
    """Échantillonner le sous-ensemble M/L/Q employé par les pistes de la carte."""
    morceaux = re.findall(r"([MLQ])([^A-Za-z]*)", d)
    if "".join(c + d for c, d in morceaux) != d:
        raise ValueError("Commande de tracé non prise en charge")
    ligne = []
    for op, coord in morceaux:
        xy = [float(t) for t in coord.replace(",", " ").split()]
        p = [xy[0] - centre.x, xy[1] - centre.y]
        if op in ("M", "L"):
            ligne.append(p)
        else:
            q = [xy[2] - centre.x, xy[3] - centre.y]
            ligne.extend(list(quadratique(ligne[-1], p, q, 24))[1:])
    return ligne


def prolongement(d, centre, sens, debut):
    """Section d’une sortie jusqu’au bord du cadre. Rester dans la même branche du chemin."""
    axe, s = {"sud": (1, 1), "nord": (1, -1), "est": (0, 1), "ouest": (0, -1)}[sens]
    borne = centre.cote / 2
    pts = polyline(d, centre)
    if math.hypot(*pts[-1]) < math.hypot(*pts[0]):
        pts.reverse()
    resultat = []
    for a, b in zip(pts, pts[1:]):
        u, v = a[axe] * s, b[axe] * s
        if v < debut or u > borne or v <= u:
            continue
        for valeur in (max(u, debut), min(v, borne)):
            f = (valeur - u) / (v - u)
            p = [x + (y - x) * f for x, y in zip(a, b)]
            if max(map(abs, p)) > borne + 0.001:
                raise ValueError(f"Tracé hors cadre à la sortie {sens}")
            if not resultat or math.dist(resultat[-1], p) > 0.001:
                resultat.append(p)
        if v >= borne:
            break
    if len(resultat) < 2 or abs(resultat[-1][axe] * s - borne) > 0.001:
        raise ValueError(f"Sortie non reliée au bord · {sens}")
    return resultat


def voies(plan, profil, centre):
    if not profil:
        return []
    chemins = [dict(points=courbe(r["points"]), largeur=r["largeur"]) for r in profil["chemins"]]
    pistes = {q["id"]: q for q in plan["pistes"]}
    for raccord in profil.get("prolongements", []):
        piste = pistes[raccord["piste"]]
        ligne = prolongement(piste["d"], centre, raccord["axe"], raccord["depuis"])
        chemins.append(dict(piste=piste["id"], points=ligne, largeur=piste["width"]))
    return chemins


def distance_toiture(x, z, batiment):
    """Distance signée d’un point à un rectangle orienté."""
    u, v, w, h, a = batiment["plan"]
    dx, dz = x - u, z - v
    if batiment.get("rayon"):
        return math.hypot(dx, dz) - batiment["rayon"]
    i = abs(dx * math.cos(a) + dz * math.sin(a)) - w / 2
    j = abs(-dx * math.sin(a) + dz * math.cos(a)) - h / 2
    return math.hypot(max(0, i), max(0, j)) + min(0, max(i, j))


def controles(chemins, profil, centre, objets, pas=0.1):
    """Tester les bords peints à 1,16 fois la largeur nominale, hors ombre des chemins."""
    arbres = [
        (o["x"] - centre.x, o["y"] - centre.y, max(0.17, o["largeur"] * 0.0415), o["id"])
        for o in objets
        if o["type"] == "arbre"
    ]

    def sondes(points):
        yield points[0]
        for a, b in zip(points, points[1:]):
            n = max(1, math.ceil(math.dist(a, b) / pas))
            for j in range(1, n + 1):
                yield (a[0] + (b[0] - a[0]) * j / n, a[1] + (b[1] - a[1]) * j / n)

    resultat = []
    for i, r in enumerate(chemins, 1):
        pts = list(sondes(r["points"]))
        demi = 0.58 * r["largeur"]
        toit = min(
            (min(distance_toiture(x, z, q) for x, z in pts) - demi, q["id"]) for q in profil["batis"]
        )
        tronc = min(
            (
                (min(math.hypot(x - u, z - v) for x, z in pts) - rayon - demi, k)
                for u, v, rayon, k in arbres
            ),
            default=(None, None),
        )
        resultat.append(dict(rue=r.get("piste", str(i)), sondes=len(pts), toit=toit, tronc=tronc))
    return resultat


def obstacles(profil):
    """Ajouter aux toits les débords du gabarit d'entrée et les montants du portail."""
    elements = list(profil["batis"])
    for q in profil["batis"]:
        x, z, w, d, a = q["plan"]
        f = q["facade"]
        flanc = d / 2 - q.get("retrait", 0.68)

        def ajouter(nom, u, v, largeur_m, h):
            px = x + u * math.cos(a) - f * v * math.sin(a)
            pz = z + u * math.sin(a) + f * v * math.cos(a)
            elements.append(dict(id=q["id"] + " · " + nom, plan=[px, pz, largeur_m, h, a]))

        commerce = q["type"] in ("restaurant", "armes", "objets", "auberge")
        largeur = 3.15 if commerce or q["type"] == "etable" else 2.5
        ajouter("degrés", 0, flanc + 0.76, largeur, 1.15)
        if commerce:
            ajouter("auvent", 0, flanc + 0.825, 4.62, 1.69)
            for s in (-1, 1):
                ajouter("montant", s * 2.1, flanc + 1.56, 0.14, 0.14)
    x, z, demi = profil["porte"]
    for s in (-1, 1):
        elements.append(dict(id="porte nord", plan=[x + s * demi, z, 2.96, 2.96, 0], rayon=1.48))
    return dict(profil, batis=elements)


def verifier(chemins, profil, centre, objets):
    ecarts = controles(chemins, obstacles(profil), centre, objets)
    for r in ecarts:
        distance, nom = min(v for v in (r["toit"], r["tronc"]) if v[0] is not None)
        if distance < 0.05:
            raise ValueError(f"Chemin {r['rue']} · marge de {distance:.3f} m à contrôler près de {nom}")
    return ecarts
