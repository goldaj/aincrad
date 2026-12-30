"""Ferme orientale de Tolbana. Trois bâtiments du même clos, trois portes existantes.

Zéro devant chaque porte dans le sens sortant, en mètres. Pour le corps de
ferme, l'est est +x, le sud +z. L'escalier ne change pas de plateau.
"""

from math import pi
from maillage import BOIS, GRÈS, LAITON, ÉMAIL, ÉTOFFE, BLOC, CHAUX
from mobilier_interieur import (
    marqueterie,
    CHENE,
    NOYER,
    BRONZE,
    OR,
    BOIS_NOIR,
    lame,
    rang,
    vase,
    bouquet,
    carpette,
    pietement,
    coffre,
    cierge,
    etagere,
    parchemin,
    chandelier,
    lit,
    tenture,
)
from charpente_logis import (
    place,
    CHARPENTE,
    CIDRE,
    PIERRE,
    MERISIER,
    PIN,
    CHAUX_CHAUDE,
    retombe,
    suspension,
    sol,
    escalier,
    poutres,
    mur,
    huis,
    Baie,
    PLANCHES,
    TOMETTES,
)
from interieurs_001_blender import Interieur
from objets_logis import linge, panier, caissette, sac, futaille, foyer, vaisselier, sieges
from profils import tour
from cour_ferme import horizon, seuil
from bain_logis import bain
from salles_eglise import chaise
from vaisselle import bol, tasse, verseuse, gobelet, pain

H = 3.588
BORD = 12.19
FOND = -13.489
POUTRE = 3.218
CHAMBRE = 5.209
CONDUIT = 7.451
ETAMINE = "ac864d"
TEINTE = "b87246"
IVOIRE = "f0d7ae"
ROUILLE = "8a4033"
BLEU = "395464"
CERISE = "92382b"
PEINT = "698164"
SOL_BAIN = ("bfad8c", "cbb998", "bbad94", "cdb99f", "b9a98c")


def vitrage(d):
    # Même façade que le bâtiment de bati_bourgs. Les quatre côtés ne sont pas interchangeables.
    for haut in (False, True):
        y = H if haut else 0
        zbaie = 5.161 - H if haut else 1.913
        h = 1.391 if haut else 1.515
        hh = 3.247 if haut else H - 0.316
        for s in (-1, 1):
            avant = s == 1
            baies = []
            for j in range(7):
                x = (j - 3) * 24.64 / 7
                nom = "Haut" if haut else "Bas"
                couleur = PIN if not haut else ROUILLE
                if avant and not haut and j == 3:
                    baies.append(huis(0, 2.527, 2.758, ferme=True, couleur="794331"))
                    continue
                if not haut and j % 4 == 0:
                    typ = "clos"
                elif haut and avant and j == 1:
                    # Le miroir de la partie sèche occupe la face intérieure du volet.
                    typ = "clos"
                elif haut and avant and j in (2, 3, 4):
                    typ = "libre"
                elif haut and avant and j == 0:
                    typ = "jour"
                    couleur = "56827a"
                    nom = "Bain"
                elif haut and avant:
                    typ = "rideau"
                    couleur = "aa8362"
                else:
                    typ = "vue"
                baies.append(Baie(-x if avant else x, 1.368, zbaie, h, typ, nom + typ.capitalize(), couleur))
            mur(
                d,
                0,
                -0.116 if avant else FOND,
                2 * BORD,
                hh,
                y=y,
                a=pi if avant else 0,
                baies=baies,
                lambris=0.61 if haut else 0.801,
            )
            baies = []
            est = s == 1
            for j in range(-1, 2):
                z = -6.82 + j * 13.64 / 3
                if haut and not est and j == 1:
                    continue  # dos de l'arrivée d'eau
                typ = "jour" if haut and est and j == 0 else "vue"
                couleur = "38666a" if haut and est else PIN
                ident = ("Est" if est else "Ouest") + ("Haut" if haut else "Bas") + typ.capitalize()
                baies.append(Baie((z + 6.82) * s, 1.368, zbaie, h, typ, ident, couleur))
            mur(d, s * BORD, -6.82, -FOND - 0.001, hh, y=y, a=s * pi * 0.5, baies=baies, lambris=0.636)
            for x in (-10.586, 0, 10.586):
                d.lumiere(
                    (x, y + 1.97, -1.147 if avant else -12.403),
                    "ffdfac" if avant else "c3e3ed",
                    4.198,
                    1.227 if avant else 1.021,
                )


