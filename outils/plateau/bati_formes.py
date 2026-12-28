"""Formes de l'architecture du plateau. Repère des volumes d'Horunka, Y vertical.

Les sous-ensembles pivotent autour de leur propre seuil. Le lot final possède
un seul repère de pose pour ses trois maillages, y compris les ornements.
"""

from contextlib import contextmanager
from math import cos, sin, tau, pi, hypot, ceil
from random import Random

from maillage import (
    Lot,
    V,
    melange,
    PLEIN,
    TUILE,
    ARDOISE,
    BOIS,
    BLOC,
    CHAUX,
    GRÈS,
    VITRE,
    LAITON,
    LAMPE,
    ÉTOFFE,
    FER,
    ÉMAIL,
)
from maisons import PALETTE

CALCAIRE = "ecd5af"
IVOIRE = "fff4d7"
ASSISE = "a1927f"
OMBRE = "453740"
BLEU = "41758c"
FER_NOIR = "394457"
OR = "eaba62"
BRONZE = "a47742"
CHENE = "995d3a"
NOYER = "6a4130"
ACAJOU = "7e3929"
CHATAIGNE = "b4774a"
EAU = "5ba1a5"


class Facade(Lot):
    def __init__(self, nom, groupe):
        super().__init__(nom, groupe=groupe)
        self.code, niveau = nom.rsplit("_", 1)
        self.lod = int(niveau)
        self.pres = self.lod == 0
        self.lisible = self.lod < 2
        self.r = Random("Aincrad001/" + self.code)
        self.base = None

    def _orienter(self, vector):
        c, s, _ = self.base
        return V((c * vector[0] - s * vector[2], vector[1], s * vector[0] + c * vector[2]))

    @contextmanager
    def repere(self, x=0.0, y=0.0, z=0.0, a=0.0):
        """Échelle métrique inchangée, origine sur le seuil ou l'axe de la pièce."""
        avant = self.base
        c, s = cos(a), sin(a)
        o = V((x, y, z))
        if avant:
            o = self._orienter(o) + avant[2]
            c, s = avant[0] * c - avant[1] * s, avant[1] * c + avant[0] * s
        self.base = (c, s, o)
        try:
            yield
        finally:
            self.base = avant

    def face(self, points, teinte="ffffff", mat=PLEIN, uv=None, vent=0.0, tons=None, normales=None):
        if self.base:
            o = self.base[2]
            points = [self._orienter(p) + o for p in points]
            if normales:
                normales = [self._orienter(v) for v in normales]
        super().face(points, teinte, mat, uv, vent, tons, normales)
        if mat == VITRE and self.uv2[-1][1] > -3.0:
            # Un même indice aux quatre coins évite un changement de décor
            # au milieu d'une vitre. Les petits carreaux opaques (5) et les
            # vitraux en émail gardent leur traitement indépendant.
            n = len(points)
            x, y, z = (sum(q[i] for q in points) / n for i in range(3))
            seuil = {"Armes": 8, "Boutique": 9, "Occasion": 10, "Auberge": 11,
                     "Ferme": 12, "Grange": 12, "Ecurie": 12, "Remise": 12, "Remise1": 12, "Cabane": 12}
            usage = 7 if y > 3.64 else seuil.get(self.code, 6)
            variation = (round(17 * x + 23 * z + 11 * y) % 16) / 32
            self.uv2[-n:] = [(VITRE, 1.0 - usage - variation)] * n

    def echelle(self, pres, moyen, loin):
        return (pres, moyen, loin)[self.lod]

    def colonne(self, x, z, bas, haut, rayon, ton=CALCAIRE, mat=GRÈS, n=None):
        n = n or self.echelle(16, 10, 7)
        rf = rayon * 0.79
        self.fut((x, bas, z), (x, haut, z), rayon, rf, ton, mat, n, nuance=0.036)
        if self.lisible:
            for y, sgn in [(bas, 1), (haut, -1)]:
                h = min(rayon, (haut - bas) * 0.08)
                self.bloc((x, y + sgn * h * 0.14, z), (2.65 * rayon, h * 0.28, 2.65 * rayon), ton, mat)
                for k, r in enumerate([1.23, 1.08] if self.pres else [1.18]):
                    self.fut(
                        (x, y + sgn * (0.26 + k * 0.26) * h, z),
                        (x, y + sgn * (0.55 + k * 0.26) * h, z),
                        rayon * r,
                        rayon * (r - 0.05),
                        melange(ton, 1.035 - 0.085 * k),
                        mat,
                        n,
                    )
                if self.pres:
                    self.fut(
                        (x, y + sgn * 0.83 * h, z),
                        (x, y + sgn * 0.98 * h, z),
                        rayon * 1.04,
                        rayon,
                        OR,
                        LAITON,
                        n,
                    )

    def couronne(self, x, y, z, r, h, ton=CALCAIRE, mat=GRÈS, n=None):
        self.fut((x, y - h * 0.5, z), (x, y + h * 0.5, z), r, r, ton, mat, n or self.echelle(32, 18, 12))

    def moulure(self, x, y, z, r, h, ton=CALCAIRE, mat=GRÈS, n=None):
        n = n or self.echelle(32, 18, 12)
        for k, a, b in [(-0.4, 0.953, 1.0), (0, 1.0, 1.0), (0.4, 1.0, 0.956)] if self.pres else [(0, 1.0, 1.0)]:
            t = h * (0.2 if self.pres and k else 0.6 if self.pres else 1.0)
            self.fut(
                (x, y + k * h - t * 0.5, z),
                (x, y + k * h + t * 0.5, z),
                r * a,
                r * b,
                melange(ton, 1 + k * 0.215),
                mat,
                n,
                cap=not self.pres or k != 0,
            )

    def dome(self, x, y, z, r, h, ton=FER_NOIR, mat=FER, n=None, ribs=True):
        """Profil de coupole par sections décroissantes, avec nervures de couverture."""
        n = n or self.echelle(48, 32, 20)
        rangs = self.echelle(12, 7, 5)
        for i in range(rangs):
            a = pi * 0.5 * i / rangs
            b = pi * 0.5 * (i + 1) / rangs
            self.fut(
                (x, y + h * sin(a), z),
                (x, y + h * sin(b), z),
                r * cos(a),
                r * cos(b),
                ton,
                mat,
                n,
                cap=False,
                nuance=0.038,
            )
        if (self.lisible or self.code == "Palais") and ribs:
            nb = self.echelle(24, 16, 12) if self.code == "Palais" else self.echelle(16, 8, 4)
            for i in range(nb):
                a = tau * i / nb
                points = []
                for j in range(rangs + 1):
                    b = pi * 0.5 * j / rangs
                    points.append((x + r * cos(a) * cos(b), y + h * sin(b), z + r * sin(a) * cos(b)))
                self.courbe(
                    points,
                    max(0.055, 0.021 * r if self.code == "Palais" else 0.014 * r),
                    "97a8b7" if self.code == "Palais" else melange(ton, 1.48),
                    mat,
                    n=6 if self.pres else 4,
                )
        self.moulure(x, y, z, r * 1.038, max(0.24, r * 0.087), melange(ton, 1.8), mat, n)
        if self.lisible:
            self.moulure(x, y + h, z, r * 0.12, max(0.22, r * 0.05), OR, LAITON, 12)

    def fleche(self, x, y, z, r, h, teinte="rouge", n=None):
        mat, ton, bord = PALETTE[teinte]
        n = n or self.echelle(28, 16, 10)
        m = self.echelle(9, 4, 2)

        def profil(q):
            return r * ((1 - q) ** 1.39 * 0.62 + (1.0 - q) * 0.38)

        for i in range(m):
            a = i / m
            b = (i + 1) / m
            self.fut(
                (x, y + h * a, z),
                (x, y + h * b, z),
                profil(a),
                profil(b),
                ton,
                mat,
                n,
                cap=i == 0,
                nuance=0.066,
            )
            if self.pres and (i % 2 == 0 or i < 4):
                self.couronne(
                    x,
                    y + a * h - 0.018,
                    z,
                    profil(a) * 1.012,
                    max(0.055, h * 0.007),
                    bord,
                    TUILE if mat == TUILE else ARDOISE,
                    n,
                )
        self.couronne(x, y - 0.05, z, r * 1.014, max(0.15, 0.024 * h), bord, BOIS, n)
        if self.lisible:
            self.fut((x, y + h * 0.949, z), (x, y + h * 1.045, z), r * 0.043, r * 0.009, OR, LAITON, 10)
            self.boule((x, y + h, z), (r * 0.05,) * 3, OR, LAITON, 10, 5)

    def toit(self, largeur, d, haut, montee, tons="rouge", coupe=0.0, tuiles=True):
        """Couverture à deux pans ou à croupes. Les pureaux changent le profil des versants."""
        mat, teinte, bord = PALETTE[tons] if isinstance(tons, str) else tons
        x, z, faîte = largeur * 0.5, d * 0.5, largeur * 0.5 - coupe
        if faîte <= 0 or montee <= 0:
            raise ValueError(f"{self.nom}: dimensions de faîte incompatibles")
        for signe in (-1, 1):
            u, v = x * signe, z * signe
            sommet = faîte * signe
            pente = hypot(z, montee)
            # L'orientation des UV du faîte au chéneau reste stable entre les trois relais.
            self.face(
                [(-u, haut, v), (u, haut, v), (sommet, haut + montee, 0), (-sommet, haut + montee, 0)],
                teinte,
                mat,
                [
                    (0, pente / 2.45),
                    (largeur / 2.9, pente / 2.45),
                    ((largeur - coupe) / 2.9, 0),
                    (coupe / 2.9, 0),
                ],
            )
            self.face(
                [(u, haut, v), (u, haut, -v), (sommet, haut + montee, 0)],
                teinte if coupe else "f4e3bd",
                mat if coupe else CHAUX,
            )
            if self.lisible:
                self.poutre((-x, haut - 0.06, v), (x, haut - 0.06, v), 0.205, NOYER, BOIS, 0.18)
                for bout in (-x, x):
                    self.poutre((bout, haut, v), (bout * faîte / x, haut + montee, 0), 0.134, bord, BOIS)
            if self.pres and tuiles and largeur <= 55:
                # Débord de chaque rang. Une ligne d'ombre et des retombées
                # irrégulières à la rive évitent une couverture parfaitement lisse.
                nb = min(26, max(5, ceil(pente / 0.392)))
                for j in range(nb):
                    t = j / nb
                    hauteur = haut + montee * t
                    w = x - coupe * t
                    face = v * (1 - t)
                    c = melange(teinte, 0.899 + 0.065 * cos(j * 131.41))
                    self.face(
                        [
                            (-w, hauteur, face),
                            (w, hauteur, face),
                            (w, hauteur + 0.045, face),
                            (-w, hauteur + 0.045, face),
                        ],
                        c,
                        mat,
                        [(0, 0.05), (w / 1.45, 0.05), (w / 1.45, 0), (0, 0)],
                    )
                    self.face(
                        [
                            (-w, hauteur + 0.045, face),
                            (w, hauteur + 0.045, face),
                            (w - coupe / nb, hauteur + montee / nb, face - v / nb),
                            (-w + coupe / nb, hauteur + montee / nb, face - v / nb),
                        ],
                        melange(teinte, 1.0 + 0.037 * cos(j * 72.56)),
                        mat,
                        [
                            ((x - w) / 2.9, (1 - t) * pente / 2.45),
                            ((x + w) / 2.9, (1 - t) * pente / 2.45),
                            ((x + w - coupe / nb) / 2.9, (1 - t - 1 / nb) * pente / 2.45),
                            ((x - w + coupe / nb) / 2.9, (1 - t - 1 / nb) * pente / 2.45),
                        ],
                    )
                for j in range(int(largeur / 0.344)):
                    u = -x + 0.172 + j * 0.344
                    self.bloc(
                        (u, haut - 0.037 + 0.023 * sin(j * 6.38), v + signe * 0.046),
                        (0.33, 0.096, 0.138),
                        melange(bord, 0.91 + 0.139 * cos(j * 7.31)),
                        mat,
                    )
                consoles = max(2, ceil(largeur / 1.94))
                for i in range(consoles):
                    a = -x + 0.817 + (largeur - 1.634) * i / (consoles - 1)
                    self.poutre(
                        (a, haut - 0.66, v - signe * 0.87),
                        (a, haut - 0.117, v - signe * 0.134),
                        0.14,
                        CHENE,
                        BOIS,
                    )
        self.face([(-x, haut, -z), (x, haut, -z), (x, haut, z), (-x, haut, z)], OMBRE, BOIS)
        if self.lisible:
            self.fut(
                (-faîte - 0.12, haut + montee, 0),
                (faîte + 0.12, haut + montee, 0),
                0.16,
                0.16,
                bord,
                mat,
                9 if self.pres else 5,
                nuance=0.13,
            )

    def arc(self, x, y, z, r, clef, prof, ton=CALCAIRE, mat=GRÈS, ovale=1.0, segments=None):
        """Voussoirs d'une arche ouverte sur deux faces. Y est la ligne de naissance."""
        n = segments or self.echelle(23, 13, 7)
        for i in range(n):
            a = pi * i / n
            b = pi * (i + 1) / n
            ro = r + clef * (1.145 if abs(2 * i + 1 - n) < 1.02 else 1.0)
            teinte = melange(ton, 0.942 + 0.057 * cos(i * 12.713) + 0.039 * sin(i * 7.72))

            def anneau(v):
                return [
                    (x + cos(t) * u, y + sin(t) * u * ovale, z + v)
                    for t, u in ((a, r), (a, ro), (b, ro), (b, r))
                ]

            devant, derriere = anneau(prof * 0.5), anneau(-prof * 0.5)
            self.face(devant, teinte, mat)
            self.face(derriere[::-1], teinte, mat)
            for k in (0, 1, 2, 3) if self.pres else (1, 3):
                j = (k + 1) % 4
                self.face(
                    [derriere[k], derriere[j], devant[j], devant[k]],
                    melange(teinte, 0.71 if k == 3 else 0.92),
                    mat,
                )

    def voute(self, largeur, base, r, volee, sommet, d, ton=CALCAIRE, mat=BLOC, pied=-1.7):
        """Mur complet dans lequel l'arche reste libre. Le volume de marche passe sous l'intrados."""
        n = self.echelle(28, 18, 12)
        for k in (-1, 1):
            self.bloc(
                (k * (largeur * 0.25 + r * 0.5), (sommet + pied) / 2, 0),
                (largeur * 0.5 - r, sommet - pied, d),
                ton,
                mat,
            )
        h = d * 0.5
        for i in range(n):
            a = pi * i / n
            b = pi * (i + 1) / n
            x0, x1 = cos(a) * r, cos(b) * r
            y0, y1 = base + sin(a) * volee, base + sin(b) * volee
            for k in (-1, 1):
                # La face côté plaine et celle côté ville regardent chacune
                # vers l'extérieur. Les UV restent calés sur les assises.
                parement = [(x1, y1, h * k), (x0, y0, h * k), (x0, sommet, h * k), (x1, sommet, h * k)][::k]
                self.face(
                    parement,
                    ton,
                    mat,
                    [(x / 3.4, -y / 2.05) for x, y, _ in parement],
                )
            self.face([(x0, y0, h), (x1, y1, h), (x1, y1, -h), (x0, y0, -h)], melange(ton, 0.619), mat)
        self.face([(-r, sommet, h), (r, sommet, h), (r, sommet, -h), (-r, sommet, -h)], ton, mat)
        if self.lisible:
            for k in (-1, 1):
                self.arc(
                    0,
                    base,
                    h * k,
                    r * 0.99,
                    min(r * 0.19, 0.39 * (largeur - 2 * r)),
                    0.51,
                    IVOIRE if mat == BLOC else ton,
                    GRÈS,
                    volee / r,
                )

    def disque(self, x, y, z, r, ton, mat=PLEIN, n=24, h=0.08):
        self.fut((x, y, z - h * 0.5), (x, y, z + h * 0.5), r, r, ton, mat, n)

    def rosace(self, x, y, z, r, dominante=BLEU):
        """Vitrail radial et cerclages ajourés en relief sur le pignon."""
        self.disque(x, y, z, r * 1.125, ASSISE, GRÈS, 32, 0.24)
        self.disque(x, y, z + 0.111, r * 1.034, IVOIRE, GRÈS, 32, 0.161)
        self.disque(x, y, z + 0.214, r, OMBRE, FER, 32, 0.064)
        if not self.lisible:
            return
        nb = 12
        for i in range(nb):
            a = tau * i / nb
            teinte = [dominante, "72adab", "905682", "d09b65", "6fa5cd", "a6445f"][i % 6]
            self.disque(
                x + r * 0.663 * cos(a),
                y + r * 0.663 * sin(a),
                z + 0.271,
                0.161 * r,
                teinte,
                FER if i % 2 else LAITON,
                12,
                0.04,
            )
            self.face(
                [
                    (x + r * rr * cos(a + da), y + r * rr * sin(a + da), z + 0.259)
                    for rr, da in ((0.09, 0), (0.38, -0.214), (0.54, 0), (0.38, 0.214))
                ],
                teinte,
                PLEIN,
            )
            if self.pres:
                self.poutre(
                    (x, y, z + 0.28),
                    (x + r * 0.98 * cos(a + pi / 12), y + r * 0.98 * sin(a + pi / 12), z + 0.28),
                    r * 0.029,
                    CALCAIRE,
                    GRÈS,
                )
                self.disque(x + r * 0.898 * cos(a), y + r * 0.898 * sin(a), z + 0.27, r * 0.045, OR, LAITON, 8)
        self.disque(x, y, z + 0.32, r * 0.161, OR, LAITON, 15)
        self.disque(x, y, z + 0.38, r * 0.116, "ad4451", PLEIN, 15)

    def lanterne(self, x, y, z, k=1.0):
        """Verre et cage de métal, uniquement sur les façades proches."""
        if not self.pres:
            return
        with self.repere(x, y, z):
            self.bloc((0, k * 0.46, k * 0.25), (0.064 * k, 0.063 * k, 0.66 * k), FER_NOIR, FER)
            self.fut(
                (0, -0.18 * k, 0.52 * k), (0, 0.22 * k, 0.52 * k), 0.125 * k, 0.164 * k, "ffce82", LAMPE, 6
            )
            for i in range(4):
                a = tau * i / 4
                self.poutre(
                    (0.12 * k * cos(a), -0.19 * k, k * (0.52 + 0.12 * sin(a))),
                    (0.146 * k * cos(a), 0.22 * k, k * (0.52 + 0.146 * sin(a))),
                    0.023 * k,
                    FER_NOIR,
                    FER,
                )
            self.fut((0, 0.22 * k, 0.52 * k), (0, 0.38 * k, 0.52 * k), 0.231 * k, 0.052 * k, FER_NOIR, FER, 8)
            self.fut(
                (0, -0.246 * k, 0.52 * k), (0, -0.17 * k, 0.52 * k), 0.088 * k, 0.16 * k, BRONZE, LAITON, 8
            )
            self.fut((0, 0.346 * k, 0.52 * k), (0, 0.46 * k, 0.52 * k), 0.024 * k, 0.024 * k, FER_NOIR, FER, 6)

    def banniere(self, x, y, z, largeur, h, ton="ab4038"):
        """Étoffe au vent sur une tringle ancrée dans la pierre."""
        self.poutre((x - largeur * 0.64, y, z), (x + largeur * 0.64, y, z), largeur * 0.052, BRONZE, LAITON)
        if self.pres:
            for s in (-1, 1):
                self.poutre(
                    (x + s * largeur * 0.5, y, z - 0.62),
                    (x + s * largeur * 0.5, y, z),
                    largeur * 0.047,
                    BRONZE,
                    LAITON,
                )
                self.boule((x + s * largeur * 0.65, y, z), (largeur * 0.06,) * 3, OR, LAITON, 8, 4)
        n = self.echelle(12, 6, 2)
        m = self.echelle(15, 6, 2)

        def point(i, j):
            a, b = i / n, j / m
            u = a - 0.5
            v = 1 - abs(u) * 0.23
            return (x + u * largeur, y - v * b * h, z + largeur * (0.013 + 0.033 * b) * sin(11 * a + 1.73 * b))

        for i in range(n):
            for j in range(m):
                pts = ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))
                trait = n > 3 and (i in (0, n - 1) or j in (1, m - 1))
                motif = abs((i + 0.5) / n - 0.5) + abs((j + 0.5) / m - 0.448) < 0.185
                self.face(
                    [point(u, v) for u, v in pts],
                    OR if trait else IVOIRE if motif else ton,
                    ÉTOFFE,
                    [(u / n, v / m) for u, v in pts],
                    [(v / m) ** 1.6 * largeur * 0.175 for u, v in pts],
                )

    def baie(self, x, y, z, largeur, h, volet=None, barres=False, arc=False):
        """Fenêtre, vitrage en retrait, traverse, appui, volets ou grille."""
        couleur = NOYER if volet else ASSISE
        self.bloc((x, y, z + 0.046), (largeur + 0.19, h + 0.18, 0.135), couleur, BOIS if volet else GRÈS)
        # Le shader VITRE sélectionne des intérieurs d'habitation. À l'église,
        # au beffroi et à l'oratoire, la surface colorée garde ses propres reflets.
        coloree = self.code in ("Oratoire", "Eglise", "Basilique", "Horloge")
        self.panneau(
            (x, y, z + 0.125),
            (largeur, 0, 0),
            (0, h, 0),
            "4d849b" if coloree else "6ea1b7",
            ÉMAIL if coloree else VITRE,
        )
        if not self.pres:
            return
        self.bloc((x, y - h * 0.5 - 0.091, z + 0.092), (largeur + 0.36, 0.15, 0.41), CALCAIRE, GRÈS)
        self.bloc(
            (x, y + h * 0.5 + 0.092, z + 0.123),
            (largeur + 0.265, 0.128, 0.295),
            couleur,
            BOIS if volet else GRÈS,
        )
        esp = 0.054 if barres else 0.072
        nb = 6 if barres else 2
        for i in range(1, nb):
            self.bloc(
                (x - largeur * 0.5 + largeur * i / nb, y, z + 0.169),
                (esp, h, 0.072),
                FER_NOIR if barres else couleur,
                FER if barres else BOIS,
            )
        self.bloc((x, y + h * 0.088, z + 0.172), (largeur, 0.067, 0.072), couleur, BOIS)
        if arc:
            self.arc(x, y + h * 0.5 + 0.13, z + 0.068, largeur * 0.53, 0.13, 0.273, CALCAIRE, GRÈS, 0.52, 9)
        if volet:
            for signe in (-1, 1):
                decal = signe * (largeur * 0.69 + 0.168)
                self.bloc((x + decal, y, z + 0.131), (largeur * 0.38, h, 0.095), volet, BOIS)
                for f in (-0.34, 0.34):
                    self.bloc((x + decal, y + f * h, z + 0.185), (largeur * 0.42, 0.068, 0.039), NOYER, BOIS)

    def vantaux(self, x, z, largeur, h, teinte=CHENE, cerne=CALCAIRE, haut=0.0, ogive=False):
        """Deux battants marquetés contre le volume de façade, poignée et ferrures."""
        with self.repere(x, haut, z):
            self.bloc((0, h * 0.5 - 0.18, 0.057), (largeur + 0.39, h + 0.62, 0.177), OMBRE, BOIS)
            for s in (-1, 1):
                self.bloc(
                    (s * (largeur * 0.5 + 0.13), h * 0.5 - 0.13, 0.12), (0.23, h + 0.72, 0.36), cerne, GRÈS
                )
            self.bloc((0, h + 0.191, 0.138), (largeur + 0.65, 0.28, 0.45), cerne, GRÈS)
            if ogive:
                self.arc(0, h + 0.186, 0.124, largeur * 0.5 + 0.04, 0.193, 0.415, cerne, GRÈS, 1.36)
                self.disque(0, h + largeur * 0.281, 0.125, largeur * 0.202, OR, LAITON, 14, 0.18)
            if not self.pres:
                self.bloc((0, h * 0.5, 0.172), (largeur, h, 0.099), teinte, BOIS)
                return
            n = max(8, 2 * ceil(largeur * 1.12))
            for i in range(n):
                xx = largeur * (-0.5 + (i + 0.5) / n)
                self.bloc(
                    (xx, h * 0.5 - 0.113, 0.206),
                    (largeur * 0.973 / n, h + 0.226, 0.113),
                    melange(teinte, 0.917 + 0.097 * sin(i * 1.76)),
                    BOIS,
                )
            for s in (-1, 1):
                self.bloc((s * largeur * 0.249, h * 0.916, 0.269), (largeur * 0.491, 0.106, 0.08), NOYER, BOIS)
                self.bloc((s * largeur * 0.249, h * 0.093, 0.269), (largeur * 0.491, 0.143, 0.08), NOYER, BOIS)
                for t in (0.26, 0.744):
                    self.bloc((s * largeur * 0.34, h * t, 0.296), (largeur * 0.34, 0.079, 0.065), FER_NOIR, FER)
                    for i in range(3):
                        self.disque(s * largeur * (0.21 + 0.109 * i), h * t, 0.338, 0.028, OR, LAITON, 6, 0.037)
                self.disque(s * 0.141, min(1.13, h * 0.51), 0.32, 0.074, OR, LAITON, 10, 0.087)
