"""Les quarante-six façades de Taran, en mètres, hors maison de la fenêtre.

Rondo §9 (L001, L003, L004) atteste la hauteur des maisons, sans fournir
de cotes d'étage. La V1 fixe les rectangles et les orientations. Nombre
de niveaux, galerie d'arcades, boiseries et retraits sont proposés ici.
"""

from math import cos, pi, sin
from random import Random

from maillage import ARDOISE, BLOC, BOIS, CHAUX, CUIVRE, FER, GRÈS, LAITON, LAMPE, PLEIN, V, VITRE, Y, melange, rotation
from taran_carte import reseau

# La gamme froide des couvertures suit la carte de Taran. Les ocres
# des enduits et le bois des traverses rattachent les rues à Urbus.
_TOITS = ("42536a", "355f75", "608575", "424252", "486f66", "4e6170", "965542")
_CHAUX = ("ebcea0", "dba578", "dfb980", "e7d6b3", "d19268", "ecd2a2")
_VOLETS = ("315660", "7c432e", "49614a", "396e6f", "694337", "855331")
# Numéros de la V1 pour les onze segments du cercle oriental.
_SECTEURS = (1, 2, 3, 4, 5, 7, 10, 11, 13, 14, 15)


def _panneau(o, p, u, w, h, ton, mat):
    x, y = u * (w * 0.5), Y * (h * 0.5)
    o.face([p - x - y, p + x - y, p + x + y, p - x + y], ton, mat)


# Vitres fumées, rideaux de lin, reflets du ciel. La couche VITRE reste commune.
_VERRES = ("727d85", "537076", "85897a", "4d5966", "b19b7c", "7f9193", "716c66", "595e67")
_PIGNONS = {2, 5, 7, 10, 13, 16, 24, 28, 30, 31, 34, 41, 46}


def _bombe(o, a, b, n, largeur, ton):
    """Petit bois à dos rond. Trois pans prennent la lumière depuis le sol."""
    u = (b - a).cross(n).normalized() * largeur
    profil = [-u * 0.5, -u * 0.26 + n * largeur * 0.417, u * 0.26 + n * largeur * 0.417, u * 0.5]
    for j, k in enumerate((0.71, 1.21, 0.87)):
        x, y = profil[j : j + 2]
        o.face([a + x, a + y, b + y, b + x], melange(ton, k), BOIS)