def charpente(d):
    m = d.lot("Comble", "Charpente")
    # Les quatre versants restent sous les tuiles. Plafond dans le brisis de la toiture, grenier perdu au-dessus.
    for s in (-1, 1):
        a, b = (-0.11, -3.806) if s == 1 else (FOND, -9.817)
        for i in range(-6, 7):
            x = i * 1.885
            m.face(
                [(x - 0.944, 6.759, a), (x + 0.944, 6.759, a), (x + 0.944, 9.069, b), (x - 0.944, 9.069, b)],
                "995c38",
                BOIS,
            )
        for z1, z2, v, t in [(a, b, 6.773, 9.067)]:
            for j in range(7):
                z = z1 + (z2 - z1) * j / 6
                yy = v + (t - v) * j / 6
                m.bloc((0, yy - 0.026, z), (24.387, 0.089, 0.092), CHENE, BOIS)
        m.bloc((0, 6.704, a), (24.489, 0.289, 0.341), NOYER, BOIS)
        # Reprise des pignons sur les cloisons longitudinales.
        for xx in (-BORD, -CHAMBRE, CHAMBRE, BORD) if s == 1 else (-BORD, CHAMBRE, BORD):
            m.face([(xx, 6.71, a), (xx, 6.71, b), (xx, 9.123, b)], CHAUX_CHAUDE, CHAUX)
            if s == 1:
                m.bloc(
                    (xx, 7.88, -5.541 if xx == -CHAMBRE else -6.81),
                    (0.198, 2.364, 3.499 if xx == -CHAMBRE else 6.114),
                    CHAUX_CHAUDE,
                    CHAUX,
                )
    for side in (-1, 1):
        m.bloc((side * BORD, 6.592, -6.82), (0.377, 0.246, 13.43), CHARPENTE, BOIS)
    for x in (-12.052, -8.798, -5.223, -1.759, 1.759, 5.223, 8.798, 12.052):
        m.bloc((x, 6.581, -6.82), (0.174, 0.238, 13.43), CHARPENTE, BOIS)
        for s in (-1, 1):
            m.poutre((x, 6.58, -6.82 + s * 6.563), (x, 8.936, -6.82 + s * 2.914), 0.21, NOYER)
            m.poutre((x, 6.621, -6.82 + s * 4.121), (x, 8.949, -6.82 + s * 3.068), 0.179, CHENE)
            m.bloc((x, 7.773, -6.82 + s * 3.012), (0.136, 2.326, 0.173), NOYER, BOIS)
            m.bloc((x, 6.577, -6.82 + s * 6.461), (0.258, 0.314, 0.391), CIDRE, BOIS)
            for j in (-1, 1):
                m.disque(x, 6.598, -6.82 + s * 6.253, 0.041, BRONZE, LAITON, 8, 0.014)
    for i in range(-5, 6):
        m.bloc((0, 9.06, -6.813 + i * 0.557), (24.433, 0.116, 0.558), CHENE, BOIS)
    for z in (-9.792, -7.873, -5.831, -3.851):
        m.bloc((0, 8.836, z), (24.465, 0.301, 0.348), NOYER, BOIS)
    d.bloc((0, 9.091, -6.807), (24.389, 0.162, 13.397), plan=False)
    # Poteaux de décharge de part et d'autre du passage.
    for u in (-2.742, 2.742):
        for v in (-8.276, -3.318):
            m.taille_douce((u, 1.592, v), (0.214, 3.187, 0.214), NOYER, BOIS)
            m.bloc((u, 0.184, v), (0.336, 0.368, 0.336), PIERRE, GRÈS)
            m.bloc((u, 2.934, v), (0.349, 0.29, 0.331), CHENE, BOIS)
            for s in (-1, 1):
                m.poutre((u, 2.121, v), (u + 0.991 * s, 3.173, v), 0.132, CHENE)
            d.bloc((u, 1.562, v), (0.298, 3.124, 0.298))
    # Les pendentifs des deux grandes cheminées suivent les souches de la toiture.
    for s in (-1, 1):
        m.bloc((s * CONDUIT, 8.372, -7.986), (1.187, 2.16, 0.889), PIERRE, BLOC)


