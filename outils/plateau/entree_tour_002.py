"""Seuil NO de la tour du 002, du dernier point de corne au niveau tour-01.

Repère V1 local. Profondeur positive vers le vestibule, à 35 m du parvis.
L012, L022 et le plan situent le fût et le relief. Le porche à claveaux
et sa frise sont proposés. Les vantaux et les vasques de L027 restent au 20.
"""

from math import cos, pi, sin, tau

import silhouette_tour_002 as tour
from maillage import BLOC, CUIVRE, GRÈS, LAITON, LAMPE, V, Y, ÉMAIL, melange

SEUIL = V((2245, 0, 8120))
ENTREE = -tour._F
U = tour._U
AXES = (U, Y, ENTREE)
DEMI = 2.35
HAUT = 4.60
LONGUEUR = 10.0


def _p(u, y, d):
    return SEUIL + U * u + Y * y + ENTREE * d


def _pan(points, distance):
    """Découpe d'une face convexe par un demi-espace, en coordonnées du plateau."""
    sortie = []
    a = points[-1]
    da = distance(a)
    for b in points:
        db = distance(b)
        if da * db < 0:
            sortie.append(a.lerp(b, da / (da - db)))
        if db >= 0:
            sortie.append(b)
        a, da = b, db
    return sortie


class _Enveloppe:
    """Réutiliser les surfaces et poser leurs contacts sans copier la tour.

    La première travée a un panneau sombre de substitution. Lui seul disparaît.
    La coupe concerne les deux pans du socle et les deux pans du glacis au-dessus.
    """

    def __init__(self, g, o):
        self.o = o
        self.appuis = g.appuis
        self.coupe = False
        self.panneaux = 0
        self.pans = 0

    def _face(self, points, c, mat):
        self.o.face(points, c, mat)
        self.appuis.face(points, "ffffff")

    def face(self, points, c, mat):
        if self.coupe and min(p.y for p in points) < HAUT:
            x = [(p - SEUIL).dot(U) for p in points]
            if min(x) < DEMI and max(x) > -DEMI and max((p - SEUIL).dot(ENTREE) for p in points) < 12:
                self.pans += 1
                s = 1 if sum(x) > 0 else -1
                # Le tableau habillé recouvre le joint de coupe de deux centimètres.
                cote = _pan(points, lambda p: s * (p - SEUIL).dot(U) - DEMI - 0.02)
                haut = _pan(points, lambda p: p.y - HAUT - 0.02)
                if len(cote) >= 3:
                    self._face(_pan(cote, lambda p: HAUT + 0.02 - p.y), c, mat)
                if len(haut) >= 3:
                    self._face(haut, c, mat)
                return
        self._face(points, c, mat)

    def bloc(self, p, taille, c, mat, axes):
        if taille == (18.7, 19, 3.2):
            self.panneaux += 1
            return
        self.o.bloc(p, taille, c, mat, axes)
        self.appuis.bloc(p, taille, "ffffff", axes=axes)

    def construire(self):
        self.coupe = True
        tour._fut(self)
        self.coupe = False
        for i in range(tour._TRAVEES):
            tour._arcade(self, i)
        assert (self.pans, self.panneaux) == (4, 1), "Vérifier la coupe de l'entrée du 002"
        tour._masque(self)
        for s in (-1, 1):
            tour._corne(self, s)


