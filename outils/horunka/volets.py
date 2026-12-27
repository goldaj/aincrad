"""Axes de fenêtre et de gonds en façade, habillage réutilisable des ouvertures."""

from math import cos, sin, pi
from random import Random

from instances import Serie
from maillage import Lot, V, X, Y, Z, FER, LAITON, GRAVURE, GRÈS, PLEIN, BLANC, rgb

NOYER = "693928"
CHENE = "a06039"
TROU = "36272a"
FONTE = "3c3a40"
MIE = "d79957"
OR = "db9e4e"


def panneau(materiaux, persienne):
    nom = "Persienne" if persienne else "Vantail"
    m = Lot("Modele_" + nom, groupe="Pépinière")
    # Largeur nominale 59 cm. Les deux faces d'un volet entrebâillé restent visibles.
    if persienne:
        for i in range(13):
            m.taille_douce(
                Y * (i - 6) * 0.094,
                (0.458, 0.116, 0.039),
                BLANC,
                GRAVURE,
                (X, Y * 0.925 + Z * 0.38, Z * 0.925 - Y * 0.38),
                k=0,
                coupe=0.008,
            )
    else:
        for i, ton in enumerate(["ece5da", BLANC, "faf3e6", "eae0df"]):
            m.taille_douce(X * (i - 1.5) * 0.117, (0.115, 1.241, 0.046), ton, GRAVURE, coupe=0.008)
        for t in (-1, 1):
            m.poutre(
                -X * 0.214 - 0.407 * Y + t * 0.037 * Z,
                X * 0.214 + 0.407 * Y + t * 0.037 * Z,
                0.063,
                "d3c4b8",
                GRAVURE,
                0.044,
            )
    for s in (-1, 1):
        m.taille_douce(s * 0.254 * X, (0.082, 1.389, 0.085), "e7e1d8", GRAVURE, k=1, coupe=0.01)
        m.taille_douce(s * 0.648 * Y, (0.592, 0.104, 0.09), BLANC, GRAVURE, k=0, coupe=0.012)
        for t in (-1, 1):
            q = s * 0.49 * Y + t * 0.045 * Z
            m.taille_douce(q, (0.588, 0.073, 0.038), "eee2da", GRAVURE, k=0, coupe=0.006)
            m.taille_douce(q + 0.024 * t * Z, (0.544, 0.042, 0.018), FONTE, FER, k=0, coupe=0.006)
            for x in (-0.241, 0, 0.241):
                p = q + X * x + 0.032 * t * Z
                m.fut(p, p + 0.012 * t * Z, 0.016, 0.009, OR, LAITON, 8)
    m.finir(materiaux)


def notes(materiaux):
    """Habillage de la traverse supérieure, du fronton et des deux corbeaux sous l'appui."""
    m = Lot("Modele_Embrasure", groupe="Pépinière")
    m.taille_douce(Y * 0.836 + 0.135 * Z, (1.623, 0.061, 0.274), NOYER, GRAVURE, k=0, coupe=0.012)
    m.taille_douce(Y * 0.794 + 0.243 * Z, (1.571, 0.036, 0.089), MIE, GRAVURE, k=0, coupe=0.009)
    m.taille_douce(0.081 * Z + Y * 0.733, (1.228, 0.038, 0.286), NOYER, GRAVURE, k=0, coupe=0.009)
    m.taille_douce(Z * 0.168 - Y * 0.779, (1.623, 0.089, 0.336), "f6d5aa", GRÈS, k=0, coupe=0.024)
    m.taille_douce(Z * 0.131 - Y * 0.846, (1.524, 0.06, 0.231), CHENE, GRAVURE, k=0, coupe=0.016)
    for s in (-1, 1):
        p = s * 0.605 * X
        m.taille_douce(p + 0.154 * Z, (0.075, 1.413, 0.068), CHENE, GRAVURE, coupe=0.011)
        m.taille_douce(p + 0.189 * Z, (0.035, 1.412, 0.041), "ca8350", GRAVURE, coupe=0.007)
        for h in (0.611, -0.611):
            m.taille_douce(p + Y * h + 0.194 * Z, (0.116, 0.135, 0.064), NOYER, GRAVURE, k=2, coupe=0.032)
            m.fut(p + Y * h + 0.222 * Z, p + Y * h + 0.239 * Z, 0.027, 0.02, OR, LAITON, 8)
        m.taille_douce(p - Y * 0.954 + Z * 0.104, (0.133, 0.239, 0.167), NOYER, GRAVURE, coupe=0.023)
        m.poutre(p - Y * 1.013 + Z * 0.112, p - Y * 0.874 + Z * 0.264, 0.076, CHENE, GRAVURE)
        m.taille_douce(p + 0.032 * Z + Y * 0.714, (0.174, 0.081, 0.345), MIE, GRAVURE, k=2, coupe=0.013)
    m.finir(materiaux)
    m = Lot("Modele_PetitsBois", groupe="Pépinière")
    for s in (-1, 1):
        p = 0.269 * s * X + Z * 0.188
        m.taille_douce(p, (0.027, 1.29, 0.033), LIN, GRAVURE, coupe=0.006)
        m.taille_douce(p + 0.388 * Y, (0.492, 0.027, 0.032), LIN, GRAVURE, k=0, coupe=0.005)
        m.taille_douce(p - 0.263 * Y, (0.492, 0.024, 0.032), LIN, GRAVURE, k=0, coupe=0.005)
    m.finir(materiaux)
    m = Lot("Modele_Vitrail", groupe="Pépinière")
    for s in (-1, 1):
        p = 0.271 * s * X + Z * 0.186
        for t in (-1, 1):
            d = p + t * 0.127 * X + 0.397 * Y
            for u in (-1, 1):
                m.poutre(d + 0.257 * Y, d + 0.122 * u * X, 0.02, "be8a4c", LAITON)
                m.poutre(d + 0.122 * u * X, d - 0.258 * Y, 0.02, "be8a4c", LAITON)
        for h in (0.19, -0.551):
            m.taille_douce(p + h * Y, (0.156, 0.116, 0.023), "c08949", LAITON, k=2, coupe=0.048)
            m.taille_douce(p + h * Y + 0.011 * Z, (0.105, 0.078, 0.024), BLEU, PLEIN, k=2, coupe=0.037)
    m.finir(materiaux)


