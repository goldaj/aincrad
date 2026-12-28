"""Pépinière originale du plateau 001. Exécuter avec Blender en arrière-plan.

La première passe écrit les collections de travail. La seconde compacte chaque
prototype en une surface et recentre sa base pour le semis. Un changement de
l'allure d'un hêtre ne réexporte pas les fougères ni les arbres des lacs.
"""

import argparse
from math import cos, sin, tau, pi
from pathlib import Path
import random
import sys

import bpy
import numpy as np

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[1]
sys.path[:0] = [str(ICI), str(ICI.parent / "horunka")]
from source_blender import enregistrer_source  # noqa: E402
from maillage import (  # noqa: E402
    Lot as Piece, Y, Z, X, V, rgb, melange, rotation, axial, PLEIN, TRONC, FRUIT, MOUSSE,
    LIMBE, PETALE, ROC, CHENE_VERT, HETRE_VERT, POMMIER, FLORAISON, FEUILLE,
)
from arbres import fibre, chaton  # noqa: E402
from botanique import limbe  # noqa: E402
from flore_especes import ARBRES, SOL, HAUTEURS  # noqa: E402
from flore_col import SORBIER, RAYON  # noqa: E402

FAMILLES = {"bocage": range(6), "sylve": range(6, 11), "rives": range(11, 15),
            "parcs": range(15, len(ARBRES)), "sol": ()}
PRES, SECOND, LOIN = "Pres", "Moyen", "Loin"


class Lot(Piece):
    def finir(self, materiaux):
        # Le peintre de l'atelier associe la patine et les normales à chaque
        # coin. Partager les positions communes sans confondre les coutures.
        xyz = np.asarray(self.sommets, dtype="<f4")
        _, indices, liens = np.unique(xyz.view("V12").ravel(), return_index=True, return_inverse=True)
        vers = liens.tolist()
        self.sommets = xyz[indices].tolist()
        self.faces = [tuple(vers[i] for i in face) for face in self.faces]
        if any(len(set(face)) != len(face) for face in self.faces):
            raise ValueError(f"Arête de longueur nulle dans {self.nom}")
        objet = super().finir(materiaux)
        if self.normales:
            mesh = objet.data
            # Un même limbe a une arête entre sa peau et son revers. Ne pas
            # casser la nervure en une collection de triangles indépendants.
            lissage = np.fromiter((p.loop_start in self.normales for p in mesh.polygons), dtype=bool)
            mesh.polygons.foreach_set("use_smooth", lissage)
            mesh.update()
            boucle = [(0., 0., 0.)] * len(mesh.loops)
            for debut, suite in self.normales.items():
                boucle[debut:debut + len(suite)] = suite
            mesh.normals_split_custom_set(boucle)
            mesh.update()
        return objet


def teinter(a, b, t):
    return tuple(c + (d - c) * t for c, d in zip(rgb(a), rgb(b)))


def pousse(m, base, d, normale, large, ton, typ=LIMBE, long=False):
    """Lame à deux faces bombées, six arêtes communes et deux crêtes.

    La nervure centrale a une épaisseur réelle. La couleur remonte de la
    naissance à la pointe. L'UV de la nervure permet de la strier au rendu.
    """
    u = d.normalized()
    if abs(u.dot(normale)) > .966:
        normale = X if abs(u.x) < .9 else Z
    v = u.cross(normale).normalized()
    n = v.cross(u)
    pli = large * .28
    a = base + d * (.24 if long else .36) + n * pli
    b = base + d * (.68 if long else .69) + n * pli * .77
    largeur_a = large * (.62 if typ == PETALE else 1.)
    largeur_b = large * (.97 if typ == PETALE else (.79 if long else .644))
    points = [base, a + v * largeur_a, b + v * largeur_b, base + d, b - v * largeur_b, a - v * largeur_a]
    uv = [(.5, 0), (1., .34), (.87, .69), (.5, 1.), (.13, .69), (0., .34)]
    normales = [n, (n + v * .378).normalized(), (n + v * .238).normalized(),
                (n + u * .31).normalized(), (n - v * .238).normalized(), (n - v * .378).normalized()]
    centre = base + d * .48 + n * (pli * .43)
    for sens in (1, -1):
        nuance = .93 + sens * .07
        o = centre + n * (sens * large * .099)
        tons = [melange(ton, k * nuance) for k in (.53, .88, 1.181, 1.35, 1.16, .822, .942)]
        for i in range(6):
            j = (i + sens) % 6
            m.face([points[i], points[j], o], mat=typ, uv=[uv[i], uv[j], (.5, .48)],
                   tons=[tons[i], tons[j], tons[-1]],
                   normales=[normales[i] * sens, normales[j] * sens, n * sens])


def feuille_basse(m, origine, d, travers, ton, groupe):
    """Petit limbe à deux crêtes. UV2.y à partir de 5 repère la rosette du collet."""
    t = d.cross(travers).normalized()
    if t.y < 0:
        t.negate()
    nervure = origine + .45 * d
    contour = [origine, nervure + travers, origine + d, nervure - travers * .93]
    uv = [(.5, 0.), (1., .42), (.5, 1.), (0., .42)]
    for sens in (-1, 1):
        pli = .42 if sens == 1 else .27
        centre = nervure + d.length * t * pli * .17
        tons = [melange(ton, k * (.927 + .073 * sens)) for k in (.45, .91, 1.47, 1.13, 1.21)]
        for i in range(4):
            j = (i + sens) % 4
            m.face([contour[i], contour[j], centre], mat=LIMBE, vent=5. + groupe,
                   tons=[tons[i], tons[j], tons[-1]], uv=[uv[i], uv[j], (.5, .45)])


def frondes(m, s, origine, orientation, groupe, proche):
    """Des crosses dressées au centre, des frondes plus longues vers la terre."""
    rng = random.Random(s.graine * 769 + groupe)
    ampleur = rng.uniform(.197, .264)
    debut = len(m.uv2)
    for j in range(7 if proche else 5):
        u, _, _ = rotation(2.4 * j + .77 * s.graine)
        u = (u + orientation * .401).normalized()
        v = u.cross(Y)
        age = (.81 + .19 * sin(1.71 * j + s.graine)) if j % 3 else rng.uniform(.1, .41)
        e = ampleur * (.72 + .26 * age) * rng.uniform(.814, 1.126)
        ton = teinter("749f34", "348440", age)
        if j == 4:
            ton = teinter("9d9f3c", "749f34", rng.uniform(.117, .718))
        base = origine + v * (.054 * e)
        elan = u * (.171 + .727 * age) + Y * (1.07 - .732 * age)
        if not proche:
            pousse(m, base, e * (elan + Y * (.245 * age)), Y - u, .107 * e, ton, long=True)
            continue
        # Un nœud du rachis à chaque paire. Les deux folioles et l'axe
        # reprennent le même point de projection sur les pentes et au vent.
        noeuds = (0., .195, .324, .449, .557, .671, .79, .889)
        ligne = []
        for t in noeuds:
            galbe = sin(pi * t)
            pli = Y * (galbe * .379 * age) + v * (.072 * galbe)
            bas = u * (.117 * (1. - age) * galbe)
            ligne.append(base + e * (elan * t + pli + bas))
        for k, (p, q) in enumerate(zip(ligne, ligne[1:])):
            m.fut(p, q, e * (.012 - .0013 * k), e * (.0107 - .0013 * k),
                  "819945", LIMBE, n=3, cap=False)
            if k == 0:
                continue
            t = noeuds[k]
            axe = (q - ligne[k - 1]).normalized()
            for signe in (-1, 1):
                longueur = (.087 + .131 * sin(pi * t)) * e
                d = (.752 * signe * v + (.653 + .098 * signe) * axe + Y * (.212 - .179 * t)).normalized()
                travers = d.cross(Y).normalized()
                feuille_basse(m, p, longueur * d, travers * (longueur * .168),
                              melange(ton, .604 + .637 * t), groupe)
        d = (ligne[-1] - ligne[-2]).normalized()
        feuille_basse(m, ligne[-1], d * (e * .118), v * (e * .027), melange(ton, 1.271), groupe)
    # La hampe et les folioles partagent la reprise au vent et la projection.
    for i in range(debut, len(m.uv2)):
        m.uv2[i] = (LIMBE, 1. - (5. + groupe))


def levee(m, s, origine, direction, groupe, proche):
    """Rejets en bouquets inégaux dans le creux d'une racine, en forêt seulement."""
    if groupe == 0:
        frondes(m, s, origine, direction, groupe, proche)
        return
    rng = random.Random(s.graine * 1049 + groupe)
    lance = s.port in ("vieux", "fleche", "tordu", "fuseau")
    largeur = .114 if lance else .173
    teinte = rng.choice(("6b873a", "64814a", "839839", "678c56")) if lance else rng.choice(
        ("5c8444", "638551", "7a9859", "699036"))
    longueur = rng.uniform(.129, .182) * (.87 if s.port == "vieux" else 1.)
    debut = len(m.uv2)
    for j in range(8 if proche else 3):
        u, _, v = rotation(s.graine * .373 + 2.3999 * j + rng.uniform(-.42, .42))
        pente = rng.uniform(.41, 1.12) + (.39 if lance else .0)
        e = longueur * rng.uniform(.527, 1.061)
        axe = (u + direction * .648).normalized()
        biais = (axe + Y * pente).normalized()
        p = origine + v * (e * .079)
        d = biais * e
        n = (Y - axe * pente + v * (.476 * sin(j * 1.731))).normalized()
        ton = melange(teinte, .771 + .37 * rng.random())
        if proche:
            limbe_courbe(m, p, d, n, largeur * e, ton, fruit=False)
        else:
            pousse(m, p, d, n, largeur * e, ton, long=lance)
    for i in range(debut, len(m.uv2)):
        m.uv2[i] = (LIMBE, 1. - (5. + groupe))