def monter(d):
    # La trémie laisse une volée entière à découvert, avec un palier avant la porte du logement.
    x0, x1 = -8.823, -1.427
    z = -11.842
    w = 1.943
    nord, sud = z - w * 0.5, z + w * 0.5
    sol(d, -BORD, 2.742, FOND, -0.103, teintes=TOMETTES, module=(0.385, 0.383), mat=GRÈS, joindre=0.008)
    sol(d, 2.742, BORD, FOND, -0.103, teintes=PLANCHES)
    for a, b, u, v in [
        (-BORD, BORD, FOND, nord),
        (-BORD, x0, nord, sud),
        (x1, BORD, nord, sud),
        (-BORD, BORD, sud, -7.301),
        (-BORD, -CHAMBRE, -7.301, -3.73),
        (-CHAMBRE, BORD, -7.301, -0.103),
    ]:
        sol(d, a, b, u, v, y=H)
    sol(d, -BORD, -CHAMBRE, -3.73, -0.103, y=H, mat=GRÈS, teintes=SOL_BAIN, module=(0.558, 0.578), joindre=0.006)
    poutres(d, -BORD, BORD, sud + 0.091, -0.173, POUTRE, fermer=False, portee=1.827)
    poutres(d, x1 + 0.129, BORD, FOND + 0.047, sud, POUTRE, fermer=False)
    poutres(d, -BORD, x0 - 0.087, FOND + 0.047, sud, POUTRE, fermer=False)
    escalier(d, x0, x1, z, w, H, n=20, retour=0)
    d.repere("Escalier", x0 - 0.819, z)
    d.repere("Palier", -0.313, z, H)
    # Couloir court débouchant sur le séjour. Les embrasures sont laissées ouvertes.
    for s in (-1, 1):
        mur(d, s * 1.473, -8.917, 3.166, 5.44, y=H, a=pi * 0.5, cloison=True, baies=[huis(0.059, 1.492, 2.264)])
        for i in (-1, 1):
            with d.lot("Seuils").repere(s * (1.212 if i < 0 else 1.326), H, -10.492):
                m = d.lots["Seuils"]
                m.bloc((0, 1.589, 0), (0.089, 3.182, 0.13), CHARPENTE, BOIS)
    mur(d, 0, -7.301, 2 * CHAMBRE, 5.467, y=H, baies=[huis(0.0, 2.057, 2.514)], cloison=True)
    for s in (-1, 1):
        haut = 3.231
        limite = FOND if s > 0 else -7.301
        l = -limite - 0.124
        mur(
            d,
            s * CHAMBRE,
            (limite - 0.124) * 0.5,
            l,
            haut,
            y=H,
            a=s * pi * 0.5,
            cloison=True,
            baies=[huis(s * (-4.365 - (limite - 0.124) * 0.5), 1.697)],
        )
        # Les pignons montent jusqu'aux rampants. Les espaces de stockage prennent le fond.
    mur(d, -(BORD + CHAMBRE) * 0.5, -7.301, BORD - CHAMBRE, 5.436, y=H, cloison=True)
    mur(
        d, (BORD + CHAMBRE) * 0.5, -10.112, BORD - CHAMBRE, 5.431, y=H, cloison=True, baies=[huis(-2.207, 1.512)]
    )
    suspension(d, -0.183, -10.427, H + 2.896, 8.411, niveau=1.66)
    carpette(d.lot("Tapis"), 0, H + 0.005, -9.046, 1.547, 2.825, "824434", "c98d42")


def chaire(m):
    chaise(m, True)


def tablee(m):
    pietement(m, 3.751, 1.324, 0.846, CHENE)
    with m.repere(y=0.848):
        m.bloc((0, 0.004, 0), (3.778, 0.007, 0.534), "c5b07a", ÉTOFFE)
        for k in (-1, 1):
            m.bloc((0, 0.011, k * 0.201), (3.774, 0.006, 0.029), ROUILLE, ÉTOFFE)
            m.bloc((1.873 * k, -0.243, 0), (0.035, 0.498, 0.539), "c7b37f", ÉTOFFE)
        for i in range(3):
            x = (i - 1) * 1.184
            for s in (-1, 1):
                with m.repere(x, 0, s * 0.422, 0 if s == 1 else pi):
                    bol(m, 0.0, 0, m.r, i % 2 == 0)
                    gobelet(m, 0.213, -0.048)
                    rang(m, (-0.182, 0.012, 0.116), (-0.138, 0.018, -0.054), 0.009, "8f8871", ÉMAIL, 6)
                    m.boule((-0.138, 0.019, -0.054), (0.023, 0.011, 0.036), "bab7a3", ÉMAIL)
        with m.repere(-1.17, 0.014, 0.017):
            verseuse(m)
        bouquet(m, 0.0, 0.013, 0.0, 0.307, n=6)
        for i in range(3):
            pain(m, 0.794 + 0.291 * i, -0.028, 0.137 + i * 0.12, m.r)


