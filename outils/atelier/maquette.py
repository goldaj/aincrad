"""Construire un volume de travail à partir d’un relevé réel du lecteur."""

from __future__ import annotations

import base64
import hashlib
import json
import math
import random
import re

from .batiments import BOIS, PIERRE, arbre, maison
from .eclate import autonome
from .glb import HAUT, Scene, melange, teinte
from .plateau import Plateau, TAILLES, lignes, lire_json
from .voies import voies, verifier
from .projection import Surface, couper
from .ornements import margelle, pavage, herbes


def valider_zone(p: Plateau, zone):
    """Ne pas remonter silencieusement une ancienne adresse E sur un autre dessin."""
    if (
        not isinstance(zone, dict)
        or zone.get("format") != "aincrad.zone/1"
        or zone.get("edition") != p.cfg["edition"]
    ):
        raise ValueError("Format ou édition de la zone incompatible avec la carte")
    c = zone["cadre"]
    if (
        not isinstance(c, dict)
        or not all(type(c[k]) in (float, int) for k in ("x", "y", "cote"))
        or c["cote"] not in TAILLES
        or c["objet"] is not None
        and not isinstance(c["objet"], str)
        or not isinstance(zone["reperes"], list)
    ):
        raise ValueError("Cadre ou liste de repères non valide")
    centre = (
        p.cadrer(objet=c["objet"], cote=int(c["cote"]))
        if c["objet"]
        else p.cadrer(xy=(float(c["x"]) or 0.0, float(c["y"]) or 0.0), cote=int(c["cote"]))
    )
    attendu = p.extraire(centre)
    for cle in ("etage", "unite", "statut", "registre", "repere", "cadre", "terrain", "objets"):
        if zone[cle] != attendu[cle]:
            raise ValueError(f"Zone différente du relevé de l’édition · {cle}")
    # L'utilisateur a pu masquer une origine dans le lecteur.
    disponibles = {r["id"]: r for r in attendu["reperes"]}
    for r in zone["reperes"]:
        if not isinstance(r, dict) or not isinstance(r.get("id"), str):
            raise ValueError("Repère sans identifiant")
        if disponibles.pop(r["id"], None) != r:
            raise ValueError(f"Repère absent, répété ou périmé · {r['id']}")
    # Un navigateur sérialise 218.0 en 218. Après vérification, prendre la même
    # écriture de chaque nombre et le même ordre de clés pour le GLB et son empreinte.
    # Les repères masqués dans l'export utilisateur restent exclus.
    attendu["reperes"] = [r for r in attendu["reperes"] if r["id"] not in disponibles]
    return centre, attendu


def lire_profil(p, nom, c):
    if not nom:
        return None
    if not re.fullmatch(r"[a-z0-9-]+", nom):
        raise ValueError("Identifiant de quartier incorrect")
    profil = lire_json(p.racine / "fabrication" / "quartiers" / (nom + ".json"))
    if profil["format"] != "aincrad.quartier/1":
        raise ValueError("Format du profil incompatible")
    site = p.sites[profil["repere"]]
    if (c.cote, c.x, c.y) != (profil["cadre"], site["x"], site["y"]):
        raise ValueError(f"Le profil demande le cadre --lieu {profil['repere']} --cote {profil['cadre']}")
    return profil


def associer(profil, objets, centre):
    """Retrouver les emprises du profil sans figer leurs numéros de ligne."""
    d = {}
    if profil:
        for bat in profil["batis"]:
            x, y, w, h, ang = bat["plan"]
            cibles = [
                o
                for o in objets
                if o["type"] == profil["repere"] + "-" + bat["type"]
                and all(
                    abs(a - b) <= 0.0051
                    for a, b in zip(
                        (o["x"], o["y"], o["largeur"], o["profondeur"], o["rotation"]),
                        (centre.x + x, centre.y + y, w, h, math.degrees(ang)),
                    )
                )
            ]
            if len(cibles) != 1 or cibles[0]["id"] in d:
                raise ValueError(f"Emprise introuvable ou ambiguë · {bat['id']}")
            d[cibles[0]["id"]] = bat
    return d