def souche(m, essence, ligne, proche):
    """Même collet aux deux distances. Les coudes et les doigts replongent en terre."""
    rng = random.Random(essence.graine + 7003)
    attaches = []
    large = essence.port in ("tordu", "vieux")
    r = essence.tronc
    for i in range(8):
        u, _, v = rotation(i * tau / 8 + rng.uniform(-.272, .253))
        e = rng.uniform(.534, 1.)
        attaches.append((u, e, r * rng.uniform(2.4, 4.1)))
        d = r * rng.uniform(3.55, 5.22) * (1.052 if large else .963)
        d *= .963 + .087 * cos(i * 2.396 + essence.graine)
        courbe = rng.uniform(-.681, .719) * r
        torsion = r * sin(1.37 * i + essence.graine) * .411
        origine = ligne(r * 1.47) + u * (.38 * r)
        a = u * r + Y * (.722 * r)
        b = u * (1.57 * r) + v * (.27 * courbe) + Y * (.253 * r)
        c = u * (1.06 * r + .338 * d) + v * (courbe + .43 * torsion) + Y * (.051 * r + .089 * torsion)
        q = u * (.615 * r + .585 * d) + v * (courbe - torsion) - Y * (.057 * r - .058 * torsion)
        retour = u * (.51 * r + .747 * d) + v * (.73 * courbe - 1.293 * torsion) - Y * (.104 * r)
        fin = u * d + v * (.68 * courbe - 1.19 * torsion) - Y * (.296 * r)
        if proche:
            # La racine garde une épaule convexe à l'enfouissement. Le bout du
            # tube reste épais et sous le sol, même sur une piste oblique.
            fibre(m, [origine, a, b, c, q, retour, fin],
                  [k * e * r for k in (.657, .581, .443, .319, .211, .147, .091)],
                  essence.ecorce, 8, i + essence.graine, .083, racine=True)
            if (i + essence.graine) % 3:
                signe = 1 if courbe < 0. else -1
                t = c + v * (.422 * signe * r) + u * (.386 * r) - Y * (.082 * r)
                coude = t + v * (.179 * signe * r) + u * (.429 * r) - Y * (.054 * r)
                retour = coude + v * (.522 * signe * r) + u * (.31 * r) - Y * (.243 * r)
                fibre(m, [c, t, coude, retour], [k * e * r for k in (.223, .179, .132, .085)],
                      essence.ecorce, 6, i + .59 * signe, racine=True)
        else:
            fibre(m, [a, b, c, q, fin], [k * e * r for k in (.59, .462, .33, .189, .096)],
                  essence.ecorce, 4, i + essence.graine, .057, racine=True)
        if i in (0, 3, 5) and essence.port not in ("fruit", "floraison", "cepee", "rideau"):
            avance = (2.996 if i == 0 else 1.896 + .37 * i) * r
            appui = u * avance + v * (.936 * r - courbe) - Y * .004
            levee(m, essence, appui, u, i, proche)
    return attaches


def gourmand(m, s, ligne, u, v, proche):
    """Petit rameau oblique émis sur un arbre adulte, de même portée aux deux distances."""
    h = s.etage * s.hauteur * (.712 + .139 * sin(s.graine))
    a = ligne(h)
    r = s.tronc
    t = .434 * sin(.73 * s.graine)
    b = a + r * (-1.097 * u + .146 * Y + .32 * t * v)
    c = a + r * (-1.467 * u + .287 * Y + t * v)
    d = a + r * (-1.879 * u + .395 * Y + .43 * t * v)
    debut = len(m.uv2)
    fibre(m, [a, b, c, d], [k * r for k in (.421, .231, .119, .038)], s.ecorce, 8 if proche else 4, s.graine)
    for i, signe in enumerate((-1, 1)):
        o = c if i == 0 else d
        q = o + r * (-.621 * u + v * signe * .482 + Y * (.286 + i * .317))
        z = q + r * (-.233 * u + v * signe * .193 + Y * (.582 + .347 * t))
        m.fut(o, q, r * .057, r * .031, s.ecorce, TRONC, 3, cap=False)
        m.fut(q, z, r * .031, r * .013, s.ecorce, TRONC, 3, cap=False)
        teinte = teinter(s.fronde, s.revers, .307 + .32 * i)
        if proche:
            for j in range(12):
                travers, _, _ = rotation(2.401 * j + .457 * s.graine + i)
                axe = (.749 * travers - .483 * u + Y * (.23 + .277 * sin(j))).normalized()
                e = .036 + .024 * (.5 + .5 * sin(i + 1.61 * j))
                pied = o.lerp(q, .168 + .151 * j) if j < 6 else q.lerp(z, (j - 5) / 6)
                pousse(m, pied, axe * e, Y, .276 * e, teinte)
        else:
            chaton(m, o, v * .134, 1.329 * (q - o), u, teinte, HETRE_VERT, .013, .021)
            chaton(m, q, u * .113, 1.453 * (z - q), v, teinte, HETRE_VERT, .013, .027)
    # Le second canal UV est retourné verticalement par l'export glTF.
    # Le code -1 permet d'ôter le rameau entier sur une partie des sujets.
    for i in range(debut, len(m.uv2)):
        m.uv2[i] = (m.uv2[i][0], 2.)


def aiguilles(m, p, a, taille, teinte):
    """Les aiguilles d'une pousse de conifère forment des faisceaux effilés."""
    u = a.normalized()
    v = u.cross(Y if abs(u.y) < .9 else X).normalized()
    n = v.cross(u)
    phase = (p.x*.37 + p.z*.83 + p.y*.77) * 36.712
    m.fut(p, p + a * .836, taille * .046, taille * .018, teinte, LIMBE, n=3, cap=False)
    for j in range(7):
        o = p + a * (.039 + .122 * j)
        t = phase + 2.4 * j + .17 * sin(phase*j)
        d = v * cos(t) + n * sin(t)
        brin = o + (u * (.614 - j * .053 + .136 * cos(t)) + d * (.293 + .126 * sin(t))) * taille
        m.fut(o, brin, taille * .071, 0., melange(teinte, .763 + .076 * j), LIMBE, 3)


def grappe(m, espece, p, u, rng, taille):
    """Fruit sphérique ou en poire, avec pédoncule relié à la pousse."""
    q = p + (u * .047 - Y * .493) * taille
    m.fut(p, q, .0023, .0011, "71552c", n=4, cap=False)
    ton = rng.choice(("f0b52c", "ffca39", "f7d848", "ffd263"))
    e = rng.uniform(.0093, .013)
    if espece.nom == "Poirier":
        m.boule(q, (e * .685, e, e * .685), ton, FRUIT, 6, 4)
        q -= Y * (.781 * e)
    m.boule(q - Y * e * .8, (e, e * 1.12, e), ton, FRUIT, 8, 5)


def limbe_courbe(m, p, axe, normale, large, teinte, fruit=True):
    """Limbes en cuillère des premières branches, visibles en contre-plongée."""
    u = axe.normalized()
    v = u.cross(normale if abs(u.dot(normale)) < .965 else Z if abs(u.z) < .96 else X)
    v.normalize()
    n = v.cross(u)
    if fruit:
        contours = [(0., .0), (.136, .586), (.323, 1.), (.574, .946), (.783, .582),
                    (1., .0), (.802, -.549), (.612, -.931), (.344, -.969), (.118, -.466)]
    else:
        contours = [(0., .0), (.161, .657), (.438, 1.), (.759, .683), (1., .0),
                    (.732, -.714), (.472, -.93), (.212, -.643)]
    bord, tons, directions, uv = [], [], [], []
    for t, largeur in contours:
        pli = .419 * sin(pi * t) + .231 * abs(largeur) - .423 * t * t
        bord.append(p + axe * t + large * (v * largeur + n * pli))
        directions.append((n - v * (.386 * largeur) + u * (.728 * t - .321)).normalized())
        tons.append(melange(teinte, .687 + .563 * t + .136 * abs(largeur)))
        uv.append((.5 + .5 * largeur, t))
    for sens in (1, -1):
        dos = melange(teinte, .916 if sens == 1 else .813)
        o = p + .445 * axe + n * large * (.263 + .076 * sens)
        for i in range(len(bord)):
            j = (i + sens) % len(bord)
            m.face([bord[i], bord[j], o], mat=LIMBE, vent=3. if fruit else 0.,
                   uv=[uv[i], uv[j], (.5, .445)], tons=[tons[i], tons[j], dos],
                   normales=[directions[i] * sens, directions[j] * sens, n * sens])


def bouquet(m, s, p, d, r, ton, graine, detail):
    """Un même volume et un point d’appui par rameau à chaque distance."""
    rng = random.Random(graine)
    conifere = s.port in ("fleche", "plateaux")
    pendule = s.port in ("rideau", "retombant")
    tendre = s.port in ("coeur", "fruit", "floraison")
    min_y = -.95 if pendule else -.52
    max_y = .11 if pendule else .37 if conifere else .85
    debut = len(m.uv2)
    nombre = 5 if conifere else 6
    for k in range(nombre):
        dir0, _, tangent = rotation(graine * .373 + 2.3999 * k + rng.uniform(-.151, .158))
        axe = (dir0 + d * .671 + Y * rng.uniform(min_y, max_y)).normalized()
        if s.port == "rideau":
            axe = (axe * .43 - Y * (1.09 if k % 3 else .166)).normalized()
        travers = axe.cross(Y).normalized()
        fin = p + axe * (rng.uniform(.8, 1.24) * r)
        appui = p.lerp(fin, .49) + tangent * (.116 * r) + Y * (.151 * r)
        nu = melange(ton, rng.uniform(.784, 1.234) * (.93 + .23 * axe.y))
        if detail == PRES:
            m.fut(p, appui, r * .022, r * .014, "847343", n=4, cap=False)
            m.fut(appui, fin, r * .015, r * .004, "858a39", n=3, cap=False)
            tirage = random.Random(graine * 357 + k * 91)
            n = 6 if conifere else 10 if s.port == "fruit" else 8
            for j in range(n):
                t = (j + tirage.uniform(.1, .83)) / n
                o = p.lerp(appui, 2 * t) if t < .5 else appui.lerp(fin, 2 * t - 1.)
                biais = 1 if j % 2 else -1
                cap = (axe * .526 + travers * biais * (.86 - .33 * t)
                       + Y * tirage.uniform(-.463, .394)).normalized()
                teinte = melange(nu, tirage.uniform(.818, 1.153))
                e = r * tirage.uniform(.239, .442) * (1. - .176 * t)
                if conifere:
                    aiguilles(m, o, cap * (1.182 * e), 1.235 * e, teinte)
                elif s.port == "fruit":
                    pli = (Y + dir0 * tirage.uniform(-1.3, .692)).normalized()
                    limbe_courbe(m, o, cap * (.929 * e), pli, .274 * e, teinte)
                else:
                    large = e * (.143 if pendule else .423 if tendre else .331)
                    pli = (Y + dir0 * tirage.uniform(-1.3, .692)).normalized()
                    if not pendule and k % 2 == 0 and j % 3 == 0 and p.y < .718 * s.hauteur:
                        limbe_courbe(m, o, cap * e, pli, large * 1.074, teinte, fruit=False)
                    else:
                        pousse(m, o, cap * e, pli, large, teinte, long=pendule)
                if s.port == "floraison" and j == n - 1 and k % 2:
                    fleur(m, fin, (Y - dir0).normalized(), e * .312, "ffced5", 5, False)
            if s.port == "fruit" and (k + graine) % 6 == 2:
                grappe(m, s, appui, axe, tirage, r)
        elif detail == SECOND:
            # Pli transversal conservé pour maintenir le volume même vu de la cime.
            code = HETRE_VERT if s.port in ("haut", "fuseau", "rideau") else CHENE_VERT
            if s.port == "floraison" and k % 2:
                code = FLORAISON
            elif s.port == "fruit":
                code = POMMIER
            elif conifere:
                code = FEUILLE
            # Aux environs du premier relais, des intervalles laissent revoir le
            # ciel entre les rameaux, comme entre les feuilles du sujet proche.
            ampleur = .879 if pendule else .837 if conifere else 1.423 if tendre else 1.161
            allonge = 1.077 if conifere else 1.281 if tendre else 1.196
            chaton(m, p, travers * r * ampleur, (fin - p) * allonge, axe.cross(travers), nu, code, .021, .213 * r)
    if detail in (PRES, SECOND) and s.port != "fruit":
        # Même décalage sur le bouquet entier et sa version intermédiaire.
        # Retrouver les 256 groupes par arrondi après compression des UV.
        decalage = 3. + ((graine * 151) % 256) / 256.
        for i in range(debut, len(m.uv2)):
            m.uv2[i] = (m.uv2[i][0], decalage)
    if detail == LOIN:
        a, _, b = rotation(graine * .453)
        v = (Y - a * .637).normalized()
        m.panneau(p, b * (r * 2.71), v * r * (1.8 if conifere else 2.37), ton, FEUILLE, .021)
        m.panneau(p + Y * .09, a * r * 2.23, (b + .43 * Y) * (2.03 * r), ton, CHENE_VERT, .019)