def salon(d):
    b = d.lot("Mobilier", "Logis")
    e = d.lot("Vaisselle", "Logis")
    d.repere("Séjour", 0.0, -5.623, H)
    d.repere("Fenêtre sud", -3.105, -0.61, H)
    # Séjour sur cour. Ne placer aucun meuble contre les trois croisées.
    with place(d, b, -2.899, -6.611, H, 3.247, 0.835, 1.19):
        sieges(b, 3.142, 0.846, "6e4932")
    with place(d, b, -2.881, -5.171, H, 2.115, 0.943, 0.548):
        pietement(b, 2.105, 0.942, 0.531, CHENE)
        with b.repere(0.0, 0.535, 0.0):
            with b.repere(-0.551, 0, -0.038):
                verseuse(b)
            tasse(b, -0.159, 0.233, 0.81, True)
            tasse(b, -0.054, -0.212, 1.374, False)
            with b.repere(0.519, 0, -0.028, 0.133):
                parchemin(b, 0, 0, 0, 0.406, 0.267)
    carpette(b, -2.894, H + 0.003, -5.212, 3.996, 3.294, "7c3734", "d7b172")
    # Flanc du séjour, au nord de la porte de la chambre.
    with place(d, b, 3.283, -6.769, H, 2.871, 0.731, 2.311):
        vaisselier(b, 2.826, 2.307)
    with place(d, b, 4.597, -1.926, H, 2.343, 0.754, 0.82, pi * 0.5):
        pietement(b, 2.313, 0.716, 0.812, CHENE)
        bouquet(b, 0.764, 0.821, 0.043, 0.374, petales=("a52633", "c9583b", "eea45e"), n=8)
        chandelier(b, -0.792, 0.819, 0.031, 0.61)
        with b.repere(y=0.824, a=0.031):
            parchemin(b, 0, 0, 0, 0.487, 0.344)
    with place(d, e, 3.711, -1.951, H, 0.549, 0.543, 1.101, -pi * 0.5):
        chaire(e)
    with place(d, e, -4.641, -1.788, H, 1.647, 0.617, 0.768, -pi * 0.5):
        coffre(e, 1.638, 0.731, 0.594, CIDRE)
        vase(e, -0.503, 0.756, 0, 0.311, "396a6a", anse=True)
    with e.repere(-2.984, H + 1.863, -7.091):
        marqueterie(e, 2.251, 1.091, "8b4940", "edbb6a", "bd8349", "5d4637")
    for s in (-1, 1):
        with e.repere(s * 1.758, H, -0.246, pi):
            e.taille_douce((0, 1.447, 0), (0.129, 3.063, 0.192), NOYER, BOIS)
            e.bloc((0, 2.611, 0.074), (0.187, 0.136, 0.208), BRONZE, LAITON)
        with e.repere(5.044 * s, H + 1.912, -2.049, s * pi * 0.5):
            tenture(e, 1.197, 1.537, ("3d665d" if s < 0 else "8a4732"), branches=6)
    # Les traverses hautes courent jusqu'au poteau d'angle, sans tronçon flottant.
    for s in (-1, 1):
        for z in (-0.327, -7.094):
            with e.repere(4.982 * s, H, z):
                e.bloc((0, 1.437, 0), (0.17, 2.966, 0.168), CHENE, BOIS)
                for y, r, t in [
                    (0.178, 0.318, NOYER),
                    (0.392, 0.247, MERISIER),
                    (2.634, 0.232, CIDRE),
                    (2.806, 0.281, NOYER),
                ]:
                    e.taille_douce((0, y, 0), (r, 0.146 if y > 0.22 else 0.319, r), t, BOIS)
                e.poutre((0, 2.261, 0), (-s * 0.713, 2.937, 0), 0.118, CHENE)
        with e.repere(1.758 * s, H, -0.331):
            for t in (-1, 1):
                e.poutre((0, 2.477, 0), (t * 0.51, 2.921, 0), 0.074, CHENE)
            e.disque(0, 2.732, -0.104, 0.044, OR, LAITON, 10)
    # Un petit coffre de voyage et le nécessaire d'écriture sur la tablette du logement.
    with b.repere(-4.591, H + 0.751, -1.546, -pi * 0.5):
        parchemin(b, 0, 0, 0, 0.406, 0.272)
        with b.repere(0.296, 0.011, -0.132):
            gobelet(b, 0, 0)
    with b.repere(2.932, H + 2.754, -7.102):
        for i in range(-2, 3):
            u = i * 0.351
            b.bloc((u, -0.092, 0), (0.095, 0.091, 0.133), CHENE, BOIS)
            b.disque(u, -0.108, 0.088, 0.028, BRONZE, LAITON, 9, 0.044)
        b.bloc((0, 0, 0.018), (1.942, 0.07, 0.131), MERISIER, BOIS)
    for x in (-2.614, 2.348):
        suspension(d, x, -3.38, 6.188, 8.716, taille=0.567, niveau=1.881, rayon=5.649)
    d.lumiere((0.118, H + 1.776, -1.882), "ffdc92", 6.73, 1.293)


