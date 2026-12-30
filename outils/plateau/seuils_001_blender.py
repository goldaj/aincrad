"""Petites scènes de raccord à la rue du 001, en mètres autour du seuil extérieur.

Le plan de chaque intérieur fournit la pose du porche et la normale de sortie.
Le décor extérieur et sa collision peuvent ainsi être chargés sans ouvrir la pièce.
"""

from pathlib import Path
from math import cos, sin, tau, pi
import sys

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))

from ensembles_blender import preparer, livrer
import cour_ferme
import perrons_moulins
import rive_pavillon
import rue_artisans
import rue_commerces
from lointain_logis import relief
from bati_formes import Facade
from interieurs_001_blender import cercle, profil, cadre, losange, flamme
from interieur_palais import sceau, OR, DORURE, OMBRE, ANCIEN, FER_BLEU, ARETE, CIEL
from appareil_interieur import grille
from maillage import X, Y, LAITON, LIMBE, FER, GRÈS, BOIS, ÉMAIL, BLOC, LAMPE, melange


def palais(m, appuis):
    """Le dernier portique du hall donne l'échelle des vantaux de la galerie."""
    # La protection de la porte s'étend à 1,77 m devant la face nue du bâtiment.
    m.bloc((0, 5.61, -1.688), (11.72, 12.12, 1.001), OMBRE, FER)
    m.disque(0, 7.011, -1.646, 5.657, ANCIEN, FER, 40, h=1.177)
    m.arc(0, 7.016, -0.893, 5.111, 1.028, 0.948, FER_BLEU, FER, 0.794, segments=33)
    m.arc(0, 7.011, -0.832, 5.061, 0.132, 1.203, OR, LAITON, 0.794, segments=33)
    for s in (-1, 1):
        m.bloc((s * 5.623, 3.126, -0.883), (1.079, 7.866, 1.046), FER_BLEU, FER)
        m.bloc((s * 5.192, 3.332, -0.386), (0.113, 7.373, 0.154), OR, LAITON)
        m.bloc((s * 2.561, 3.313, -0.848), (5.07, 7.619, 0.571), ANCIEN, FER)
        for k in range(3):
            u = s * (0.911 + 1.655 * k)
            cadre(m, u, 3.872, -0.501, 1.583, 5.179, 0.122, ARETE, FER)
            losange(m, u, 3.87, -0.419, 0.681, 2.411, OMBRE, FER, 0.114)
            losange(m, u, 3.87, -0.291, 0.221, 1.034, OR, LAITON, 0.083)
        for y in (0.22, 0.813, 6.52, 6.911):
            m.bloc((s * 2.594, y, -0.378), (5.076, 0.221, 0.238), FER_BLEU, FER)
            for i in range(12):
                u = s * (0.277 + i * 0.411)
                m.fut((u, y, -0.263), (u, y, -0.199), 0.05, 0.049, DORURE, LAITON, 8)
        m.disque(s * 0.551, 1.643, -0.256, 0.264, OMBRE, FER, 24, h=0.104)
        m.fut((s * 0.551, 1.643, -0.31), (s * 0.551, 1.643, -0.02), 0.076, 0.058, OR, LAITON, 12)
        cercle(m, (s * 0.551, 1.452, -0.079), X, Y, 0.19, 0.041, DORURE, n=22)
        m.bloc((s * 0.097, 4.91, -0.362), (0.151, 10.312, 0.226), OR, LAITON)
        m.bloc((s * 3.771, 0.04, -0.367), (2.524, 0.054, 0.143), CIEL, LAMPE)
        # Deux veilleuses encadrent la zone de franchissement.
        x, z = s * 5.615, 1.108
        appuis.fut((x, -0.187, z), (x, 1.827, z), 0.516, 0.41, OMBRE, FER, 12)
        profil(
            m,
            x,
            -0.186,
            z,
            [
                (0, 0.52),
                (0.339, 0.511),
                (0.581, 0.347),
                (0.71, 0.225),
                (1.318, 0.193),
                (1.634, 0.547),
                (1.722, 0.534),
                (1.833, 0.429),
            ],
            FER_BLEU,
            ÉMAIL,
            16,
        )
        for h, r, e in (
            (0.179, 0.544, 0.091),
            (0.46, 0.341, 0.074),
            (1.162, 0.341, 0.141),
            (1.512, 0.568, 0.061),
        ):
            m.couronne(x, h, z, r, e, OR, LAITON, 16)
        flamme(m, (x, 1.644, z), 1.237)
    for i in range(21):
        a = pi * (i + 0.5) / 21
        m.poutre(
            (1.897 * cos(a), 7.124 + 1.58 * sin(a), -0.764),
            (5.2 * cos(a), 7.124 + 4.063 * sin(a), -0.736),
            0.118,
            ARETE,
            FER,
        )
    sceau(m, 0, 8.305, -0.294, 1.821, rayons=12)
    m.bloc((0, 3.41, -0.313), (0.046, 7.287, 0.073), CIEL, LAMPE)


