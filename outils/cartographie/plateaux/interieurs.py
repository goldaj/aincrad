"""Construire les niveaux d'une tour sans modifier les emplacements du plateau.

Les galeries principales, les paliers, les salles particulières et le sens des
ouvertures viennent du dessin de chaque édition. Les branches remplissent les
espaces disponibles sans créer de passage à travers un autre couloir.
"""
import json
import math
from random import Random


def projeter(a, b, t):
    return tuple(x + (y-x)*t for x, y in zip(a, b))


def pied(a, b, p):
    u, v = b[0]-a[0], b[1]-a[1]
    t = ((p[0]-a[0])*u+(p[1]-a[1])*v) / (u*u+v*v or 1)
    return math.dist(p, projeter(a, b, min(1., max(0., t))))


def ecart(point, centre, rayon, facettes):
    """Distance signée au cercle ou au demi-plan le plus contraignant."""
    a, b = [v-w for v, w in zip(point, centre)]
    if not facettes:
        return math.hypot(a, b) - rayon
    apotheme = rayon * math.cos(math.pi/facettes)
    directions = ((i+.5)*math.tau/facettes for i in range(facettes))
    return max(a*math.sin(t)-b*math.cos(t) for t in directions) - apotheme


def rive(trace, centre, rayon, facettes):
    """Intersection de la voie d'arrivée et de la façade du fût."""
    for a, b in reversed(list(zip(trace, trace[1:]))):
        if ecart(a, centre, rayon, facettes) >= 0 and ecart(b, centre, rayon, facettes) <= 0:
            for _ in range(40):
                c = projeter(a, b, .5)
                if ecart(c, centre, rayon, facettes) > 0:
                    a = c
                else:
                    b = c
            return tuple(round(x-y, 5) for x, y in zip(b, centre))
    raise ValueError("Aucun seuil entre la route et le pied de la tour")


def grille(trame, pas, rayon, angle):
    if trame == "roue":
        for i in range(1, int(rayon/pas)+1):
            nb = round(i*math.tau)
            for k in range(nb):
                t = angle + math.tau*k/nb
                yield round(pas*i*math.cos(t), 4), round(pas*i*math.sin(t), 4)
    elif trame in ("damier", "hexagones"):
        h = pas if trame == "damier" else pas*math.sqrt(.75)
        m = math.ceil(rayon/h)
        for j in range(-m, m+1):
            for i in range(-m, m+1):
                x = pas*(i+(.5 if j % 2 and trame == "hexagones" else 0))
                y = j*h
                if math.hypot(x, y) <= rayon:
                    yield x, round(y, 4)
    else:
        raise ValueError(trame)


def croise(a, b, c, d):
    def sens(x, y, z):
        return (y[0]-x[0])*(z[1]-x[1]) - (y[1]-x[1])*(z[0]-x[0])
    return sens(a, b, c)*sens(a, b, d) < 0 and sens(c, d, a)*sens(c, d, b) < 0


def ramifications(n, niveau, trajet, rayon):
    branches = [[tuple(p) for p in t] for t in niveau.get("branches", [])]
    salles = [tuple(p) for p in niveau.get("pieces", [])]
    if niveau["trame"] in ("sommet", "manuel"):
        return branches, salles
    rng = Random(n * 7129)
    pas = niveau["pas"]
    reserve = niveau.get("reserve", 0)
    # Interdire la traversée des cages, du refuge et de la salle cachée.
    fixes = [trajet[0], trajet[-1]]
    axes = list(zip(trajet, trajet[1:])) + list(branches)
    noeuds = [q for q in trajet[1:-1] if math.hypot(*q) >= reserve]
    libres = [q for q in grille(niveau["trame"], pas, rayon-11, n*.47)
              if math.hypot(*q) >= reserve
              and min(pied(a, b, q) for a, b in axes) > max(10, pas*.65)
              and min(math.dist(q, x) for x in fixes) > 13]
    sorties = {}
    taille = max(6.6, niveau["largeur"]+1.6)

    def autorise(a, b):
        if reserve and pied(a, b, (0, 0)) < reserve-1:
            return False
        for c, d in axes:
            if a in (c, d):
                if pied(a, b, d if a == c else c) < taille or pied(c, d, b) < taille:
                    return False
                continue
            if croise(a, b, c, d) or min(pied(a, b, c), pied(a, b, d), pied(c, d, a), pied(c, d, b)) < taille:
                return False
        return True

    # Arbre à plusieurs racines. Mélanger les branches courtes et longues
    # en choisissant tantôt le dernier nœud, tantôt un point de la frontière.
    while noeuds and libres:
        i = len(noeuds)-1 if rng.random() < .61 else rng.randrange(len(noeuds))
        u = noeuds[i]
        proches = [q for q in libres if math.dist(u, q) <= pas*1.6]
        rng.shuffle(proches)
        proches.sort(key=lambda q: round(math.dist(u, q)/(pas*.5)))
        suivant = next((q for q in proches if autorise(u, q)), None)
        if suivant is None:
            noeuds.pop(i)
            continue
        noeuds.append(suivant)
        libres.remove(suivant)
        branches.append([u, suivant])
        axes.append((u, suivant))
        sorties[u] = sorties.get(u, 0) + 1
        sorties[suivant] = 0

    for p, nb in sorties.items():
        if p in trajet or (nb == 1 and rng.random() > .2):
            continue
        w, h = rng.randint(8, 11), rng.randint(8, 11)
        # Laisser une paroi entre les cul-de-sac et la galerie la plus proche.
        if any(p not in (u, v) and pied(u, v, p) < .5*math.hypot(w, h)+taille/2 for u, v in axes):
            continue
        if n % 4 == 2 and nb >= 2:
            genre = "rot"
            w = h = min(w, h)
        else:
            genre = "cul" if not nb else "salle"
        salles.append((*p, w, h, genre))
    return branches, salles


