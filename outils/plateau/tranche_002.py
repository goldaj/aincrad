"""Bord du deuxième plateau, en mètres locaux d’Urbus, sans appuis ni garde-fou.

Extrapolation du projet, d’après bord() dans cartes/002-v1/fabrication/sites.cjs.
Les six traits de l’atlas deviennent des filets sertis dans le fer. Le flanc
se termine sous la lèvre, sans ajout au plafond ni au socle du premier plateau.
"""

from bisect import bisect_right
from math import cos, sin, tau

CENTRE = 1000.0, 3950.0
RAYON = 4960.0
JOINT = 4942.5
SECTEURS = 380
COTES = SECTEURS * 4
PAS = tau / COTES
PAR_LOT = 5


def _xz(r, a):
    return CENTRE[0] + r * cos(a), CENTRE[1] + r * sin(a)


def _coupe(carte, a):
    # Le joint suit la corde exacte du polygone de sol, pas le cercle circonscrit.
    facteur = cos(PAS * 0.5) / cos(a % PAS - PAS * 0.5)
    mesures = []
    for i in range(4):
        r = (JOINT - 3.0 + i) * facteur
        mesures.append((r, carte.mesure(*_xz(r, a))))
    return mesures


def _coupes(carte):
    """Le dernier profil reprend exactement le premier, y compris au joint de lots."""
    angles, lignes = [0.0], [_coupe(carte, 0.0)]

    def ajouter(b, droite, milieu=None):
        a, gauche = angles[-1], lignes[-1]
        m = 0.5 * (a + b)
        milieu = milieu or _coupe(carte, m)
        q1 = _coupe(carte, (a + m) * 0.5)
        q3 = _coupe(carte, (m + b) * 0.5)
        erreur = max(
            abs(z[1] - (x[1] + y[1]) * 0.5)
            for u, v, w in (
                (gauche, droite, milieu),
                (gauche, milieu, q1),
                (milieu, droite, q3),
            )
            for x, y, z in zip(u, v, w)
        )
        if erreur > 0.034 and (b - a) * JOINT > 0.10:
            ajouter(m, milieu, q1)
            ajouter(b, droite, q3)
        else:
            angles.append(b)
            lignes.append(droite)

    for i in range(1, 2 * COTES):
        a = i * (PAS * 0.5)
        ajouter(a, _coupe(carte, a))
    ajouter(tau, lignes[0])
    return angles, lignes


# Chaque teinte s’applique au pan venant du point précédent. La saignée
# sous le nez de rive reste sombre et la sous-face rentre vers le terrain.
# Les six traits de 20, 17, 13, 8, 5 et 3 m sont centrés à R−9.
_PROFIL = (
    (4957.45, -5.70, "273948"),
    (4959.88, -4.85, "344654"),
    (4959.88, -1.65, "344654"),
    (4959.40, -1.39, "1c303c"),
    (4959.40, -0.78, "425e67"),
    (4959.88, -0.62, "b59362"),
    (4959.88, 0.08, "344654"),
    (4959.50, 0.28, "45637a"),
    (4957.50, 0.32, "a1a99e"),
    (4955.00, 0.36, "426176"),
    (4953.50, 0.38, "9f9784"),
    (4952.50, 0.49, "ffdea4"),
    (4951.95, 0.42, "4f5b62"),
    (4950.05, 0.42, "394857"),
    (4949.50, 0.49, "4f5b62"),
    (4948.50, 0.38, "ffdea4"),
    (4947.00, 0.36, "9f9784"),
    (4944.50, 0.32, "426176"),
)
_TEINTES = (
    "263944",
    "293e4b",
    *(couleur for _, _, couleur in _PROFIL),
    "a1a99e",
    "344654",
    "536f79",
    "95a49e",
)


def _profil(a, mesures):
    def point(r, h):
        x, z = _xz(r, a)
        return x, h, z

    ri, hi = mesures[0]
    re, he = mesures[-1]
    return [
        point(ri, hi - 2.5),
        point(re, he - 4.5),
        *(point(r, he + dh) for r, dh, _ in _PROFIL),
        *(point(r, h + 0.225) for r, h in reversed(mesures)),
    ]


def _angle(j):
    return j * tau / SECTEURS + sin(j * 0.37) * 0.0004