def nuit(d):
    m = d.lot("Alcove", "Logis")
    d.repere("Chambre est", 8.118, -4.496, H)
    d.repere("Garde-robe", 8.532, -11.721, H)
    with place(d, m, 8.984, -8.512, H, 2.489, 2.597, 1.016):
        lit(m, 2.238, 2.417, "405b59", bois=NOYER)
        for s in (-1, 1):
            for k in (-1, 1):
                u, v = s * 1.127, k * 1.198
                tour(
                    m,
                    (u, 0.034, v),
                    [
                        (0, 0.079),
                        (0.361, 0.086),
                        (0.47, 0.055),
                        (1.931, 0.046),
                        (2.066, 0.093),
                        (2.134, 0.064),
                        (2.463, 0.063),
                        (2.522, 0.092),
                    ],
                    NOYER,
                    BOIS,
                    9,
                )
                m.boule((u, 2.591, v), (0.092, 0.127, 0.092), BRONZE, LAITON, 10, 5)
                retombe(m, u, 0.103, 0.528, 2.341, "803b32", s, passe=v + 0.081 * k)
            m.bloc((s * 1.13, 2.436, 0), (0.116, 0.139, 2.533), CHENE, BOIS)
            m.bloc((0, 2.436, s * 1.2), (2.414, 0.133, 0.125), CHENE, BOIS)
            m.bloc((0, 2.409, s * 1.273), (2.438, 0.026, 0.023), OR, LAITON)
        for j in range(24):
            u = (j - 11.5) * 0.094
            m.bloc((u, 2.478 - 0.133 * (1.0 - (u / 1.211) ** 2), 0), (0.099, 0.031, 2.374), "b56849", ÉTOFFE)
    for s in (-1, 1):
        u = 8.984 + s * 1.882
        with place(d, m, u, -8.942, H, 0.845, 0.742, 0.822):
            pietement(m, 0.848, 0.723, 0.772, NOYER)
            if s == 1:
                chandelier(m, -0.128, 0.772, 0, 0.532, 3)
            else:
                vase(m, -0.202, 0.772, 0, 0.239, "675348")
                parchemin(m, 0.128, 0.781, 0.0, 0.334, 0.222, ouvert=False, teinte=BLEU)
    with place(d, m, 8.962, -6.658, H, 1.911, 0.682, 0.616):
        coffre(m, 1.881, 0.588, 0.686, CHENE)
        with m.repere(0.538, 0.615, 0.0):
            linge(m, 0.566, 0.352, 2)
    carpette(m, 8.922, H + 0.005, -5.277, 3.892, 3.323, "3c5a5b", "c7a86c")
    with place(d, m, 8.138, -0.911, H, 2.683, 0.784, 0.814, pi):
        pietement(m, 2.643, 0.761, 0.803, CHENE)
        with m.repere(0.0, 0.807, 0.032, -0.064):
            parchemin(m, 0, 0, 0, 0.435, 0.301)
        cierge(m, 0.873, 0.806, 0.0, 0.377, 0.046)
        vase(m, 0.507, 0.806, 0.014, 0.166, BLEU, anse=True)
        bouquet(m, -0.93, 0.817, 0.032, 0.31, teinte=MERISIER)
    with place(d, m, 8.0, -1.654, H, 0.511, 0.609, 1.114, pi + 0.172):
        chaire(m)
    with place(d, m, 11.538, -4.61, H, 2.371, 0.772, 2.696, pi * 0.5):
        etagere(m, 2.353, 2.651, rayons=6, stock="livres")
    for x in (6.961, 10.691):
        with place(d, m, x, -12.92, H, 1.637, 0.623, 0.761):
            coffre(m, 1.611, 0.728, 0.652)
            with m.repere(y=0.75):
                linge(m, 0.683, 0.474, 4)
        with m.repere(x, H + 1.482, -13.303):
            lame(m, (0, 0.671, 0.115), (1.762, 0.124, 0.373), NOYER)
            for i in range(-1, 2):
                retombe(m, i * 0.512, -0.393, 0.492, 1.604, ("356579", "b47649", "606432")[i + 1], passe=0.237)
    with m.repere(8.948, H + 1.776, -9.991):
        marqueterie(m, 1.901, 0.911, "829699", "ffe0ad", "836a42", "305043", clocher=False)
    suspension(d, 8.986, -4.412, H + 2.831, 8.773, teinte="ffd9ac")
    suspension(d, 8.482, -11.522, H + 2.487, 7.672, niveau=1.521)
    d.lumiere((11.334, H + 1.673, -6.496), "ffd5ab", 4.981, 1.323)
    d.lumiere((6.883, H + 1.557, -8.133), "ffbb68", 3.937, 0.831)
    # Placards des deux côtés du couloir d'accès.
    for s in (-1, 1):
        x = s * 3.721
        with place(d, m, x, -7.968, H, 2.211, 0.662, 2.665, pi):
            etagere(m, 2.19, 2.593, rayons=5, stock="mixte" if s > 0 else "livres")
    with place(d, m, 4.488, -11.927, H, 0.873, 0.919, 0.772):
        panier(m, 0.559, 0.449, charge="linge")


