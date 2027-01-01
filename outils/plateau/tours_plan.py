"""Plans d'ascension métriques à volée circulaire. Hors Blender, sans palette imposée."""

from itertools import pairwise
from math import cos, sin, dist, hypot, tau


def vecteur(a, b):
    d = dist(a, b)
    return [round((v - u) / d, 7) for u, v in zip(a, b)]


def local(q, centre):
    return [round(a - b, 5) for a, b in zip(q, centre)]


def convertir(plan, pied, parvis, prefixe, palette, *, titre):
    """Les cartes donnent X, Z et la cote depuis la première dalle.

    Les repères du modèle sont locaux au palier. Le trajet conserve tous les
    nez de marche, même quand les deux extrémités se superposent en plan.
    """
    n = plan["level"]
    x, z = plan["fit"][:2]
    base = plan["h"]
    axe = [local(q, (x, z)) for q in plan["spine"]]
    cotes = [round(q[2] - base, 5) for q in plan["spine"]]
    annexes = [[local(q, (x, z)) for q in ligne] for ligne in plan["annexes"]]
    pieces = [[*local(q, (x, z)), *q[2:]] for q in plan["pieces"]]
    (e,) = plan["stairs"]
    depart, fin = e["debut"], e["fin"]
    if fin != len(axe) - 1 or fin - depart != e["marches"] or cotes[-1] != plan["height"]:
        raise ValueError(f"{n} · mauvais raccord de la volée")
    centres = [q[:2] for q in pieces if q[4] in ("up", "spirale")]
    if len(centres) != 1:
        raise ValueError(f"{n} · centre de la cage inconnu")
    (centre,) = centres
    r = round(dist(axe[depart], centre), 5)
    if any(abs(dist(q, centre) - r) > 0.0001 for q in axe[depart:]):
        raise ValueError(f"{n} · volée non circulaire")
    longueur = sum(hypot(dist(a, b), y - z0) for (a, b), (y, z0) in zip(pairwise(axe), pairwise(cotes)))
    pierre, lueur, metal = palette
    stations = [[s["name"], *local(s["point"], (x, z)), s["txt"]] for s in plan["stations"]]
    stations.insert(
        -1, ["Pied du colimaçon", *axe[depart], f"{e['marches']} marches suivent le tracé du plan."]
    )
    return dict(
        nom=f"{titre} · {n:02} · " + plan["name"],
        numero=n,
        cle=f"{prefixe}{n:02}",
        axe=axe,
        cotes=cotes,
        centre=[x, round(pied + base, 5), z],
        annexes=annexes,
        pieces=pieces,
        largeur=plan["width"],
        secondaire=round(plan["width"] * 0.94, 4),
        stations=stations,
        reperes=[parvis],
        longueur=round(longueur, 3),
        volees=[],
        escaliers=[],
        bassins=[],
        pierre=pierre,
        lueur=lueur,
        metal=metal,
        bas=axe[0],
        haut=axe[-1],
        lumieres=[],
        motifs={},
        regard_bas=vecteur(*axe[:2]),
        regard_haut=vecteur(axe[-1], axe[-2]),
        spirale=dict(
            centre=centre,
            rayon=r,
            debut=depart,
            largeur=e["largeur"],
            marches=e["marches"],
            tours=e["tours"],
        ),
    )


def registre(liste, format_tour):
    return {"format": format_tour, "niveaux": {str(t["numero"]): t for t in liste}}