def _levre(carte, lot, pan, ton, metal):
    # La lèvre passe à 22,5 cm du sol. Au pied des falaises, un simple
    # quadrilatère peut recouper la diagonale du terrain. Reprendre chaque
    # arête par le même test depuis les deux faces qui la partagent.
    def milieu(a, b):
        x, z = (a[0] + b[0]) * 0.5, (a[2] + b[2]) * 0.5
        w = carte.mesure(x, z) + 0.225
        if abs(w - (a[1] + b[1]) * 0.5) > 0.037:
            return x, w, z
        if abs(a[1] - b[1]) > 0.024 or abs(a[0] - b[0]) + abs(a[2] - b[2]) > 1.15:
            for x0, y0, z0 in (a, b):
                sol = carte.mesure((x + x0) * 0.5, (z + z0) * 0.5)
                if abs(sol + 0.225 - (y0 + w) * 0.5) > 0.038:
                    return x, w, z

    def triangle(a, b, c, niveau=0):
        m, n, p = milieu(a, b), milieu(b, c), milieu(c, a)
        if not (m or n or p) or niveau >= 10:
            lot.face([a, b, c], ton, metal)
            return
        if m and n and p:
            triangle(a, m, p, niveau + 1)
            triangle(b, n, m, niveau + 1)
            triangle(c, p, n, niveau + 1)
            triangle(m, n, p, niveau + 1)
            return
        # Placer la première subdivision en AB et laisser CA d’un seul tenant.
        while not m or p:
            a, b, c, m, n, p = b, c, a, n, p, m
        triangle(a, m, c, niveau + 1)
        if n:
            triangle(m, b, n, niveau + 1)
            triangle(m, n, c, niveau + 1)
        else:
            triangle(m, b, c, niveau + 1)

    a, b, c, d = pan
    if (
        any(milieu(pan[i - 1], p) for i, p in enumerate(pan))
        or milieu(a, c)
        or milieu(b, d)
    ):
        triangle(a, b, c)
        triangle(c, d, a)
    else:
        lot.face(pan, ton, metal)


class _Ferrures:
    """Dessiner en rayon et en distance tangentielle, sur la pente des bandes."""

    def __init__(self, lot, j, angles, lignes):
        self.lot = lot
        self.a = _angle(j)
        # Reprendre aussi les deux demi-baies qui se touchent à l’est.
        self.coupes = []
        for borne in (self.a, self.a + tau) if j == 0 else (self.a,):
            i = bisect_right(angles, borne - 32.0 / 4951.0)
            k = bisect_right(angles, borne + 32.0 / 4951.0)
            for a in angles[i:k]:
                if a != tau:
                    self.coupes.append((a - borne) * 4951.0)
        self.coupes.sort()
        self.angles, self.lignes = angles, lignes

    def point(self, r, s, h, ligne=-1):
        a = (self.a + s / 4951.0) % tau
        if a == tau:  # Un décalage infinitésimal négatif peut s’arrondir à un tour.
            a = 0.0
        i = bisect_right(self.angles, a) - 1
        t = (a - self.angles[i]) / (self.angles[i + 1] - self.angles[i])
        sol = (1.0 - t) * self.lignes[i][ligne][1] + t * self.lignes[i + 1][ligne][1]
        x, z = _xz(r, a)
        return x, sol + h, z

    def plaque(self, contour, bas, haut, ton, mat):
        # Contour convexe. Fractionner les pièces aux plis de la rive
        # pour que ni le sommet des côtes ni le creux d’un vallon ne les avalent.
        bords = sorted(set(s for r, s in contour))
        hauteurs = sorted(
            bords
            + [
                s
                for s in self.coupes
                if bords[0] < s < bords[-1] and all(abs(s - t) > 0.015 for t in bords)
            ]
        )
        avant = None
        for s in hauteurs:
            rayons = []
            for i, (r1, s1) in enumerate(contour):
                r0, s0 = contour[i - 1]
                if s0 != s1 and min(s0, s1) <= s <= max(s0, s1):
                    rayons.append(r0 + (r1 - r0) * (s - s0) / (s1 - s0))
            ri, re = min(rayons), max(rayons)
            coupe = [
                self.point(ri, s, bas),
                self.point(ri, s, haut),
                self.point(re, s, haut),
                self.point(re, s, bas),
            ]
            if avant is None:
                if re - ri > 1e-5:
                    self.lot.face(coupe, ton, mat)
            else:
                for i in (0, 1, 2):
                    pan = [avant[i], coupe[i], coupe[i + 1], avant[i + 1]]
                    if i == 1 and avant[1] == avant[2]:
                        pan.pop()
                    if i == 1 and ri == re:
                        pan.pop(2)
                    self.lot.face(pan, ton, mat)
            avant = coupe
        if re - ri > 1e-5:
            self.lot.face(coupe[::-1], ton, mat)

    def vis(self, r, s, h, ton, detail, ligne=-1):
        from maillage import FER, LAITON

        def tete(hauteur, rayon, mat, couleur, n):
            pied, face = [], []
            for i in range(n):
                a = tau * i / n
                x, z = rayon * cos(a), rayon * sin(a)
                pied.append(self.point(r + x, s + z, hauteur - 0.044, ligne))
                face.append(
                    self.point(
                        r + x * 0.81, s + z * 0.81, hauteur + rayon * 0.54, ligne
                    )
                )
            for i in range(n):
                self.lot.face(
                    [pied[i - 1], face[i - 1], face[i], pied[i]], couleur, mat
                )
            self.lot.face(face[::-1], couleur, mat)

        tete(h, 0.138, LAITON, ton, 8 if detail else 6)
        if detail:
            tete(h + 0.074, 0.068, FER, "4f5b62", 6)

    def nervures(self, j):
        from maillage import FER, LAITON, melange

        def applique(r, s, largeur, epaisseur, coupe):
            return [
                (r - largeur + coupe, s - epaisseur),
                (r + largeur - coupe, s - epaisseur),
                (r + largeur, s - epaisseur + coupe),
                (r + largeur, s + epaisseur - coupe),
                (r + largeur - coupe, s + epaisseur),
                (r - largeur + coupe, s + epaisseur),
                (r - largeur, s + epaisseur - coupe),
                (r - largeur, s - epaisseur + coupe),
            ]

        # Le promeneur qui vient du balcon voit les fixations de près.
        if 170 <= j <= 175 or (j and j % 11 == 0):
            for centre in (-33.0, -16.5, 0.0, 16.5, 33.0):
                for sens in (-1, 1):
                    self.vis(4940.5, centre + sens * 0.58, 0.225, "b1864b", True, 1)

        for i in (-1, 0, 1):
            s = 27.0 * i + 0.7
            acier = melange("253d4d", 0.98 + 0.09 * cos(j * 2.71 + i))
            laiton = melange("c59755", 1.0 + 0.09 * sin(j * 0.71 - i))
            self.plaque(applique(4951, s, 7, 0.70, 0.18), 0.24, 0.68, acier, FER)
            self.plaque(
                applique(4953.5, 27.0 * i + 0.25, 3.5, 0.25, 0.08),
                0.68,
                0.76,
                "fff9e3",
                LAITON,
            )
            detail = 170 <= j <= 175 or (j * 3 + i) % 13 == 0
            for r in (
                (4944.75, 4945.85, 4947.24, 4957.38)
                if detail
                else (4944.75, 4947.24, 4957.38)
            ):
                self.vis(r, s, 0.68, laiton, detail)

    def console(self):
        from maillage import FER, LAITON, ÉMAIL

        # La V1 dessine une pointe hors disque. Conserver l’axe à R−10 et
        # les 64 m de largeur, mais rabattre la saillie dans l’épaisseur du bord.
        def sertir(points, bas, haut, ton, mat):
            contour = [(RAYON - 10.0 + (x + 10.0) * 0.2175, s) for x, s in points]
            self.plaque(contour, bas, haut, ton, mat)

        sertir(
            [(-44, -9), (-22, -32), (8, -23), (32, 0), (8, 23), (-22, 32), (-44, 9)],
            0.08,
            0.91,
            "3e566a",
            FER,
        )
        sertir(
            [(-39, -7), (-24, -27), (7, -20), (24, 0), (7, 20), (-24, 27), (-39, 7)],
            0.88,
            1.01,
            "ceb175",
            LAITON,
        )
        for rayon, niveau, ton, mat in (
            (19, 1.09, "425263", FER),
            (14, 1.15, "d7c8aa", LAITON),
            (11, 1.21, "334d58", FER),
            (6, 1.31, "8dcbc9", ÉMAIL),
        ):
            # En paires miroir pour conserver des stations exactement communes.
            moitie = [
                (rayon * cos(i * tau / 32), rayon * sin(i * tau / 32))
                for i in range(-7, 8)
            ]
            disque = [(-10, -rayon), *((-10 + x, y) for x, y in moitie), (-10, rayon)]
            disque.extend((-10 - x, y) for x, y in reversed(moitie))
            sertir(disque, niveau - 0.12, niveau, ton, mat)
        for signe in (-1, 1):
            for r, s in ((4947.4, 29.0), (4944.2, 11.0), (4953.9, 21.3)):
                self.vis(r, signe * s, 0.91, "dbbc7a", True)