def cuisine(d):
    m = d.lot("Cuisine", "Rez")
    v = d.lot("Miche", "Rez")
    d.repere("Salle de ferme", -0.335, -3.124)
    d.repere("Foyer", -7.019, -6.09)
    d.repere("Pétrin", -10.217, -3.74)
    with place(d, m, -7.451, -8.177, 0, 2.918, 0.44, 2.995):
        foyer(m, 2.669, 3.271, ferme=True)
        for s in (-1, 1):
            with m.repere(1.494 * s, 0, 0.637):
                for i in range(5):
                    m.fut(
                        (0.0, 0.07 + 0.105 * i, -0.268),
                        (0.078, 0.08 + 0.105 * i, 0.283),
                        0.081,
                        0.089,
                        BOIS_NOIR if i % 2 else CHENE,
                        BOIS,
                        7,
                    )
    d.bloc((-7.451, 0.362, -7.687), (3.069, 0.778, 1.36))
    with place(d, m, -6.471, -3.868, 0.0, 3.789, 1.373, 0.813):
        tablee(m)
    for j in range(3):
        for s in (-1, 1):
            x = -6.472 + (j - 1) * 1.184
            z = -3.868 + s * 1.014
            d.bloc((x, 0.524, z), (0.499, 1.053, 0.513))
            d.serie("ChaiseFerme", (x, 0, z), pi if s < 0 else 0.0, chaire)
    with place(d, m, -11.546, -6.111, 0, 2.512, 0.818, 2.635, -pi * 0.5):
        vaisselier(m, 2.466, 2.616)
    with place(d, m, -11.416, -2.16, 0, 2.571, 0.893, 0.917, -pi * 0.5):
        pietement(m, 2.546, 0.878, 0.902, CIDRE)
        with m.repere(0.71, 0.902, 0.066):
            panier(m, 0.262, 0.256, anse=False)
        with m.repere(-0.011, 0.909, 0.124):
            m.taille_douce((-0.352, 0.024, -0.023), (1.086, 0.04, 0.45), CHENE, BOIS, k=0)
            with m.repere(y=0.047):
                pain(m, -0.55, 0, 0.11, m.r)
                pain(m, -0.314, -0.016, -0.171, m.r)
            rang(m, (-0.072, 0.065, -0.25), (-0.029, 0.073, 0.064), 0.031, CIDRE, BOIS)
            rang(m, (-0.083, 0.066, -0.33), (-0.012, 0.076, 0.209), 0.016, CHENE, BOIS)
        for k in range(3):
            vase(m, 0.117 - 0.314 * k, 0.912, -0.269, 0.203 + k * 0.041, ("ac7c54", "b8653a", "d5c9ad")[k])
    for k in range(3):
        with place(d, v, -4.905 + 0.744 * k, -0.868, 0, 0.721, 0.731, 0.982):
            futaille(v, 0.721 + 0.114 * k, 0.316, bois=CHENE if k == 1 else NOYER)
    with place(d, v, 1.982, -0.664, 0, 0.842, 0.671, 0.621):
        panier(v, 0.383, 0.336)
    # Cloison des réserves et de la pièce de tissage, deux accès sur l'axe est.
    mur(
        d,
        4.396,
        -6.826,
        13.246,
        3.279,
        a=-pi * 0.5,
        baies=[huis(-3.502, 1.826), huis(3.393, 1.759)],
        cloison=True,
    )
    mur(d, 8.286, -6.844, 7.623, 3.278, baies=[huis(0.313, 1.457)], cloison=True)
    d.repere("Réserves", 8.694, -10.026)
    d.repere("Tissage", 8.39, -3.153)
    for j in range(5):
        x = 5.578 + j * 1.328
        d.serie("TonneauStock", (x, 0, -12.491), 0.464 * j, futaille, 1.186, 0.411)
        d.pilier(x, -12.491, 0.414, 1.181)
        if j < 2:
            with place(d, v, x, -11.412, 0, 0.77, 0.753, 0.954):
                sac(v, 0.853, 0.336, ton="b69569", ouvert=j == 1)
    with place(d, m, 11.516, -9.421, 0, 2.819, 0.783, 2.276, pi * 0.5):
        etagere(m, 2.812, 2.276, rayons=4, stock="officine")
    for j in range(2):
        with place(d, v, 5.619 + j * 1.596, -7.793, 0, 1.375, 0.866, 1.147):
            caissette(v, 1.367, 0.656, 0.879)
            with v.repere(0.0, 0.658, 0):
                panier(v, 0.278, 0.308, charge="pommes" if j else "linge")
    with place(d, v, 6.164, -5.831, 0, 2.396, 0.736, 0.841):
        pietement(v, 2.381, 0.736, 0.822)
        for j in range(9):
            c = ("bb713a", "913a34", "435542", "245d68", "b28a47")[j % 5]
            x = (j - 4) * 0.231
            tour(
                v,
                (x, 0.823, 0.0),
                [(0, 0.067), (0.017, 0.097), (0.043, 0.081), (0.296, 0.078), (0.334, 0.105)],
                c,
                ÉTOFFE,
                9,
            )
            rang(v, (x, 0.825, 0.0), (x, 1.201, 0.0), 0.014, CHENE, BOIS, 8)
    with place(d, v, 10.988, -3.29, 0, 1.447, 1.682, 1.617, pi * 0.5):
        metier(v)
    with place(d, v, 9.816, -3.29, 0, 0.571, 0.507, 1.133, pi * 0.5):
        chaire(v)
    with place(d, v, 6.374, -0.994, 0, 1.891, 0.804, 0.738):
        coffre(v, 1.872, 0.747, 0.791, CHENE)
        with v.repere(0.121, 0.762, 0.043):
            linge(v, 0.841, 0.466, 4)
    carpette(v, 7.859, 0.003, -3.384, 3.041, 2.772, "54513e", "ba9045")
    carpette(v, 0.04, 0.001, -4.158, 2.641, 6.577, "774737", "cfaa65")
    for i, (x, z) in enumerate(
        [
            (0, -3.451),
            (-6.481, -3.821),
            (-3.448, -8.914),
            (-10.336, -10.45),
            (3.118, -10.94),
            (8.476, -10.104),
            (7.582, -3.481),
        ]
    ):
        suspension(d, x, z, 2.578 if i > 0 else 2.612, POUTRE + 0.07, taille=0.461, niveau=1.919)
    d.lumiere((-7.472, 1.022, -7.153), "ff932f", 4.71, 2.828, 2.612)