def enveloppe(d, rayon, pans, *, chambre=False, entree=False, soupiraux=()):
    """Plan métrique des circulations et chambres, sans modification de l'axe.

    Le lecteur SVG des cartes retient 94 % pour les chemins secondaires et
    des abouts ronds. Les bouts sont coupés au fût sauf l'embrasure d'entrée.
    """
    import shapely as sh
    from shapely import Point, LineString, Polygon, box
    from granit_plan import normaliser, trianguler

    def disque(q, r):
        return Point(q).buffer(r, quad_segs=12)

    contour = Polygon([(rayon * sin(tau * i / pans), -rayon * cos(tau * i / pans)) for i in range(pans)])
    escalier = d["spirale"]
    centre = escalier["centre"]
    n = d["numero"]
    principal = d["axe"][: escalier["debut"] + 1]
    chemins = [principal, *d["annexes"]]
    corridors = [
        LineString(voie).buffer(0.5 * (d["secondaire"] if j else d["largeur"]), quad_segs=4)
        for j, voie in enumerate(chemins)
    ]
    for x, z, w, h, style in d["pieces"]:
        if style in ("rot", "spirale", "up", "down"):
            piece = sh.affinity.scale(disque((x, z), 0.5), w, h, origin=(x, z))
        else:
            piece = box(x - 0.5 * w, z - 0.5 * h, x + 0.5 * w, z + 0.5 * h)
        corridors.append(piece)
    forme = contour if chambre else sh.union_all(corridors, grid_size=0.0001).intersection(contour)
    if entree:
        # La dalle continue dans la feuillure de la porte, à l'aplomb du seuil.
        x, z = principal[0]
        u, v = d["regard_bas"]
        forme = forme.union(
            LineString([(x - 1.11 * u, z - 1.11 * v), (x + 1.23 * u, z + 1.23 * v)]).buffer(
                d["largeur"] * 0.5, cap_style=2
            )
        )
    if not forme.is_valid or forme.geom_type != "Polygon":
        raise ValueError(f"{n} · volume à raccorder {forme.geom_type}")
    sol = sh.orient_polygons(forme.simplify(0.004))
    limites = [normaliser(c.coords) for c in (sol.exterior, *sol.interiors)]
    if not all(sol.covers(LineString(ligne).buffer(0.44)) for ligne in chemins):
        raise ValueError(f"{n} · passage obstrué")
    # Une ouverture verticale indépendante du plan de marche suit chaque cage.
    puits = disque(centre, escalier["rayon"] + escalier["largeur"] / 2 + 0.115)
    if not sol.covers(puits):
        raise ValueError(f"{n} · cage trop étroite")
    ouvertures = [puits]
    ouvertures.extend(disque(p, r) for p, r in soupiraux)
    plafond = sol.difference(sh.union_all(ouvertures))
    return dict(
        plan=d,
        metal=d["metal"],
        limites=limites,
        sol=trianguler(sol),
        plafond=trianguler(plafond),
        arcs=arches(sol, chemins, centre) if not chambre else [],
        trappes=[normaliser(g.exterior.coords) for g in ouvertures],
        aire=round(sol.area, 4),
    )


def arches(sol, chemins, centre):
    """Repérer deux appuis sur des murs opposés, hors des intersections."""
    from shapely import Point, LineString, get_parts, union_all
    from math import atan2

    axes = union_all([LineString(ligne) for ligne in chemins])
    resultat = []
    for j, voie in enumerate(chemins):
        for a, b in pairwise(voie):
            largeur = dist(a, b)
            u, v = vecteur(a, b)
            nombre = int((largeur + 1.16) / (6.63 if not j else 9.223))
            for k in range(nombre):
                x, z = a[0] + u * largeur * (k + 0.5) / nombre, a[1] + v * largeur * (k + 0.5) / nombre
                if dist(centre, (x, z)) < 3.831 or dist((x, z), chemins[0][0]) < 2.32:
                    continue
                if any(dist((x, z), p[:2]) < 4.2 for p in resultat):
                    continue
                ligne = LineString([(x - v * r, z + u * r) for r in (-5.53, 5.53)])
                for s in get_parts(sol.intersection(ligne)):
                    if (
                        s.geom_type != "LineString"
                        or s.distance(Point(x, z)) > 0.001
                        or not 1.94 < s.length < 5.44
                    ):
                        continue
                    a0, b0 = s.coords[0], s.coords[-1]
                    if any(Point(p).distance(axes) < 0.943 for p in (a0, b0)):
                        continue
                    if min(dist(p, (x, z)) for p in (a0, b0)) < 0.952:
                        continue
                    resultat.append(
                        [
                            round((a0[0] + b0[0]) / 2, 5),
                            round((a0[1] + b0[1]) / 2, 5),
                            round(atan2(u, -v), 7),
                            round(s.length, 5),
                        ]
                    )
    return resultat