def installer(g):
    """Ajouter la décoration seule. Le sol et les limites restent gérés par le plateau."""
    from maillage import FER, LAITON, melange

    angles, lignes = _coupes(g.carte)
    premiere = _profil(0.0, lignes[0])
    avant = premiere
    i = 1
    for j in range(SECTEURS):
        if j % PAR_LOT == 0:
            lot = g.lot(f"Tranche_{j // PAR_LOT:02d}", "Tranche")
        # Même ligne aux deux extrémités, sans joue intermédiaire ni superposition.
        fin = (j + 1) * tau / SECTEURS
        while i < len(angles) and angles[i] <= fin + 1e-12:
            apres = premiere if i == len(angles) - 1 else _profil(angles[i], lignes[i])
            nuance = 0.97 + 0.045 * cos(angles[i] * 16.0) + 0.035 * sin(1.47 * i)
            for k, ton in enumerate(_TEINTES):
                metal = LAITON if ton in ("ffdea4", "b59362") else FER
                pan = [avant[k - 1], avant[k], apres[k], apres[k - 1]]
                if k >= len(_TEINTES) - 3:
                    _levre(g.carte, lot, pan, melange(ton, nuance), metal)
                else:
                    lot.face(pan, melange(ton, nuance), metal)
            avant = apres
            i += 1
        fer = _Ferrures(lot, j, angles, lignes)
        fer.nervures(j)
        if j and j % 11 == 0:
            fer.console()