def relief(scene, centre, alt, profil, rayon):
    """Découper le terrain aux limites du carré sans prolonger les sommets manquants."""
    m = scene.maille("Sol", "terrain")
    h = centre.cote / 2
    pas = scene.extras["pas"]

    def valeurs(c):
        return sorted(
            {-h, h} | {j * pas - c for j in range(math.ceil((c - h) / pas), math.floor((c + h) / pas) + 1)}
        )

    xx, zz = valeurs(centre.x), valeurs(centre.y)
    rng = random.Random(3017)

    def herbe(x, z):
        d = math.hypot(x * 0.8, z)
        if profil:
            c = melange("#cfc18a", "#94b957", (d - 24) / 42 + math.sin(x / 22) * 0.09)
        else:
            c = "#97ad70"
        return teinte(c, rng.uniform(0.967, 1.04))

    pts = {(x, z): (x, alt(x, z), z) for x in xx for z in zz}
    tons = {k: herbe(*k) for k in pts}
    for xl, xr in zip(xx, xx[1:]):
        for zn, zs in zip(zz, zz[1:]):
            nw, ne, sw, se = (xl, zn), (xr, zn), (xl, zs), (xr, zs)
            quatuor = [nw, sw, se, ne]
            valides = [pts[k][1] is not None for k in quatuor]
            if all(valides):
                triangles = [[nw, sw, ne], [ne, sw, se]]
            elif any(valides):
                # Intersecter chaque arête du carreau avec le cercle mathématique.
                # La corde entre les deux points reste dans le disque.
                poly = []
                for i, q in enumerate(quatuor):
                    a = quatuor[i - 1]
                    if valides[i - 1] != valides[i]:
                        x, z = a
                        if x == q[0]:
                            v = math.sqrt(max(0, rayon**2 - (centre.x + x) ** 2))
                            z = math.copysign(v, centre.y + (z + q[1]) / 2) - centre.y
                        else:
                            v = math.sqrt(max(0, rayon**2 - (centre.y + z) ** 2))
                            x = math.copysign(v, centre.x + (x + q[0]) / 2) - centre.x
                        bord = (x, z)
                        if all(math.dist(k, bord) > 1e-6 for k in poly):
                            y = alt(x, z)
                            if y is None:
                                raise ValueError("Échantillon manquant au bord du plateau")
                            pts[bord] = (x, y, z)
                            if bord not in tons:
                                tons[bord] = herbe(x, z)
                            poly.append(bord)
                    if valides[i] and all(math.dist(k, q) > 1e-6 for k in poly):
                        poly.append(q)
                triangles = [[poly[0], poly[j - 1], poly[j]] for j in range(2, len(poly))]
            else:
                triangles = []
            for ks in triangles:
                m.facette([pts[k] for k in ks], None, HAUT, [tons[k] for k in ks])
    if not m.indices:
        raise ValueError("Cadre sans sol")
    # Une tranche amovible aide à lire la limite d’un morceau de terrain. Ne pas fermer le vide du disque.
    socle = scene.maille("Tranche de présentation", "socle")
    bas = m.bas[1] - min(6, centre.cote * 0.026)
    if profil:
        for x, z, w, d in ((0, -h, 1, 0), (0, h, 1, 0), (-h, 0, 0, 1), (h, 0, 0, 1)):
            v = xx if w else zz
            for a, b in zip(v, v[1:]):
                u1, v1, s1 = pts[x + a * w, z + a * d]
                u2, v2, s2 = pts[x + b * w, z + b * d]
                if v1 is None or v2 is None:
                    continue
                socle.facette(
                    [(u1, v1, s1), (u2, v2, s2), (u2, bas, s2), (u1, bas, s1)], "#916b47", (x, 0, z)
                )
        socle.facette([(-h, bas, -h), (h, bas, -h), (h, bas, h), (-h, bas, h)], "#513f33", (0, -1, 0))