def compiler(spec, centre, rayon, trace):
    x, y = centre

    def absolu(a, b):
        return [round(x+a, 5), round(y+b, 5)]

    facettes = spec.get("facettes", 0)
    debut = rive(trace, centre, rayon, facettes)
    courant = spec.get("rayon_escalier", 2.25)
    cage = round(2*courant + spec["largeur_escalier"] + .4, 3)
    if cage.is_integer():
        cage = int(cage)
    resultat = {}
    nombre = len(spec["niveaux"])
    for n, niveau in enumerate(spec["niveaux"], 1):
        sommet = n == nombre
        h = round((n-1)*spec["hauteur_courante"], 4)
        haut = round(spec["hauteur"]-h if sommet else spec["hauteur_courante"], 4)
        etapes = [debut] + list(map(tuple, niveau["voie"]))
        branches, pieces = ramifications(n, niveau, etapes, rayon)
        if n > 1:
            # La cage débouche au bord nord du disque intérieur de l'escalier.
            pieces.append((debut[0], debut[1]+courant, cage, cage, "down"))
        if not sommet:
            pieces.append((etapes[-1][0], etapes[-1][1]+courant, cage, cage, "up"))
        axe = [[*absolu(*q), h] for q in etapes]
        # Le palier haut porte exactement le premier point du plan suivant.
        u, v = etapes[-1]
        if sommet:
            r, tours, sens = spec.get("rayon_sommet", 2.4), spec.get("tours_sommet", 2.5), 1
            marches = spec.get("marches_sommet", 80)
        else:
            r, tours, sens = courant, spec.get("tours", 1), -1
            marches = spec.get("marches", 28)
        for i in range(1, marches+1):
            t = math.tau*tours*i/marches
            axe.append([*absolu(u+r*math.sin(t), v+sens*r*(math.cos(t)-1)), round(h+haut*i/marches, 5)])
        stations = [
            dict(name=spec.get("porte", "Porte du nord") if n == 1 else f"Depuis le niveau {n-1}", point=axe[0],
                 txt="Départ sur la dalle de ce niveau.", genre="x"),
            dict(name=f"Vers le {spec.get('destination', 5):03}" if sommet else f"Vers le niveau {n+1}", point=axe[-1],
                 txt="Dernière marche du colimaçon.", genre="x")]
        cle = f"tour-{n:02}"
        resultat[cle] = dict(
            name=niveau["nom"], kind="hall" if sommet else "tower", origin=spec["lieu"],
            renvois=niveau.get("renvois", []),
            plan="tour", fit=[x, y, 35], level=n, height=haut, h=h, key=cle,
            prev=f"tour-{n-1:02}" if n > 1 else "", next=f"tour-{n+1:02}" if not sommet else "",
            sources=niveau.get("lectures", [33]), dims=niveau.get("cotes", ["C095"]),
            appui=niveau.get("appui", spec["appui"]), dessin=niveau["dessin"], width=niveau["largeur"],
            spine=axe, annexes=[[absolu(*p) for p in ch] for ch in branches],
            pieces=[[*absolu(a, b), w, hauteur, genre] for a, b, w, hauteur, genre in pieces],
            exits=[spec["lieu"]], stations=stations,
            distance=round(sum(math.dist(p[:2], q[:2]) for p, q in zip(axe, axe[1:])), 3),
            stairs=[dict(debut=len(etapes)-1, fin=len(axe)-1, largeur=spec["largeur_escalier"],
                         marches=marches, tours=tours)])
        if facettes:
            resultat[cle].update(facettes=facettes, chambre=niveau.get("chambre"))
            verifier_pan(resultat[cle], centre, rayon, n)
        debut = etapes[-1]
    return resultat


def verifier_pan(plan, centre, rayon, n):
    """Le nu du mur, le chemin et les angles des chambres respectent chaque pan."""
    empreinte = plan["facettes"]
    principaux = [p[:2] for p in plan["spine"]]
    connus = {tuple(p) for p in principaux}
    if n == 1 and abs(ecart(principaux[0], centre, rayon, empreinte)) > .001:
        raise ValueError(f"Niveau {n} · porte non située sur le pan")
    for a, b in plan["annexes"]:
        if tuple(a) not in connus or tuple(b) in connus:
            raise ValueError(f"Niveau {n} · branche non raccordée {a} {b}")
        connus.add(tuple(b))
    for p in connus:
        if n == 1 and list(p) == principaux[0]:
            continue
        if ecart(p, centre, rayon, empreinte) > -plan["width"]/2:
            raise ValueError(f"Niveau {n} · galerie hors des pans {p}")
    for a, b, w, h, genre in plan["pieces"]:
        for i in (-1, 1):
            for j in (-1, 1):
                if ecart([a+i*w/2, b+j*h/2], centre, rayon, empreinte) > 0:
                    raise ValueError(f"Niveau {n} · {genre} hors des pans en {a} {b}")


def lire_specification(rep):
    fichier = rep / "tour.json"
    if fichier.is_file():
        return json.loads(fichier.read_text(encoding="utf-8-sig"))
    return None