class _Porche:
    def __init__(self, g):
        self.o = g.lot("Tour002_Lointaine", "Tour")
        self.appuis = g.appuis

    def bloc(self, x, h, d, w, haut, ep, c, mat=BLOC, contact=True):
        p = _p(x, h, d)
        taille = (w, haut, ep)
        self.o.bloc(p, taille, c, mat, AXES)
        if contact:
            self.appuis.bloc(p, taille, "ffffff", axes=AXES)

    def pan(self, points, ton, mat=BLOC):
        self.o.face(points, ton, mat)
        self.appuis.face(points, "ffffff")

    def fut(self, a, b, r1, r2, c, mat, n=8):
        self.o.fut(a, b, r1, r2, c, mat, n, angle=pi / n)
        self.appuis.fut(a, b, r1, r2, "ffffff", n=n, angle=pi / n)

    def galerie(self):
        # Le sol à Y0 appartient à la nappe extérieure puis au dallage intérieur.
        # La voie conserve partout 4,70 m au moins. Les décors latéraux
        # sont installés dans des retraits, hors de ce gabarit.
        cotes = (0, 1.35, 3.55, 5.75, 7.95, LONGUEUR)
        for i, (a, b) in enumerate(zip(cotes, cotes[1:])):
            d = (a + b) / 2
            ep = b - a
            # Sous-face de la dalle de 4,60 m, avec un joint de pierre et
            # deux rives de laiton. Ni copie du sol ni traverse à hauteur d'œil.
            x0 = -2.57
            for x1, c, mat in (
                (-1.812, "524e55", BLOC),
                (-1.728, "b99454", LAITON),
                (1.728, "5b6170" if i % 2 else "646e79", BLOC),
                (1.812, "b99454", LAITON),
                (2.57, "524e55", BLOC),
            ):
                self.pan([_p(x0, HAUT, a), _p(x1, HAUT, a), _p(x1, HAUT, b), _p(x0, HAUT, b)], c, mat)
                x0 = x1
            if not i:
                # La dernière tangente de corne fait 23,4° avec la galerie.
                # Ouvrir les deux joues avant le piédroit pour les 4,50 m de la route.
                a = 0.678
                d, ep = (a + b) * 0.5, b - a
                for s in (-1, 1):
                    face = [_p(s * 2.557, 0, 0), _p(s * DEMI, 0, a), _p(s * DEMI, HAUT, a), _p(s * 2.557, HAUT, 0)]
                    self.pan(face[::s], "bfa67c", GRÈS)
            for s in (-1, 1):
                # La feuillure des piliers et la plinthe arrivent juste au nu.
                self.bloc(s * 2.675, HAUT / 2, d, 0.27, HAUT, ep, "535862" if i % 2 else "494e57")
                for y0, y1, ret, c, mat in (
                    (0, 0.32, 0, "454557", BLOC),
                    (0.32, 0.473, 0.038, "c59b63", GRÈS),
                    (0.473, 0.86, 0.091, "66717a", BLOC),
                    (0.86, 0.923, 0.064, "b6874e", LAITON),
                    (3.615, 3.753, 0.073, "a67845", CUIVRE),
                    (3.753, 4.23, 0.129, "455765", BLOC),
                    (4.23, HAUT, 0, "b9a585", GRÈS),
                ):
                    largeur = 0.212 - ret
                    self.bloc(s * (DEMI + ret + largeur / 2), (y0 + y1) / 2, d, largeur, y1 - y0, ep, c, mat)
                self.bloc(s * 2.464, 2.273, a + 0.086, 0.228, 2.702, 0.172, "c1a477", GRÈS)
                self.bloc(s * 2.485, 2.265, d + 0.055, 0.129, 2.193, ep - 0.457, "394353", GRÈS, False)
                if i in (0, 2, 4):
                    self.lumiere(s, d + 0.054, i)

    def lumiere(self, s, d, i):
        # Le métal enserre une lame d'ambre en retrait. La même géométrie
        # s'atténue vers l'intérieur sans faire dépendre la visite d'une lumière.
        teinte = ("ffcf75", "efa662", "bf935e")[i // 2]
        for x, w, y, h, ep, c, mat in (
            (2.43, 0.073, 2.39, 1.397, 0.338, "856140", CUIVRE),
            (2.389, 0.046, 2.39, 1.184, 0.187, teinte, LAMPE),
            (2.413, 0.117, 1.737, 0.123, 0.389, "d1a96c", LAITON),
            (2.413, 0.117, 3.032, 0.133, 0.389, "d1a96c", LAITON),
        ):
            self.bloc(s * x, y, d, w, h, ep, c, mat, False)
        for y in (1.936, 2.754):
            self.bloc(s * 2.376, y, d, 0.033, 0.047, 0.247, "745338", CUIVRE, False)

    def pilier(self, s, grand):
        # Bases polygonales épaulées, fûts à huit arêtes, chapiteaux évasés.
        # Leur usage sur la façade prolonge le vocabulaire du manga, sans
        # transposer la porte ni l'implantation de la salle du dernier niveau.
        x, d, h, r = (7.408 * s, 2.186, 14.48, 1.278) if grand else (3.647 * s, 0.895, 4.62, 0.883)
        profil = (
            (0, 1.02, None, None),
            (0.068, 1.02, "55575d", BLOC),
            (0.089, 0.917, "b58549", CUIVRE),
            (0.161, 0.907, "858386", GRÈS),
            (0.174, 0.833, "c19964", LAITON),
            (0.214, 0.714, "42515f", BLOC),
            (0.235, 0.711, "c8a373", GRÈS),
            (0.738, 0.666, "9a9280", GRÈS),
            (0.817, 0.733, "79838b", GRÈS),
            (0.839, 0.782, "bc8e52", CUIVRE),
            (0.893, 0.816, "3d6668", ÉMAIL),
            (0.959, 1.026, "b5a27f", GRÈS),
            (1, 1.059, "654c46", CUIVRE),
        )
        for (y0, r0, _, _), (y1, r1, c, mat) in zip(profil, profil[1:]):
            self.fut(_p(x, y0 * h, d), _p(x, y1 * h, d), r * r0, r * r1, c, mat)
        # Chevrons en saillie sur les cinq pans tournés vers le parvis.
        for j in range(-2, 3):
            a = pi * j / 4
            n = U * sin(a) - ENTREE * cos(a)
            u = U * cos(a) + ENTREE * sin(a)
            bas = _p(x, h * 0.244, d) + n * (r * 0.648)
            haut = _p(x, h * 0.716, d) + n * (r * 0.609)
            large = u * (0.154 * r)
            m = bas.lerp(haut, 0.37)
            dos = m + n * (0.078 * r)
            self.o.face([bas, m - large, haut, dos], "605555", CUIVRE)
            self.o.face([bas, dos, haut, m + large], "d39a52", LAITON)

    def voussure(self, y, r, gradins, pas):
        """Chaque moulure rejoint la précédente sur le même rayon de coupe."""
        avant = None
        for i in range(pas + 1):
            angle = pi * (i / pas - 0.5)

            def point(e, d):
                return _p((r + e) * sin(angle), y + (r + e) * cos(angle), d)

            bord = [point(e, d) for e, d, _, _ in gradins]
            if avant is not None:
                for k, (_, _, ton, mat) in enumerate(gradins[1:]):
                    couleur = melange(ton, 1.083 if i % 2 else 0.891)
                    self.pan([avant[k], avant[k + 1], bord[k + 1], bord[k]], couleur, mat)
            avant = bord

    def medaillon(self, h, d, r, n):
        """Rouelle à rayons, enchâssée dans la maçonnerie du tympan."""
        q = _p(0, h, d)
        for a, b, r0, r1, c, mat in (
            (0.12, -0.072, 1, 1, "734834", CUIVRE),
            (-0.072, -0.128, 1, 0.939, "c19457", LAITON),
            (-0.128, -0.153, 0.894, 0.853, "315060", ÉMAIL),
            (-0.153, -0.199, 0.466, 0.416, "ce9d5a", LAITON),
            (-0.199, -0.274, 0.353, 0.247, "458488", ÉMAIL),
            (-0.274, -0.297, 0.129, 0.126, "ffc882", LAMPE),
        ):
            self.fut(q + ENTREE * (a * r), q + ENTREE * (b * r), r0 * r, r1 * r, c, mat, 2 * n)
        for i in range(n):
            angle = tau * i / n
            v = (U * cos(angle) + Y * sin(angle)) * r
            cote = (Y * cos(angle) - U * sin(angle)) * (r * 0.119)
            a = q - ENTREE * (0.162 * r)
            pied = a + v * 0.345
            bout = a + v * (0.799 if i % 2 else 0.89)
            crete = a + v * 0.59 - ENTREE * (0.081 * r)
            for s in (-1, 1):
                m = a + v * 0.552 + cote * s
                self.o.face([pied, m, bout, crete][::s], "f1c57b" if s < 0 else "ac7041", LAITON)

    def facade(self):
        # Les trois retraits épaississent le seuil sous l'ancienne arcade.
        # La voie de 4,70 m reste entièrement ouverte jusqu'à la dalle haute.
        for s in (-1, 1):
            self.bloc(s * 6.085, 2.31, 6.485, 6.79, 4.62, 7.11, "526071")
            self.bloc(s * 3.987, 2.31, 2.31, 2.612, 4.62, 2.107, "68616a")
            self.bloc(s * 2.6225, 2.3, 0.339, 0.131, 4.60, 0.678, "ac966f", GRÈS)
            self.bloc(s * 2.823, 2.31, 0.967, 0.488, 4.62, 1.313, "465362")
            self.bloc(s * 5.258, 2.31, 2.141, 0.519, 4.62, 2.082, "878481", GRÈS)
            self.pilier(s, False)
            # Une ligne de lumière au fond de la feuillure guide le retour.
            for x, w, d, ep, ton, mat in (
                (2.606, 0.129, 0.047, 0.074, "c78a48", LAITON),
                (2.702, 0.152, 0.314, 0.127, "365a65", ÉMAIL),
                (2.70, 0.059, 0.243, 0.031, "e1ac55", LAMPE),
            ):
                self.bloc(s * x, 2.29, d, w, 4.54, ep, ton, mat, False)
            for y in (0.279, 0.648, 3.456, 4.239):
                self.bloc(s * 2.71, y, 0.267, 0.334, 0.082, 0.116, "d4ad76", LAITON, False)
        self.bloc(0, 5.04, 1.858, 10.621, 0.84, 3.111, "505565")
        self.bloc(0, 4.781, 0.276, 10.78, 0.318, 0.548, "b39a73", GRÈS)
        self.bloc(0, 4.959, 0.096, 10.44, 0.082, 0.108, "c49058", CUIVRE)
        self.pan([_p(-2.51, HAUT, 0), _p(-2.51, 4.653, 0), _p(2.51, 4.653, 0), _p(2.51, HAUT, 0)], "886644", CUIVRE)
        self.bloc(0, 9.56, 6.476, 18.835, 9.88, 7.13, "4c5363")

        # Fond cintré de la travée monumentale.
        def rive(t):
            return _p(9.4 * cos(t), 14.5 + 9.4 * sin(t), 2.924)

        for j in range(12):
            self.pan([_p(0, 14.5, 2.924), rive((j + 1) * pi / 12), rive(j * pi / 12)], "404758")
        for s in (-1, 1):
            self.pilier(s, True)
        self.voussure(
            14.5,
            6.227,
            (
                (0, 3.13, None, None),
                (0, 1.32, "4a4249", BLOC),
                (0.184, 1.075, "c49a58", LAITON),
                (0.421, 1.075, "57716e", ÉMAIL),
                (0.59, 1.383, "876442", CUIVRE),
                (1.921, 1.383, "919398", GRÈS),
                (2.198, 0.993, "ccb184", GRÈS),
                (2.42, 0.993, "946733", LAITON),
                (2.736, 1.507, "405765", ÉMAIL),
                (3.274, 1.507, "8c7b66", BLOC),
            ),
            24,
        )
        self.voussure(
            4.961,
            2.348,
            (
                (0, 3.016, None, None),
                (0, 0.384, "745546", BLOC),
                (0.132, 0.171, "c79752", LAITON),
                (0.261, 0.171, "4d7771", ÉMAIL),
                (0.371, 0.351, "a26f45", CUIVRE),
                (1.129, 0.351, "cbae7c", GRÈS),
                (1.263, 0.195, "e2c283", GRÈS),
                (1.467, 0.195, "795337", CUIVRE),
                (1.58, 0.365, "b59067", LAITON),
                (2.22, 0.365, "626572", BLOC),
                (2.22, 3.01, "414652", BLOC),
            ),
            18,
        )
        self.medaillon(13.403, 2.858, 3.445, 20)
        self.medaillon(6.217, 2.87, 0.911, 8)

    def fond_exterieur(self):
        # Dans la seule banque du plateau, la pénombre clôt le champ au-delà
        # de la portion commune. Le niveau intérieur continue sur le même axe.
        def cadre(d, w, h):
            return [_p(-w, 0, d), _p(-w, h, d), _p(w, h, d), _p(w, 0, d)]

        a = cadre(LONGUEUR, 2.573, HAUT)
        b = cadre(10.43, 2.543, HAUT)
        for k in range(3):
            p = [a[k], b[k], b[k + 1], a[k + 1]]
            self.o.face(p, "343343", BLOC, tons=["393845", "11101a", "11101a", "393845"])
            self.appuis.face(p, "ffffff")
        self.pan(b, "110f1b")


def passage(g):
    """Réemploi côté tour-01. Fournir un sol Y0 et la suite à partir de d=10 m."""
    porche = _Porche(g)
    porche.galerie()
    porche.facade()
    return porche


def installer(g):
    """Substitut extérieur de silhouette_tour_002.installer, même lot de visibilité."""
    porche = passage(g)
    porche.fond_exterieur()
    _Enveloppe(g, porche.o).construire()
    # La boîte d'occultation est entièrement dans le noyau, derrière le vestibule.
    # Les contacts de vol suivent les vrais pans, le masque bovin et les deux cornes.
    g.masque(tour._C + Y * 50, (150, 97, 150))