def _baie(o, p, u, n, w, h, bois, peinture, style, relief, cintre=False, ouvrage=False):
    """L'imposte en éventail et le chambranle suivent le même cintre."""
    axe = (u, Y, n)
    q = p + n * 0.018
    vitre = _VERRES[(style * 7 + style // 5) % len(_VERRES)]
    # Une seule face pour le verre afin de garder une projection continue.
    cote = n * (0.13 if relief else 0.086)
    chapeau = 0.28 if cintre else 0
    base = q + Y * (h / 2 - 0.037)
    contour = [(-1, -1), (1, -1)]
    contour += [(cos(j * pi / 6), 1) for j in range(7)] if cintre else [(1, 1), (-1, 1)]
    fond, rive = [], []
    for x, y in contour:
        dy = chapeau * max(0, 1 - x * x) ** 0.5
        a = q + u * (x * w / 2) + Y * (h * y / 2 + dy)
        fond.append(a)
        rive.append(a + (u * x + Y * y) * 0.073 + cote)
    o.face(fond, vitre, VITRE)
    chambranle = "c0985d" if cintre and style % 2 else bois
    for k in range(len(rive)):
        ton = melange(chambranle, (0.73, 1.192, 0.77)[k] if k < 3 else 0.674)
        o.face([fond[k - 1], rive[k - 1], rive[k], fond[k]], ton, BOIS)
        o.face([rive[k - 1], rive[k - 1] - cote - n * 0.03, rive[k] - cote - n * 0.03, rive[k]], chambranle, BOIS)
    ton = (melange(bois, 1.52), "b38958", "997349", "825333", "b89968")[style % 5]
    t = q + n * 0.027
    if ouvrage:
        _bombe(o, t - Y * h / 2, t + Y * h / 2, n, 0.064, ton)
        for f in (-0.188, 0.161):
            m = t + n * 0.014 + Y * h * f
            _bombe(o, m - u * w / 2, m + u * w / 2, n, 0.052, ton)
    else:
        _panneau(o, t, u, 0.055, h, ton, BOIS)
        _panneau(o, t + Y * h * 0.153 + n * 0.007, u, w, 0.059, ton, BOIS)
        if relief:
            _panneau(o, t - Y * h * 0.201 + n * 0.007, u, w, 0.044, ton, BOIS)
    if cintre:
        a = base + n * 0.066
        _bombe(o, a - u * w / 2, a + u * w / 2, n, 0.076, chambranle)
        for k in (3, 5, 7):
            _bombe(o, a, fond[k] + n * 0.026, n, 0.031, ton)
    if relief:
        o.bloc(p + n * 0.093 - Y * (h * 0.5 + 0.085), (w + 0.39, 0.134, 0.275), "cda976", GRÈS, axe)
        if style % 4 != 2 and not cintre:
            for s in (-1, 1):
                largeur = w * 0.37
                a = p + u * (s * (w * 0.5 + largeur * 0.5 + 0.106)) + n * 0.068
                o.bloc(a, (largeur, h + 0.07, 0.087), peinture, BOIS, axe)
                for k in (-1, 0, 1):
                    _panneau(
                        o, a + n * 0.052 + Y * (k * h * 0.36), u, largeur * 0.95, 0.087, melange(peinture, 1.42), BOIS
                    )


class _Maison:
    def __init__(self, g, i, b, sens):
        _, x, z, self.w, self.d, a = b
        self.i = i
        self.p = V((x, 3, z))
        self.g = g
        self.r = r = Random(231009 + 113 * i)
        self.angle = a
        u, _, n = rotation(a)
        # Rotation de 180° si la rue dessert l'autre face. L'emprise reste inchangée.
        self.u, self.n = u * sens, n * sens
        self.axes = (self.u, Y, self.n)
        self.place = 2 <= i <= 13
        self.galerie = i in (1, 2, 4, 6, 8, 10, 11, 13, 16, 20, 23)
        self.balcon = self.place or i == 1 or (i <= 24 and i % 2)
        self.socle = 3.84 if self.galerie else r.uniform(3.21, 3.55)
        self.pas = r.uniform(2.77, 3.05)
        # Étages au-dessus du rez-de-chaussée, du pourtour vers le centre.
        self.nb = (
            (3, 5, 4, 3, 4, 5, 4, 3, 4, 4, 5, 3, 4)[i - 1]
            if i <= 13
            else (2 + (i % 3 != 1) if i < 25 else 2 + (i % 4 == 2))
        )
        self.h = self.socle + self.nb * self.pas
        self.chaux = r.choice(_CHAUX)
        self.boiserie = r.choice(("624234", "6e4733", "59382c", "634636"))
        self.peinture = r.choice(_VOLETS)
        self.pierre = r.choice(("997c65", "ac8b68", "8e7765", "92735b"))
        self.toit = _TOITS[_SECTEURS[i - 3] % 6] if 3 <= i <= 13 else r.choice(_TOITS)
        if i == 1:
            self.toit, self.peinture, self.chaux = _TOITS[1], "2c6169", "eabe81"
        if i == 2:
            self.toit, self.peinture, self.chaux = _TOITS[3], "823e32", "f0d7ae"
        nom = {1: "TaranTaverne", 2: "TaranLoges"}.get(i, f"TaranMaisons_{i:02}")
        self.o = g.lot(nom, "Taran")

    def point(self, x, h, z):
        return self.p + self.u * x + Y * h + self.n * z

    def bloc(self, x, h, z, w, hauteur, d, couleur, mat, contact=False):
        p = self.point(x, h, z)
        taille = (w, hauteur, d)
        self.o.bloc(p, taille, couleur, mat, self.axes)
        if contact:
            self.g.appuis.bloc(p, taille, "ffffff", axes=self.axes)

    def peau(self, points, c, mat):
        self.o.face(points, c, mat)
        self.g.appuis.face(points, "ffffff")

    def arcades(self):
        # Bord du parvis à z=d/2. Les pierres de tête prolongent les piles
        # jusqu'au plafond en laissant des évidements réellement traversables.
        k = 5 if self.i == 1 else 3
        pas = (self.w - 0.94) / k
        rayon = (pas - 0.42) * 0.5
        avant = self.d * 0.5 - 0.081
        fond = avant - 0.34
        haut = self.socle - 0.037
        h = 2.40 if self.i == 2 else 2.28
        for j in range(k + 1):
            x = (j - k * 0.5) * pas
            self.bloc(x, h * 0.5, (avant + fond) * 0.5, 0.42, h, 0.34, self.pierre, GRÈS, True)
            self.bloc(x, 0.21, avant - 0.18, 0.593, 0.42, 0.49, "80634f", BLOC, True)
            self.bloc(x, h - 0.105, avant - 0.178, 0.61, 0.208, 0.50, "ddbb82", GRÈS)
            self.bloc(x, (haut + h) * 0.5, (avant + fond) * 0.5, 0.42, haut - h, 0.34, self.pierre, BLOC, True)
            if j == k:
                continue
            centre = x + pas * 0.5
            precedent = None
            for m in range(9):
                a = pi * (1 - m / 8)
                u = centre + rayon * cos(a)
                y = h + (1.061 if self.i != 2 else 1.174) * sin(a)
                b = self.point(u, y, avant)
                c = self.point(u, haut, avant)
                d = self.point(u, y, fond)
                e = self.point(u, haut, fond)
                if precedent is not None:
                    b0, c0, d0, e0 = precedent
                    self.peau([b0, b, c, c0], melange(self.pierre, 1.31 if m % 2 else 1.53), GRÈS)
                    self.peau([d0, e0, e, d], self.pierre, GRÈS)
                    self.peau([b0, d0, d, b], "886547", GRÈS)
                    # Le bandeau suit l'arc réel, avec joints radiaux et clé.
                    if self.i <= 13:
                        bord = []
                        for angle in (a + pi / 8, a):
                            q = self.point(
                                centre + (rayon + 0.196) * cos(angle),
                                h + ((1.061 if self.i != 2 else 1.174) + 0.195) * sin(angle),
                                avant + 0.026,
                            )
                            bord.append(q)
                        self.o.face(
                            [b0 + self.n * 0.026, b + self.n * 0.026, bord[1], bord[0]],
                            "dfbd8b" if m % 2 else "b58559",
                            GRÈS,
                        )
                precedent = b, c, d, e
            self.bloc(centre, haut - 0.203, avant - 0.07, 0.28, 0.39, 0.26, "e5c688", GRÈS)

    def porte(self, z):
        # Un seuil de plain-pied et des vantaux de bois sous une imposte.
        r = self.r
        w = 1.72 if self.i <= 2 else r.uniform(1.26, 1.516)
        bois, c = self.boiserie, self.peinture
        self.bloc(0, 1.30, z + 0.026, w + 0.28, 2.60, 0.08, bois, BOIS, True)
        self.bloc(0, 2.647, z + 0.087, w + 0.44, 0.142, 0.22, "d2b178", GRÈS)
        for j in range(8):
            x = w * ((j + 0.5) / 8 - 0.5)
            self.bloc(x, 1.097, z + 0.082, w / 8 - 0.011, 2.174, 0.058, melange(c, r.uniform(0.82, 1.15)), BOIS)
        for s in (-1, 1):
            self.bloc(s * (w / 2 + 0.087), 1.297, z + 0.066, 0.146, 2.594, 0.15, "c7a779", GRÈS)
            self.bloc(s * (w / 2 + 0.087), 0.232, z + 0.109, 0.21, 0.464, 0.218, self.pierre, BLOC)
            for y in (0.34, 1.865):
                self.bloc(s * w * 0.286, y, z + 0.124, w * 0.432, 0.082, 0.042, "343336", FER)
                for x in (0.128, 0.432):
                    a = self.point(s * w * x, y, z + 0.144)
                    self.o.fut(a, a + self.n * 0.023, 0.018, 0.013, "d2a563", LAITON, 5, cap=False)
        self.bloc(0, 2.371, z + 0.072, w, 0.296, 0.045, "57807b", VITRE)
        for j in range(-2, 3):
            self.bloc(j * w * 0.186, 2.37, z + 0.108, 0.041, 0.321, 0.034, bois, BOIS)
        a = self.point(0.148, 1.075, z + 0.107)
        self.o.fut(a, a + self.n * 0.047, 0.092, 0.079, "503434", FER, 8)
        self.o.fut(a + self.n * 0.043, a + self.n * 0.111, 0.031, 0.056, "efac5e", LAITON, 8)
        # Applique entre la porte et la première baie, jamais dans l'axe du passage.
        x = w * 0.5 + 0.427
        x *= 1 if self.i % 2 else -1
        self.bloc(x, 2.049, z + 0.075, 0.109, 0.571, 0.119, bois, BOIS)
        self.bloc(x, 2.09, z + 0.185, 0.18, 0.274, 0.15, "f3ac4a", LAMPE)
        for h in (1.927, 2.25):
            self.bloc(x, h, z + 0.177, 0.23, 0.061, 0.226, "574034", FER)

        return w + 0.307

    def balconnet(self, y, haut):
        # Les loggias sont creusées à l'intérieur du contour V1.
        w = self.w - 0.28
        z = self.d * 0.5 - 0.137
        teinte = self.peinture if self.i % 3 else self.boiserie
        self.bloc(0, y - 0.104, z - 0.618, w, 0.208, 1.354, self.boiserie, BOIS, True)
        self.bloc(0, y + 0.207, z, w - 0.02, 0.416, 0.108, teinte, BOIS, True)
        self.bloc(0, y + 0.949, z, w, 0.097, 0.139, "bb8455", BOIS)
        self.g.appuis.bloc(self.point(0, y + 0.674, z), (w, 0.53, 0.104), "ffffff", axes=self.axes)
        n = max(3, round(w / 2.55))
        self.bloc(0, y + haut - 0.103, z - 0.026, w, 0.206, 0.197, self.boiserie, BOIS, True)
        self.bloc(0, y + haut - 0.207, z - 0.014, w - 0.03, 0.047, 0.218, "be8957", GRÈS)
        for j in range(n + 1):
            x = (w - 0.17) * (j / n - 0.5)
            self.bloc(x, y + haut / 2, z, 0.14, haut, 0.154, self.boiserie, BOIS, True)
            self.bloc(x, y + haut - 0.219, z - 0.583, 0.126, 0.159, 1.304, self.boiserie, BOIS)
            if self.i <= 13 and 0 < j < n:
                self.ferrure(x, y + haut - 0.513, z, (w - 0.17) / n)
            if j < n:
                for k in range(1, 6):
                    a = x + k * (w - 0.17) / (6 * n)
                    self.bloc(a, y + 0.661, z, 0.047, 0.521, 0.061, teinte, BOIS)
        for s in (-1, 1):
            x = s * (w / 2 - 0.082)
            self.bloc(x, y + 0.445, z - 0.624, 0.131, 0.90, 1.18, teinte, BOIS, True)
            self.bloc(x, y + 0.949, z - 0.624, 0.135, 0.096, 1.203, "bb8455", BOIS)

    def etage(self, niveau):
        bas = self.socle + (niveau - 1) * self.pas if niveau else 0
        h = self.pas if niveau else self.socle
        balcon = self.balcon and (niveau == 1 or (niveau == self.nb and self.i in (1, 2, 6, 9, 13)))
        # Travées saillantes propres aux maisons du premier rang.
        avance = {1: (1, 3), 2: (1,), 3: (0, 2), 5: (0,), 7: (2,), 9: (0,), 11: (1,), 12: (2,)}.get(self.i, ())
        if niveau < 2 or balcon or (niveau > 2 and self.i not in (2, 7, 11)):
            avance = ()
        retrait = (
            0.914
            if avance
            else 1.32
            if balcon
            else (2.095 if self.galerie and not niveau else (0.34 if niveau else 0.41))
        )
        avant, arriere = self.d / 2 - retrait, -self.d / 2 + 0.34
        z = (avant + arriere) * 0.5
        d = avant - arriere
        w = self.w - (0.65 if niveau else 0.80)
        bois = self.boiserie
        # Un étage en retrait crée l'ombre sur le balcon inférieur. Les
        # retours latéraux suivent exactement le retrait du fond de galerie.
        c = self.chaux if niveau else melange(self.chaux, 0.87)
        self.bloc(0, bas + h / 2, z, w, h, d, c, CHAUX, True)
        if not niveau:
            ouverture = self.porte(avant)
            # Le soubassement s'interrompt au droit du seuil.
            for y, hauteur, ep, c, mat in (
                (0.315, 0.754, 0.11, self.pierre, BLOC),
                (0.711, 0.105, 0.133, "dab57d", GRÈS),
            ):
                self.bloc(0, y, z - ep, w + 2 * ep, hauteur, d, c, mat, mat == BLOC)
                largeur = (w + 2 * ep - ouverture) * 0.5
                for s in (-1, 1):
                    self.bloc(s * (ouverture + largeur) * 0.5, y, avant, largeur, hauteur, 2 * ep, c, mat, mat == BLOC)
            if self.galerie:
                self.arcades()
        if balcon:
            self.balconnet(bas, h)
        # Linteaux et traverses suivent la couleur mais pas la hauteur du voisin.
        self.bloc(0, bas + h - 0.123, z, w + 0.233, 0.216, d + 0.223, bois, BOIS)
        for sx in (-1, 1):
            for sz in (-1, 1):
                self.bloc(
                    sx * (w / 2 - 0.006), bas + h / 2, z + sz * (d / 2 - 0.006), 0.147, h - 0.004, 0.107, bois, BOIS
                )
        for cote, (t, b, L, D) in enumerate(
            ((self.u, self.n, w, d), (-self.n, self.u, d, w), (-self.u, -self.n, w, d), (self.n, -self.u, d, w))
        ):
            f = self.point(0, bas, z) + b * (D * 0.5)
            if cote == 0:
                nb = 5 if L > 11.6 else 3
            else:
                nb = max(1, round(L / 3.39))
            pas = L / nb
            for j in range(nb):
                x = pas * (j - (nb - 1) * 0.5)
                if j and (not cote or niveau and self.i % 3):
                    self.o.bloc(f + t * (x - pas / 2) + Y * h * 0.5, (0.131, h - 0.09, 0.104), bois, BOIS, (t, Y, b))
                if not niveau and not cote and j == nb // 2:
                    continue
                code = 19 * self.i + 7 * niveau + 3 * cote + j
                if not cote and j in avance:
                    self.oriel(x, bas, h, avant, code)
                    continue
                if cote and code % 6 == 2:
                    # Travée aveugle avec décharge oblique sur un mur latéral.
                    if niveau:
                        a = f + Y * 0.24 + t * (x - pas * 0.38) + b * 0.037
                        q = f + Y * (h - 0.34) + t * (x + pas * 0.38) + b * 0.037
                        self.o.poutre(a, q, 0.096, bois, BOIS)
                    continue
                hauteur = min(1.71, h - 1.42) if niveau else 1.64
                large = min(1.22, pas * 0.428, 0.944 if cote else 1.241)
                if niveau and not cote and self.i <= 13:
                    large *= (0.798, 1.072, 0.92, 1.126)[(self.i + niveau) % 4]
                    if self.i in (2, 5, 9, 10) and niveau % 2:
                        hauteur += 0.173
                p = f + t * x + Y * (h * 0.509 if niveau else 1.727)
                relief = not niveau or (not cote and (self.place or niveau == 1))
                if not niveau and not cote and pas < 2.61:
                    relief = False
                ouvrage = not cote and (self.i <= 13 or (niveau == 0 and self.i < 25))
                cintre = ouvrage and (self.i in (1, 2) or (self.i + niveau * 2) % 5 == 0)
                _baie(self.o, p, t, b, large, hauteur, bois, self.peinture, code, relief, cintre, ouvrage)
        # Le bandeau visible en sous-face ferme l'espace entre deux étages.
        if niveau == 1 and self.galerie:
            front = 0.98 if balcon else 0.08
            self.bloc(
                0, bas - 0.122, self.d / 2 - (2.16 + front) / 2, self.w - 0.49, 0.22, 2.16 - front, bois, BOIS, True
            )

    def toiture(self):
        # Croupe complète ou demi-croupe. Les faîtages changent de sens
        # d'une rue à l'autre et les deux pans sont des surfaces d'atterrissage.
        pignon = self.i in _PIGNONS
        sens = pignon or self.i not in (1, 2) and self.i % 5 in (0, 1)
        w, d, u, n = (self.d, self.w, -self.n, self.u) if sens else (self.w, self.d, self.u, self.n)
        h = self.h
        r = self.r
        pente = r.uniform(0.52, 0.784)
        section = self.w if self.i not in (1, 2) and self.i % 5 in (0, 1) else self.d
        fleche = min(3.43, section * 0.5 * pente)
        retrait = w * (0.084, 0.206, 0.293, 0.391)[self.i % 4]
        if pignon:
            retrait = 0
            self.pignon(fleche)
        a = self.p + Y * h
        b = a + Y * fleche
        x, z = u * (w / 2), n * (d / 2)
        dx = u * (w / 2 - retrait)
        self.bloc(0, h - 0.134, 0, self.w - 0.054, 0.268, self.d - 0.052, self.boiserie, BOIS, True)
        for s in (-1, 1):
            self.peau(
                [a + z * s - x * s, a + z * s + x * s, b + dx * s, b - dx * s],
                melange(self.toit, 1.071 if s > 0 else 0.936),
                ARDOISE,
            )
            if pignon:
                continue
            self.peau([a + x * s + z * s, a + x * s - z * s, b + dx * s], melange(self.toit, 0.789), ARDOISE)
            for k in (-1, 1):
                # Deux fines joues sur chaque arêtier. Les rives obliques
                # s'appuient sur les pans au lieu de traverser le débord de toit.
                pied, bout = a + x * s + z * k, b + dx * s
                for rive in (-u * s, -n * k):
                    shift = rive * 0.125
                    self.o.face(
                        [pied + shift, pied + Y * 0.041, bout + Y * 0.041, bout.lerp(pied, 0.07) + shift],
                        melange(self.toit, 1.34),
                        ARDOISE,
                    )
        self.o.poutre(b - dx, b + dx, 0.214, melange(self.toit, 1.36), ARDOISE)
        self.g.appuis.poutre(b - dx, b + dx, 0.214, "ffffff", PLEIN)
        if not sens and fleche > 2.26 and self.i % 3 != 0:
            paire = self.i == 1 or (self.w - 2 * retrait > 3.65 and self.w > 9.7)
            for x0 in (-1.496, 1.496) if paire else (0,):
                self.lucarne(x0, fleche)
        # Souche en retrait du faîtage, au-dessus du pan arrière.
        if self.i % 5 != 3:
            q = a + dx * (0.56 if self.i % 2 else -0.57) - z * 0.447
            sommet = fleche + r.uniform(0.19, 1.15)
            for y, largeur, ep, c, mat in (
                (sommet / 2, 0.794, sommet, self.pierre, BLOC),
                (sommet - 0.164, 0.942, 0.137, "c18d66", GRÈS),
                (sommet + 0.087, 0.974, 0.186, self.toit, ARDOISE),
                (sommet + 0.188, 0.582, 0.03, "383137", BLOC),
            ):
                p = q + Y * y
                self.o.bloc(p, (largeur, ep, largeur * 0.843), c, mat, (u, Y, n))
                if ep > 0.03:
                    self.g.appuis.bloc(p, (largeur, ep, largeur * 0.843), "ffffff", axes=(u, Y, n))

    def pignon(self, h):
        # Ferme triangulée sous l'avancée de couverture. Les loges ont
        # un oculus central et deux ajours étroits de part et d'autre.
        o = self.o
        bois = self.boiserie
        z = self.d / 2 - 0.284
        for s in (-1, 1):
            m = self.point(0, self.h, z * s)
            a = self.u * (self.w / 2)
            self.peau([m - a * s, m + a * s, m + Y * h], melange(self.chaux, 0.87), CHAUX)
            if s < 0:
                continue
            q = m + self.n * 0.101
            o.poutre(q - a * 0.959, q + a * 0.959, 0.144, bois, BOIS)
            for k in (-1, 1):
                pied = q + a * (k * 0.939)
                sommet = q + Y * (h - 0.18)
                o.poutre(pied, sommet, 0.157, bois, BOIS)
                o.poutre(q + a * (k * 0.112), pied.lerp(sommet, 0.506), 0.108, bois, BOIS)
                if self.i == 2:
                    _panneau(o, m + Y * 0.561 + a * (k * 0.335) + self.n * 0.036, self.u, 0.40, 0.796, "455962", VITRE)
            p = q + Y * (0.446 * h)
            r = min(0.741, 0.218 * h)
            o.fut(p - self.n * 0.11, p + self.n * 0.057, r, r * 0.95, bois, BOIS, 14)
            o.fut(p + self.n * 0.049, p + self.n * 0.078, r * 0.815, r * 0.795, "6d7f80", VITRE, 14)
            rayons = 6 if self.i == 2 else 3
            for k in range(rayons):
                a = (Y * cos(k * pi / rayons) + self.u * sin(k * pi / rayons)) * r * 0.809
                _bombe(o, p - a + self.n * 0.089, p + a + self.n * 0.089, self.n, 0.047, "b78647")

    def oriel(self, x, bas, h, fond, code):
        # Une travée d'habitation dépasse de 63 cm le plan retiré des baies.
        # Ses trois pans, ses reins obliques et son assise portent en vol.
        z = self.d * 0.5 - 0.284
        p = self.point(x, bas, z)
        contour = [self.point(x + u, bas, d) for u, d in ((-1.305, fond), (-0.967, z), (0.967, z), (1.305, fond))]
        y = Y * (h - 0.153)
        for k in range(3):
            a, b = contour[k : k + 2]
            self.peau([a, b, b + y, a + y], melange(self.chaux, 1.128), CHAUX)
            self.o.poutre(a, a + y, 0.105, self.boiserie, BOIS)
            self.o.poutre(a + y, b + y, 0.11, self.boiserie, BOIS)
            if k != 1:
                t = (b - a).normalized()
                n = t.cross(Y)
                _baie(self.o, (a + b) * 0.5 + y * 0.531, t, n, 0.4, 1.51, self.boiserie, self.peinture, code, False)
        self.o.poutre(contour[-1], contour[-1] + y, 0.105, self.boiserie, BOIS)
        self.peau(contour[::-1], self.boiserie, BOIS)
        self.peau([a + y for a in contour], self.toit, ARDOISE)
        self.bloc(x, bas + 0.115, z - 0.347, 2.351, 0.23, 0.817, self.boiserie, BOIS, True)
        _baie(self.o, p + y * 0.524, self.u, self.n, 1.46, 1.536, self.boiserie, self.peinture, code, True, True, True)
        for s in (-1, 1):
            a = self.point(x + s * 0.87, bas - 0.43, fond - 0.47)
            self.o.poutre(a, a + Y * 0.462 + self.n * 1.042, 0.133, self.boiserie, BOIS)

    def _suspension(self, x, z):
        """Une console porte les maillons alternés et la lanterne à six pans."""
        o = self.o
        fer = "443b37"
        self.bloc(x, 3.535, z + 0.189, 0.102, 0.118, 0.75, fer, FER)
        a = self.point(x, 3.53, z)
        o.poutre(a, a + self.n * 0.45 - Y * 0.415, 0.042, fer, FER)
        for k in range(5):
            p = a - Y * (0.057 + k * 0.108)
            u = (self.u if k % 2 else self.n) * 0.043
            anneau = [p + u * cos(j * pi / 4) + Y * (0.071 * sin(j * pi / 4)) for j in range(9)]
            o.courbe(anneau, 0.012, fer, FER, 3, cap=False)
        q = a - Y * 0.558
        for y1, y2, r1, r2, c, mat in (
            (0.057, 0.117, 0.023, 0.112, "b97939", LAITON),
            (0.117, 0.231, 0.12, 0.238, fer, FER),
            (0.231, 0.27, 0.243, 0.233, "c5904e", LAITON),
            (0.27, 0.577, 0.191, 0.144, "f9b359", LAMPE),
            (0.577, 0.637, 0.174, 0.168, fer, FER),
            (0.637, 0.734, 0.143, 0.021, "bb703a", LAITON),
        ):
            o.fut(q - Y * y1, q - Y * y2, r1, r2, c, mat, 6)
        for j in range(6):
            v = self.u * cos(j * pi / 3) + self.n * sin(j * pi / 3)
            o.poutre(q + v * 0.201 - Y * 0.24, q + v * 0.156 - Y * 0.584, 0.02, fer, FER)

    def descente(self, s):
        # La conduite longe l'angle, y compris au droit des étages en retrait.
        z = self.d / 2 - 0.448
        x = s * (self.w / 2 - 0.119)
        m = self.point(x, 0, z)
        cuivre = "83523c" if self.i % 3 else "48635a"
        p = m + Y * (self.h - 0.368)
        self.o.fut(p, p + Y * 0.217, 0.068, 0.113, cuivre, CUIVRE, 7)
        self.o.courbe(
            [p, m + Y * 0.442, m + Y * 0.311 + self.n * 0.035, m + Y * 0.172 + self.n * 0.196], 0.067, cuivre, CUIVRE, 7
        )
        for j in range(self.nb + 1):
            a = m + Y * (0.786 if j == 0 else self.socle + (j - 1) * self.pas - 0.097)
            self.o.fut(a, a + Y * 0.082, 0.081, 0.081, "bd8245", LAITON, 7, cap=False)
            self.o.poutre(a, a - self.u * (0.361 * s), 0.038, "45362c", FER)
        if self.galerie:
            k = 5 if self.i == 1 else 3
            self._suspension(s * (self.w - 0.94) * 0.319 / k, self.d / 2 - 0.649)

    def ferrure(self, x, y, z, w):
        # Le ruban forgé se lit à contre-jour, par-dessus la lisse basse.
        o = self.o
        q = self.point(x, y, z + 0.011)
        for s in (-1, 1):
            u = self.u * s
            haut = q + Y * 0.423 + u * (0.291 * w)
            bas = q - Y * 0.501
            liste = [
                bas,
                q - Y * 0.283 + u * (w * 0.086),
                q + u * (w * 0.228) + Y * 0.284,
                haut,
                haut + u * 0.154 - Y * 0.094,
                haut + u * 0.094 - Y * 0.197,
                haut - Y * 0.127,
            ]
            o.courbe(liste, 0.037, "664334", FER, 4, cap=False)
        o.fut(q, q + self.n * 0.095, 0.11, 0.052, "d29549", LAITON, 8)

    def lucarne(self, x, fleche):
        # Les joues se terminent exactement sur le pan de couverture.
        pente = 2 * fleche / self.d
        z = self.d * 0.396
        y = self.h + fleche - z * pente
        h = 1.15
        front = self.point(x, y, z)
        pointe = front + Y * (h + 0.539)
        fin = pointe - self.n * ((h + 0.539) / pente)
        a = self.u * 0.82
        self.peau([front - a, front + a, front + a + Y * h, front - a + Y * h], self.chaux, CHAUX)
        self.peau([front - a + Y * h, front + a + Y * h, pointe], self.boiserie, BOIS)
        for s in (-1, 1):
            bas = front + a * s
            haut = bas + Y * h
            dos = haut - self.n * (h / pente)
            self.peau([bas, dos, haut][::s], self.pierre, GRÈS)
            self.peau([haut, dos, fin, pointe][::s], melange(self.toit, 1.29), ARDOISE)
            self.o.poutre(haut, pointe, 0.113, self.boiserie, BOIS)
        _baie(self.o, front + Y * 0.57, self.u, self.n, 0.71, 0.86, self.boiserie, self.peinture, 2, False)

    def enseigne(self):
        # Sur l'arc central de la taverne, une chope à anse et deux filets
        # turquoise rappellent le bassin voisin. Sur les loges, une rosace.
        tav = self.i == 1
        z = self.d / 2 - 0.052
        centre = self.socle + (0.619 if tav else 0.496)
        a = self.point(0, centre, z)
        r = 0.548 if tav else 0.436
        self.o.fut(a - self.n * 0.227, a, r, r * 0.968, "c38440", LAITON, 14)
        self.o.fut(a, a + self.n * 0.018, r * 0.90, r * 0.90, self.peinture, BOIS, 14)
        if tav:
            self.bloc(-0.035, centre + 0.003, z + 0.024, 0.238, 0.288, 0.035, "e7af60", LAITON)
            for y in (-0.086, 0.187):
                self.bloc(-0.036, centre + y - 0.056, z + 0.026, 0.259, 0.036, 0.046, "ffe4ac", GRÈS)
            anse = [
                a + self.u * (0.071 + 0.109 * sin(k * pi / 6)) + Y * (0.082 * cos(k * pi / 6)) + self.n * 0.03
                for k in range(7)
            ]
            self.o.courbe(anse, 0.02, "f3cc81", LAITON, n=5)
            for s in (-1, 1):
                for i in (0, 1):
                    self.bloc(
                        2.36 * s,
                        self.socle + 0.114 + i * 0.121,
                        z - 0.051,
                        3.664,
                        0.052,
                        0.088,
                        ("559992", "d3bc78")[i],
                        BOIS,
                    )
        else:
            q = a + self.n * 0.029
            for k in range(8):
                t = k * pi / 4
                u = self.u * cos(t) + Y * sin(t)
                n = (Y * cos(t) - self.u * sin(t)) * 0.059
                self.o.face([q, q + u * 0.136 - n, q + u * 0.293, q + u * 0.136 + n], "f3c878", LAITON)

    def batir(self):
        for niveau in range(1 + self.nb):
            self.etage(niveau)
        self.toiture()
        if self.i <= 13:
            for s in (-1, 1) if self.i <= 2 or self.galerie else (1 if self.i % 2 else -1,):
                self.descente(s)
        if self.i <= 2:
            self.enseigne()
        # Masque contenu dans l'intersection des niveaux, à l'écart de la galerie.
        recul = 2.17 if self.galerie else (1.39 if self.balcon else 0.53)
        self.g.masque(
            self.point(0, self.h / 2, (0.43 - recul) * 0.5),
            (self.w - 0.912, self.h - 0.07, self.d - recul - 0.43),
            self.angle,
        )


def installer(g):
    r = reseau()
    assert len(r["portes"]) == 46
    for porte in r["portes"]:
        i = porte["index"]
        b = r["batiments"][i]
        assert b[0] in ("taran-maison", "taverne", "loges")
        _Maison(g, i, b, porte["sens"]).batir()
