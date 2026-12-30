"""Deux maisons sur arche du 001. Les cages en retour occupent les piles opposées du passage."""

from math import pi, tau
from maillage import BLOC, BOIS, LAITON, ÉMAIL, GRÈS
from interieurs_001_blender import Interieur
from fenetres_logis import position, repere, cour, poses
from charpente_logis import sol, Baie, mur, huis, escalier, poutres, suspension
from boutiques import bastingage
from mobilier_interieur import CHENE, NOYER, OR, BRONZE, marqueterie
from enseignes import panneau, SARCELLE, VERMILLON

# Niveaux calés sur les sablières des deux maisons, à partir de la rue.
ETAGE = 6.136
PALIER = ETAGE * 0.5
PLAFOND = 11.773
AXE = 7.6635
DEBUT, FIN = -0.626, 3.588
PROCHE, LOIN = -0.923, -2.425
LARGEUR = 1.449
FOND = -3.319
PAREMENT = ("af7d59", "bb9167", "c7a375", "a67749")
DALLAGE = ("b6a48c", "d3bda1", "cdb9a1", "d1b594")


def ornement(m, ton, bois):
    # Pendeloque en forme de feuille sur le départ de chaque main courante.
    m.bloc((0, -0.045, 0), (0.163, 0.342, 0.169), bois, BOIS)
    m.couronne(0, 0.132, 0, 0.112, 0.043, OR, LAITON, 12)
    m.boule((0, 0.241, 0), (0.092, 0.116, 0.092), ton, ÉMAIL, 16, 7)
    for k in range(4):
        with m.repere(a=tau * k / 4):
            m.courbe(
                [(0, 0.136, 0.061), (0, 0.213, 0.093), (0, 0.283, 0.088), (0, 0.316, 0.057)],
                0.011,
                OR,
                LAITON,
                6,
            )