def treuil(m, x, y, z):
    brun = "715446"
    sombre = "302f36"
    bronze = "a9895e"
    with m.repere(x, y, z):
        for s in (-1, 1):
            m.fut((0, 0, 0.63 * s), (0, 0, 0.71 * s), 0.819, 0.819, brun, BOIS, 28)
            cercle(m, (0, 0, 0.721 * s), X, Y, 0.756, 0.052, bronze, FER, n=28)
            for i in range(8):
                a = tau * i / 8
                m.poutre(
                    (0, 0, 0.733 * s), (0.676 * cos(a), 0.676 * sin(a), 0.733 * s), 0.118, sombre, FER, 0.087
                )
                m.fut(
                    (0.673 * cos(a), 0.673 * sin(a), 0.738 * s),
                    (0.673 * cos(a), 0.673 * sin(a), 0.821 * s),
                    0.047,
                    0.042,
                    bronze,
                    LAITON,
                    8,
                )
        m.fut((0, 0, -0.988), (0, 0, 0.951), 0.163, 0.165, bronze, FER, 14)
        for i in range(11):
            cercle(m, (0, 0, i * 0.108 - 0.545), X, Y, 0.399, 0.061, "a48258", BOIS, n=20)
        m.bloc((0.314, 0.12, 0.871), (0.669, 0.167, 0.115), sombre, FER)
        m.fut((0.598, 0.117, 0.896), (0.598, 0.117, 1.25), 0.068, 0.064, brun, BOIS, 9)
        m.bloc((0, -0.941, 0), (0.971, 0.43, 1.56), brun, BOIS)
        for s in (-1, 1):
            for dz in (-0.43, 0.43):
                m.poutre((0.36 * s, -0.938, dz), (0.19 * s, 0.029, dz), 0.141, brun, BOIS)
            m.bloc((s * 0.411, -1.759, 0), (0.166, 1.566, 1.464), brun, BOIS)