def penne_sorbier(m, p, d, normale, ton):
    """Un rachis arqué, cinq paires de folioles et une terminale."""
    axe = d.normalized()
    rive = axe.cross(normale).normalized()
    haut = rive.cross(axe)
    a = p + .49*d + haut*(.083*d.length)
    b = p + .89*d + haut*(.043*d.length)
    m.courbe([p, a, b], [.0014, .0011, .0006], "937040", PLEIN, 3, cap=False)
    for i in range(5):
        t = .162+.194*i
        o = p.lerp(a, 2.*t) if t <= .5 else a.lerp(b, 2.*t-1.)
        e = d.length*(.297+.062*sin(.891*i)-.021*i)
        for signe in (-1, 1):
            v = (signe*rive*(1.-.086*i) + axe*(.37+.106*i)
                 + haut*(.06+.13*cos(3.*i+signe))).normalized()
            pli = (haut + .246*signe*rive).normalized()
            pousse(m, o, v*e, pli, e*.25, melange(ton, .79+.077*i+.053*signe), long=True)
    pousse(m, b, d*.291-haut*(.031*d.length), haut, .068*d.length, melange(ton, 1.146), long=True)


def corymbe(m, appui, d, graine, detail):
    """Les fruits pendent sous le limbe, chacun sur son pédicelle."""
    rng = random.Random(graine)
    e = rng.uniform(.86, 1.17)/RAYON
    pli = appui + (d*.049-Y*.042)*e
    centre = pli + (X*.016-Y*.096)*e
    m.courbe([appui, pli, centre], [.0041, .0028, .0021], "956132", PLEIN, 4)
    for j in range(4):
        u, _, v = rotation(graine*.511+j*tau/4.)
        noeud = centre + (u*.043-Y*(.022+.014*cos(j+graine)))*e
        m.fut(centre, noeud, .0021, .0013, "a15a28", n=4, cap=False)
        if detail == SECOND:
            m.boule(noeud-Y*.014, (.048*e, .04*e, .052*e), "fa5218", FRUIT, 5, 3)
            continue
        for k in range(4):
            a = tau*k/4.+j*.797
            q = noeud + (u*(.038*cos(a))+v*(.038*sin(a))-Y*rng.uniform(.028,.073))*e
            r = rng.uniform(.021,.029)*e
            m.fut(noeud, q, .0011, .00074, "c87530", n=3, cap=False)
            baie = rng.choice(("df3517", "fc4d12", "f75b15", "ed3212", "ff7320"))
            n, latitude = (9, 5) if appui.y*RAYON < 2.34 else (7, 4)
            m.boule(q, (r, .947*r, r), baie, FRUIT, n, latitude)
            # Ombilic sur le revers, surtout visible en contre-plongée.
            m.boule(q-Y*(.92*r), (.203*r, .097*r, .203*r), "7c301c", PLEIN, 5, 2)


def rameau_sorbier(m, origine, d, taille, graine, charge, detail):
    """Conserver les attaches d'une même pousse aux trois distances."""
    rng = random.Random(graine)
    debut = len(m.uv2)
    ampleur = taille/RAYON
    # Les jeunes pousses sont plus claires vers l'extérieur de la couronne.
    ton = teinter(SORBIER.fronde, SORBIER.revers, min(.87, .24*origine.y+rng.uniform(-.135, .37)))
    if graine%9 == 2:
        ton = teinter("8b7134", "c6a346", rng.uniform(.12, .62))
    for k in range(5):
        u, _, v = rotation(graine*.716 + k*2.39996)
        dir0 = (u*.946 + d*.683 + X*.302 + Y*rng.uniform(-.43, .71)).normalized()
        axe = dir0.lerp(X, .18)
        rive = axe.cross(Y).normalized()
        fin = origine + (axe+Y*.133)*ampleur*rng.uniform(.784, 1.19)
        a = origine.lerp(fin, .52) + (.078*v+.062*Y)*ampleur
        teinte = melange(ton, rng.uniform(.88, 1.13))
        if detail == LOIN:
            chaton(m, origine, rive*(.982*ampleur), 1.38*(fin-origine), axe.cross(rive),
                   teinte, HETRE_VERT, 0., .18*ampleur)
            continue
        m.courbe([origine, a, fin], [.0061, .0036, .0016], "997043", PLEIN, 4, cap=False)
        tirage = random.Random(graine*317+k)
        for j in range(3):
            # Incliner les pennes sous le vent, en alternant les deux rangs.
            t = (.311, .644, 1.)[j]
            p = origine.lerp(a, 2*t) if t < .5 else a.lerp(fin, 2*t-1.)
            signe = 1. if (k+j)%2==0 else -1.
            q = (axe*(.51+.27*j) + rive*(signe*(.866-.306*j)) + X*.206
                 + Y*tirage.uniform(-.535, .317)).normalized()
            pli = (Y+u*tirage.uniform(-.41,.84)).normalized()
            longueur = ampleur*tirage.uniform(.616, .957)
            nuance = melange(teinte, tirage.uniform(.81, 1.294))
            if detail == PRES:
                penne_sorbier(m, p, q*longueur, pli, nuance)
            else:
                cote = q.cross(pli).normalized()
                chaton(m, p, cote*(.81*longueur), q*(1.231*longueur), cote.cross(q),
                       nuance, HETRE_VERT, 0., .103*longueur)
        if charge and k == graine%5:
            corymbe(m, a.lerp(fin, .29), axe, graine+119, detail)
    if detail != LOIN:
        # Le relais spatial fait partir ensemble le rachis, ses fruits et ses feuilles.
        code = 3. + ((graine * 151) % 256)/256.
        for i in range(debut, len(m.uv2)):
            m.uv2[i] = (m.uv2[i][0], code)


def fibre_sorbier(m, ligne, rayons, ton, n, germe, detail, attaches=()):
    """Arrondir les coudes en repassant par tous les points de ramification."""
    appuis, sections = [ligne[0]], [rayons[0]]
    for i, (a, b) in enumerate(zip(ligne, ligne[1:])):
        avant = ligne[i-1] if i>0 else a
        apres = ligne[i+2] if i+2<len(ligne) else b
        for t in ((1./3., 2./3.) if detail == PRES else ()):
            u = 1.-t
            p = a.lerp(b, t*t*(3.-2.*t))
            appuis.append(p + .5*t*u*(u*(b-avant)-t*(apres-a)))
            sections.append(rayons[i]*u + rayons[i+1]*t)
        appuis.append(b)
        sections.append(rayons[i+1])
    fibre(m, appuis, sections, ton, n, germe, .057, bool(attaches), attaches=attaches)


