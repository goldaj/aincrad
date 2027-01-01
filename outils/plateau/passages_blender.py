"""Blender 4.5 · volumes des trois passages, dans le repère du premier plateau."""

from collections import defaultdict
import json
from math import atan2, cos, hypot, pi, sin, tau
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ensembles_blender import preparer, livrer, ROOT, radial, anneau
from maillage import (
    Lot,
    X,
    Y,
    Z,
    V,
    melange,
    rotation,
    FER,
    CUIVRE,
    GRÈS,
    LAITON,
    LAMPE,
    TERRE,
    ÉMAIL,
    ARDOISE,
    BLOC,
    ROC,
    SILEX,
    MOUSSE,
    PLEIN,
    CHAUX,
)
from passages_plan import plans, enveloppe, coord


def v(x, y, z):
    return V((x, y, z))


class Galerie:
    """Les grandes formes restent éditables, les motifs répétés ont un pivot commun."""

    def __init__(self, p):
        self.p = p
        self.r = Random(1073 + p.reperes[0])
        self.objets = []
        self.info = p.donnees()
        self.info.update(motifs=defaultdict(list), lumieres=[], bassins=[])
        self.sol = self.lot("Relief")
        self.parement = self.lot("Parement")
        self.contact = self.lot("Appuis", "Contacts")
        self.art = self.lot("Ouvrages")
        self.clair = self.lot("Issues")
        self.air = self.lot("Voiles")

    def lot(self, nom, groupe=None):
        o = Lot(nom + "_" + self.p.nom, self.p.centre, groupe=groupe or self.p.nom)
        self.objets.append(o)
        return o

    def poser(self, modele, q, angle=0.0, taille=1.0):
        if isinstance(taille, (float, int)):
            taille = (taille,) * 3
        self.info["motifs"][modele].append(coord([*q, angle, *taille]))

    def point(self, x, z, h=0.0):
        return v(x, self.p.hauteur(x, z) + h, z)

    def eclairer(self, q, couleur, portee, energie=2.0, frequence=0.0):
        self.info["lumieres"].append([*coord(q), couleur, *coord((portee, energie, frequence))])

    def obstacle(self, q, rayon, h):
        self.contact.fut(q - Y * 0.27, q + Y * h, rayon, rayon, "b7c6ba", n=9)

    def parois(self):
        p = self.p
        faces, hauteurs, rives, normales = enveloppe(p)
        plancher, plafond, bords = {}, {}, {}
        teinte_sol = "a39b85" if p.naturel else ("9db1c3" if p.tour else "89aeb2")
        teinte_ciel = "99857b" if p.naturel else ("718095" if p.tour else "618589")
        for (x, z), h in hauteurs.items():
            pied = v(x, h, z)
            toit = pied + Y * p.plafond(x, z)
            plancher[x, z] = pied
            plafond[x, z] = toit
            if (x, z) not in normales:
                continue
            n = normales[x, z]
            axe = v(n.real, 0, n.imag)
            if p.naturel:
                # Sept anneaux communs aux deux pans d'une faille. La partie
                # praticable reste à l'aplomb du bord de la galerie.
                a = sin(1.37 * x + 0.8 * z) + 0.57 * cos(z * 2.7 - x) + 0.28 * sin(x * 0.72 - z * 3.5)
                k = max(0.22, min(1.0, (toit.y - h - 2.0) * 0.27))
                bords[x, z] = [
                    pied,
                    pied + Y * (0.37 + 0.11 * a) - axe * (0.27 + 0.11 * a),
                    pied + Y * (1.32 - 0.19 * a) - axe * (0.48 - 0.23 * a),
                    pied + Y * (2.63 + 0.12 * a) - axe * (0.55 + 0.28 * a),
                    pied.lerp(toit, 0.77) - axe * (0.18 - 0.19 * a),
                    pied.lerp(toit, 0.926) + axe * (0.45 + 0.22 * a) * k,
                    toit + axe * (0.79 + 0.18 * a) * k,
                ]
                plafond[x, z] = bords[x, z][-1]
            else:
                bords[x, z] = [pied, toit]
        for face in faces:
            bas = [plancher[a] for a in reversed(face)]
            haut = [plafond[a] for a in face]
            # La collision conserve une rampe uniforme sous chaque escalier.
            tons = [melange(teinte_sol, 0.73 if a in normales else 1.0) for a in reversed(face)]
            # Au droit d'une coupe rabattue sur le bord de la maille,
            # conserver le point de couture et choisir l'autre diagonale.
            pli = None
            if p.naturel and len(bas) == 4:
                pli = next((i for i, t in enumerate(bas)
                           if (bas[i-1]-t).cross(bas[(i+1)%4]-t).length_squared < 1e-16), None)
            if pli is None:
                self.sol.face(bas, mat=TERRE if p.naturel else BLOC, tons=tons)
            else:
                for j in (0, 2):
                    indices = [(pli + j + k) % 4 for k in range(3)]
                    self.sol.face([bas[k] for k in indices], mat=TERRE, tons=[tons[k] for k in indices])
            self.sol.face(haut, teinte_ciel, ROC if p.naturel else ARDOISE)
        for a, b in rives:
            ga, gb = bords[a], bords[b]
            if p.naturel:
                palette = ("766554", "ad9274", "94867b", "908579", "a09685", "706963")
                for i, t in enumerate(palette):
                    self.parement.face(
                        [ga[i], gb[i], gb[i + 1], ga[i + 1]],
                        melange(t, self.r.uniform(0.858, 1.103)),
                        ROC,
                    )
            else:
                t = "95aabd" if p.tour else "86a5a1"
                self.parement.face(
                    [ga[0], gb[0], gb[1], ga[1]],
                    mat=CHAUX,
                    vent=[0.0, 0.0, gb[1].y - gb[0].y, ga[1].y - ga[0].y],
                    tons=[melange(t, f) for f in (0.59, 0.59, 1.0, 1.0)],
                )
                # Plinthe chanfreinée en trois lits, ajustée sur la pente.
                d = (gb[0] - ga[0]) * v(1.0, 0.0, 1.0)
                n = v(-d.z, 0, d.x).normalized()
                plinthe = [
                    (-0.08, 0.28, 0.22, 0.22, "647981"),
                    (0.28, 0.39, 0.22, 0.108, "a8b8b4"),
                    (0.39, 0.65, 0.108, 0.108, "708790"),
                    (0.65, 0.68, 0.108, 0.0, "bfc5bb"),
                ]
                if p.tour:
                    # Corniche continue, sans interruption au débouché des bras.
                    plinthe.extend(
                        [
                            (3.681, 3.717, 0, 0.114, "b7b29b"),
                            (3.717, 3.771, 0.114, 0.114, "c19e66"),
                            (3.771, 3.84, 0.114, 0.067, "495775"),
                            (3.84, 4.031, 0.067, 0.067, "43596e"),
                            (4.031, 4.12, 0.067, 0.217, "9eaabc"),
                            (4.12, 4.241, 0.217, 0.217, "4d637a"),
                        ]
                    )
                for y, yy, k, kk, ton in plinthe:
                    bas_pan, r = Y * y + n * k, Y * yy + n * kk
                    self.art.face(
                        [ga[0] + bas_pan, gb[0] + bas_pan, gb[0] + r, ga[0] + r],
                        ton,
                        GRÈS,
                    )
            self.contact.face(
                [
                    ga[0] - Y * 0.29,
                    v(a[0], ga[-1].y + 0.38, a[1]),
                    v(b[0], gb[-1].y + 0.38, b[1]),
                    gb[0] - Y * 0.29,
                ]
            )
        return rives, normales

    def marches(self):
        p = self.p
        for x, debut, fin, h0, h1, nombre, largeur in p.volees:
            a = v(x, h0, debut)
            b = v(x, h1, fin)
            pas = (b - a) / nombre
            h = abs(pas.y)
            pierre = "c1b19b" if p.naturel else ("9aaeb9" if p.tour else "8eb7ba")
            if p.tour:
                aile = X * (largeur * 0.5)
                bord = b - Z * 2.93
                for c, d in ((a, b), (b, bord)):
                    self.contact.face([c - aile, c + aile, d + aile, d - aile])
                    # Les murets latéraux ferment le dessous du palier.
                    for s in (-1, 1):
                        gauche = c + s * aile
                        droite = d + s * aile
                        self.contact.face(
                            [
                                gauche + Y * 1.12,
                                droite + Y * 1.12,
                                droite - Y * 5.0,
                                gauche - Y * 5.0,
                            ]
                        )
                self.art.bloc(b - Z * 1.47 - Y * 2.3, (largeur, 4.6, 2.94), pierre, BLOC)
                self.contact.face(
                    [
                        bord - aile - Y * 4.8,
                        bord + aile - Y * 4.8,
                        bord + aile + Y * 0.22,
                        bord - aile + Y * 0.22,
                    ]
                )
            for i in range(nombre):
                u = a + pas * (i + 0.5)
                y = u.y + h * 0.5
                t = melange(pierre, self.r.uniform(0.865, 1.073))
                larg = largeur + (1.25 if p.naturel else 0.01)
                if p.tour:
                    self.art.bloc((x, y * 0.5, u.z), (largeur, y, -pas.z), t, GRÈS)
                else:
                    # Dessus légèrement plus haut que la rampe continue.
                    self.art.bloc(
                        (x, y - 0.5 * h - 0.046, u.z),
                        (larg, h + 0.126, -pas.z),
                        t,
                        GRÈS,
                    )
                ton = "d3cbb6" if p.naturel else "c3cfd5"
                cote = 1 if pas.y > 0 else -1
                nez = v(
                    x,
                    y + (0.0 if p.tour else 0.017),
                    u.z - cote * (pas.z * 0.5 + 0.018),
                )
                self.art.taille_douce(
                    nez - Y * 0.029,
                    (larg + 0.013, 0.067, 0.078),
                    ton,
                    GRÈS,
                    k=0,
                    coupe=0.012,
                )
                if p.tour and i % 4 == 2:
                    self.art.bloc((x, y + 0.006, u.z), (3.1, 0.012, 0.042), "d3ad69", LAITON)
            for s in (-1, 1):
                q = X * s * (largeur * 0.5 - 0.045)
                for k, ep, ton in [(0.0, 0.37, "68767a"), (0.175, 0.217, "b1ada1")]:
                    self.art.poutre(a + q + Y * k, b + q + Y * k, ep, ton, GRÈS, 0.325)
                if p.tour:
                    for rang, (m, n) in enumerate(((a + q, b + q), (b + q, b + q - Z * 2.93))):
                        for dy in (0.37, 1.06):
                            self.art.poutre(m + Y * dy, n + Y * dy, 0.129, "d7ad66", LAITON)
                        for i in range(rang, 5):
                            t = m.lerp(n, i * 0.25)
                            self.art.fut(t, t + Y * 1.12, 0.091, 0.073, "526573", FER, 8)
                            self.art.boule(t + Y * 1.146, (0.119, 0.16, 0.119), "f2d89e", LAITON, 8)
                for i in range(4, nombre, 12):
                    t = a + pas * i + q
                    if p.naturel:
                        self.poser("FleurDeSel", t - X * s * 0.192, 0.4 * s, 0.78)
                    else:
                        self.poser("Borne", t - X * s * 0.24, s * pi * 0.5, 0.71)
                    if s < 0 or p.naturel:
                        self.eclairer(
                            t - X * s * 0.97 + Y * 1.03,
                            "87e2fe" if p.naturel else "ffc785",
                            7.0,
                            1.43,
                        )

    def issues(self):
        p = self.p
        for i, indice in enumerate([0] if p.tour else [0, -1]):
            x, z = p.axe[indice]
            s = 1 if i else -1
            q = self.point(x, z) - Z * s * 1.03
            r = p.largeur * 0.454
            h = 3.97 if p.tour else (4.39 if p.naturel else 5.37)
            # Une sortie découpée dans l'ombre, plusieurs plans de relief à contre-jour.
            self.contact.face(
                [
                    q - X * r * 1.37 - Y * 0.36,
                    q + X * r * 1.37 - Y * 0.36,
                    q + X * r * 1.37 + Y * (h + 1.0),
                    q - X * r * 1.37 + Y * (h + 1.0),
                ]
            )
            self.clair.face(
                [
                    q - X * r - Y * 0.094,
                    q + X * r - Y * 0.094,
                    q + X * r + Y * h,
                    q - X * r + Y * h,
                ],
                "ffefbf",
                PLEIN,
                uv=[(0, 0), (1, 0), (1, 1), (0, 1)],
            )
            if p.naturel:
                for j in range(13):
                    a = j * pi / 12
                    u = q + X * (r * cos(a)) + Y * (1.9 + (h - 1.89) * sin(a)) + Z * s * 0.42
                    self.art.boule(
                        u,
                        (0.67, 0.67 + self.r.random() * 0.93, 0.47),
                        "8f8873",
                        ROC,
                        7,
                        5,
                    )
                for k in (-1, 1):
                    self.art.boule(
                        q + X * (r * k) + Y * 0.88 + Z * s * 0.44,
                        (0.604, 1.58, 0.71),
                        "777564",
                        ROC,
                    )
                    self.poser("Fronde0", q + X * ((r - 0.67) * k) + Z * s * 0.94, k, 1.3)
            else:
                self.poser(
                    "Arc" + str(int(p.tour)),
                    q + Z * s * 0.57,
                    0.0,
                    (r * 0.402, h / 4.08, 1.0),
                )
                for k in (-1, 1):
                    self.poser("Borne", q + X * ((r - 0.57) * k) + Z * s * 1.28)
            for k in (-1, 1):
                self.poser("Eclats0", q + X * (r * k * 0.64) + Z * s * 0.67, s, 1.0)
            self.eclairer(q + Z * s * 1.56 + Y * 1.89, "ffdf99" if not i else "d6f9ff", 11.4, 5.86)

    def concretions(self, rives, normales):
        p, r = self.p, self.r
        for a, b in rives:
            if r.random() > 0.58 * hypot(a[0] - b[0], a[1] - b[1]):
                continue
            x, z = a
            u = v(normales[a].real, 0, normales[a].imag)
            q = self.point(x, z)
            h = p.plafond(x, z)
            k = r.random()
            if k < 0.193 and not (z < -140 and abs(x - 84) < 3.8):
                self.poser(
                    "Crete" + str(r.randrange(3)),
                    q - u * 0.426,
                    atan2(-u.x, u.z),
                    (
                        r.uniform(0.56, 1.437),
                        r.uniform(0.331, 2.218),
                        r.uniform(0.48, 0.88),
                    ),
                )
                self.obstacle(q - u * 0.351, 0.814, 0.866)
            elif k < 0.33:
                self.poser("Eclats0", q + u * 0.58, r.random() * tau, r.uniform(0.41, 1.19))
            elif k < 0.48:
                self.poser("Mycenes", q + u * 0.29, r.random() * tau, r.uniform(0.42, 1.12))
            elif k < 0.56:
                self.poser(
                    "Druse" + str(r.randrange(3)),
                    q + u * 0.21,
                    r.random() * tau,
                    r.uniform(0.35, 0.91),
                )
            elif k < 0.69:
                self.poser(
                    "Fronde" + str(int(z < 53)),
                    q + u * 0.18,
                    r.random() * tau,
                    r.uniform(0.24, 0.81),
                )
            else:
                f = r.uniform(0.286, 0.757)
                self.poser(
                    "Aiguille" + str(r.randrange(3)),
                    q - u * 0.06,
                    r.random() * tau,
                    (f, r.uniform(0.72, 2.77), f * 0.874),
                )
                self.obstacle(q - u * 0.06, f * 0.76, 1.193)
            if r.random() < 0.54:
                f = r.uniform(0.152, 0.52)
                self.poser(
                    "Draperie" + str(r.randrange(3)),
                    q + u * r.uniform(0.573, 1.251) + Y * (h - 0.17),
                    r.random() * tau,
                    (f, min(h - 2.85, r.uniform(0.73, 2.51)), f * 0.882),
                )

        for i, (x, z, w, profondeur, typ) in enumerate(p.pieces):
            nef = typ == "nef"
            nombre = 29 if nef else 13
            for j in range(nombre):
                a = j * tau / nombre
                u = x + w * r.uniform(0.264, 0.44) * cos(a)
                t = z + profondeur * r.uniform(0.27, 0.44) * sin(a)
                q = self.point(u, t)
                h = p.plafond(u, t)
                k = r.uniform(0.419, 1.147) * (1.26 if nef else 0.87)
                self.poser(
                    "Draperie" + str(j % 3),
                    q + Y * h,
                    a,
                    (k, r.uniform(0.28, 0.65) * h, k * 0.75),
                )
                # Dégager l'axe des couloirs, y compris les petites branches.
                if abs(t - z) < 1.9 or abs(u - x) < 2.57 or (not nef and not self.libre(u, t, 1.99)):
                    continue
                hauteur = r.uniform(0.17, 0.61) * h
                self.poser("Aiguille" + str((j + i) % 3), q, a, (k, hauteur, k))
                self.obstacle(q, k * 0.766, hauteur * 0.73)
                self.poser("Eclats0", q + Z * 0.66, a, 1.13)
            if typ == "goutte":
                # L'atelier du calcaire construit les rives après le plafond.
                continue
            if nef:
                for s in (-1, 1):
                    for j in range(3):
                        q = self.point(x + s * (4.1 + j * 0.35), z + 8.8 - j * 9.54)
                        self.poser(
                            "Aiguille" + str(j),
                            q,
                            s * j,
                            (1.48 + 0.131 * s, 4.62 + 0.69 * j + 0.487 * s, 1.293),
                        )
                        self.obstacle(q, 1.12, 5.92)
                        self.poser(
                            "Druse" + str((j + s) % 3),
                            q - X * s * 1.866 + Z * 0.623,
                            0.4,
                            0.689 + 0.129 * j,
                        )
                        self.eclairer(
                            q - X * s * 2.54 + Y * 2.617 + Z * 1.174,
                            "6be6f5" if s < 0 else "ffbf80",
                            11.1,
                            2.29,
                        )
                self.eclairer(self.point(x, z - 13.0, 4.7), "fff1cf", 16.0, 6.4)
            else:
                self.eclairer(self.point(x, z, 3.09), "88eaff" if i % 2 else "ffd38c", 10.0, 2.81)
        # Traces minérales le long du passage principal. La poche des gouttes
        # et le passage étroit reçoivent une lumière froide plus rare.
        for j, (a, b, largeur) in enumerate(p.trajets):
            d = v(b[0] - a[0], 0, b[1] - a[1])
            n = d.normalized().cross(Y)
            principal = j < len(p.axe) - 1
            nombre = max(1, round(d.length / (13.6 if principal else 20.0)))
            for i in range(nombre):
                t = (i + 0.49) / nombre
                m = v(a[0], 0, a[1]) + d * t
                sens = 1 if (i + j) % 2 else -1
                m += n * sens * (largeur - 0.637)
                q = self.point(m.x, m.z)
                if principal and j > 15:
                    continue
                choix = ["Druse1", "FleurDeSel", "Druse0", "Mycenes", "Druse2"][j % 5]
                self.poser(
                    choix,
                    q,
                    r.uniform(-1.0, 1.0),
                    r.uniform(0.68, 1.19) if principal else 0.65,
                )
                self.eclairer(
                    q + Y * 0.94 - n * sens * 0.63,
                    ("86cdff" if j % 3 else "8de7cd") if principal else "b0acff",
                    9.84 if principal else 7.72,
                    2.41 if principal else 1.53,
                    0.39,
                )
                for k in range(4):
                    m = v(a[0], 0, a[1]) + d * r.random() + n * r.uniform(-0.951, 0.951)
                    self.poser(
                        "Eclats0",
                        self.point(m.x, m.z, 0.003),
                        r.uniform(-pi, pi),
                        r.uniform(0.087, 0.324),
                    )

    def libre(self, x, z, marge):
        for (u, vv), (a, b), _ in self.p.trajets:
            dx, dz = a - u, b - vv
            f = min(1.0, max(0.0, ((x - u) * dx + (z - vv) * dz) / (dx * dx + dz * dz)))
            if hypot(x - u - f * dx, z - vv - f * dz) < marge:
                return False
        return True

    def architecture(self, rives):
        p, r = self.p, self.r
        tour = int(p.tour)
        # Approche des carrefours. Les jambages en retrait gardent une
        # profondeur réelle. Chaque traverse revient au mur ou à la voûte.
        for j, (a, b, largeur) in enumerate(p.trajets):
            d = v(b[0] - a[0], 0, b[1] - a[1])
            milieu = v(a[0], 0, a[1]) + d * 0.5
            yaw = atan2(-d.x, d.z)
            u = rotation(yaw)[0]
            principal = j < len(p.axe) - 1
            if not tour and abs(p.h[a] - p.h[b]) > 2.5:
                continue
            if d.length < 12:
                continue
            if not tour and any(
                abs(milieu.x - x) < w / 2 and abs(milieu.z - z) < profondeur / 2
                for x, z, w, profondeur, _ in p.pieces
            ):
                continue
            q = self.point(milieu.x, milieu.z)
            sx = largeur / 2.58
            sy = 1.0 if tour else 1.463
            arche = not tour or principal or j % 3 != 1
            if arche:
                self.poser("Arc" + str(tour), q, yaw, (sx, sy, 1.0))
                for s in (-1, 1):
                    self.obstacle(q + u * (2.297 * s * sx), 0.309 * sx, 2.5 * sy)
            if not arche or d.length > 28:
                for s in (-1, 1):
                    t = q + u * s * (largeur - 0.31)
                    self.poser("Borne", t, yaw, 0.83)
                    self.obstacle(t, 0.172, 1.14)
            if tour:
                # Clé des coupoles. Une fine ligne de laiton sur le trajet de repos.
                if principal:
                    self.art.bloc(
                        q + Y * 0.006,
                        (1.83, 0.012, 0.09),
                        "dabe83",
                        LAITON,
                        rotation(yaw),
                    )
                self.eclairer(
                    q + Y * 2.7,
                    "ffc589" if principal and j % 2 else "82cdff",
                    10.9,
                    1.24 if arche else 2.71,
                )
            else:
                self.eclairer(q + Y * 3.78, "9ed6fa" if j % 2 else "81eedf", 14.0, 2.4)

        # Maçonnerie éclatée, appliques et végétation des vestiges. La pose
        # part du bord réel après union, jamais d'un mur disparu à une jonction.
        intervalle = 10.6 if tour else 7.7
        recent = []
        for a, b in rives:
            d = v(b[0] - a[0], 0, b[1] - a[1])
            u = d.normalized()
            n = u.cross(Y)
            q = self.point((b[0] + a[0]) * 0.5, (b[1] + a[1]) * 0.5)
            yaw = atan2(u.z, u.x)
            if not tour and r.random() < d.length * 0.29:
                t = q + n * r.uniform(0.29, 0.83)
                self.poser("Eclats1", t, r.random() * tau, r.uniform(0.36, 1.13))
                if r.random() < 0.54:
                    self.poser(
                        "Fronde" + str(r.randrange(2)),
                        t,
                        r.uniform(-pi, pi),
                        r.uniform(0.58, 1.71),
                    )
            if d.length < 0.88 or r.random() > d.length * 0.27:
                continue
            if any((q - t).length_squared < intervalle**2 for t in recent[-120:]):
                continue
            recent.append(q)
            j_foyer = len(recent) % (4 if tour else 5)
            feu = j_foyer in ((1, 2) if tour else (2, 3, 4))
            k = 1.0 if tour else 1.16
            ancre = q + Y * (1.972 if tour else 2.29)
            self.poser("Flamme" if feu else "Lanterne", ancre - n * 0.021, yaw, k)
            self.eclairer(
                ancre + Y * 0.28 + n * 0.943,
                "ff9e47" if feu else "8eddfa",
                8.53 if tour else 10.63,
                2.84 if feu else 2.37,
                2.29 if feu else 0.0,
            )

        for i, (x, z, w, profondeur, typ) in enumerate(p.pieces):
            q = self.point(x, z)
            h = p.plafond(x, z)
            if typ == "up":
                self.rotonde(q)
                continue
            if typ == "repos":
                self.repos(q)
            if typ in ("vest", "rot", "atrium", "repos") or (typ == "halle" and i % 3):
                k = min(w, profondeur) * (0.248 if typ in ("repos", "vest") else 0.156)
                self.poser("Boussole" + str(tour), q + Y * 0.018, i * pi / 4, (k, 0.6, k))
            if typ == "cul":
                self.niche(x, z, w, profondeur, i)
                continue
            if typ == "pile":
                self.canal(x, z, w, profondeur)
                continue
            if tour:
                # Le tympan est creusé dans une dalle de 37 cm. L'éclairage
                # du plafond tourne avec le décor plutôt qu'avec le regard.
                couleur = "ffc680" if i % 4 == 0 else "76d8ff"
                if typ in ("vest", "rot", "repos"):
                    for rayon, ep, ton in [
                        (min(w, profondeur) * 0.287, 0.118, "748b9a"),
                        (min(w, profondeur) * 0.254, 0.064, "c5a366"),
                    ]:
                        anneau(self.art, q + Y * 4.133, X, Z, rayon, ep, ton, LAITON, 32)
                    self.art.fut(q + Y * 4.04, q + Y * 4.232, 1.47, 1.7, "455f71", ÉMAIL, 16)
                    self.art.fut(q + Y * 4.018, q + Y * 4.067, 0.87, 0.956, couleur, LAMPE, 16)
                self.eclairer(q + Y * 3.61, couleur, 11.38, 2.48 if typ != "vest" else 3.52)
            else:
                self.jour(q, h, w, profondeur, i)
            dx, dz = w * 0.303, profondeur * 0.303
            for j, (sx, sz) in enumerate(((-1, -1), (-1, 1), (1, 1), (1, -1))):
                t = self.point(x + sx * dx, z + sz * dz)
                if not self.libre(t.x, t.z, 2.29):
                    continue
                casse = not tour and (i + 3 * j) % 5 == 1
                self.colonne(t, casse)
                if tour:
                    self.poser("Borne", t - v(sx * 0.772, 0, sz * 0.772), 0.0, 0.751)
                else:
                    for m in range(3):
                        self.poser(
                            "Fronde" + str(int((j + m + i) % 4 == 2)),
                            t + radial(m * 2.4) * 0.966,
                            j * 0.7,
                            r.uniform(0.81, 1.6),
                        )
                if j % 2 == i % 2:
                    self.eclairer(
                        t - v(sx * 1.14, -1.62, sz * 1.14),
                        "ffbd6b" if i % 3 else "80dbfe",
                        7.75,
                        1.94,
                    )
        if not tour:
            for x, z in [(-73, -46), (-81, -44.3), (-78.4, -49), (-75.63, -49.1)]:
                self.poser("Fronde0", self.point(x, z), r.random() * tau, 1.58)

    def colonne(self, t, casse=False):
        h = self.p.plafond(t.x, t.z)
        self.poser(
            "FutBrise" if casse else "Colonne" + str(int(self.p.tour)),
            t,
            0.0,
            (1.0, 1.0 if casse else (h + 0.125) * 0.2, 1.0),
        )
        self.obstacle(t, 0.814, 1.973 if casse else h)
        if casse:
            self.poser("Eclats1", t + Z * 1.15, 0.59, 1.266)

    def jour(self, q, h, w, profondeur, i):
        # Corniche rongée autour du puits de jour.
        k = min(w, profondeur) * 0.22
        t = q + Y * (h - 0.33)
        self.art.fut(t, t + Y * 0.413, k, k + 0.64, "607675", GRÈS, 8)
        self.art.fut(t - Y * 0.043, t, k * 0.739, k * 0.786, "bcf3ff", LAMPE, 8)
        for j in range(4):
            self.art.bloc(
                t - Y * 0.102,
                (k * 1.69, 0.13, 0.115),
                "4c6769",
                FER,
                rotation(j * pi / 4),
            )
        self.eclairer(t - Y * 1.72, "89e9ff", 18.0, 7.14)
        self.rayon(t - Y * 0.174, q + X * 1.297 + Z * 1.89, k * 0.967, "b8ebfe", 0.89)
        self.eclairer(q + Y * 3.16, "acfbff" if i % 2 else "ffdb99", 11.0, 2.54)
        for j in range(7):
            a = tau * j / 7
            t = q + v(cos(a) * w * 0.388, 0, sin(a) * profondeur * 0.384)
            if self.libre(t.x, t.z, 1.73):
                self.poser("Fronde" + str(int(j % 3 == 0)), self.point(t.x, t.z), a, 1.59)

    def canal(self, x, z, w, profondeur):
        axe = X if w > profondeur else Z
        n = axe.cross(Y)
        longueur = max(w, profondeur)
        d = min(w, profondeur)
        centre = self.point(x, z)
        bancs = max(3, round(longueur / 6.62))
        for i in range(bancs):
            a = (i - (bancs - 1) * 0.5) * longueur / bancs
            for s in (-1, 1):
                q = centre + axe * a + n * (s * d * 0.305)
                self.colonne(self.point(q.x, q.z), (i - 2 * s) % 7 == 1)
                if (i + s) % 3:
                    self.poser(
                        "Fronde0",
                        self.point(q.x - s * n.x, q.z - s * n.z),
                        i * 0.857,
                        1.26,
                    )
            q = centre + axe * a
            self.eclairer(
                self.point(q.x, q.z, 4.228),
                "91e9fa" if i % 3 else "ffcb76",
                12.31,
                4.38,
            )
            if w > profondeur:
                hauteur = self.p.plafond(q.x, q.z)
                self.poser(
                    "Traverse",
                    self.point(q.x, q.z, hauteur - 1.296),
                    pi * 0.5,
                    (d * 0.305 / 4.183, 1.0, 1.0),
                )
                if i % 2 == 0:
                    t = self.point(q.x, q.z, hauteur - 1.72)
                    self.poser("Liane" + str(i % 2), t + Z * d * 0.257, pi / 2, 1.376)
                    self.art.fut(t, t + Y * 0.973, 0.51, 0.574, "5e8068", CUIVRE, 8)
                    self.art.fut(t - Y * 0.047, t, 0.416, 0.427, "a9c5c6", LAMPE, 8)
                    for h0, r0, ton in [
                        (0.028, 0.592, "cea86d"),
                        (0.212, 0.553, "428e82"),
                        (0.729, 0.581, "c69a62"),
                    ]:
                        self.art.fut(t + Y * h0, t + Y * (h0 + 0.084), r0, r0 + 0.016, ton, CUIVRE, 12)
                    for j in range(8):
                        u = radial(j * pi / 4)
                        v = Y.cross(u)
                        a = t + Y * 0.444 + u * 0.536
                        self.art.poutre(
                            t + u * 0.411 - Y * 0.066, t + u * 0.098 - Y * 0.124, 0.047, "a0764c", CUIVRE
                        )
                        self.art.face(
                            [a - v * 0.158, a + Y * 0.229 + u * 0.032, a + v * 0.158, a - Y * 0.172],
                            "4f938c",
                            ÉMAIL,
                        )
                        a += u * 0.041
                        self.art.face(
                            [a - v * 0.096, a + Y * 0.156, a + v * 0.096, a - Y * 0.116], "d3aa5e", LAITON
                        )
                    self.art.boule(t - Y * 0.094, (0.147, 0.108, 0.147), "bbfff4", LAMPE, n=8, etages=4)
                    self.rayon(t - Y * 0.066, q + X * 1.04, 1.975, "bce5ef", 0.671)
        if w < profondeur:
            self.jour(centre, self.p.plafond(x, z), w, profondeur, 2)
            for i in range(17):
                q = self.point(x + self.r.uniform(-3.0, 3.0), z + self.r.uniform(-9.0, 9.0))
                self.poser("Eclats1", q, i * 1.43, 0.67)
            return
        for i in range(24):
            u, vv = x + (i / 24 - 0.5) * w, x + ((i + 1) / 24 - 0.5) * w
            a = self.point(u, z, 0.042)
            b = self.point(vv, z, 0.042)
            self.art.face(
                [a - Z * 0.68, a + Z * 0.68, b + Z * 0.68, b - Z * 0.68],
                "3b5358",
                ARDOISE,
            )
            for s in (-1, 1):
                self.art.poutre(a + Z * s * 0.73, b + Z * s * 0.73, 0.112, "b9bdac", GRÈS, 0.19)
            if i % 3:
                self.poser("Eclats0", a + Z * sin(i * 1.58) * 0.44, 1.7 * i, 0.357)
            if i in (0, 5, 11, 17, 23):
                for j in range(4):
                    self.art.bloc(
                        a + X * (0.12 * j - 0.18) + Y * 0.037,
                        (0.06, 0.062, 1.381),
                        "765535",
                        CUIVRE,
                    )

    def niche(self, x, z, w, profondeur, i):
        q = self.point(x, z)
        if i % 3:
            for sx in (-1, 1):
                for sz in (-1, 1):
                    t = q + X * sx * w * 0.283 + Z * sz * profondeur * 0.285
                    if self.libre(t.x, t.z, 2.1):
                        if i % 3 == 1:
                            self.colonne(t)
                        else:
                            self.poser("Borne", t)
                            self.obstacle(t, 0.233, 1.38)
        self.eclairer(q + Y * 2.85, ["ffbb69", "8dbbd8", "b9a2ff"][i % 3], 8.3, 1.89)

    def repos(self, q):
        # Quatre banquettes adossées aux retours du mur, ouvertes sur le médaillon.
        for s in (-1, 1):
            for k in (-1, 1):
                t = q + Z * 5.61 * s + X * 3.545 * k
                for y, h, large, teinte in [
                    (0.151, 0.334, 0.73, "657e95"),
                    (0.361, 0.112, 0.874, "dfc799"),
                    (0.461, 0.121, 0.94, "b7c1bd"),
                ]:
                    self.art.taille_douce(t + Y * y, (3.84, h, large), teinte, GRÈS, k=0, coupe=0.047)
                self.art.taille_douce(
                    t + Y * 0.736 + Z * s * 0.383,
                    (3.84, 0.93, 0.185),
                    "748497",
                    ARDOISE,
                    k=0,
                    coupe=0.068,
                )
                self.contact.bloc(t + Y * 0.39, (3.84, 0.844, 0.92), "6b8a98")
                self.eclairer(t - Z * s * 1.04 + Y * 1.852, "ffb65b", 7.5, 2.53)
        for s in (-1, 1):
            q0 = q + (X * 6.844 + Z * 3.052) * s
            self.poser("Borne", q0, 0.0, 1.211)
            self.obstacle(q0, 0.315, 1.57)

    def rotonde(self, q):
        t = q + Y * 8.637
        for rayon, ep, ton in [
            (6.23, 0.241, "506375"),
            (5.77, 0.091, "cbb58c"),
            (3.28, 0.222, "71959d"),
            (2.84, 0.057, "c9a771"),
        ]:
            anneau(self.art, t, X, Z, rayon, ep, ton, LAITON, 48)
        self.art.fut(t - Y * 0.043, t + Y * 0.32, 2.69, 2.94, "81d9ff", LAMPE, 24)
        for i in range(12):
            u = radial(i * pi / 6)
            self.art.poutre(
                t + u * 0.14 - Y * 0.131,
                t + u * 6.293 - Y * 0.131,
                0.123,
                "927650",
                CUIVRE,
            )
            self.art.fut(t + u * 5.83 - Y * 1.13, t + u * 5.83, 0.061, 0.061, "705a42", CUIVRE)
            self.art.boule(t + u * 5.83 - Y * 1.27, (0.19, 0.33, 0.19), "ffc781", LAMPE, 8)
        for s in (-1, 1):
            for k in (-1, 1):
                a = q + X * 5.234 * s + Z * 4.748 * k
                self.colonne(a)
                self.eclairer(a + Y * 3.156 - X * s, "ffab58", 10.0, 3.86)
            self.poser("Borne", q + X * 1.826 * s + Y * 4.62 - Z * 6.919)
        self.eclairer(q + Y * 7.57, "a6dcff", 14.0, 5.73)
        self.eclairer(q + Z * 6.216 + Y * 2.5, "8dd8ff", 8.6, 2.51)
        # Porte close du palier. Le motif d'orientation du premier niveau
        # marque la limite de la visite sans ouvrir de deuxième niveau.
        t = q + Y * 4.6 - Z * 7.35
        self.art.bloc(t + Y * 1.966, (4.58, 4.14, 0.287), "26394f", ÉMAIL)
        self.contact.bloc(t + Y * 1.974 + Z * 0.119, (4.61, 4.154, 0.626), "364352")
        for s in (-1, 1):
            for j in range(3):
                w = X * s * (0.42 + 0.618 * j)
                for k in (-1, 1):
                    self.art.bloc(
                        t + w + Y * (2.03 + k * 1.616) + Z * 0.254,
                        (0.468, 0.319, 0.056),
                        "45616c",
                        ÉMAIL,
                    )
                    tige = t + w + Y * (2.03 + k * 1.616) + Z * 0.293
                    self.art.boule(tige, (0.058, 0.061, 0.041), "dfbf74", LAITON)
        for y in (0.16, 0.764, 3.319, 3.835):
            self.art.taille_douce(
                t + Y * y + Z * 0.24,
                (4.35, 0.095, 0.152),
                "b29c67",
                LAITON,
                k=0,
                coupe=0.026,
            )
        for i in range(9):
            self.art.bloc(
                t + X * (i - 4) * 0.438 + Y * 1.98 + Z * 0.16,
                (0.072, 3.911, 0.122),
                "66757b",
                FER,
            )
        for s in (-1, 1):
            self.art.poutre(
                t + X * s * 2.154 + Z * 0.232,
                t + X * s * 2.154 + Z * 0.232 + Y * 3.93,
                0.176,
                "b59c64",
                LAITON,
            )
        t += Y * 1.946 + Z * 0.35
        for rayon in (0.832, 1.234):
            anneau(self.art, t, X, Y, rayon, 0.055, "d3ba77", LAITON, 32)
        for i in range(4):
            u = X * cos(i * pi * 0.5) + Y * sin(i * pi * 0.5)
            self.art.poutre(t + u * 0.27, t + u * 1.39, 0.152, "ba966e", LAITON)
        for i in range(12):
            u = X * cos(i * pi / 6) + Y * sin(i * pi / 6)
            n = Y * cos(i * pi / 6) - X * sin(i * pi / 6)
            self.art.face(
                [
                    t + u * 0.248,
                    t + u * 0.647 + n * 0.127,
                    t + u * 1.067,
                    t + u * 0.647 - n * 0.127,
                ],
                "db9e4a" if i % 2 else "8edbe0",
                LAITON if i % 2 else ÉMAIL,
            )
            self.art.boule(t + u * 1.243 + Z * 0.021, (0.07, 0.07, 0.073), "dbb65d", LAITON)
        self.art.boule(t, (0.249, 0.249, 0.122), "7cefff", LAMPE, 12)
        self.eclairer(t + Z * 1.92, "b4faff", 5.91, 1.454)

    def rayon(self, t, u, largeur, ton, volume=1.0):
        """Rubans de poussière et poussières isolées, au droit d'une fente ou d'un oculus."""
        r = Random(round(t.x * 2000 + t.z))
        for i in range(5):
            n = radial(i * 0.6283)
            a = t + radial(i * 2.39) * (0.213 * largeur)
            b = u + radial(i * 2.39) * (0.411 * largeur)
            self.air.face(
                [
                    a - n * largeur * 0.54,
                    b - n * largeur,
                    b + n * largeur,
                    a + n * largeur,
                ],
                melange(ton, volume),
                PLEIN,
                uv=[(0, 0), (0, 1), (1, 1), (1, 0)],
            )
        for i in range(57):
            q = t.lerp(u, r.random()) + radial(i * 2.4) * r.uniform(0.012, largeur * 1.193)
            v = r.uniform(0.008, 0.028)
            axe = radial(i * 0.13) * v
            self.air.face(
                [q - axe, q + Y * v, q + axe, q - Y * v],
                ton,
                MOUSSE,
                vent=r.random() * 3.0,
                uv=[(0, 0.5), (0.5, 0), (1, 0.5), (0.5, 1)],
            )

    def percee(self):
        # La salle profonde doit recevoir le jour même si la lampe s'éteint.
        # Fissure au-dessus de la montée. Les bords masquent la source oblique.
        q = self.point(84, -135.52, 4.558)
        a = [
            -2.814,
            -2.36,
            -1.882,
            -1.49,
            -1.13,
            -0.54,
            -0.26,
            0.233,
            0.82,
            1.485,
            2.1,
            2.62,
            2.99,
        ]
        for j in range(len(a) - 1):

            def bord(i, k):
                x = a[i]
                return (
                    q
                    + X * x
                    + Y * (0.266 * sin(4.2 * x) + 0.325 * cos(2.94 * x) + k * (2.45 + 0.84 * sin(1.7 * x)))
                    + Z * (0.67 * k + 0.14 * cos(x))
                )

            self.art.face(
                [bord(j, 0), bord(j + 1, 0), bord(j + 1, 1), bord(j, 1)],
                "ffedbb",
                LAMPE,
            )
            for k in (0, 1):
                u, w = bord(j, k), bord(j + 1, k)
                r = v(0.211, (k - 0.5) * 1.76, -0.38)
                self.art.face([u, w, w + r, u + r], "897559", ROC)
                self.art.boule(u + r * 0.47, (0.57, 0.79, 0.64), "8c7865", ROC, n=7)
            if j % 3 == 1:
                self.poser("Draperie2", bord(j, 1) + Z * 0.37, j, (0.35, 1.66, 0.35))
        # Deux pieds rocheux et un linteau naturel adossent la fissure à
        # la voûte. La trouée ne reste pas suspendue au milieu de la nef.
        pied = self.point(84, -135.52)
        for sens in (-1, 1):
            t = pied + X * sens * 4.04
            self.poser("Crete" + str(sens + 1), t, sens * pi * 0.51, (2.25, 7.88, 1.697))
            self.obstacle(t, 1.49, 7.4)
            self.art.boule(t + Y * 6.71 - Z * 0.77, (1.93, 3.8, 2.4), "78695a", ROC, 9, 6)
            self.art.boule(
                t + Y * 8.46 + X * sens * 0.53 - Z * 0.24,
                (3.18, 3.73, 2.28),
                "867260",
                ROC,
                9,
                6,
            )
            self.art.boule(
                t + Y * 3.594 - X * sens * 1.16 - Z * 0.93,
                (1.138, 1.016, 1.31),
                "8e785e",
                ROC,
                8,
                5,
            )
        for j in range(5):
            self.art.boule(
                pied + X * (j - 2) * 1.12 + Y * (3.92 + 0.137 * cos(j * 1.14)) - Z * 0.793,
                (1.13, 0.685, 1.39),
                "857866",
                ROC,
                8,
                5,
            )
            self.art.boule(
                pied + X * (j - 2) * 1.16 + Y * (9.24 + 0.431 * sin(j * 0.99)) - Z * 0.534,
                (1.617, 2.842, 1.64),
                "786956",
                ROC,
                8,
                6,
            )
        self.eclairer(q + Z * 2.16 + Y * 0.23, "ffe3a3", 14.6, 4.676)
        self.rayon(q + Y * 0.866 + Z * 0.56, q + v(-1.32, -4.58, 11.38), 2.87, "ffdf99", 1.33)
        self.rayon(q + Y * 0.723 + Z * 0.285, q + v(2.407, -4.58, 7.77), 1.356, "fff6b8", 0.86)
        for k in (-1, 1):
            for i in range(6):
                x = 84 + k * (6.827 + 0.73 * cos(i * 2.155))
                z = -122.5 + (i - 3) * 3.912
                u = self.point(x, z, -0.139)
                self.poser("Crete" + str(i % 3), u, k * pi / 2, (2.174, 1.772 + i * 0.36, 1.43))
                self.obstacle(u, 1.32, 1.67)

    def humidite(self, q, toit, r):
        for i in range(7):
            a = q + radial(i * 2.394) * r.uniform(0.23, 1.827)
            accroche = toit(a.x, a.z)
            t = accroche - Y * r.uniform(0.69, 2.47)
            self.art.courbe(
                [accroche + Y * 0.57, accroche - Y * 0.16, accroche.lerp(t, 0.61), t],
                [0.59, 0.33, 0.173, 0.027],
                "978678",
                SILEX,
                9,
                lisser=True,
            )
            self.art.boule(t, (0.031, 0.066, 0.031), "a4e5e3", LAMPE, 6, 4)
            # Épaississements autour de chaque point humide. Quelques plis
            # rejoignent la voûte avant la rupture de la goutte.
            self.art.boule(accroche, (0.685, 0.513, 0.641), "aa987a", SILEX, 8, 4)
            for k in range(5):
                d = radial(k * 2.39 + i) * r.uniform(0.145, 0.394)
                self.art.courbe(
                    [
                        accroche + d + Y * 0.261,
                        accroche + d - Y * 0.258,
                        accroche.lerp(t, 0.623) + d * 0.713,
                        t + Y * 0.071,
                    ],
                    [0.176, 0.131, 0.071, 0.017],
                    "c4ad88",
                    SILEX,
                    6,
                    lisser=True,
                )
            if i % 2 == 0:
                self.eclairer(t + X * 0.71 - Y * 0.151, "93d6e4", 3.347, 0.57)
            self.poser(
                "Orgue" + str(i % 3),
                accroche + Y * 0.037,
                r.random() * tau,
                (0.46, 0.74, 0.43),
            )
            demi_largeur = X * 0.018 + Z * 0.018
            self.air.face(
                [
                    a - demi_largeur,
                    t - demi_largeur,
                    t + demi_largeur,
                    a + demi_largeur,
                ],
                "cdebf5",
                TERRE,
                vent=i * 0.147,
                uv=[(0, 0), (0, 1), (1, 1), (1, 0)],
            )
            for j in range(2):
                k = Z * (0.49 + j * 0.266)
                demi_largeur = X * (0.49 + j * 0.266)
                y = Y * (0.016 + j * 0.007)
                self.air.face(
                    [
                        a - demi_largeur - k + y,
                        a - demi_largeur + k + y,
                        a + demi_largeur + k + y,
                        a + demi_largeur - k + y,
                    ],
                    "97dbff",
                    ÉMAIL,
                    vent=i * 0.147,
                    uv=[(0, 0), (0, 1), (1, 1), (1, 0)],
                )

    def sculptures(self, rives):
        """Animer en priorité les fonds de salles, puis les grandes travées latérales."""
        p = self.p
        r = Random(829)
        # Rassembler les petits tronçons de la même paroi sans perdre l'aplomb.
        suite = {a: b for a, b in rives}
        precedent = {b: a for a, b in rives}
        for a, b in rives:
            d = v(b[0] - a[0], 0, b[1] - a[1])
            n = d.normalized().cross(Y)
            yaw = atan2(d.z, d.x)
            avant = precedent[a]
            if (avant[0] - a[0]) * d.z == (avant[1] - a[1]) * d.x:
                continue
            t = b
            while t in suite:
                u = suite[t]
                if (u[0] - t[0]) * d.z != (u[1] - t[1]) * d.x:
                    break
                t = u
            longueur = hypot(a[0] - t[0], a[1] - t[1])
            if longueur < 3.6:
                continue
            d.normalize()
            if longueur < 5.4 and not p.tour:
                continue
            for j in range(1 + int(longueur // 10)):
                dist = (j + 0.5) * longueur / (1 + int(longueur // 10))
                x, z = a[0] + d.x * dist, a[1] + d.z * dist
                q = self.point(x, z)
                if any(
                    abs(cx - x) < w / 2 + 0.24 and fin - 1 < z < debut + 1
                    for cx, debut, fin, _, _, _, w in p.volees
                ):
                    continue
                if any(abs(h[0] - x) < 1.17 and abs(h[1] - z) < 2.78 for h in p.axe):
                    continue
                if any(
                    hypot(t[0] - x, t[2] - z) < 1.66
                    for nom in ("Lanterne", "Flamme")
                    for t in self.info["motifs"][nom]
                ):
                    continue
                if any(
                    hypot(t[0] - x, t[2] - z) < 3.54
                    for nom in ("Arc0", "Arc1")
                    for t in self.info["motifs"][nom]
                ):
                    continue
                if p.tour:
                    from passages_tour import travee

                    travee(self, q, yaw, n, r.random())
                else:
                    from passages_medai import travée

                    travée(self, q, d, n, yaw, j, r)
        for i, (x, z, w, profondeur, typ) in enumerate(p.pieces):
            if p.tour:
                if typ in ("up", "vest", "rot", "repos", "cul"):
                    continue
                q = self.point(x, z, 4.133)
                for s in (-1, 1):
                    for u, n in ((X, Z), (Z, X)):
                        b = min(w, profondeur) * 0.286
                        self.art.poutre(
                            q + u * s * b + n * b,
                            q + u * s * b - n * b,
                            0.18,
                            "4e5e6b",
                            GRÈS,
                            0.273,
                        )
                        self.art.poutre(
                            q + u * s * b + n * b - Y * 0.104,
                            q + u * s * b - n * b - Y * 0.104,
                            0.062,
                            "a58455",
                            CUIVRE,
                            0.168,
                        )
                if i % 2:
                    self.art.fut(q - Y * 0.116, q + Y * 0.102, 1.583, 1.712, "506679", FER, 12)
                    self.art.fut(
                        q - Y * 0.137,
                        q - Y * 0.116,
                        1.246,
                        1.33,
                        "e4ad6f" if i % 5 == 1 else "83bacd",
                        LAMPE,
                        12,
                    )
                    for j in range(6):
                        n = radial(j * pi / 6)
                        self.art.poutre(
                            q + n * 1.287 - Y * 0.183,
                            q - n * 1.287 - Y * 0.183,
                            0.061,
                            "855b44",
                            CUIVRE,
                        )
            else:
                for j in range(7):
                    a = j * 2.128 + i
                    q = self.point(x + w * 0.377 * cos(a), z + profondeur * 0.357 * sin(a))
                    if self.libre(q.x, q.z, 2.1):
                        self.poser(
                            "Crete" + str(j % 3),
                            q - Y * 0.064,
                            -a,
                            (0.72, 0.413, 0.567),
                        )
                        self.poser("Fronde" + str(j % 2), q + 0.264 * Z, a, 0.942)

    def fabriquer(self):
        rives, normales = self.parois()
        self.marches()
        self.issues()
        if self.p.naturel:
            self.concretions(rives, normales)
            self.percee()
            from passages_calcaire import galerie

            galerie(self, rives, normales)
        else:
            self.architecture(rives)
            self.sculptures(rives)
            if self.p.tour:
                from passages_tour import galerie

                galerie(self)
            else:
                from passages_medai import nervures

                nervures(self)


def main():
    from passages_motifs import motifs

    mat = preparer()
    modeles = motifs()
    lots = {"motifs": [m.finir(mat) for m in modeles]}
    d = {"format": "aincrad.passages/1", "lieux": {}}
    for p in plans():
        g = Galerie(p)
        g.fabriquer()
        assert set(g.info["motifs"]) <= {m.nom for m in modeles}
        lots[p.nom.lower()] = [o.finir(mat) for o in g.objets if o.faces]
        d["lieux"][p.nom] = g.info
        print(
            p.nom,
            "faces",
            sum(len(o.faces) for o in g.objets),
            "poses",
            sum(map(len, g.info["motifs"].values())),
        )
    livrer("Passages", "passages", lots, (-283, 1654, 11), 79.0, ("Contacts",))
    sortie = Path(sys.argv[sys.argv.index("--") + 1]) if "--" in sys.argv else ROOT
    monde = sortie / "jeu/monde"
    monde.mkdir(parents=True, exist_ok=True)
    (monde / "passages.json").write_text(
        json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