def douves(m, appuis):
    """Culée de la chaussée nord, épaisse jusqu'à l'escalier des égouts."""
    GRES = "8f8e86"
    ACIER = "566674"
    ROCHE = "515461"
    OXYDE = "507473"
    MIEL = "c5a076"
    # Extrados, deux piles et mur de fond. La grille franchissable est alignée sur l'axe du bas.
    appuis.bloc((0, 1.675, -1.746), (10.47, 6.77, 5.211), ROCHE)
    m.bloc((0, 1.729, -2.626), (10.33, 6.719, 3.007), ROCHE, BLOC)
    m.bloc((0, 3.49, -0.383), (9.875, 3.176, 1.581), ROCHE, BLOC)
    m.bloc((0, 4.847, -1.79), (10.649, 0.491, 5.223), GRES, GRÈS)
    m.bloc((0, 5.229, -1.79), (10.997, 0.188, 5.415), OXYDE, FER)
    m.bloc((0, 5.361, -1.79), (10.81, 0.184, 5.256), ACIER, FER)
    m.bloc((0, 1.19, 0.416), (3.557, 4.719, 0.21), "192539", FER)
    m.disque(0, 2.487, 0.417, 1.772, "192539", FER, 32, h=0.225)
    grille(m, 0, -0.684, 0.613, 3.357, 3.256, espacement=0.207, ton=ACIER, bagues=MIEL)
    m.arc(0, 2.447, 0.641, 1.71, 0.492, 0.565, GRES, GRÈS, 1.0, segments=19)
    for k in range(13):
        x = (k - 6) * 0.243
        m.fut((x, 2.401, 0.604), (x, 2.41 + (1.71**2 - x * x) ** 0.5, 0.604), 0.041, 0.039, ACIER, FER, 7)
    for h, e, c in ((2.411, 0.199, ACIER), (2.637, 0.083, MIEL), (0.21, 0.173, ACIER)):
        m.bloc((0, h, 0.723), (3.613, e, 0.121), c, FER)
    m.bloc((0, 1.792, 0.677), (0.108, 4.152, 0.136), MIEL, LAITON)
    sceau(m, 0, 2.998, 0.793, 0.656, sombre=True)
    for s in (-1, 1):
        m.bloc((s * 3.46, 1.6, -1.647), (3.446, 6.34, 4.64), ROCHE, BLOC)
        m.bloc((s * 1.973, 1.058, 0.624), (0.524, 2.91, 0.598), GRES, GRÈS)
        for x in (2.341, 4.757):
            m.bloc((x * s, 1.655, 0.638), (0.59, 6.041, 0.71), GRES, GRÈS)
            for h, k, c in (
                (0.361, 0.404, ACIER),
                (0.68, 0.061, MIEL),
                (3.549, 0.16, OXYDE),
                (4.603, 0.273, ACIER),
            ):
                m.bloc((x * s, h, 0.692), (0.812, k, 0.817), c, FER)
        appuis.bloc((s * 3.536, 1.233, 0.783), (3.406, 4.68, 0.777), ROCHE)
        tr = s * 3.51
        m.lanterne(tr, 3.128, 1.269, 1.41)
        m.bloc((tr, 2.247, 0.806), (1.616, 0.183, 0.602), GRES, GRÈS)
        for k in range(4):
            m.bloc((tr, 0.56 + 0.405 * k, 0.71), (1.512, 0.339, 0.154), melange(GRES, 0.61 + 0.09 * k), GRÈS)
        m.couronne(s * 4.667, 5.502, -0.026, 0.524, 0.43, ACIER, FER, 12)
        m.fut((s * 4.667, 5.71, -0.026), (s * 4.667, 6.684, -0.026), 0.267, 0.183, OXYDE, FER, 12)
        m.boule((s * 4.667, 6.797, -0.026), (0.25, 0.36, 0.25), MIEL, LAITON, 10, 5)
        for j in range(3):
            x = s * (7.31 + 4.31 * j)
            m.bloc((x, -0.245, -2.761), (4.32, 1.547, 1.36), GRES, BLOC)
            m.bloc((x, 0.605, -2.761), (4.329, 0.164, 1.441), ACIER, FER)
            appuis.bloc((x, -0.341, -2.761), (4.329, 2.104, 1.44), ROCHE)
            for t in range(3):
                u = x + s * (t - 1) * 1.354
                m.bloc((u, 1.032, -2.761), (0.16, 0.954, 0.19), ACIER, FER)
                m.boule((u, 1.566, -2.761), (0.117, 0.162, 0.117), MIEL, LAITON, 8, 4)
            m.bloc((x, 1.461, -2.761), (4.314, 0.102, 0.164), OXYDE, FER)
        for i in range(4):
            x = s * (5.155 + i * 4.308)
            m.bloc((x, -0.523, -2.782), (0.769, 3.956, 1.844), ACIER, GRÈS)
            m.bloc((x, 1.467, -2.782), (0.974, 0.181, 1.953), GRES, GRÈS)
        # Arcades sous le tablier vues du canal.
        for j in range(3):
            x = s * (7.31 + 4.31 * j)
            m.arc(x, -0.983, -3.502, 1.813, 0.268, 0.421, ACIER, BLOC, 0.644, segments=15)
        appuis.bloc((s * 11.643, 1.049, -2.761), (12.98, 1.2, 0.29), ACIER)
        # Abords du canal, piles de l'ouvrage et anneaux d'amarrage.
        for i in range(7):
            x = s * (6.468 + 2.036 * i)
            cercle(m, (x, 0.419, -3.516), X, Y, 0.173, 0.035, MIEL, FER, 14)
            m.fut((x, 0.561, -3.361), (x, 0.561, -3.618), 0.061, 0.054, MIEL, FER, 9)
            if i % 2 == 0:
                u = s * (6.181 + 2.031 * i)
                for k in range(4):
                    m.boule(
                        (u + 0.129 * k, -0.976, -3.569),
                        (0.512, 0.735, 0.418),
                        m.r.choice(("4c5661", "657062", "786f61")),
                        GRÈS,
                        7,
                        4,
                        0.245,
                    )
    treuil(m, 6.614, 1.159, -0.957)
    appuis.bloc((6.614, 0.894, -0.871), (1.675, 2.459, 1.88), ACIER)
    for s in (-1, 1):
        m.poutre((0.0, 5.427, -1.849), (3.621 * s, 5.576, -1.849), 0.218, OXYDE, FER, 0.144)
    # Fond lisible depuis la rive opposée.
    grille(m, 0, 0.019, -4.271, 7.884, 3.835, espacement=0.27)
    for x in (-3.82, 0.0, 3.82):
        m.bloc((x, 0.917, -4.22), (0.384, 7.83, 0.412), ACIER, GRÈS)
    m.bloc((0, -0.362, -4.101), (9.693, 0.727, 0.714), GRES, GRÈS)