def sorbier(detail, mat):
    """Sur la ligne de crête. Coupe du sujet en mètres, X dans le vent."""
    m = Lot(f"Modele_{SORBIER.nom}_{detail}", groupe=detail)
    pres = detail == PRES
    tronc = [V(p)/RAYON for p in (
        (0.,-.29,0.), (0.,.017,0.), (-.014,.147,.014), (-.044,.394,.021),
        (-.079,.801,-.018), (.028,1.197,-.052), (.016,1.59,-.106), (.095,1.906,-.128),
        (.207,2.246,-.11), (.517,2.575,-.174), (.74,2.977,-.101), (1.151,3.407,-.18),
        (1.424,3.861,-.143), (1.895,4.105,-.088))]
    profil = (1.56, 1.451, 1.207, 1.107, 1., .945, .803, .759, .699, .625, .485, .321, .217, .051)
    attaches = ()
    if detail != LOIN:
        attaches = souche(m, SORBIER, lambda h: V((-.103*h, h, .05*h)), pres)
    fibre_sorbier(m, tronc, [SORBIER.tronc*r for r in profil], SORBIER.ecorce,
                  20 if pres else 9 if detail == SECOND else 4, SORBIER.graine, detail, attaches)

    # Rejet de souche, fourches basses puis trois étages de branches de plus
    # en plus rabattues. La face exposée garde un petit rameau qui se redresse.
    # Nœud du tronc, rayon au départ, étendue des pousses, coudes et pointe.
    branches = (
        (1, .044, .318, (-.38,.26,.23), (-.39,.67,.41), (-.17,1.04,.5), (.11,1.17,.77)),
        (5, .067, .459, (.247,1.41,.293), (.524,1.575,.493), (.887,1.574,.675), (1.239,1.717,.738)),
        (6, .069, .478, (.242,1.842,-.249), (.568,2.04,-.317), (1.066,2.052,-.53), (1.453,2.014,-.897)),
        (7, .086, .472, (-.295,2.228,.015), (-.472,2.37,.352), (-.498,2.61,.524), (-.239,2.809,.817)),
        (8, .093, .582, (.545,2.49,.20), (.938,2.595,.567), (1.399,2.685,.841), (1.926,2.529,1.07)),
        (8, .071, .526, (-.03,2.469,-.506), (-.113,2.765,-.709), (.097,3.001,-.909), (.65,3.178,-1.187)),
        (9, .083, .546, (1.07,2.786,-.223), (1.595,2.955,-.413), (2.134,3.021,-.408), (2.781,3.222,-.547)),
        (10, .061, .546, (1.048,3.203,-.034), (1.467,3.32,.339), (1.854,3.435,.664), (2.28,3.528,.809)),
        (10, .056, .502, (.557,3.228,.038), (.492,3.48,.212), (.561,3.712,.399), (.763,3.931,.547)),
        (11, .049, .492, (1.318,3.71,-.563), (1.633,3.83,-.845), (1.991,3.954,-.873), (2.345,3.912,-.945)),
        (12, .031, .515, (1.526,4.021,.096), (1.758,4.103,.229), (2.177,4.12,.28), (2.398,4.202,.356)),
    )
    for i, (depart, r, e, *noeuds) in enumerate(branches):
        ligne = [tronc[depart]]+[V(p)/RAYON for p in noeuds]
        germe = SORBIER.graine+i*19
        fibre_sorbier(m, ligne, [r*t/RAYON for t in (1.08, .807, .657, .461, .117)],
                      SORBIER.ecorce, 8 if pres else 5 if detail == SECOND else 3, germe, detail)
        axe = (ligne[-1]-ligne[-2]).normalized()
        rameau_sorbier(m, ligne[-1], axe, e, germe, i>0, detail)
        # Bifurcations latérales, les premières portent les fruits les plus bas.
        for j in range(2 if i in (1, 3, 4, 5, 6, 8) else 1):
            s = (1. if i%2 else -1.)*(1.-2.*j)
            v = (axe.cross(Y)*s + Y*(.55-.42*j) + X*.358).normalized()
            o = ligne[2+j]
            a = o + (.284*v+.143*Y)*e/RAYON
            b = a + (.462*v+.292*axe+.123*X)*e/RAYON
            fibre_sorbier(m, [o, a, b], [r*t/RAYON for t in (.439, .274, .062)],
                          "886847", 6 if pres else 3, germe+j+.36, detail)
            rameau_sorbier(m, b, v, e*(.825+.125*j), germe+3+j, i in (1, 2, 4, 5, 7), detail)
    rameau_sorbier(m, tronc[-1], X, .568, 21343, True, detail)
    return m.finir(mat)


def arbre(s, detail, mat):
    m = Lot(f"Modele_{s.nom}_{detail}", groupe=detail)
    rng = random.Random(s.graine)
    couverture = s.envergure
    fleche = s.port == "fleche"
    court = s.port in ("etale", "fruit", "cepee")
    tordu = s.port in ("tordu", "vieux", "cepee")
    courbe = rng.uniform(-2.51, 2.55)
    u, _, v = rotation(courbe)

    def pied(h):
        t = max(0., h / s.hauteur)
        sinueux = (.127 if tordu else .056) * min(1., t * 3.)
        x = s.courbure * t * t + sinueux * sin(7.622 * t + courbe)
        z = s.courbure * sin(t * 4.76) * t * .697 + sinueux * sin(12.325 * t)
        return u * x + Y * h + v * z

    fin = s.hauteur * (.972 if fleche else .86)
    if detail != LOIN:
        proche = detail == PRES
        attaches = souche(m, s, pied, proche)
        bas = [(-.137, 1.689), (.012, 1.449), (.061, 1.211), (.133, 1.067),
               (.267, .987), (.341, .932), (.46, .944)]
        if not proche:
            bas = [bas[i] for i in (0, 1, 3, 4, 6)]
        n = 16 if proche else 8
        sections = bas + [(.46 + (fin - .46) * i / n, .97 - .91 * (i / n) ** 1.155)
                          for i in range(1, n + 1)]
        fibre(m, [pied(h) for h, _ in sections], [s.tronc * r for _, r in sections],
              s.ecorce, 24 if proche else 9, s.graine, .056, True, attaches=attaches)
        if s.port in ("vieux", "tordu") or s.nom in ("Chene", "Orme"):
            gourmand(m, s, pied, u, v, proche)
    else:
        m.fut(-Y * .13, pied(.264), 1.793 * s.tronc, .994 * s.tronc, s.ecorce, TRONC, 4, cap=False)
        m.fut(pied(.264), pied(fin * .55), s.tronc, .621 * s.tronc, s.ecorce, TRONC, 4, cap=False)
        m.fut(pied(fin * .55), pied(fin), .628 * s.tronc, .022, s.ecorce, TRONC, 4, cap=False)

    # La forme générale est tirée dans sa propre séquence. Changer les feuilles ou
    # les racines ne déplace ni le tronc, ni sa silhouette de loin.
    n = 19 if fleche else 12 if s.port == "rideau" else 11
    for j in range(n):
        t = j / (n - 1)
        a, _, b = rotation(j * 2.39996 + s.graine * .024 + rng.uniform(-.314, .39))
        base = s.hauteur * (s.etage + (.793 - s.etage) * t)
        origine = pied(base)
        longueur = couverture * rng.uniform(.547, .834)
        if fleche:
            longueur *= 1.12 - .87 * t
        elif s.port == "fuseau":
            longueur *= .656 - .27 * t
        elif s.port == "rideau":
            longueur *= 1.12 - .33 * t**2
        else:
            longueur *= (1.09 if court else .884) * (1. - .473 * t**3)
        port = (.018 + .093 * t if fleche else .023 if s.port == "plateaux" else
                .062 + .24 * (1. - t) if court else .225 - .148 * t)
        haut = min(.91 * s.hauteur, base + s.hauteur * port + rng.uniform(-.116, .117))
        bout = origine + a * longueur + b * rng.uniform(-.131, .134)
        bout.y = haut
        joint = origine.lerp(bout, .268) + b * rng.uniform(-.079, .091)
        coude = origine.lerp(bout, .58) + b * rng.uniform(-.09, .11)
        coude.y -= rng.uniform(.021, .127)
        if fleche:
            # Sur les aiguilles basses, ployer la branche tout entière.
            # Un seul coude brusque découpait une pointe dans la silhouette.
            joint = joint.lerp(origine.lerp(bout, .29), .47) - Y * (.041 * (1. - t))
            coude = coude.lerp(origine.lerp(bout, .657), .483) - Y * (.024 * (1. - t))
        if s.port == "rideau":
            coude.y += .334
        r = (1. - .541 * t) * s.tronc * (.429 if fleche else .612)
        # La ramification latérale est attachée au même nœud aux deux distances.
        # La naissance s'élargit dans le fût avant de s'amincir en montant.
        if detail == PRES:
            genou = origine.lerp(joint, .572) + Y * min(.032, r * .337)
            entre = joint.lerp(coude, .557) + .061 * (joint + coude - origine - bout)
            approche = coude.lerp(bout, .484) + .071 * (coude * 2. - joint - bout)
            fibre(m, [origine, genou, joint, entre, coude, approche, bout],
                  [r * 1.12, r * .879, r * .713, r * .533, r * .421, r * .24, .005],
                  s.ecorce, 8 if not fleche else 5, j + s.graine)
        elif detail == SECOND:
            fibre(m, [origine, joint, coude, bout], [r * 1.12, r * .73, r * .432, .005],
                  s.ecorce, 4, j + s.graine)
        elif j % 2 == 0:
            m.fut(origine, bout, r, .008, s.ecorce, TRONC, n=3, cap=False)
        if fleche and j < 11 and detail != LOIN:
            signe = 1 if j % 2 else -1
            avance = (.167 * a + .143 * signe * b - Y * .073) * (1. - .438 * t)
            m.fut(joint, joint + avance, r * .232, .0031, s.ecorce, TRONC, n=3, cap=False)
            couleur = melange(s.fronde, .873 + .227 * t)
            if detail == PRES:
                for k in range(5):
                    attache = joint + avance * (.24 + k * .187)
                    axe = (.062 * a + b * (.079 if k % 2 else -.082) - Y * (.069 if k % 3 else .018))
                    aiguilles(m, attache, axe * (1. - .428 * t), .075, couleur)
            else:
                chaton(m, joint, b * .23, avance * 1.325, Y, couleur, FEUILLE, .021, -.041)
        grosseur = (.328 + .047 * sin(j * .533)) * (1. - .269 * t)
        if fleche:
            grosseur *= (1. - .293 * t) * .76
        ton = teinter(s.fronde, s.revers, t**2 * .781 + .076)
        for k in range(3 if fleche else 4):
            q = [bout, coude, coude, joint][k]
            signe = 1 if k % 2 else -1
            d = (a * (.875 if not k else .383) + b * signe * rng.uniform(.391, .734)).normalized()
            fin_brin = q + d * rng.uniform(.096, .227) + Y * rng.uniform(.056, .219)
            if fleche:
                fin_brin = q + d * longueur * .236 - Y * (.105 * (1. - t))
            elif s.port == "rideau":
                fin_brin.y -= rng.uniform(.073, .493) * (1. - t)
            if detail == PRES:
                fibre(m, [q, q.lerp(fin_brin, .463) + Y * .019, fin_brin], [r * .33, .009, .0041],
                      s.ecorce, 5, j + .17 * k)
            elif detail == SECOND:
                m.fut(q, fin_brin, r * .311, .004, s.ecorce, TRONC, n=3, cap=False)
            if detail != LOIN or k in (0, 1, 3):
                bouquet(m, s, fin_brin, d, grosseur * (1. if detail != LOIN else 1.287),
                        ton, s.graine * 106 + j * 7 + k, detail)
    bouquet(m, s, pied(fin), u, .246 if fleche else .376, s.revers, s.graine * 17, detail)
    return m.finir(mat)