def reserver(be, centre, rayon, *, retrait=1.5, angulation=0.0):
    """Placer un meuble rond en lisière d'une salle, à l'écart de toutes ses voies.

    La cote de retrait est un rayon libre autour de l'axe des passages.
    L'angle retourné tourne le devant local +Z vers le centre de la salle.
    """
    from math import atan2
    from shapely import Polygon, Point, MultiLineString

    limites = be["limites"]
    sol = Polygon(limites[0], limites[1:])
    plan = be["plan"]
    lignes = MultiLineString([plan["axe"], *plan["annexes"]])
    for distance in (5.27, 4.84, 5.63, 4.54):
        for i in range(32):
            a = angulation + tau * i / 32
            x = centre[0] + distance * cos(a)
            z = centre[1] + distance * sin(a)
            p = Point(x, z)
            if p.distance(lignes) >= retrait + rayon and sol.covers(p.buffer(rayon)):
                return [round(x, 5), round(z, 5), round(atan2(x - centre[0], centre[1] - z), 7)]
    raise ValueError(f"{plan['cle']} · meuble trop proche de l'itinéraire")


def tracer(
    index,
    bas,
    dessins,
    origine,
    *,
    seuil,
    sortie,
    largeur,
    hauteur_etage=5.0,
    marches=32,
    rayon=2.69,
    voie=2.14,
    supplement=None,
):
    """Le dernier point coté est réutilisé sans changement pour le palier supérieur."""
    if not 0 <= index < len(dessins) or rayon <= voie / 2 or marches < 4:
        raise ValueError(f"Géométrie de palier invalide au rang {index + 1}")
    nom, halte, indice, etapes, annexes = dessins[index]
    n = index + 1
    hauteur = index * hauteur_etage

    def monde(q):
        return [round(a + b, 5) for a, b in zip(origine, q)]

    principal = [bas, *etapes]
    haut = etapes[-1]
    u, v = vecteur(*principal[-2:])
    centre = haut[0] - v * rayon, haut[1] + u * rayon
    spine = [[*monde(p), hauteur] for p in principal]
    debut = len(spine) - 1
    for i in range(1, marches + 1):
        a = tau * i / marches
        p = centre[0] + rayon * (v * cos(a) + u * sin(a)), centre[1] + rayon * (v * sin(a) - u * cos(a))
        spine.append([*monde(p), hauteur + hauteur_etage * i / marches])
    diam = 14.0 + 2.0 * (index % 3)
    salon = etapes[indice]
    pieces = [
        (*centre, 9.82, 9.82, "spirale" if n == len(dessins) else "up"),
        (*salon, diam, diam - 1.11, "rot" if n % 3 else "salle"),
    ]
    if n > 1:
        pieces.append((*bas, 7.44, 7.44, "down"))
    autres = list(annexes)
    for k, ligne in enumerate(annexes):
        q = ligne[-1]
        if q not in principal:
            pieces.append((*q, 6.51 + 1.41 * k, 7.21, "rot" if k % 2 else "salle"))
    stations = [
        ("Seuil", bas, seuil if n == 1 else f"Retour au niveau {n - 1}."),
        (halte, salon, nom),
    ]
    if supplement:
        detour, salles, notes = supplement()
        autres.append(detour)
        pieces.extend(salles)
        stations.extend(notes)
    stations.append(("Palier supérieur", haut, sortie if n == len(dessins) else "Reprendre la montée."))
    return dict(
        level=n,
        fit=origine,
        name=nom,
        width=largeur,
        h=hauteur,
        height=hauteur_etage,
        spine=spine,
        stairs=[dict(debut=debut, fin=debut + marches, marches=marches, largeur=voie, tours=1.0)],
        pieces=[[*monde((x, z)), largeur, h, k] for x, z, largeur, h, k in pieces],
        annexes=[[monde(q) for q in ligne] for ligne in autres],
        stations=[dict(name=titre, point=monde(q), txt=txt) for titre, q, txt in stations],
    )