LIN = "f6dca5"
BLEU = "2a7781"
TEINTES = {
    "maison-est": "597d85",
    "maison-ouest": "337970",
    "logement": "8f4b39",
    "maison-sud": "497263",
    "maison-verger": "677d46",
    "restaurant": "487166",
    "auberge-h": "397165",
    "armes-h": "36506b",
    "objets-h": "268587",
}


def reserves(mat):
    panneau(mat, True)
    panneau(mat, False)
    notes(mat)


class Ouvrants:
    def __init__(self, m, profil, depot):
        self.m = m
        self.id = profil["id"]
        self.f = profil["facade"]
        self.teinte = TEINTES.get(self.id, "874638")
        self.depot = depot
        self.lots = {}
        self.rng = Random("volet-" + self.id)
        self.persienne = self.id in ["logement", "maison-est", "auberge-h", "maison-verger", "objets-h"]

    def lot(self, modele):
        if modele not in self.lots:
            self.lots[modele] = Serie(self.depot, modele, self.id, "fenetre", self.m.centre, self.m.angle)
        return self.lots[modele]

    def poser(self, centre, face, largeur, riche, plantes=False, etage=False, flanc=False):
        if self.id == "etable":
            return
        c = V(centre)
        rng = self.rng
        u = Y.cross(face)
        w = 0.853 if flanc else 1.0
        t = 0.029 if flanc else 0.0
        p = c + face * t
        self.lot("Embrasure").poser(p, u * w, Y, face, "ffffff")
        k = rng.random()
        if k < 0.228 or self.id in ["restaurant", "auberge-h"] and k < 0.465:
            self.lot("Vitrail").poser(p, u * w, Y, face, "ffffff")
        elif k < 0.73:
            self.lot("PetitsBois").poser(p, u * w, Y, face, "ffffff")
        devant = face == Z * self.f
        battant = 0.581 * w
        # Le gond n'ouvre jamais dans la jardinière ni dans l'axe du commerce.
        if not riche and rng.random() < (0.521 if flanc else 0.398):
            return
        if flanc and largeur < 1.78:
            return
        modele = "Persienne" if self.persienne else "Vantail"
        fermes = not plantes and not devant and rng.random() < 0.231
        si_entrebaille = not plantes and not fermes and rng.random() < 0.19
        max_portee = largeur * 0.5 - 0.135 - 0.635 * w
        for signe in (-1, 1):
            s = 1 if signe == 1 else -1
            if fermes:
                angle = pi - rng.uniform(0.016, 0.047)
            elif si_entrebaille and (s == 1 or rng.random() > 0.73):
                angle = rng.uniform(1.38, 2.597)
            else:
                angle = rng.uniform(0.064, 0.285)
                if max_portee < battant:
                    angle = max(angle, 0.951 if flanc else 0.597)
                if plantes:
                    angle = min(angle, 0.211)
            largeur_libre = (
                battant if angle > 1.17 else min(battant, max(0.269, max_portee / max(0.19, cos(angle))))
            )
            axe = u * cos(angle) + s * face * sin(angle)
            z = axe.cross(Y)
            pivot = p + s * u * 0.636 * w + face * 0.219
            q = pivot + s * axe * (largeur_libre * 0.5)
            ton = rgb(self.teinte)
            variante = rng.uniform(0.819, 1.143)
            couleur = tuple(v * variante for v in ton) + (12.0,)
            self.lot(modele).poser(q, axe * (largeur_libre / 0.59), Y, z, "ffffff", couleur)
            for h in (0.511, -0.511):
                self.m.fut(pivot + Y * (h - 0.066), pivot + Y * (h + 0.066), 0.025, 0.025, FONTE, FER, 8)
