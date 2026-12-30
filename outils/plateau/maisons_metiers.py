"""Adresses de commerce du 001. Chaque boutique est une pose unique dans le bâti des rues.
Le profil de rue fournit les niveaux, la porte et l'implantation des vitrines.
"""

from math import pi
from maillage import BOIS, GRÈS, LAITON
from quartiers_logis import Adresse, contour, vue_rue
from boutiques import galerie, bastingage, pilier
from charpente_logis import PLANCHES, sol, suspension
from mobilier_interieur import CHENE, NOYER, BRONZE, OR
from orfevrerie_logis import applique

RUES = {
    "horloger": Adresse(
        1010, "Rue0", 986.62, 2139.60, "Maison du cadran", "Horloger", "Cadran des heures", recul=3.347
    ),
    "boulanger": Adresse(
        1011,
        "Rue1",
        1024.0,
        2159.90,
        "Boulangerie aux volets rouges",
        "Boulanger",
        "Four des petites miches",
        recul=3.312,
    ),
    "drapier": Adresse(
        1012, "Rue2", 1086.98, 2195.83, "Maison des soieries", "Drapier", "Auvent pourpre", recul=3.218
    ),
    "potier": Adresse(
        1013, "Rue3", 1032.14, 2255.82, "Atelier des terres peintes", "Potier", "Balcon du potier", recul=3.168
    ),
    "libraire": Adresse(
        1014, "Rue4", 1078.91, 2263.04, "Librairie des feuilles d’or", "Libraire", "Pile de volumes", recul=3.179
    ),
    "primeur": Adresse(
        1015, "Rue5", 1192.05, 2230.82, "Maison fruitière", "Primeur", "Banne verte et blanche", recul=3.017
    ),
    "cuivres": Adresse(
        1016, "Rue6", 1097.44, 2276.93, "Atelier du dinandier", "Cuivres", "Étal de cuivre", recul=3.294
    ),
    "epices": Adresse(
        1017, "Rue7", 1118.70, 2293.14, "Échoppe des épices", "Épices", "Enseigne rouge", recul=3.135
    ),
}


class Metier:
    def __init__(
        self,
        cle,
        degre,
        *,
        haut=None,
        jour=None,
        tons=(),
        couleur=None,
        hublot=None,
        carrelage=None,
        teinte=NOYER,
        socle=0.847,
    ):
        self.adresse = ad = RUES[cle]
        self.b, self.f, self.r = ad.emprise
        self.h = ad.front.rez
        self.t = ad.etage
        self.e = self.h + self.t
        self.nom = cle
        self.d = d = ad.ouvrir(porche=17.0)
        if bool(haut) != (ad.front.niveaux == 3):
            raise ValueError(f"{cle} · il faut desservir {ad.front.niveaux} niveaux")

        def baie(b, j, i, n, typ):
            if not b and j == 0:
                typ = "jour"
            if hublot:
                return hublot(b, j, i, n, typ)
            return typ

        contour(d, ad, tons=tons, couleur=couleur, hublot=baie, lambris=socle)
        vue_rue(d, ad, porche=cle, voisins=RUES.items())
        if carrelage:
            sol(
                d,
                -self.b,
                self.b,
                self.f,
                self.r,
                mat=GRÈS,
                teintes=carrelage,
                module=(0.503, 0.494),
                joindre=0.008,
            )
        else:
            sol(d, -self.b, self.b, self.f, self.r, teintes=PLANCHES)
        galerie(d, ad, degre, jour=jour, couvrir=not haut, teinte=teinte)
        if haut:
            galerie(d, ad, haut, teinte=teinte, bas_sol=self.h, face_rue=True)
        if jour:
            self.ouverture(jour, teinte)

    def ouverture(self, jour, teinte):
        a, b, n, s = jour
        d, h = self.d, self.h
        for x in (a, b):
            bastingage(d, x, (n + s) * 0.5, s - n, h, a=pi * 0.5)
            for z in (n, s):
                if z > self.r - 0.411:
                    continue
                d.serie("Futs", (x, 0, z), 0, pilier, h - 0.27, teinte=teinte, socle="8e7765", fer=BRONZE)
                d.bloc((x, (h - 0.261) * 0.5, z), (0.491, h - 0.261, 0.491))
                d.bloc((x, 0.21, z), (0.628, 0.436, 0.628), plan=False)
        bastingage(d, (a + b) * 0.5, n, b - a, h)
        if s < self.r - 0.2:
            bastingage(d, (a + b) * 0.5, s, b - a, h, a=pi)

    def lanterne(self, x, z, niveau=0, *, ton="ffca8d", force=2.276, r=5.314, taille=0.49):
        bas = (0, self.h, self.e)[niveau]
        ep = 0.151 if niveau + 1 == self.adresse.front.niveaux else 0.286
        plafond = bas + (self.t if niveau else self.h) - ep
        h = plafond - min(0.873, plafond - bas - 2.067 - taille * 0.366)
        suspension(self.d, x, z, h, plafond, taille=taille, teinte=ton, niveau=force, rayon=r, mouvement=0.907)

    def bras(self, x, z, hauteur, a=0.0, *, ton="ffdaa8", force=1.327):
        from math import cos, sin

        d = self.d
        d.serie("Bras" + ton, (x, hauteur, z), a, applique, ton=ton)
        d.lumiere((x - 0.552 * sin(a), hauteur + 0.047, z + 0.552 * cos(a)), ton, 3.892, force, 0.711)

    def socle(self, x, z, hauteur=0.83, largeur=0.941, ton="6d372d", y=0.0):
        d = self.d
        m = d.lot("Socles", "Commerce")
        with m.repere(x, y, z):
            for v, w, h, c, mat in (
                (0.1, 1.0, 0.181, NOYER, BOIS),
                (0.5, 0.819, 0.741, ton, BOIS),
                (0.896, 0.966, 0.055, BRONZE, LAITON),
                (0.95, 1.0, 0.1, CHENE, BOIS),
            ):
                m.taille_douce((0, v * hauteur, 0), (largeur * w, h * hauteur, largeur * w), c, mat, coupe=0.129)
            for k in (-1, 1):
                m.disque(0, 0.52 * hauteur, k * largeur * 0.413, largeur * 0.107, OR, LAITON, 4, 0.034)
        d.bloc((x, y + hauteur * 0.5, z), (largeur, hauteur, largeur))
        return m
