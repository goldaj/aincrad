"""Tour du deuxième plateau. Vingt volumes indépendants tirés de la carte 002 V1.

L012, L022 et L027 définissent l’enchaînement. Les décors, matériaux,
motifs de repos et distributions propres à chaque niveau sont originaux.
"""

from math import sin, cos, pi
from pathlib import Path
from random import Random
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ensembles_blender import preparer, livrer, ROOT, anneau, radial
from maillage import X, Y, Z, V, BLOC, BOIS, CUIVRE, GRÈS, LAITON, LAMPE, melange
from ascension_blender import Niveau, point
from labyrinthe_plan import niveaux
import entree_tour_002


def _masque(g):
    """Le porche est dessiné dans le repère d’Urbus, le vestibule dans celui du fût."""
    g.appuis = g.lot("AppuisPorche", "Contacts")
    porche = entree_tour_002.passage(g)
    for o in (g.appuis, porche.o):
        o.sommets = [(x - 2320.0, y + 8220.0, z) for x, y, z in o.sommets]
    seuil = point(g.p.axe[0])
    direction = point(g.p.entree)
    demi = entree_tour_002.U * 2.35
    a, b = seuil - demi, seuil + demi
    c, d = a + direction * 10, b + direction * 10
    ouest, coin, nord = [point(q) for q in g.p.raccord]
    # La voûte extérieure reprend la pente du ciel puis le plafond
    # de la galerie à 4,23 m. La salle aveugle voisine reste close.
    g.base.face([a, c, d, b], "6d8592", BLOC)
    g.base.face([c, ouest, coin, nord, d], "899ca3", BLOC)
    g.base.face(
        [c + Y * 4.6, d + Y * 4.6, nord + Y * 4.23, coin + Y * 4.23, ouest + Y * 4.23],
        "4f6577",
        GRÈS,
    )
    for p, q in [(c, ouest), (d, nord)]:
        g.base.face([p, q, q + Y * 4.23, p + Y * 4.6], "344963", GRÈS)
        for h, ep in [(0.24, 0.41), (0.56, 0.062), (3.897, 0.18)]:
            g.decor.poutre(
                p + Y * h,
                q + Y * h,
                ep,
                g.metal if ep < 0.2 else "646b73",
                LAITON if ep < 0.2 else GRÈS,
                0.182,
            )
    # À la première travée, retrouver le rythme et la largeur du pavage du 002.
    for j in range(12):
        t = seuil + direction * (j * 2.55 + 0.72)
        for s in (-1, 1):
            t0 = t + Y * 0.018 + demi * (s * 0.8)
            g.decor.poutre(t0, t0 + direction * 2.55, 0.026, g.metal, LAITON, 0.053)
        if j in (1, 4, 8, 11):
            g.eclairer(t + Y * 3.061, "ffe5ac" if j == 1 else g.col, 8.12, 2.1)
    g.eclairer(seuil + Y * 2.551, "d5f7ff", 6.37, 2.678)
    # Le seuil constitue la sortie du volume en sens inverse.
    g.appuis.face([a, b, b + Y * 4.6, a + Y * 4.6])
    g.jour = g.lot("IssuesPorche")
    g.jour.face([a, b, b + Y * 4.6, a + Y * 4.6], "eedcaa", LAMPE)


class Labyrinthe(Niveau):
    def __init__(self, p):
        super().__init__(p)
        self.r = Random(170423 + 223 * p.n)

    def porte(self, q, n, numero, haut):
        if not numero:
            return
        if not haut:
            # La pièce basse du dernier palier est large de 13 m.
            # L'axe et le point de bascule restent à la position V1.
            piece = next((m for m in self.p.pieces if m[4] == "down"), None)
            if piece is not None:
                dim = piece[2] if abs(n.x) > 0.5 else piece[3]
                q = q + n * max(0.0, 7.622 - dim * 0.5)
        super().porte(q, n, numero, haut)

    def pilier_montee(self, axe, cote):
        # Conserver deux passages latéraux sous les tribunes, jusque dans
        # les salles qui ont une bifurcation de chaque côté de la volée.
        return super().pilier_montee(axe, cote) + point(self.p.sortie) * 3.997

    def special(self, q):
        if self.p.n == 1 and (q - point(self.p.axe[1])).length < 10.72:
            return True
        return super().special(q)

    def poser(self, nom, q, angle=0.0, taille=1.0):
        if nom.startswith("Signature"):
            _reliquaire(self, q, angle)
        else:
            super().poser(nom, q, angle, taille)

    def fabriquer(self):
        if self.p.n == 20:
            from anneau_002 import installer

            installer(self)
        else:
            self.coque()
            if self.p.n == 1:
                _masque(self)
            self.axes()
            self.repos()
            self.escalier()
        return self


