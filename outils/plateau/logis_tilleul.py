"""Les deux rues et le quai vus depuis les maisons de la place du tilleul."""

from math import pi
from maillage import BOIS, GRÈS
from bati_tilleul import maison_gauche, maison_droite, relieur, maison_du_quai, passage_couvert
from charpente_logis import sol, poutres, escalier, PLANCHES
from orfevrerie_logis import applique
from boutiques import bastingage
from releve_baies import Releve
from parements_logis import Parements
from vue_vallee import vue_vallee

LISTE = {
    "beffroi": (
        1024,
        "Auberge du beffroi",
        "Arc du quai",
        "Beffroi",
        "TolBeffroi",
        (3044, -3320),
        maison_droite,
    ),
    "lueurs": (
        1025,
        "Lueurs · ciergerie",
        "Boutique des Lueurs",
        "Lueurs",
        "TolPignon",
        (3005, -3298),
        maison_gauche,
    ),
    "reliure": (
        1026,
        "Reliure et gravure",
        "Porte bleue du relieur",
        "Reliure",
        "LogisTerrasse",
        (3024, -3319),
        relieur,
    ),
}


class Logis:
    def __init__(self, cle):
        self.cle = cle
        numero, titre, rue, court, modele, position_bourg, dessiner = LISTE[cle]
        r = self.releve = Releve(modele, position_bourg, dessiner)
        entrees = [f for f in r.jours if f.porte]

        def choisir(test):
            candidats = [e for e in entrees if test(e)]
            if len(candidats) != 1:
                raise ValueError(f"{titre} · baie unique attendue, {len(candidats)} candidats")
            return candidats[0]

        if cle == "beffroi":
            entree = choisir(lambda f: f.z > 4)
        elif cle == "lueurs":
            entree = choisir(lambda f: f.x > 6)
        else:
            entree = choisir(lambda f: f.x > 0)
        jours = r.orienter(entree)
        self.d = d = r.ouvrir(
            numero,
            titre,
            rue,
            court,
            entree,
            ambiance="auberge" if cle == "beffroi" else "boutique",
            recul=2.49 if cle != "reliure" else 2.141,
            accueil=1.575,
        )
        self.p = Parements(d, jours)
        d.plan.update(mobilier=cle + "_series", regard=0.012)

        def issue(f, nom, recul, accueil):
            j = jours[r.jours.index(f)]
            d.issue(
                nom,
                *r.ancrer(f),
                (j.x, 0.0, j.z),
                j.normale,
                recul=recul,
                portee=recul + 0.311,
                largeur=f.w * 0.5 + 0.116,
                accueil=accueil,
            )

        if cle == "beffroi":
            issue(choisir(lambda f: f.x < 0), "Porte brune de la ruelle", 1.969, 1.836)
            issue(choisir(lambda f: f.z < -4), "Revers du beffroi", 1.806, 1.558)
            self.bords = (-9.485, 3.148, -9.538, -0.049)
            self.etage = 3.867
            self.plafond = 7.21
            self.montee = (-1.639, -7.413, -8.326, 1.543)
            d.plan.update(orientation_accueil=0.46, axe=[[0.0, 0.0], [0.0, -3.18], [-7.6, -3.18]])
        elif cle == "lueurs":
            issue(choisir(lambda f: f.x < -6), "Revers des Lueurs", 2.153, 1.784)
            self.bords = (-5.246, 3.392, -12.672, -0.034)
            self.etage = 3.108
            self.plafond = 8.164
            self.montee = (-3.294, 1.391, -9.017, 1.52)
            d.plan.update(orientation_accueil=0.225, axe=[[0.0, 0.0], [-0.83, -5.216], [-0.99, -10.71]])
        else:
            issue(choisir(lambda f: f.x < 0 and f.z > 0), "Atelier des gravures", 1.963, 1.678)
            issue(choisir(lambda f: f.x < 0 and f.z < 0), "Cour des gravures", 1.729, 1.567)
            self.bords = (-7.26, 9.164, -7.714, -0.036)
            self.etage = 3.438
            self.plafond = 7.074
            self.montee = (0.944, 6.019, -6.542, 1.496)
            d.plan.update(orientation_accueil=-0.663, axe=[[0.0, 0.0], [0.0, -2.922], [5.35, -3.445]])
        self.abords()
        self.cotes()

    def abords(self):
        r = self.releve
        d = self.d
        m = vue_vallee(d, r.g)
        x0, x1, z0, z1 = self.bords
        # Aucun morceau du dallage ou du terrain ne doit traverser une lame intérieure.
        for i, (x, v, y) in enumerate(m.sommets):
            if x0 - 0.667 < x < x1 + 0.667 and z0 - 0.667 < -v < z1 + 0.667:
                m.sommets[i] = (x, v, min(y, -0.245))
        if self.cle == "beffroi":
            # Le logis du guet appartient au même modèle que le beffroi, hors de son enveloppe.
            guet = d.lot("PerspectiveGuet", "Abords")
            maison_du_quai(guet)
            for i, (x, v, y) in enumerate(guet.sommets):
                guet.sommets[i] = (x * r.sx - r.x, v * r.sz + r.z, y * r.sy)
        if self.cle == "lueurs":
            avanc = d.lot("PerspectiveAuvent", "Abords")
            for s, x in [(-1, x1), (1, x0)]:
                with avanc.repere(x, 0.0, -6.354, s * pi * 0.5):
                    passage_couvert(avanc, s)
                    avanc.bloc((0, 4.899, 0.557), (12.66, 0.136, 1.154), "764c3b", BOIS)
                    for u in (-6.036, -3.702, -1.288, 1.287, 3.68, 6.035):
                        avanc.poutre((u, 4.111, 0.044), (u, 4.716, 1.187), 0.135, "603929", BOIS)
                        avanc.poutre((u, 4.059, 0.024), (u, 4.742, 0.024), 0.207, "885934", BOIS)
                    avanc.face(
                        [
                            (-6.534, 4.761, 1.376),
                            (6.487, 4.761, 1.376),
                            (6.487, 6.817, 0.01),
                            (-6.534, 6.817, 0.01),
                        ],
                        "9b4436",
                        BOIS,
                    )
            for i, (x, v, y) in enumerate(avanc.sommets):
                avanc.sommets[i] = (x, v, y * r.sy)

    def cotes(self):
        p, d, h, k = self.p, self.d, self.etage, self.plafond
        x0, x1, z0, z1 = self.bords
        w = 0.123
        gauche, droite = x0 + w, x1 - w
        n, s = z0 + w, z1 - w
        if self.cle == "beffroi":
            # Le toit carré reste en double hauteur. Le pignon vert surplombe la chambre médiane.
            vert = "a3b798"
            p.paroi((x0, n), (-3.211, n), 0, k, "e8d2a4", drap="a15b37")
            p.paroi((-3.211, n), (x1, n), 0, k, "dfcba6")
            p.paroi((gauche, s), (gauche, n), 0, h, "dfc39e")
            p.paroi((gauche, s), (gauche, -3.769), h, k, "825d48", drap="624438")
            p.paroi((gauche, -3.769), (gauche, -6.217), h, k, "d6af87")
            p.paroi((gauche, -6.217), (gauche, n), h, k, "d6af87", drap="8f4135")
            p.paroi((droite, n), (droite, -7.89), 0, k, "eddbb6")
            p.paroi((droite, -7.89), (droite, s), 0, 10.15, "e3d3b1")
            p.paroi((x1, s), (-3.154, s), 0, 10.15, vert)
            p.paroi((-3.154, s), (x0, s), 0, h, "ffdeb7")
            p.paroi((-3.154, 0.491), (-7.749, 0.491), h, k, "edd2a3")
            p.paroi((-7.749, s), (x0, s), h, k, "866046")
            p.paroi((-3.154, s), (-3.154, 0.491), h, k, vert)
            p.paroi((-7.748, 0.491), (-7.748, s), h, k, "e5c597")
            sol(d, -7.842, -3.137, s, 0.584, y=h)
            poutres(d, -7.842, -3.137, s, 0.584, k - 0.156, aisseliers=False)
            p.paroi((-3.024, s), (-3.024, -7.337), 6.742, 10.15, vert)
            p.paroi((-3.154, -7.337), (x1, -7.337), 6.742, 10.15, vert)
            poutres(d, x0, -3.145, n, s, k - 0.191, portee=1.428, aisseliers=False)
            poutres(d, -3.145, x1, n, -7.318, k - 0.191, portee=1.113, aisseliers=False)
            poutres(d, -3.145, x1, -7.318, s, 9.938, portee=1.721, aisseliers=False)
            p.verifier(10.15)
        else:
            lieux = self.cle == "lueurs"
            if lieux:
                p.paroi((x0, n), (x1, n), 0, k, "dcb688", lambris=0.425)
                p.paroi((x1, s), (x0, s), 0, k, "e6bd84", lambris=0.417)
                p.paroi((gauche, s), (gauche, n), 0, k, "ece0b9", lambris=0.413)
                p.paroi((droite, n), (droite, s), 0, k, "e6d3ac", lambris=0.416)
            else:
                p.paroi((x0, n), (-2.727, n), 0, k, "ae7660", drap="544c65")
                p.paroi((-2.727, n), (x1, n), 0, k, "dfc6a2", drap="456c63")
                p.paroi((x1, s), (-2.727, s), 0, k, "d6b684", drap="416355")
                p.paroi((-2.727, s), (x0, s), 0, k, "cd9d72", drap="704146")
                p.paroi((gauche, s), (gauche, n), 0, k, "e4c691")
                p.paroi((droite, n), (droite, s), 0, k, "f0d7b3")
            poutres(d, x0, x1, n, s, k - 0.171, portee=1.643 if lieux else 1.779, aisseliers=False)
            p.verifier(k)

    def planchers(self, *, vide=None, teinte="894e2f", sol_rez=None):
        d, h = self.d, self.etage
        x0, x1, z0, z1 = self.bords
        if sol_rez:
            sol(d, x0, x1, z0, z1, teintes=sol_rez, mat=GRÈS)
        else:
            sol(d, x0, x1, z0, z1, teintes=PLANCHES)
        depart, arrivee, z, w = self.montee
        u, v = sorted((depart, arrivee))
        n, s = z - w * 0.5, z + w * 0.5
        plans = [(x0, x1, z0, n), (x0, u, n, s), (v, x1, n, s)]
        if vide:
            a, b, c, e = vide
            if not (x0 < a < b < x1 and s <= c < e < z1):
                raise ValueError("Le vide central empiète sur la volée")
            plans.extend([(x0, x1, s, c), (x0, a, c, e), (b, x1, c, e), (x0, x1, e, z1)])
            for j in (a, b):
                bastingage(d, j, (e + c) * 0.5, e - c, h, a=pi * 0.5)
            for j in (c, e):
                bastingage(d, (a + b) * 0.5, j, b - a, h)
        else:
            plans.append((x0, x1, s, z1))
        for a, b, c, e in plans:
            sol(d, a, b, c, e, y=h)
            poutres(d, a, b, c, e, h - 0.292, fermer=False, portee=1.671, aisseliers=False)
        escalier(d, depart, arrivee, z, w, h, retour=0, couleur=teinte)
        # Appliques sur les montants, hors des croisées.
        for a in (0.27, 0.756):
            x = depart + (arrivee - depart) * a
            y = h * a + 2.013
            if self.cle == "lueurs":
                # L'établi du peigne longe le mur du fond entre les deux séries de baies.
                y = 5.107
            elif self.cle == "reliure":
                x = 1.647 if a < 0.5 else 4.822
                y = 2.754 if a < 0.5 else 4.033
            d.serie("BougeoirPalier", (x, y, z0 + 0.236), 0.0, applique)
            d.lumiere((x, y + 0.127, z0 + 0.851), "ffca85", 4.233, 1.593, 0.667)
        signe = 1.0 if depart < arrivee else -1.0
        d.repere("Escalier", depart - 0.949 * signe, z)
        d.repere("Palier", arrivee + 1.013 * signe, z, h)
        d.vue("montee", (depart - signe * 1.14, 1.67, z), (arrivee, h + 0.831, z), 64)
        d.vue("palier", (arrivee + signe * 1.123, h + 1.67, z), (depart, 0.719, z), 64)

    def vue(self, nom, x, z, regard, champ=64, *, haut=False):
        y = self.etage if haut else 0.0
        self.d.vue(nom, (x, y + 1.67, z), regard, champ)