def metier(m):
    """Métier dressé avec chaîne tendue, barres d'écartement et navette de cuivre."""
    for s in (-1, 1):
        m.taille_douce((0.654 * s, 0.817, -0.166), (0.121, 1.731, 0.133), NOYER, BOIS)
        m.bloc((s * 0.621, 0.531, 0.0), (0.11, 0.125, 1.613), CHENE, BOIS)
        m.poutre((s * 0.624, 0.553, 0.763), (s * 0.669, 1.464, -0.163), 0.092, CIDRE)
        m.bloc((s * 0.621, 0.306, 0.703), (0.118, 0.631, 0.117), NOYER, BOIS)
        m.bloc((s * 0.621, 0.069, 0.0), (0.136, 0.134, 1.625), NOYER, BOIS)
    for y, z in [(1.533, -0.195), (1.169, 0.101), (0.637, 0.701)]:
        rang(m, (-0.752, y, z), (0.752, y, z), 0.075, CHENE, BOIS, 12)
        for s in (-1, 1):
            m.boule((s * 0.777, y, z), (0.061, 0.083, 0.086), BRONZE, LAITON, 10, 5)
    for j in range(41):
        x = (j - 20) * 0.0262
        ton = ("e0ce9f", "82382e", "c0a472")[j % 3]
        rang(m, (x, 1.489, -0.111), (x, 0.696, 0.703), 0.007, ton, ÉTOFFE, 5)
    for j in range(21):
        ton = ("954131", "884228", "7b3d2c", "d3b86e", "9f8354", "486357", "3c5a58")[j % 7]
        m.bloc((0, 0.681 + j * 0.02, 0.786 - j * 0.0195), (1.061, 0.026, 0.032), ton, ÉTOFFE)
    lame(m, (0.0, 1.044, 0.497), (0.457, 0.064, 0.053), NOYER)
    rang(m, (-0.112, 1.081, 0.497), (0.091, 1.081, 0.497), 0.034, OR, LAITON, 8)