def massif(mat, pin):
    """Deux silhouettes économiques. Plusieurs plans obliques, aucun face-caméra."""
    m = Lot("Modele_" + ("Epicea" if pin else "Bocage") + "_Cime", groupe="Cime")
    m.fut(-Y * .13, Y * 1.862, .098, .031, "89765e", TRONC, n=4, cap=False)
    for k in range(7):
        u, _, v = rotation(2.4 * k + .37)
        q = k / 6
        largeur = 1.618 - .38 * q
        if pin:
            hauteur = .937 + 1.44 * q
            largeur *= 1.143 - .89 * q
            rayon = .364 - q * .286
        else:
            hauteur = 1.531 + .838 * q
            rayon = .587 - .456 * q * q
        p = u * rayon + Y * hauteur
        m.panneau(p, v * largeur, (Y - .341 * u) * largeur * .79, "689440", FEUILLE, .014)
        m.panneau(p + Y * .123, u * largeur * .954, (v + .279 * Y) * largeur * .837, "719e47", FEUILLE, .018)
    return m.finir(mat)


def horizon(mat, pin):
    """À plusieurs kilomètres, deux arêtes du tronc et quatre bouquets inclinés."""
    m = Lot("Modele_" + ("Epicea" if pin else "Bocage") + "_Horizon", groupe="Horizon")
    for a in (X, Z):
        m.face([-a * .167 - Y * .124, a * .167 - Y * .124, Y * 1.916], "89765e", TRONC)
    for k in range(3):
        u, _, v = rotation(tau * k / 3 + .37)
        if pin:
            p = u * (.176 - .055 * k) + Y * (.921 + .657 * k)
            large = 2.227 - .553 * k
            h = 1.342
        else:
            p = u * .307 + Y * (1.486 + .229 * k)
            large = 2.526 - .121 * k
            h = 1.853
        m.panneau(p, v * large, (Y - .483 * u) * h, "689440", FEUILLE)
    large = 1.991 if pin else 2.582
    m.panneau(Y * (1.203 if pin else 1.967), X * large, (Z + .171 * Y) * large, "719e47", FEUILLE)
    return m.finir(mat)

def fleur(m, p, axe, rayon, teinte, petales, ample=True):
    u = axe.cross(X if abs(axe.x) < .82 else Z).normalized()
    v = axe.cross(u)
    for k in range(petales):
        t = k * tau / petales
        h = u * cos(t) + v * sin(t)
        d = (h + axe * (.316 + .143 * sin(k * 3.841))) * rayon
        hauteur = (h * .58 + axe).normalized()
        largeur = rayon * (3.044 / petales)
        if ample:
            limbe(m, p, d, hauteur, largeur, teinte, "petale", 1, .251, -.109, .215, PETALE)
        else:
            pousse(m, p, d, hauteur, largeur, teinte, PETALE)
    m.boule(p + axe * (.226 * rayon), (.327 * rayon,) * 3, "ffd94e", FRUIT, 7 if ample else 5, 3)


def roche(m, i, detail):
    """Plans de clivage et arêtes ébréchées. Les lèvres sortent du sol."""
    h = HAUTEURS[i]
    rng = random.Random(8673 + i)
    n = 15 if i==0 else 11 if detail == PRES else 8
    a = rng.uniform(-.255, .18)
    b = rng.uniform(-.21, .22)
    teinte = ("768699", "b6a997", "777c71", "97918e")[i]
    angles = [k * tau / n + .145 * sin(1.63 * k + i) for k in range(n)]
    base = []
    for t in angles:
        # Deux flancs plus plats, avec des cassures obliques continues.
        def signe(v):
            return v / (.01 + abs(v))**(.18 if i == 2 else .443)
        r = 1. - .113 * cos(4 * t + i) + .158 * sin(2 * t + i * .24)
        base.append(X * (signe(cos(t)) * r) + Z * (signe(sin(t)) * r * (.691 + .056 * i)))
    passes = [(-.388, .603), (.047, .943), (.358, 1.), (.691, .872), (.86, .786), (1., .577)]
    if i == 0:
        # Le schiste s'ouvre en feuillets. Les deux lèvres rapprochées
        # gardent leur découpe en vue rasante comme en vue de dessus.
        passes = [(-.566,.758), (.042,.92), (.289,1.), (.347,.903), (.382,.981),
                  (.689,.851), (.746,.742), (.797,.828), (.938,.751), (1.019,.611)]
        a, b = -.238, .118
    faces = []
    for j, (y, r) in enumerate(passes):
        if detail == SECOND and j in (() if i == 0 else (1, 4)):
            continue
        ligne = []
        for k, u in enumerate(base):
            rayon = r
            if i==0 and j in (3,6):
                # La fissure s'efface au raccord des pans, elle ne ceinture
                # pas chaque pierre comme deux rubans réguliers.
                arrondi = .5+.5*cos(.7*j+1.52*k)
                rayon += (.081 if j==3 else .069)*arrondi
            bord = u * rayon + X * (.14 * y) + Z * (.04 * y)
            if i == 2 and y > .5:
                bord *= 1. - .49 * (y - .5)
            t = y + u.x * a + u.z * b
            if i==0:
                # La même cassure traverse toute la strate.
                t += .051*sin(k*2.381+y*.915) + .038*cos(k*1.751+4.*y)
                bord.z += .112*y
            else:
                t += sin(j * .761 + k * 5.471) * (.04 if j in (0, 5) else .079)
            ligne.append(bord + Y * (h * t))
        if faces:
            for k, q in enumerate(ligne):
                voisin = (k + 1) % n
                roue = [faces[k], q, ligne[voisin], faces[voisin]]
                p = (roue[1] - roue[0]).cross(roue[2] - roue[0]).normalized()
                ton = melange(teinte, 1. - .23 * cos(y * pi) + .148 * p.y + .056 * sin(k * 14. + 2. * i))
                if i==0 and j in (3, 4, 6, 7):
                    nuance = .5+.5*cos(1.233*j-.938*k)
                    ton = teinter("879299", "aaa9a1" if j in (3, 6) else "667583", nuance)
                m.face(roue, ton, ROC)
        else:
            m.face(ligne, melange(teinte, .63), ROC)
        faces = ligne
    m.face(faces[::-1], melange(teinte, 1.19), ROC)
    if i == 3 and detail == PRES:
        # Les lichens suivent une seule face du rocher, comme une trace d'humidité.
        for j in range(7):
            p = rng.choice(faces)
            q = p * (.73 + .096 * cos(j)) + Y * (.25 * h)
            m.boule(q, (.113, .056, .098), "78844a", MOUSSE, 7, 3)


def penne(m, rng, detail):
    for k in range(8 if detail == PRES else 6):
        u, _, v = rotation(k * 2.399 + rng.uniform(-.35, .35))
        r = .55 + .17 * sin(2.5 * k)
        pente = .357 + .208 * cos(k * 2.13)
        def axe(t):
            return u * r * t + Y * (1.33 * t * (1.-.7*t) * r + pente * t - .047)
        p = axe(0)
        n = 13 if detail == PRES else 6
        for j in range(1, n + 1):
            t = j / n
            q = axe(t)
            m.fut(p, q, .006 * (1.03 - .72 * t), .005 * (1.03 - .7 * t), "6a9427", n=4 if detail == PRES else 3, cap=False)
            if t > .19:
                for s in (-1, 1):
                    taille = r * (.092 + .262 * sin(t**.778 * pi))
                    d = (u * (.517 + .29 * t) + v * s * .77 - Y * (.21 + .063 * sin(j))) * taille
                    n0 = (Y + s * v * .34).normalized()
                    ton = teinter("396634", "97c440", t)
                    pousse(m, q, d, n0, taille * (.137 if detail == PRES else .278), ton, long=True)
            p = q


def massette(m, p, d, j, pres):
    """Une seule peau du rhizome à la pointe. L'épi prolonge sa tige au vent."""
    # Conserver l'enveloppe de la touffe de départ, jusqu'au point le plus
    # enterré du pied incliné à cinq pans et aux 6 cm de pointe d'origine.
    _, u, v = axial(d)
    racine = p + Y * min(.011 * (u * cos(tau * i / 5) + v * sin(tau * i / 5)).y for i in range(5))
    attache = p + d + Y * .472
    pointe = attache + Y * .224 + Y * .06
    # La flexion de flore_vent atteint sa limite à 1,30 fois l'échelle.
    # Y placer le collet le plus bas reporte le coude sur la tige souple.
    collet = attache.copy()
    collet.y = max(1.309, collet.y)
    h, r, velours, fauve = (
        (.229, .0233, "72422d", "9c6035"),
        (.164, .0189, "63372f", "87553c"),
        (.216, .0245, "80502e", "a36941"),
    )[j]
    profil = [
        (p + Y * .003, .0105, "50683c"),
        (p + d * .464, .0093, "6c873e"),
        (p + d, .008, "7f954d"),
        (collet - Y * .201, .007, "93a04c"),
        (collet - Y * .005, .0057, "9e833b"),
        (collet + Y * .003, .60 * r, "5c3522"),
        (collet + Y * .010, .84 * r, "603a25"),
        (collet + Y * .020, .97 * r, velours),
        (collet + Y * .037, 1.01 * r, teinter(velours, fauve, .24)),
        (collet + Y * (h * .54), .968 * r, teinter(velours, fauve, .22)),
        (collet + Y * (h - .029), .94 * r, fauve),
        (collet + Y * (h - .018), .88 * r, fauve),
        (collet + Y * (h - .009), .72 * r, "a86e49"),
        (collet + Y * (h - .003), .51 * r, "98633d"),
        (collet + Y * h, .249 * r, "744429"),
        (collet + Y * (h + .004), .004, "a37741"),
        (pointe - Y * .020, .0035, "b79457"),
        (pointe - Y * .005, .0021, "b9965b"),
        (pointe - Y * .001, .0012, "c9ad68"),
    ]
    # Mêmes cotes aux deux distances. Les brins les plus fins disparaissent
    # avec la distance, le grand arrondi des deux épaules reste lisible.
    rangs = range(len(profil)) if pres else (0, 2, 4, 6, 9, 10, 12, 14, 17)
    n = 10 if pres else 5
    anneaux, couleurs, normales = [], [], []
    sens = (Z, X, -X)[j]
    inflexion = (.0041, .0033, .0057)[j]
    for k in rangs:
        centre, rayon, ton = profil[k]
        # La pointe sèche fléchit légèrement au-dessus de l'épi, dans le
        # prolongement de son axe. Aucun déplacement de la souche.
        t = (centre.y - collet.y - h) / (pointe.y - collet.y - h)
        if t > 0.:
            centre += sens * (inflexion * t * t)
        points, tons = [], []
        for i in range(n):
            a = tau * i / n + j * 2.399
            # Grain du velours et cannelures. Le tirage des feuilles est indépendant.
            grain = sin(9.68 * k + 136.19 * i + 7.13 * j) if 5 <= k < 14 else 0.
            rayon_local = rayon * (1. + .017 * grain)
            points.append(centre + (X * cos(a) + Z * sin(a)) * rayon_local)
            tons.append(melange(ton, 1. + .078 * cos(3 * a + .13 * k) + .152 * grain))
        anneaux.append(points)
        couleurs.append(tons)
    pointe += sens * inflexion
    for k, couronne in enumerate(anneaux):
        lisse = []
        for i, q in enumerate(couronne):
            avant = anneaux[k - 1][i] if k else racine
            apres = anneaux[k + 1][i] if k + 1 < len(anneaux) else pointe
            du = couronne[(i + 1) % n] - couronne[i - 1]
            dv = (q - avant).normalized() + (apres - q).normalized()
            lisse.append(dv.cross(du).normalized())
        normales.append(lisse)
    for i in range(n):
        b = (i + 1) % n
        m.face([racine, anneaux[0][i], anneaux[0][b]], profil[0][2], normales=[-Y] * 3)
        for k in range(len(rangs) - 1):
            coins = ((k, i), (k + 1, i), (k + 1, b), (k, b))
            m.face([anneaux[t][a] for t, a in coins], mat=FRUIT if 4 <= rangs[k] < 14 else PLEIN,
                   uv=[((i + (a == b)) / n, profil[rangs[t]][0].y) for t, a in coins],
                   tons=[couleurs[t][a] for t, a in coins], normales=[normales[t][a] for t, a in coins])
        m.face([anneaux[-1][i], pointe, anneaux[-1][b]], profil[-1][2],
               normales=[normales[-1][i], Y, normales[-1][b]])