class Maison:
    def __init__(self, cle):
        self.large = cle == "enseignes"
        if self.large:
            self.ton, self.bois = VERMILLON, "773933"
            g = position("Echoppe1_0", 3145, 2837)
            titre, id, court, lieu = "Atelier des enseignes", 1018, "Enseignes", "Arcade des peintres"
        else:
            self.ton, self.bois = SARCELLE, "327567"
            g = position("Echoppe0_0", 3213, 2791)
            titre, id, court, lieu = "Salon de thé du puits", 1019, "Salon de thé", "Arcade des thés"
        self.h = 16.5 if self.large else 13.0
        self.bord = self.h - 0.837
        self.fond = 8.169
        u = self.h - 6.46
        self.cx, self.cz = -u, -AXE
        d = Interieur(id, titre, lieu, repere(g, u, AXE), ambiance="boutique", recul=3.226)
        self.d = d
        d.plan.update(
            court=court,
            largeur_entree=1.079,
            largeur_sortie=1.075,
            superpose=True,
            accueil=0.904,
            axe=[[0.0, 0.0], [0.0, -0.903], [-1.347, -0.903], [-1.347, LOIN]],
        )
        # Le second perron se trouve sur la façade opposée, derrière l'autre pile.
        d.issue(
            "Revers des peintres" if self.large else "Revers des thés",
            repere(g, -u, -AXE),
            (0.0, -1.0),
            (-2 * u, 0.0, -2 * AXE),
            (0.0, -1.0),
            recul=3.009,
            portee=3.633,
            largeur=1.07,
            accueil=0.904,
        )
        # Le chemin commence à gauche. Regarder la première volée plutôt que son revers à 75 cm.
        d.plan["orientation_accueil"] = d.plan["issues"][0]["orientation_accueil"] = 1.203
        cour(
            d,
            g,
            rayon=66.0,
            banques=("ville", "commun", "margelle", "ferrures"),
            exceptions=("Fanal",),
            attendus=("PuitsClair_0",),
        )
        d.plan["abords"]["arbres"] = 157.0
        lots = d.plan["abords"]["lots"]
        for nom, banque, t in poses(g[3], g[11], 203.0, 2):
            if banque != "ville" or (g[3] - t[3]) ** 2 + (g[11] - t[11]) ** 2 <= 66.0**2:
                continue
            if nom.startswith(("Rue", "Cite", "Echoppe")):
                lots.setdefault("bati-ville", {}).setdefault(nom, []).append(list(t[:12]))
        sol_rue = d.lot("Perspective", "Abords")
        sol_rue.bloc((self.cx, -0.178, self.cz), (491.0, 0.32, 491.0), "c4b099", BLOC)
        # Revers de l'encorbellement au-dessus de la venelle.
        sol_rue.bloc((self.cx, 5.859, self.cz), (2 * self.bord + 0.494, 0.21, 2 * (AXE + FOND)), self.bois, BOIS)
        for k in (-1, 1):
            sol_rue.bloc(
                (self.cx, 5.782, self.cz + k * 8.373), (2 * self.bord + 0.65, 0.235, 0.141), NOYER, BOIS
            )
        for s in (-1, 1):
            self.pile(s)
        self.salle()

    def pile(self, s):
        d = self.d
        ox, oz = (0.0, 0.0) if s == 1 else (2 * self.cx, 2 * self.cz)
        a = 0.0 if s == 1 else pi

        def x(u):
            return ox + s * u

        def z(v):
            return oz + s * v

        def table(x0, x1, z0, z1, y=0.0, **opts):
            sol(d, *sorted((x(x0), x(x1))), *sorted((z(z0), z(z1))), y=y, **opts)

        table(-2.202, 5.114, FOND, 0.0, teintes=DALLAGE, mat=GRÈS)
        table(FIN, 5.114, FOND, -0.061, PALIER, teintes=PAREMENT)
        largeur = 7.292
        w = 1.723 if self.large else 1.515
        mur(
            d,
            x(1.46),
            z(-0.107),
            largeur,
            ETAGE,
            a=pi + a,
            ep=0.162,
            baies=[
                huis(1.46, w, 2.733 if self.large else 2.602, ferme=True, couleur=self.bois if s > 0 else CHENE),
                Baie(-1.527, 1.596, 2.083, 1.933, "libre", "Pile", self.bois),
            ],
            ton="e8d0aa",
            lambris=0.826,
        )
        mur(d, x(1.46), z(FOND + 0.093), largeur, ETAGE, a=a, ep=0.166, ton="d0bb9d", lambris=1.014)
        for k in (-1, 1):
            mur(
                d,
                x(1.46 + k * 3.572),
                z(FOND * 0.5),
                3.181,
                ETAGE,
                a=a + k * pi / 2,
                ep=0.159,
                ton="ceb99c",
                lambris=0.794,
            )
        escalier(
            d, x(DEBUT), x(FIN), z(LOIN), LARGEUR, PALIER, n=16, ouvert=False, retour=None, couleur=self.bois
        )
        escalier(
            d,
            x(FIN),
            x(DEBUT),
            z(PROCHE),
            LARGEUR,
            ETAGE,
            n=16,
            bas=PALIER,
            ouvert=True,
            retour=None,
            couleur=self.bois,
        )
        # Fermer le dessous de la volée haute jusque dans le palier de retour.
        with d.lot("Doublage").repere(ox, 0, oz, a):
            m = d.lots["Doublage"]
            for j in range(14):
                r = (j + 0.5) / 14
                t = PROCHE + (r - 0.5) * (LARGEUR - 0.15)
                m.poutre(
                    (FIN, PALIER - 0.226, t),
                    (DEBUT, ETAGE - 0.224, t),
                    0.074,
                    NOYER if j in (0, 13) else CHENE,
                    BOIS,
                    (LARGEUR - 0.14) / 14,
                )
            # Panneau à hauteur de l'œil sur le mur du palier et sous la première rampe.
            with m.repere(4.888, PALIER + 1.612, -1.681, pi * 0.5):
                panneau(m, int(not self.large), self.ton)
            with m.repere(1.553, 1.819, -1.659):
                m.bloc((0, 0, -0.091), (4.158, 2.824, 0.092), NOYER, BOIS)
                for k in range(13):
                    m.bloc(
                        ((k - 6) * 0.31, 0, -0.038),
                        (0.304, 2.762, 0.034),
                        self.bois if k % 4 == 0 else CHENE,
                        BOIS,
                    )
                panneau(m, int(not self.large), self.ton)
                for u in (-1.959, -1.12, 1.12, 1.959):
                    m.bloc((u, -0.056, -0.009), (0.067, 2.681, 0.071), NOYER, BOIS)
                    for h in (-0.844, 0.844):
                        m.disque(u, h, 0.04, 0.034, OR, LAITON, 9, 0.041)

            # Deux paysages composés à la main. Le second se découvre au demi-tour des marches.
            tons = (
                ("c67564", "ffe48d", "ae6966", "553256")
                if self.large
                else ("698e91", "fff0af", "437f77", "2a5051")
            )
            with m.repere(-2.024, 1.622, -1.647, -pi / 2):
                marqueterie(m, 2.01, 1.174, *tons, clocher=self.large)
            with m.repere(1.243, 3.717, FOND + 0.183):
                marqueterie(m, 1.627, 0.971, *tons, clocher=not self.large)
            for k in (-1, 1):
                u = 4.898
                m.bloc((u, 4.718, -1.672 + k * 1.042), (0.136, 2.801, 0.123), self.bois, BOIS)
                m.bloc((u, 4.672 + k * 0.693, -1.672), (0.135, 0.076, 2.069), NOYER, BOIS)
                m.bloc((u - 0.021, 4.672 + k * 0.626, -1.672), (0.135, 0.021, 1.973), OR, LAITON)
            for j in range(13):
                t = j / 12
                u = DEBUT + t * (FIN - DEBUT)
                h = t * PALIER
                m.bloc((u, h + 0.526, FOND + 0.192), (0.355, 1.147, 0.052), self.bois if j % 2 else NOYER, BOIS)
                m.disque(u, h + 0.869, FOND + 0.23, 0.057, OR, LAITON, 8, 0.021)
                for k in (-1, 1):
                    m.disque(u + 0.089 * k, h + 0.869 + k * 0.065, FOND + 0.23, 0.021, BRONZE, LAITON, 8, 0.023)
                if j % 2:
                    m.bloc((u, h + 1.423, FOND + 0.21), (0.083, 0.549, 0.049), CHENE, BOIS)
                    m.disque(u, h + 1.623, FOND + 0.247, 0.068, BRONZE, LAITON, 8, 0.034)
            for h, c, r in ((0.681, OR, 0.028), (1.142, NOYER, 0.111), (1.221, BRONZE, 0.038)):
                m.poutre(
                    (DEBUT - 0.184, h - 0.134, FOND + 0.23),
                    (FIN + 0.166, h + PALIER + 0.121, FOND + 0.23),
                    r,
                    c,
                    BOIS if c == NOYER else LAITON,
                )
            # Une bordure remonte avec la dernière volée sans traverser sa fenêtre.
            m.bloc((1.445, 5.926, -0.192), (6.836, 0.131, 0.087), NOYER, BOIS)
            m.bloc((1.445, 5.815, -0.193), (6.836, 0.048, 0.048), BRONZE, LAITON)
            for t in (0.046, 0.312, 0.578, 0.844):
                with m.repere(-1.72 + 6.983 * t, 5.323, -0.212, pi):
                    m.disque(0, 0, 0.0, 0.179, self.bois, BOIS, 12, 0.045)
                    m.disque(0, 0, 0.023, 0.131, OR, LAITON, 8, 0.04)
                    m.disque(0, 0, 0.059, 0.099, self.ton, ÉMAIL, 4, 0.041)
                    m.bloc((0, 0.318, 0), (0.039, 0.345, 0.056), BRONZE, LAITON)
        for t in (PROCHE, LOIN):
            d.serie(
                "Cabochon",
                (x(DEBUT), 1.16 if t == LOIN else ETAGE + 1.16, z(t - 0.654)),
                a,
                ornement,
                self.ton,
                self.bois,
            )
        for xa, xb, v in ((DEBUT, 5.159, FOND - 0.029), (DEBUT, 5.159, -0.103)):
            bastingage(d, x((xa + xb) * 0.5), z(v), xb - xa, ETAGE, a=a)
        bastingage(d, x(DEBUT), z(-2.511), 1.622, ETAGE, a=a + pi * 0.5)
        bastingage(d, x(5.141), z(-1.717), 3.182, ETAGE, a=a + pi * 0.5)
        suspension(d, x(-1.359), z(-1.498), 3.362, ETAGE - 0.16, taille=0.464, rayon=5.634, niveau=2.64)
        suspension(d, x(4.271), z(-1.731), PALIER + 2.722, PLAFOND, taille=0.493, rayon=6.773, niveau=2.3)
        face = "Sud" if s > 0 else "Nord"
        d.repere("Palier " + face.lower(), x(4.286), z(-1.658), PALIER)
        d.vue("retour" + face, (x(4.244), PALIER + 1.67, z(-0.952)), (x(1.684), PALIER + 2.623, z(-0.952)), 69)
        d.vue("pied" + face, (x(-1.462), 1.67, z(LOIN)), (x(2.427), 3.171, z(LOIN)), 62)
        d.vue("depart" + face, (x(-1.427), ETAGE + 1.67, z(PROCHE)), (x(1.941), ETAGE - 0.922, z(PROCHE)), 68)

    def baies(self, demi, retour, s, haut):
        from bati_passages import travees

        # Le regard s'inverse entre la face sur rue et le parement intérieur.
        for j, c, pas, angle, variante, paire in travees(demi + 0.147, retour, s, self.large):

            def fenetre(u, y, w, h, nom):
                return Baie(
                    -c - u, w, y - (9.061 if haut else ETAGE), h, "libre" if haut else "vue", nom, self.bois
                )

            if haut:
                if variante in (1, 4) and not angle:
                    for k in (-1, 1):
                        yield fenetre(k * 0.617, 10.43, 0.843, 1.336, "ImpostePaire")
                else:
                    yield fenetre(0, 10.427, 1.309 if self.large else 1.348, 1.511, "Imposte")
            elif angle:
                yield fenetre((-1 if retour or j == 1 else 1) * pas * 0.264, 8.216, 0.847, 0.866, "Echarpe")
            elif paire:
                for i in (-1, 1):
                    yield fenetre(i * 0.649, 7.672, 0.916, 1.647, "Duo")
            else:
                yield fenetre(0, 7.673, 1.511, 1.549, "Haute")

    def salle(self):
        d = self.d
        b, t = self.bord, self.fond
        x, z = self.cx, self.cz
        # Une seule bande centrale, puis les rives évidées au-dessus des deux escaliers.
        sol(d, x - b, x + b, 2 * z - FOND, FOND, y=ETAGE, teintes=PAREMENT)
        for s in (-1, 1):

            def plancher(a, c, u, v):
                sol(
                    d,
                    *sorted((x + s * a, x + s * c)),
                    *sorted((z + s * u, z + s * v)),
                    y=ETAGE,
                    teintes=PAREMENT,
                )

            r = -self.cx
            plancher(-b, r + DEBUT, AXE + FOND, t)
            plancher(r + 5.156, b, AXE + FOND, t)
            plancher(r + DEBUT, r + 5.156, AXE - 0.104, t)
            for haut in (False, True):
                base, h = (9.061, PLAFOND - 9.061) if haut else (ETAGE, 9.061 - ETAGE)
                for retour, u, v, angle, demi in (
                    (False, x, z + s * t, pi if s == 1 else 0, b),
                    (True, x + s * b, z, s * pi * 0.5, t),
                ):
                    mur(
                        d,
                        u,
                        v,
                        2 * demi,
                        h,
                        a=angle,
                        y=base,
                        baies=self.baies(demi, retour, s, haut),
                        ton="f5dfa8" if haut else "e3ba86" if self.large else "f4dbae",
                        lambris=0 if haut else 0.604,
                        bois=self.bois,
                    )
        poutres(d, x - b, x + b, z - t, z + t, PLAFOND, portee=3.116)
        m = d.lot("Comble")
        for i in range(-2, 3):
            u = x + i * (5.68 if self.large else 4.387)
            m.taille_douce((u, PLAFOND - 0.324, z), (0.259, 0.414, 2 * t), NOYER, BOIS)
            m.bloc((u, PLAFOND - 0.533, z), (0.241, 0.043, 2 * t), "b0894b", LAITON)
            for s in (-1, 1):
                m.poutre(
                    (u, PLAFOND - 1.719, z + s * (t - 0.111)),
                    (u, PLAFOND - 0.312, z + s * (t - 1.623)),
                    0.193,
                    CHENE,
                    BOIS,
                )
                m.bloc((u, PLAFOND - 1.054, z + s * (t - 0.274)), (0.354, 1.558, 0.271), NOYER, BOIS)
                m.couronne(u, PLAFOND - 1.804, z + s * (t - 0.274), 0.218, 0.085, BRONZE, LAITON, 10)
        for s in (-1, 1):
            for j in (-1, 1):
                suspension(
                    d,
                    x + s * b * 0.531,
                    z + j * 4.183,
                    ETAGE + 3.282,
                    PLAFOND,
                    taille=0.685,
                    teinte="ffc478" if self.large else "f9d79a",
                    rayon=8.812,
                    niveau=2.296,
                )
        d.repere("Balcon sud", x - self.cx - 1.412, z + AXE + PROCHE, ETAGE)
        d.repere("Balcon nord", x + self.cx + 1.412, z - AXE - PROCHE, ETAGE)

    def vue(self, nom, pos, cible, champ=60):
        self.d.vue(
            nom,
            (self.cx + pos[0], ETAGE + 1.67, self.cz + pos[1]),
            (self.cx + cible[0], ETAGE + cible[1], self.cz + cible[2]),
            champ,
        )

    def repere(self, nom, x, z):
        self.d.repere(nom, self.cx + x, self.cz + z, ETAGE)