def ruban(m, points, largeur, alt, couche, limite):
    pts = []
    for p, q in zip(points, points[1:]):
        n = max(1, math.ceil(math.dist(p, q) / 2.5))
        pts.extend([[x + (y - x) * j / n for x, y in zip(p, q)] for j in range(n)])
    pts.append(points[-1])
    bandes = []
    for j, (x, z) in enumerate(pts):
        a, b = pts[max(0, j - 1)], pts[min(j + 1, len(pts) - 1)]
        angle = math.atan2(b[1] - a[1], b[0] - a[0])

        def bord(t):
            u, v = x - math.sin(angle) * t, z + math.cos(angle) * t
            return u, 0, v

        bandes.append([bord(t * largeur) for t in (-0.58, -0.48, 0.48, 0.58)])
    carre = [(-limite, -limite), (limite, -limite), (limite, limite), (-limite, limite)]

    def poser(poly, ton):
        for i, angle in enumerate(carre):
            poly = couper(poly, carre[i - 1], angle)
            if len(poly) < 3:
                return
        pts = [(x, alt(x, z) + 0.043 + couche * 0.004, z) for x, _, z in poly]
        for j in range(2, len(pts)):
            u, v, w = pts[0], pts[j - 1], pts[j]
            aire = (v[0] - u[0]) * (w[2] - u[2]) - (v[2] - u[2]) * (w[0] - u[0])
            if abs(aire) > 1e-6:
                m.facette([u, v, w], ton, HAUT)

    for a, b in zip(bandes, bandes[1:]):
        for j, ton in enumerate(("#be9d68", "#d9ba84", "#be9d68")):
            poser([a[j], a[j + 1], b[j + 1]], ton)
            poser([a[j], b[j + 1], b[j]], ton)


def paysage(scene, profil, alt):
    routes = scene.maille("Chemins du quartier", "voies")
    for j, rue in enumerate(scene.extras["chemins"]):
        ruban(routes, rue["points"], rue["largeur"], alt, j, scene.extras["cadre"]["cote"] / 2)
    for j, (x, z, w, d, a, fruit) in enumerate(profil["parcelles"], 1):
        m = scene.maille(f"Culture {j}", "cultures", (x, alt(x, z), z), a)
        m.bloc((0, 0.04, 0), (w, 0.18, d), "#996c37" if not fruit else "#839746")
        couleur = "#60903d" if fruit else "#e2b54e"
        for k in range(7):
            u = -w / 2 + 2.35 + k * 3.8
            m.bloc((u, 0.26, 0), (2.65, 0.32, d - 1.6), teinte(couleur, 0.78))
            for s in (-1, 0, 1):
                m.bloc(
                    (u + 0.72 * s, 0.45, 0),
                    (0.53, 0.44 + 0.12 * math.sin(11 * k + 12 * s), d - 2),
                    teinte(couleur, 1 + 0.067 * s),
                )
    barrieres = scene.maille("Clôtures des pâturages", "cultures")
    for ligne in profil["barrieres"]:
        for p, q in zip(ligne, ligne[1:]):
            n = max(1, math.ceil(math.dist(p, q) / 4.3))
            for i in range(n + 1):
                x, z = [a + (b - a) * i / n for a, b in zip(p, q)]
                y = alt(x, z)
                barrieres.bloc((x, y + 0.68, z), (0.23, 1.46, 0.23), BOIS)
            for h in (0.55, 1.14):
                barrieres.poutre(
                    (p[0], alt(*p) + h, p[1]), (q[0], alt(*q) + h, q[1]), 0.16, "#a16a38", 0.19
                )
    for x, z in profil["meules"]:
        barrieres.tour((x, alt(x, z), z), 1.26, 1.93, "#e8bd54", sommet=0.69, pans=9)
    gx, gz, demi = profil["porte"]
    m = scene.maille("Porte nord", "ouvrage")
    for s in (-1, 1):
        x = gx + s * demi
        y = alt(x, gz)
        m.tour((x, y, gz), 1.48, 4.1, PIERRE, sommet=1.23, pans=8)
        m.tour((x, y + 4.1, gz), 2.03, 2.4, "#be5833", sommet=0, pans=8)
        m.poutre((x, y + 1.1, gz), (gx + s * 17, y + 1.1, gz + 4), 0.34, BOIS)
        for t in (0.31, 0.65, 1):
            m.bloc((x + s * (17 - demi) * t, y + 0.74, gz + 4 * t), (0.38, 1.56, 0.38), BOIS)
    x, z, r = profil["eau"]
    m = scene.maille("Bassin de la place", "ouvrage", (x, alt(x, z), z))
    m.tour((0, -0.05, 0), r, 0.68, "#cebda0", pans=20)
    m.tour((0, 0.625, 0), r - 0.35, 0.05, "#3caeaf", pans=20)
    m.tour((0, 0.675, 0), 0.55, 1.26, PIERRE, sommet=0.28)
    m.tour((0, 1.9, 0), 0.49, 0.18, "#e9dfc6")
    margelle(m, r)
    pavage(scene.maille("Dalles et seuils", "pavage"), alt, profil)
    herbes(scene.maille("Prairie en fleurs", "herbes"), alt, profil)