def _reliquaire(g, p, angle):
    """Petits cabinets arrêtés aux haltes. Deux lectures d'un même signe par salle."""
    o = g.decor
    n = g.p.n
    metal = g.metal
    bois = "73503a" if n % 2 else "59423c"
    a = V((cos(angle), 0, sin(angle)))
    b = a.cross(Y)
    axes = (a, Y, b)

    def pt(x, h, z=0):
        return p + a * x + Y * h + b * z

    for y, h, rayon, ton in [
        (0.0, 0.176, 1.02, "454654"),
        (0.176, 0.25, 0.944, metal),
        (0.25, 0.57, 0.826, g.ton),
        (0.57, 0.646, 0.865, metal),
    ]:
        o.fut(
            p + Y * y,
            p + Y * h,
            rayon,
            rayon * 0.96,
            ton,
            GRÈS if ton != metal else LAITON,
            8,
        )
    for j in range(8):
        u = radial(j * pi * 0.25)
        o.boule(p + u * 0.802 + Y * 0.418, (0.069, 0.112, 0.069), g.col, LAMPE, 7, 4)
    if n in (1, 4, 12, 15, 17):
        for s in [-1, 1]:
            pts = [
                pt(s * x, h, d)
                for x, h, d in (
                    (0.09, 0.61, 0.0),
                    (0.354, 0.89, 0.09),
                    (0.628, 1.28, 0.133),
                    (0.647, 1.77, 0.0),
                    (0.518, 2.13, -0.084),
                    (0.388, 2.36, 0.0),
                )
            ]
            o.courbe(
                pts,
                [0.225, 0.249, 0.174, 0.133, 0.071, 0.008],
                "e6c691" if n == 1 else bois,
                BOIS,
                n=11,
                lisser=True,
            )
            for i in range(1, 5):
                o.fut(
                    pts[i],
                    pts[i].lerp(pts[i + 1], 0.17),
                    0.283 - 0.048 * i,
                    0.272 - 0.048 * i,
                    metal,
                    LAITON,
                    10,
                )
                if n != 1:
                    for m in (-1, 1):
                        t = pts[i] + a * (s * m * 0.219) + Y * 0.145
                        o.fut(pts[i], t, 0.037, 0.008, "74966b", BOIS)
                        o.boule(
                            t,
                            (0.137, 0.128, 0.088),
                            g.col if n == 17 else "84bc76",
                            CUIVRE,
                            7,
                            4,
                        )
        o.boule(pt(0, 1.155), (0.218, 0.395, 0.218), g.col, LAMPE, 12, 7)
    elif n in (2, 7, 9, 14):
        # Coupes et amphores au tour, montures ajourées.
        anneaux = {
            2: [0.41, 0.331, 0.113, 0.296, 0.613, 0.739],
            7: [0.67, 0.536, 0.42, 0.396, 0.346, 0.114],
            9: [0.724, 0.288, 0.425, 0.386, 0.168, 0.424],
            14: [0.3, 0.572, 0.71, 0.37, 0.183, 0.263],
        }[n]
        for j, (u, v) in enumerate(zip(anneaux, anneaux[1:])):
            q = pt(0, 0.64 + j * 0.29)
            o.fut(q, q + Y * 0.292, u, v, metal if n == 7 else g.ton, CUIVRE, 20)
            anneau(o, q, X, Z, u, 0.025, metal, LAITON, 20)
        anneau(o, pt(0, 2.088), X, Z, anneaux[-1], 0.046, g.col, LAMPE, 20)
        if n == 14:
            for s in (-1, 1):
                anneau(o, pt(0.51 * s, 1.605), a, Y, 0.242, 0.051, metal, CUIVRE, 16)
    elif n in (3, 5, 6, 8, 13, 16, 19):
        for u in (-0.641, 0.641):
            o.fut(pt(u, 0.635), pt(u, 2.162), 0.144, 0.071, "a79163", LAITON, 9)
            o.boule(pt(u, 2.18), (0.135, 0.174, 0.135), g.col, LAMPE, 8, 6)
        o.poutre(pt(-0.773, 2.07), pt(0.773, 2.07), 0.13, bois, BOIS)
        for i in range(2 + n % 3):
            phi = 0.036 * n + i * 0.547
            anneau(
                o,
                pt(0, 1.433),
                a * cos(phi) + b * sin(phi),
                Y,
                0.54 - 0.042 * i,
                0.048 if n != 6 else 0.069,
                metal,
                LAITON,
                24,
            )
        if n == 13:
            o.fut(pt(0, 2.07), pt(-0.218, 1.07), 0.031, 0.039, metal, LAITON)
        o.boule(
            pt(-0.218 if n == 13 else 0.0, 1.07 if n == 13 else 1.422),
            (0.238, 0.174 + n % 5 * 0.04, 0.118),
            g.col,
            LAMPE,
            8 + n,
            6,
        )
    else:
        o.bloc(pt(0, 1.51, -0.08), (1.28, 1.676, 0.186), bois, BOIS, axes)
        for j in range(9):
            u = (j - 4) * 0.141
            h = 0.31 + 0.281 * cos(j * 0.727 + n)
            o.bloc(
                pt(u, 1.45 + h * 0.333, 0.057),
                (0.143, 1.198 + h * 0.57, 0.085),
                melange(g.ton, 0.722 + 0.194 * (j % 3)),
                BLOC,
                axes,
            )
            o.bloc(pt(u, 1.424 + h, 0.115), (0.112, 0.131, 0.048), metal, LAITON, axes)
        anneau(o, pt(0, 1.438, 0.151), a, Y, 0.332, 0.033, g.col, LAMPE, 24)
        o.boule(pt(0, 1.438, 0.155), (0.134, 0.119, 0.134), metal, LAITON, 9, 6)


def main():
    mat = preparer()
    lots = {}
    d = {"format": "aincrad.labyrinthe/1", "niveaux": {}}
    for p in niveaux():
        g = Labyrinthe(p).fabriquer()
        d["niveaux"][str(p.n)] = g.d
        lots[p.id] = [o.finir(mat) for o in g.objets if o.faces]
        print(p.id, p.titre, sum(map(len, g.d["motifs"].values())), "poses", flush=True)
        del g
    livrer(
        "Labyrinthe002", "labyrinthe", lots, (1320, -4270, 91.0), 148.0, ("Contacts",)
    )
    sortie = Path(sys.argv[sys.argv.index("--") + 1]) if "--" in sys.argv else ROOT
    monde = sortie / "jeu/monde"
    monde.mkdir(parents=True, exist_ok=True)
    (monde / "labyrinthe.json").write_text(
        json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