def hampe(m, p, d, e, ton, n=5):
    q = p + d
    m.fut(p, q, e, e * .689, ton, n=n, cap=False)
    return q


def panicule(m, nom, detail):
    """Quatre ports de prairie. Chaque épi part d'un nœud de tige."""
    pres = detail == PRES
    rang = SOL.index(nom)
    brut = random.Random(9571 + rang)
    avoine = nom == "Avoine"
    plume = nom == "Linaigrette"
    etoile = nom == "Achillee"
    tiges = 9 if avoine else 7 if plume else 4 if etoile else 3
    vert = "8f9c4f" if avoine else "5c886b" if plume else "629554"
    for j in range(tiges if pres else (tiges+1)//2):
        a = 2.4*j + .528
        u, _, v = rotation(a)
        r = brut.uniform(.042, .181)
        t = 1. if j == 0 else brut.uniform(.611, .927)
        hauteur = (1.312 if avoine else .847 if plume else .946 if etoile else 1.49)*t
        e = (.008 if avoine or plume else .011) * (.96 if pres else 1.39)
        deroute = brut.uniform(.064, .333)
        p = u*r - .058*Y
        # La tige traverse les nœuds de ses feuilles. L'amplitude du vent varie
        # avec la hauteur et n'est donc pas linéaire entre le pied et la tête.
        for k in range(3 if pres else 2):
            f = (k+1)/(3 if pres else 2)
            longueur = .78 if avoine else .91 if plume else .874 if etoile else .648
            q = u*(r + deroute*f*f) + Y*(hauteur * longueur * f)
            m.fut(p, q, e, e*.879, vert, n=5 if pres else 3, cap=False)
            w, _, _ = rotation(a + 2.973*k)
            if k > 0 or pres:
                d = (Y*.232 + w*(.151 if avoine else .199))*t
                pousse(m, p, d, w, (.019 if avoine or plume else .041)*t, vert, long=True)
            p = q
        if etoile:
            for k in range(6 if pres else 3):
                w, _, _ = rotation(a + 2.4*k)
                d = (Y*(.089+.027*cos(k*2.7)) + w*(.058+(.071 if k%2 else 0.)))*t
                q = hampe(m, p, d, e*.511, "adbd66", 4)
                if pres:
                    fleur(m, q, (Y + .632*w).normalized(), .058*t, "fff6da", 5, False)
                else:
                    m.boule(q, (.078*t, .032*t, .063*t), "fff9dd", PETALE, 5, 2)
        elif plume:
            q = hampe(m, p, (.061*Y+.024*u)*t, e, "b78c66", 4)
            m.boule(q, (.037*t, .058*t, .032*t), "fffdf7", PETALE, 7 if pres else 5, 4 if pres else 3)
            if pres:
                for k in range(6):
                    w, _, _ = rotation(a + 2.4*k)
                    pousse(m, q - Y*(.016*t), (w*.049 + Y*(.062+.022*cos(k*2.71)))*t,
                           w, .018*t, "f3f5ff" if k%2 else "fff7da", PETALE)
        elif avoine:
            # Panicule en éventail, deux rangs de grains étroits et recourbés.
            for k in range(5 if pres else 3):
                f = k/(5 if pres else 3)
                w, _, _ = rotation(a + 2.399*k)
                d = (Y*(.061-.031*f) + u*(.023+.055*f))*t*(1. if pres else 1.59)
                q = hampe(m, p, d, .006, "d7c275", 3)
                for sens in (1, -1) if pres else (1,):
                    bout = (w*sens*(.054-.032*f) + u*.038 + Y*(.064+.019*f))*t
                    or0 = ("f5d378", "f9ebb1", "efc78a")[(k+j)%3]
                    pousse(m, p, bout, v, (.017 if pres else .034)*t, or0, PETALE, True)
                p = q
            pousse(m, p, (.072*u+.041*Y)*t, v, .016*t, "faebac", PETALE)
        else:
            # Fleurs ouvertes en bas, boutons serrés au bout de la grappe.
            for k in range(8 if pres else 5):
                f = k/(8 if pres else 5)
                w, _, _ = rotation(a + k*2.4)
                q = hampe(m, p, (Y*.062 + u*(.027*f))*t*(1. if pres else 1.54), e*.81, "97564a", 4)
                d = (w*(.097-.07*f) + Y*.031)*t
                base = hampe(m, p, d, e*.48, "a5614e", 4)
                if f < .71:
                    teinte = ("e94460", "f57578", "ff9478", "d43765")[(j+k)%4]
                    fleur(m, base, (w+Y*.406).normalized(), (.089-.05*f)*t, teinte, 4, False)
                else:
                    m.boule(base, (.024*t,.041*t,.024*t), "e35b76", PETALE, 5, 3)
                p = q
            m.boule(p, (.021*t,.04*t,.023*t), "e78b79", PETALE, 5, 3)
    if pres or plume or avoine:
        for i in range(16 if pres else 5):
            u, _, v = rotation(2.4*i-.309)
            pousse(m, u*(.014*i) - Y*.044, u*.168 + Y*(.341+.132*cos(i*.83)), v,
                   .019 if avoine or plume else .032, vert, long=True)


def treille(m, detail):
    """Rameau horizontal greffé sur le fruitier de rue, pivot à son pied."""
    pres = detail == PRES
    brun = "a57955"
    taille = 9 if pres else 5
    rameaux = []
    # L'échelle longitudinale de la greffe varie avec la largeur du boulevard.
    # L'axe X va du tronc vers le milieu de la voie.
    noeuds = [V(p) for p in ((0., 2.38, .0), (1.14, 3.18, -.08), (2.31, 3.49, .218),
                            (3.66, 4.1, .092), (4.829, 4.183, -.37), (5.953, 4.628, -.11),
                            (7.128, 4.943, .276), (8.248, 5.103, .319), (9.513, 5.334, -.023),
                            (10.771, 5.32, .201))]
    for j, (a, b) in enumerate(zip(noeuds, noeuds[1:])):
        r = .229-.0214*j
        m.fut(a, b, r, r-.0213, brun, TRONC, taille, cap=False)
        if j>0:
            m.boule(a, (r,)*3, brun, TRONC, taille, 3)
        if j<2:
            continue
        sens = 1 if j%2 else -1
        for k in range(2):
            d = (sens if k==0 else -sens)*(.791 if k==1 else 1.)
            u = (X*(.72+.362*cos(j*.97)) + Z*d*1.192 + Y*(.277+.251*k))
            p = b + u*.51
            q = b + u + Y*(.17*sin(j*1.633))
            s = q + X*(.34+.515*sin(j*5.31)) + Z*(.886*d) + Y*(.417*cos(j*1.77))
            m.fut(b, p, r*.588, r*.313, brun, TRONC, taille, cap=False)
            m.fut(p, q, r*.345, r*.249, brun, TRONC, taille, cap=False)
            m.fut(q, s, r*.251, .018, brun, TRONC, taille, cap=False)
            rameaux.extend((p, q, s))
        rameaux.append(b)
    rng = random.Random(18898)
    for j, p in enumerate(rameaux):
        h = rng.uniform(.589,.917)
        ton = ("a94836","be4334","db6838","d0863e","bd6336","a38b35","b8372c")[j%7]
        # Le même bourgeon porte un éventail dissymétrique de pousses.
        # Les feuilles rouges prennent la forme des limbes du mirabellier.
        for k in range(5):
            u, _, v = rotation(2.4*k+1.141*j)
            cote = rng.uniform(-.172,.623)
            fin = p + (u * rng.uniform(.844,1.26) + Y*cote)*h
            m.fut(p, fin, .017, .007, "765636", n=4 if pres else 3, cap=False)
            nuance = melange(ton, rng.uniform(.693,1.189))
            if pres:
                tirage = random.Random(j*341 + k*113)
                for g in range(7):
                    f = (g+.191)/7
                    base = p.lerp(fin, f)
                    direction = (u*.854 + v*(1 if g%2 else -1.)*(1.15-.613*f) +
                                 Y*tirage.uniform(-.576,.362)).normalized()
                    pli = (Y+u*tirage.uniform(-1.28,.884)).normalized()
                    e = (.389-.091*f)*tirage.uniform(.752,1.27)
                    limbe_courbe(m, base, direction*e, pli, e*.309, nuance)
            else:
                pousse(m, p, (fin-p)*1.292, (Y+u*.536).normalized(), .34*h, nuance)
                pousse(m, p.lerp(fin,.36), (u*.59+v*.439-Y*.274)*h, Y, .219*h, nuance)
        if rng.random()<.297:
            continue
        for k in range(1+int(j%7==3)):
            u, _, _ = rotation(j*1.837 + 2.419*k)
            q = p+u*(.149+.074*k)-Y*(.171+.122*k+.257*rng.random())
            m.fut(p, q, .012, .008, "69532f", n=4, cap=False)
            rayon = rng.uniform(.053,.081)*(1. if pres else 1.18)
            fruit = q-Y*(rayon*.746)
            m.boule(fruit, (rayon,1.137*rayon,rayon), rng.choice(("ffc744","f7dc3c","ffe55b","ecad23")),
                    FRUIT, 11 if pres else 7, 7 if pres else 4)
            if pres:
                limbe_courbe(m, q+Y*.05, u*.171-Y*.063, Y, .056, "ac7846")


def bouquet_sol(m, nom, detail):
    """Touffes différenciées à hauteur d'œil. Toutes les corolles sont en volume."""
    rng = random.Random(SOL.index(nom) * 873 + 56)
    pres = detail == PRES
    if nom in ("Achillee", "Avoine", "Linaigrette", "Epilobe"):
        panicule(m, nom, detail)
        return
    if nom == "Treille":
        treille(m, detail)
        return
    if nom == "Ilot":
        # Deux demi-pelouses de la fontaine, franchissables de tous les côtés.
        # La pièce de 10 m de large accepte la variation des lits à la pose.
        def contour(retrait, y):
            a, b = 5. - retrait, 7.98 - retrait
            c = .765 - .4*retrait
            return [V((x, y, z)) for x, z in
                    [(-a+c,-b),(-a,-b+c),(-a,b-c),(-a+c,b),
                     (a-c,b),(a,b-c),(a,-b+c),(a-c,-b)]]

        sections = [contour(r, y) for r, y in ((0., -.08), (0., .051), (.024, .077),
                                             (.171, .077), (.202, .059))]
        for k, (bord, interieur) in enumerate(zip(sections, sections[1:])):
            for i in range(8):
                j=(i+1)%8
                n=max(1, round((bord[j]-bord[i]).length / (1.43 if pres else 4.)))
                for t in range(n):
                    f, g = (t + .002) / n, (t + .998) / n
                    ton = melange("cfb798", (.84 + .136*rng.random()) * (1. if k else .85))
                    m.face((bord[i].lerp(bord[j], f), bord[i].lerp(bord[j], g),
                            interieur[i].lerp(interieur[j], g), interieur[i].lerp(interieur[j], f)), ton)
        m.face(sections[-1], "80bd57")
        return
    if nom == "PlateBande":
        # Un arc court. Les pierres biseautées alternent avec des joints
        # sombres, sur une assise basse qui se franchit à pied.
        n = 6 if pres else 3
        for i in range(n):
            a = (.35 / 16) * (i / n - .5)
            b = (.35 / 16) * ((i + 1) / n - .5)
            def point(r, h, angle):
                return V((r * cos(angle) - 141., h, r * sin(angle)))
            for r0, r1, niveau, teinte in ((134.44, 134.88, .082, "d3c4a8"),
                                             (134.86, 147.14, .061, "657736"),
                                             (147.12, 147.56, .082, "ceba92")):
                vert = niveau < .08
                jour = .0 if vert else .000029
                sections = [(r0, -.14), (r0, niveau - .018), (r0 + .03, niveau),
                            (r1 - .03, niveau), (r1, niveau - .018), (r1, -.14)]
                f = [point(r, h, a + jour) for r, h in sections]
                g = [point(r, h, b - jour) for r, h in sections]
                m.face(f[::-1], teinte)
                m.face(g, teinte)
                for j in range(len(f) - 1):
                    m.face((f[j], g[j], g[j + 1], f[j + 1]), melange(teinte, 1. + .068 * sin(i * 42)))
        return
    if nom == "Fougere":
        penne(m, rng, detail)
        return
    if nom == "Tronc":
        q = V((1.315, .11, -.077))
        bois = "795439"
        fibre(m, [V((-1.221, .079, .127)), -X * .559 + Y * .113, X * .617 + Y * .137, q],
              [.19, .203, .156, .127], bois, 11 if pres else 6, 6, .134, racine=True)
        for k in range(3):
            u, _, v = rotation(k * 2.39)
            a = V((k * .572 - .667, .177, 0.))
            b = a + u * .31 + Y * .148
            m.fut(a, b, .077, .035, bois, TRONC, n=6)
        for k in range(5 if pres else 2):
            a = V((k * .271 - .473, .308, -.032))
            m.boule(a, (.237, .069, .124), "9b9c36", MOUSSE, 8, 4)
        return
    if nom == "Ronce":
        for i in range(4 if pres else 2):
            u, _, v = rotation(i * 2.4)
            p = -Y * .041
            for j in range(1, 10):
                t = j / 9
                q = u * (.68 * t) + Y * (.55 * sin(t * pi) + .076 * t) + v * (.108 * cos(t * 3.73))
                m.fut(p, q, .009, .008, "634c38", n=5, cap=False)
                s = 1 if j % 2 else -1
                if pres:
                    m.fut(q, q - u * .022 + v * .024, .006, 0., "9e6852", n=4)
                pousse(m, q, (v * s + .32 * u + .18 * Y) * .126, (Y + .47 * u).normalized(),
                       .057, "467234" if s > 0 else "679641")
                if j % 3 == 0 and j < 8:
                    a = hampe(m, q, Y * .084 - v * s * .063, .004, "799241")
                    fleur(m, a, (Y - v * .59 * s).normalized(), .042, "ffd6ce", 5, pres)
                p = q
        return
    if nom in ("Massettes", "Iris"):
        for j in range(18 if pres else 9):
            u, _, v = rotation(j * 2.399)
            p = u * rng.uniform(.066, .227) - Y * .061
            d = u * rng.uniform(.15, .41) + Y * rng.uniform(.423, .927)
            if nom == "Massettes":
                d *= 1.43
            pousse(m, p, d, u, .029 if pres else .049, rng.choice(("658045", "829141", "87963f")), long=True)
            if j < (3 if pres else 2):
                axe = (Y + u * .082) * rng.uniform(.768, 1.083)
                if nom == "Massettes":
                    massette(m, p, axe, j, pres)
                else:
                    q = hampe(m, p, axe, .011, "709149")
                    fleur(m, q, Y, .11, "775dc1", 3, pres)
                    for k in range(3):
                        a, _, b = rotation(tau * (k + .5) / 3)
                        pousse(m, q, .049 * a + .093 * Y, b, .039, "a77cbf", PETALE)
        return
    if nom in ("Fragon", "Bruyere", "Genet"):
        for k in range(8 if pres else 5):
            u, _, v = rotation(k * 2.399 + .15)
            p = u * .11 - Y * .018
            h = rng.uniform(.303, .671) * (1.41 if nom == "Genet" else 1.)
            q = hampe(m, p, (u * .631 + Y) * h, .011, "86743a")
            n = 11 if pres else 5
            for j in range(n):
                t = .16 + .84 * j / n
                racine = p.lerp(q, t)
                s = 1 if j % 2 else -1
                d = (u * .26 + v * s * .718 + Y * .212) * (.204 - .107 * t)
                couleur = "497942" if nom == "Fragon" else "6f8943"
                pousse(m, racine, d, (Y + u * .4).normalized(), .039 if nom == "Fragon" else .019,
                       melange(couleur, .76 + .46 * t), long=nom != "Fragon")
                if nom == "Fragon" and j % 4 == 0:
                    m.boule(racine + d * .391 + Y * .016, (.016, .017, .016), "dc3d23", FRUIT, 7 if pres else 4, 3)
                elif nom != "Fragon" and t > .53:
                    fleur(m, racine, (Y - v * s).normalized(), .032,
                          "f6c52d" if nom == "Genet" else "e5a1c8", 4, False)
        return
    if nom == "Digitale":
        for i in range(2 if pres else 1):
            u, _, v = rotation(3.21 * i)
            p = u * .146 - Y * .026
            q = p + (Y + u * .168) * (1.11 - .34 * i)
            feuilles = [.073 * k + .054 for k in range(7 if pres else 4)]
            n = 11 if pres else 6
            fleurs = [.559 + .441 * j / n for j in range(n)]
            # Un anneau exactement à chaque insertion. Les points de la hampe
            # suivent ainsi la même courbure au vent que les pétioles.
            dernier = None
            cote = u - Y * .168
            faces = 7 if pres else 4
            for t in (0., *feuilles, *fleurs, 1.):
                centre = p.lerp(q, t)
                rayon = .012 * (1. - .41 * t)
                anneau = [centre + rayon * (cote * cos(k*tau/faces) - v * sin(k*tau/faces))
                          for k in range(faces)]
                if dernier:
                    for j in range(faces):
                        m.face([dernier[j-1], dernier[j], anneau[j], anneau[j-1]], "6d8a34")
                dernier = anneau
            m.boule(q, (.013, .018, .013), "799941", FRUIT, faces, 3)
            m.boule(q + Y*.019, (.011, .018, .011), "d484a3", FRUIT, faces, 3)
            for k, t in enumerate(feuilles):
                a, _, b = rotation(k * 2.4)
                o = p.lerp(q, t)
                pousse(m, o, (a + Y * .34) * (.27 - .019 * k), Y, .065 - .005 * k, "5b8640")
            for j, position in enumerate(fleurs):
                a, _, b = rotation(j * 2.4)
                t = j / n
                o = p.lerp(q, position)
                q0 = hampe(m, o, a * (.052-.017*t) + Y*.011, .005, "679247")
                d = (a - Y * .754).normalized()
                r = .042 - .023 * t
                m.boule(q0 + d*r*.08, (r*.39,)*3, "779143", FRUIT, 6 if pres else 4, 3)
                for k in range(5):
                    w = cos(k * tau / 5) * b + sin(k * tau / 5) * d.cross(b)
                    pousse(m, q0, (d * 2.3 + w * .783) * r, w, r * .572, "c4619c", PETALE)
        return
    couleur, rayon, n, h = {
        "Anemone": ("fffee8", .057, 6, .261), "Pavot": ("eb5440", .071, 5, .45),
        "Aster": ("8ab5eb", .055, 9, .493), "Doree": ("ffcb3c", .048, 8, .349),
        "Trefle": ("f1bfd1", .031, 6, .177),
    }[nom]
    for k in range(5 if pres else 3):
        u, _, v = rotation(k * 2.4)
        p = u * rng.uniform(.086, .291) - Y * .023
        q = hampe(m, p, (Y + u * rng.uniform(.066, .481)) * h * rng.uniform(.716, 1.23),
                  .006, "7c913a", 5 if pres else 3)
        if pres:
            for j in range(4):
                a, _, _ = rotation(2.39 * j + k)
                o = p.lerp(q, .166 + .119 * j)
                pousse(m, o, (a + Y * .33) * (.071 + h * .12), Y, .027, "639343")
        fleur(m, q, (Y + u * .737).normalized(), rayon, couleur, n if pres else max(4, n - 2), pres)


def inflorescence(m, detail):
    """Petit groupe de capitules. Les mêmes tiges et axes portent les deux définitions."""
    rng = random.Random(9386)
    for k in range(4):
        u, _, v = rotation(2.4 * k)
        p = u * (.21 + rng.uniform(-.13, .169)) - Y * .032
        h = rng.uniform(.337, .642)
        r = rng.uniform(.041, .073)
        q = p + Y * h + u * .141 + v * rng.uniform(-.13, .136)
        axe = (Y + u * (1.32 if k % 2 else .751)).normalized()
        if detail == PRES:
            genou = p.lerp(q, .661) + v * .032
            m.fut(p, genou, .0043, .0031, "7a8a32", n=4, cap=False)
            m.fut(genou, q, .0031, .0026, "839738", n=4, cap=False)
            pousse(m, p.lerp(genou, .46), (v + .761 * Y) * .119, u, .015, "779733", long=True)
            pousse(m, p.lerp(genou, .74), (u + .714 * Y) * .095, v, .016, "97b943", long=True)
            fleur(m, q, axe, r, "fff6da", 5 + k % 3, False)
        else:
            m.fut(p, q, .0057, .0041, "738a35", n=3, cap=False)
            m.fut(q - axe * .241 * r, q + axe * .194 * r, r * .24, r * 1.055,
                  "fff5dc", PETALE, n=5)
            m.fut(q + axe * .194 * r, q + axe * .514 * r, r * .423, r * .129,
                  "ffd35a", FRUIT, n=3, cap=False)


def touffe(m, detail, genre):
    """Une motte à feuilles effilées de .12 à .94 m et panicules retombantes."""
    if genre == 3:
        inflorescence(m, detail)
        return
    rng = random.Random(352 + 217 * genre)
    n = (38, 27, 21)[genre] if detail == PRES else (18, 12, 9)[genre]
    for j in range(n):
        u, _, v = rotation(j * 2.4 + rng.uniform(-.33, .372))
        p = u * (.386 * rng.random() ** .664) - Y * .018
        h = rng.uniform(.142, .354) * (1., 1.91, 2.51)[genre]
        ton = teinter(("5d8a2a", "426427", "788241")[genre],
                      ("adca46", "89af41", "b2b355")[genre], rng.random())
        d = (Y + u * rng.uniform(.078, .688) + v * rng.uniform(-.21, .182)) * h
        large = rng.uniform(.0034, .0061) * (1. + genre * .258)
        if detail == PRES:
            pousse(m, p, d, u, large, ton, long=True)
        else:
            # La pointe reste à sa place. Des faisceaux de section
            # triangulaire remplacent les nervures quand on s'éloigne.
            m.fut(p, p + d, large * 1.677, 0., ton, LIMBE, n=3)
        if j >= (2, 4, 2)[genre]:
            continue
        bout = p + Y * h * (1.47 if genre == 1 else 1.149) + u * .097
        if detail == PRES:
            milieu = p.lerp(bout, .623) - u * .053
            m.fut(p, milieu, .0027, .0021, "7f9431", n=3, cap=False)
            m.fut(milieu, bout, .0021, .0016, "adab47", n=3, cap=False)
        elif j % 2 == 0:
            m.fut(p, bout, .0044, .0031, "929c39", n=3, cap=False)
        else:
            continue
        e = .079 if genre == 0 else .142
        axe = (Y + u * (.51 + .052 * j)).normalized()
        if genre == 1 and detail == PRES:
            m.fut(bout, bout + axe * e, .0025, .0013, "d7c571", n=3, cap=False)
            for k in range(6):
                lateral = v if k % 2 else -v
                b = bout + axe * (e * .139 * k)
                fin = b + (lateral * .253 + axe * .395) * e
                m.fut(b, fin, .0037, .0029, "c4ae63", FRUIT, n=3, cap=False)
                m.fut(fin, fin + axe * .041, .0057, 0., "ffe299", FRUIT, n=3)
        else:
            m.fut(bout, bout + axe * e, .0064 if detail == PRES else .0091, 0.,
                  "deca78" if genre != 2 else "b98b51", FRUIT, n=4)


def prairie_loin(m):
    """Un bouquet à lire au-delà des touffes, volumique dans toutes les directions."""
    rng = random.Random(1353)
    for k in range(10):
        u, _, v = rotation(2.4*k)
        p = u * rng.uniform(.194, .941) - Y * .026
        h = rng.uniform(.216, .721)
        q = p + u * rng.uniform(.061, .197) + Y * h + v * rng.uniform(.018, .082)
        ton = teinter("6c932c", "aac848", rng.random())
        m.fut(p, q, rng.uniform(.014, .03), 0., ton, LIMBE, n=3)
        if k % 2:
            axe = (Y + u * 1.83).normalized()
            r = rng.uniform(.037, .081)
            m.fut(q - axe * r * .34, q + axe * r * .126, .011, r, "fff4dd", PETALE, n=4)


def sol(mat):
    for i, nom in enumerate(SOL):
        for j, detail in enumerate((PRES, SECOND)):
            m = Lot(f"Modele_{nom}_{detail}", groupe=detail)
            if i < 4:
                roche(m, i, detail)
            else:
                bouquet_sol(m, nom, detail)
            position = (32., -21. * j, 0) if nom == "Ilot" else (i % 6 * 3.5, (i // 6 * 2 + j) * -3., 0)
            if i>=20:
                position = ((i-20)*3.5, -34.-6.*j, 0)
            tasser(m.finir(mat), mat, position)
    for k, nom in enumerate(("Fetuque", "Canche", "Laiche", "Fleurette")):
        for j, detail in enumerate((PRES, SECOND)):
            m = Lot(f"Modele_{nom}_{detail}", groupe=detail)
            touffe(m, detail, k)
            tasser(m.finir(mat), mat, (3.5 * k, -18. - 2. * j, 0))
    prairie = Lot("Modele_Prairie_Loin", groupe=LOIN)
    prairie_loin(prairie)
    tasser(prairie.finir(mat), mat, (14., -20., 0))



def materiau():
    """Un matériau par prototype. UV2 décrit l'écorce, la feuille ou le pétale."""
    mat = bpy.data.materials.new(name="Patine vegetale")
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    ton = nodes.new("ShaderNodeVertexColor")
    ton.layer_name = "Patine"
    ton.location = (-312, 431)
    pbr = nodes.get("Principled BSDF")
    mat.node_tree.links.new(ton.outputs["Color"], pbr.inputs["Base Color"])
    pbr.inputs["Roughness"].default_value = .88
    # Conserver les codes et couleurs de l'atelier dans l'UV et dans Patine.
    return [mat] * 48


def tasser(objet, mat, pos):
    obj = objet.data
    obj.materials.clear()
    obj.materials.append(mat[0])
    objet.location = pos
    obj.update()
    return objet


def fabriquer(nom, dossier, reprendre=False):
    """Séparer la planche de travail Blender et l'origine à zéro des prototypes."""
    bpy.context.preferences.filepaths.save_version = 0
    source = dossier / "sources" / "plateau" / f"Flore_{nom}.blend"
    export = dossier / "jeu" / "art" / f"flore_{nom}.glb"
    if reprendre:
        bpy.ops.wm.open_mainfile(filepath=str(source))
    else:
        source.parent.mkdir(parents=True, exist_ok=True)
        bpy.ops.wm.read_factory_settings(use_empty=True)
        mat = materiau()
        for i, index in enumerate(FAMILLES[nom]):
            espece = ARBRES[index]
            for j, niveau in enumerate((PRES, SECOND, LOIN)):
                tasser(arbre(espece, niveau, mat), mat, (i * 3.5, j * -4, 0))
        if nom == "parcs":
            for j, niveau in enumerate((PRES, SECOND, LOIN)):
                tasser(sorbier(niveau, mat), mat, (len(FAMILLES[nom])*3.5, j*-4, 0))
        if nom == "bocage":
            for i, pin in enumerate((False, True)):
                tasser(massif(mat, pin), mat, (i * 3.5, -12, 0))
                tasser(horizon(mat, pin), mat, (i * 3.5, -16, 0))
        if nom == "sol":
            sol(mat)
        bpy.context.scene["atelier"] = "La plantation place le pied des modèles à l’origine et règle leur taille."
        enregistrer_source(source)
    export.parent.mkdir(parents=True, exist_ok=True)
    total = 0
    for objet in bpy.context.scene.objects:
        if objet.type != "MESH":
            continue
        objet.location = (0, 0, 0)
        if len(objet.data.materials) != 1:
            raise ValueError(f"{objet.name} comporte plusieurs matériaux")
        objet.data.calc_loop_triangles()
        total += len(objet.data.loop_triangles)
    bpy.ops.export_scene.gltf(
        filepath=str(export), export_format="GLB", export_texcoords=True,
        export_normals=True, export_cameras=False, export_lights=False,
        export_vertex_color="ACTIVE", export_materials="EXPORT",
        export_animations=False, export_yup=True, export_skins=False, export_morph=False,
    )
    print(nom, "·", total, "triangles ·", export.stat().st_size, "octets", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lot", choices=FAMILLES)
    parser.add_argument("--sortie", type=Path, default=RACINE)
    parser.add_argument("--depuis-blend", action="store_true", help="Conserver les retouches manuelles.")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    for nom in [args.lot] if args.lot else FAMILLES:
        fabriquer(nom, args.sortie, args.depuis_blend)


if __name__ == "__main__":
    main()