def construire(p, zone, nom=None):
    c, zone = valider_zone(p, zone)
    profil = lire_profil(p, nom, c)
    batis = associer(profil, zone["objets"], c)
    ident = profil["repere"] if profil else None
    titre = p.sites[ident]["titre"] if ident else f"Relevé de {c.cote} m"
    reperes = {r["id"] for r in zone["reperes"]}
    sources = {
        row["id"]: {"oeuvre": row["oeuvres"], "fans": row["lecteurs"]}
        for row in lignes(p.donnees / "reperes.csv")
        if row["id"] in reperes
    }
    info = dict(
        format="aincrad.volume/1",
        documentation=sources,
        chemins=voies(p.plan, profil, c),
        parcelles=profil["parcelles"] if profil else [],
        barrieres=profil["barrieres"] if profil else [],
        edition=p.cfg["edition"],
        etage=p.cfg["etage"],
        titre=titre,
        profil=nom,
        cadre=vars(c).copy(),
        pas=zone["terrain"]["pas"],
        origine_plan=[c.x, c.y, 0],
        unite="m",
        axes="X est, Y haut, Z sud",
        statut="Maquette de travail. Cotes et positions du projet. Les volumes, matériaux et végétaux sont interprétés.",
        registre=p.cfg["registre"],
        reperes=zone["reperes"],
        objets=len(zone["objets"]),
        zone_sha256=hashlib.sha256(
            json.dumps(zone, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
        ).hexdigest(),
    )
    scene = Scene(info)

    def alt(x, z):
        return p.relief.altitude(c.x + x, c.y + z)

    relief(scene, c, alt, profil, p.rayon)
    if profil:
        info["passages"] = verifier(info["chemins"], profil, c, zone["objets"])
        paysage(scene, profil, alt)
    surface = Surface(scene.mailles[0], p.relief.pas)
    par_lieu = {r["id"]: r for r in zone["reperes"]}
    for o in zone["objets"]:
        e = o["id"]
        x, z = o["x"] - c.x, o["y"] - c.y
        q = batis.get(e)
        y = o["sol"]
        pos = (x, y, z)
        angle = math.radians(o["rotation"])
        if q:
            rep = par_lieu.get(q["id"])
            legende = rep["titre"] if rep else q["id"].capitalize().replace("-", " ")
            m = scene.maille(
                legende,
                "bati",
                pos,
                angle,
                emprise=o,
                repere=q["id"] if rep else None,
                egout=q["egout"],
                faite=q["faite"],
                toiture=q["toit"],
                forme="croupe" if q["croupe"] else "deux pans",
                facade=q["facade"],
            )
            maison(m, o, q)
        elif profil and o["type"] == "arbre":
            m = scene.maille("Arbre " + e, "arbre", pos, angle, emprise=o)
            arbre(m, o["largeur"] / 2, z < profil["verger"]["sud"] and x > profil["verger"]["ouest"], e)
        else:
            # La projection épouse le maillage jusqu’au bord du secteur et du disque.
            m = scene.maille(o["type"] + " " + e, "emprise", pos, angle, emprise=o)
            surface.marquer(m, o)
            if not m.indices:
                info.setdefault("hors_surface", []).append(e)
    info["batiments"] = len(batis)
    info["arbres"] = sum(m.extras["role"] == "arbre" for m in scene.mailles)
    info["empreintes"] = sum(m.extras["role"] == "emprise" and bool(m.indices) for m in scene.mailles)
    info["triangles"] = sum(len(m.indices) // 3 for m in scene.mailles)
    return scene


def produire(p, zone, profil, sortie, vue=None):
    if sortie.suffix.lower() != ".glb" or vue and vue.suffix.lower() != ".html":
        raise ValueError("Indiquer un .glb pour la maquette et un .html pour sa vue")
    scene = construire(p, lire_json(zone), profil)
    b = scene.octets()
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_bytes(b)
    if vue:
        autonome("volume", dict(nom=sortie.name, glb=base64.b64encode(b).decode("ascii")), vue)
    s = scene.extras
    print(
        f"{sortie} · {s['batiments']} bâtiments · {s['arbres']} arbres · {s['empreintes']} emprises seules · {s['triangles']} triangles"
    )