def annexe_haute(d):
    m = d.lot("Comptoir", "Logis")
    d.repere("Grenier à linge", -6.441, -9.116, H)
    for i in range(3):
        x = -10.729 + i * 2.444
        with place(d, m, x, -8.029, H, 2.139, 0.705, 1.116, pi):
            coffre(m, 2.02, 0.715, 0.702, CHENE if i % 2 else NOYER)
            with m.repere(-0.462, 0.744, 0.0):
                linge(m, 0.698, 0.46, 4)
            with m.repere(0.529, 0.721, 0.021):
                panier(m, 0.318, 0.261, anse=False, charge="linge")
    with place(d, m, -11.276, -11.224, H, 1.969, 0.719, 2.459, -pi * 0.5):
        etagere(m, 1.938, 2.445, rayons=4, stock="mixte")
    suspension(d, -6.733, -9.244, 6.248, 8.691, niveau=1.433)


def corps(d):
    vitrage(d)
    charpente(d)
    monter(d)
    cuisine(d)
    nuit(d)
    salon(d)
    bain(d, H)
    annexe_haute(d)
    d.vue("seuil", (-0.21, 1.67, -1.62), (-5.677, 1.214, -5.503), 71)
    d.vue("potage", (-4.543, 1.67, -2.235), (-6.498, 0.883, -3.661), 57)
    d.vue("cheminee", (-5.393, 1.67, -5.818), (-7.486, 1.169, -7.635), 61)
    d.vue("petrin", (-9.51, 1.67, -3.218), (-11.374, 1.123, -2.401), 57)
    d.vue("tissage", (6.607, 1.67, -3.406), (10.551, 1.051, -4.192), 69)
    d.vue("reserve", (9.362, 1.67, -8.011), (6.861, 0.958, -11.793), 65)
    d.vue("escaliers", (-10.479, 1.67, -11.589), (-4.338, 3.187, -11.813), 71)
    d.vue("grenier", (-3.578, H + 1.67, -9.311), (-8.131, H + 1.166, -9.497), 69)
    d.vue("location", (0.163, H + 1.67, -11.651), (0.103, H + 1.331, -6.153), 63)
    d.vue("sejour", (-0.034, H + 1.67, -6.41), (-0.579, H + 1.225, -1.132), 72)
    d.vue("cour", (-3.105, H + 1.67, -0.61), (-18.421, 2.767, 21.179), 39)
    d.vue("prairie", (0.384, H + 1.67, -0.791), (0.042, 3.449, 26.832), 54)
    d.vue("sofa", (0.731, H + 1.67, -2.83), (-2.677, H + 1.156, -5.862), 61)
    d.vue("chambre", (5.934, H + 1.67, -4.605), (9.113, H + 1.184, -7.416), 71)
    d.vue("ecriture", (9.619, H + 1.67, -2.753), (7.996, H + 0.819, -1.114), 56)
    d.vue("linge", (-6.442, H + 1.67, -4.371), (-10.131, H + 1.218, -5.676), 71)
    d.vue("bain", (-6.918, H + 1.67, -3.332), (-10.943, H + 0.821, -2.133), 62)
    d.vue("coque", (-9.169, H + 1.67, -3.343), (-10.868, H + 0.482, -2.074), 58)
    d.vue("bronze", (-10.354, H + 1.67, -3.363), (-11.516, H + 1.048, -2.154), 43)
    d.vue("tapis", (-10.17, H + 1.67, -3.377), (-7.471, H + 0.956, -5.51), 73)
    d.vue("palier", (-6.883, H + 1.67, -9.837), (-3.104, 3.49, -11.938), 65)


def construire(cle):
    numero, nom, court, rue, recul, taille, adresse = {
        "ferme": (1004, "Ferme à l’est de Tolbana", "Ferme", "Cour du logis", 3.494, 56.0, "ferme"),
        "grange": (1005, "Grange de la ferme", "Grange", "Poulie du fenil", 3.264, 22.0, "grange"),
        "ecurie": (1006, "Écurie de la ferme", "Écurie", "Porte du deuxième box", 2.434, 22.0, "ecurie"),
    }[cle]
    _, q, sortie = seuil(cle)
    d = Interieur(numero, nom, rue, q, sortie, ambiance=adresse, recul=recul)
    d.plan.update(court=court, porche=taille, superpose=True, largeur_entree=1.624, largeur_sortie=1.569)
    horizon(d, cle)
    if cle == "ferme":
        corps(d)
    else:
        from dependances_ferme import grange, ecurie

        (grange if cle == "grange" else ecurie)(d)
    return d