def eglise(m, appuis):
    from jardins_logis import parvis

    parvis(m, appuis)


OUVRAGES = {
    "palais": palais,
    "douves": douves,
    "eglise": eglise,
    "ferme": cour_ferme.ferme,
    "grange": cour_ferme.grange,
    "ecurie": cour_ferme.ecurie,
    "auberge": rue_commerces.auberge,
    "armurerie": rue_commerces.armurerie,
    "occasion": rue_commerces.occasion,
    "horloger": rue_artisans.horloger,
    "boulanger": rue_artisans.boulanger,
    "drapier": rue_artisans.drapier,
    "potier": rue_artisans.potier,
    "libraire": rue_artisans.libraire,
    "primeur": rue_artisans.primeur,
    "cuivres": rue_artisans.cuivres,
    "epices": rue_artisans.epices,
    "pavillon": rive_pavillon.pavillon,
    "carillon": perrons_moulins.carillon,
    "huilerie": perrons_moulins.huilerie,
    "papeterie": perrons_moulins.papeterie,
}


def lancer():
    mats = preparer()
    modeles = {}
    for i, (cle, batir) in enumerate(OUVRAGES.items()):
        m = Facade("Rue_" + cle + "_0", "Ouvrages")
        a = Facade("Appuis_" + cle + "_0", "Appuis")
        batir(m, a)
        # 46 sans ancrage est réservé aux feuilles tombées sur le relief du plateau.
        # Les feuilles des bacs et des pots doivent rester solidaires de leur tige.
        m.uv2 = [(t, -13.0 if t == LIMBE and v > -11.5 else v) for t, v in m.uv2]
        objets = [m.finir(mats), a.finir(mats)]
        for objet in objets:
            objet.location.x = 69.0 * i
        modeles[cle] = objets
    # Les trois fenêtres donnent sur un même relief éditable, sans solides dupliqués.
    fond = Facade("FondVallee_0", "Lointains")
    relief(fond)
    objet = fond.finir(mats)
    objet.location.y = 312.0
    modeles["fond_vallee"] = [objet]
    livrer(
        "Seuils001",
        "seuils_001",
        modeles,
        (34.5 * (len(modeles) - 1), 0.0, 5.0),
        31.0 + 39.0 * len(modeles),
        masques=("Appuis", "Lointains"),
    )


if __name__ == "__main__":
    lancer()
