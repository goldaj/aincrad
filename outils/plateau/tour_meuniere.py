"""Galeries et prise de vue d'une tour de meunier. Sens des baies pris sur bati_places.moulin."""

from math import sin, cos, pi, tau, atan2
from maillage import BOIS, BLOC, CHAUX, LAITON
from mobilier_interieur import CHENE, NOYER, BRONZE, OR, battant
from profils import cercle
from colimacon import p, secteur, colimacon
from charpente_logis import lanterne
from fenetres_logis import position, repere, cap, dehors, cour
from fenetres_eau import terrain, ponts
from interieurs_001_blender import Interieur

CENDRE = "d9ceb5"
AVOINE = "edd8a8"
POUTRE = "4e3023"
PAPIER = "fff0c7"
FERS = "483837"
HORIZON = (0.0, 3.643, 8.35, 11.027, 15.821)
RAYONS = (5.795, 5.449, 4.87, 4.548, 4.02)
NOMS = ("carillon", "huilerie", "papeterie")


def ancrage(k):
    titre, court, rue, couleur, lieu = (
        ("Moulin du carillon", "Carillon", "Fournil de la place", "276072", (3011, -3323)),
        ("Huilerie des terrasses", "Huilerie", "Talus de la vallée", "8e3927", (3096, -3356)),
        ("Moulin à papier", "Papeterie", "Chemin du pont", "40624a", (2957, -3254)),
    )[k]
    g = position("Eolienne" + str(k) + "_0", *lieu)
    s = g[5]
    if k:
        seuil = repere(g, 0, 6.511)
        direction = dehors(g)
        x, z = 0.0, -s * 6.511
        a = 0.0
    else:
        local = position("PainChaud_0", 3007.15, -3318.026)
        seuil = repere(local, -4.267, 0.433)
        direction = (-1.0, 0.0)
        x, z = g[11] - seuil[1], seuil[0] - g[3]
        a = cap(g) - pi * 0.5
    return titre, court, rue, couleur, g, s, seuil, direction, x, z, a


class Moulin:
    def __init__(self, cle):
        self.k = k = NOMS.index(cle)
        titre, court, rue, self.couleur, g, self.s, seuil, direction, self.x, self.z, self.a = ancrage(k)
        self.g = g
        self.d = d = Interieur(
            1021 + k, titre, rue, seuil, direction, ambiance="moulin", recul=3.485 if k else 2.891
        )
        self.ys = [h * self.s for h in HORIZON]
        self.rs = [r * self.s for r in RAYONS]
        d.plan.update(
            court=court,
            superpose=True,
            moulin=g[3],
            accueil=1.863 if k else 1.324,
            largeur_sortie=1.02 if k else 0.886,
            largeur_entree=1.278 if k else 1.041,
            porche=51.0,
            regard=0.032 if k else 0.013,
            orientation_accueil=0.344 if k else 0.739,
            mobilier=cle + "_series",
        )
        d.plan["axe"] = [[0.0, 0.0], [0.0, -1.42], [-0.83, -2.61], [self.x + 2.291, self.z + 1.94]]
        d.plan["machine"] = [self.x, self.z, self.s, self.a]
        self.abords()

    def abords(self):
        d, g = self.d, self.g
        cour(
            d,
            g,
            rayon=328.0,
            proche=69.0,
            banques=("vallee", "fontainiers", "theatre", "commun"),
            exceptions=("PainChaud",) if not self.k else (),
            niveau=1,
        )
        a = d.plan["abords"]
        a["voiles"] = {k: v for k, v in a["lots"]["bati-vallee"].items() if k.startswith("Eolienne")}
        a["voiles"]["Eolienne" + str(self.k) + "_0"] = [list(g[:12])]
        d.plan["coursive"] = [
            self.x,
            self.z,
            5.697 * self.s,
            pi * 0.5 if self.k else pi * 0.25 - self.a,
            self.ys[2],
        ]
        a.update(arbres=363.0, relief=True, panorama=True, plancher=0.0, pres=39.0)
        ponts(a["lots"], "Tolbana")
        # Projection simplifiée de l'ombre des bâtiments les plus voisins.
        h = []
        for banque, dans in a["lots"].items():
            if banque not in ("bati-vallee", "bati-fontainiers"):
                continue
            for nom, poses in dans.items():
                if not nom.startswith(("Tol", "Eolienne", "PainChaud", "Cantons", "LogisTerrasse")):
                    continue
                for t in poses:
                    h.append(
                        ((t[3] - g[3]) ** 2 + (t[11] - g[11]) ** 2, [t[3], t[11], 5.091 * t[5], 4.471 * t[5]])
                    )
        a["ombres"] = [[g[3], g[11], 5.371 * self.s, 5.634 * self.s]] + [v for _, v in sorted(h)[:7]]
        # Reconstituer le terrain derrière toutes les croisées dans le repère du seuil.
        x, z = d.plan["seuil"]
        cap_rue = atan2(*d.plan["dehors"])
        m = d.lot("Perspective", "Abords")
        with m.repere(a=cap_rue):
            terrain(
                m,
                (x, g[7], z),
                bornes=(x - 715, x + 715, z - 641, z + 713),
                proche=(min(x - 58, 2992), max(x + 58, 3114), min(z - 58, -3367), max(z + 58, -3246)),
                pas=9,
                sol_bourg=True,
            )

        # Le talus oriental dépasse de la dalle de fondation. N'abaisser que
        # ses sommets masqués sous la tour, dans la copie des abords intérieurs.
        if self.k == 1:
            fond = self.rs[0] + 1.538
            for i, (u, v, y) in enumerate(m.sommets):
                if (u - self.x) ** 2 + (-v - self.z) ** 2 <= fond * fond:
                    m.sommets[i] = (u, v, min(y, -0.307))

    def vue(self, nom, x, z, etage, cible, champ=64):
        self.d.vue(
            nom,
            (self.x + x, self.ys[etage] + 1.67, self.z + z),
            (self.x + cible[0], cible[1], self.z + cible[2]),
            champ,
        )

    def repere(self, nom, x, z, etage):
        self.d.repere(nom, self.x + x, self.z + z, self.ys[etage])

    def coord(self, u, h, w):
        return self.x + cos(self.a) * u - sin(self.a) * w, h, self.z + sin(self.a) * u + cos(self.a) * w

    def bati(self):
        d = self.d
        colimacon(d, self.x, self.z, self.ys, self.rs, self.couleur)
        m = d.lot("Cylindre")
        for j in range(8):
            angle = self.a - tau * j / 8
            with m.repere(self.x, 0, self.z, angle), d.appuis.repere(self.x, 0, self.z, angle):
                self.travee(m, j)
        with m.repere(self.x, 0, self.z, self.a):
            self.couverture(m)
        for i, y in enumerate(self.ys):
            u, v = (1.714 if i % 2 else -1.571), (0.582 if i % 2 else -0.711)
            d.lumiere((self.x + u, y + 2.127, self.z + v), "ffcf92", 6.517 * self.s, 2.528 if i != 2 else 1.618)
            d.lumiere((self.x - u, y + 2.03, self.z - v), "ffe7c0", 6.353 * self.s, 1.976 if i != 2 else 1.442)
            for s in (-1, 1):
                r = self.rs[i] - 0.592
                a = s * pi * 0.5 - 0.043
                h = (self.ys[i + 1] if i < 4 else 20.265 * self.s) - 0.38
                if h - y < 2.86:
                    continue
                q = (self.x + r * sin(a), h - 0.418, self.z + r * cos(a))
                d.serie("Patere", q, s * pi * 0.5, lanterne, 0.418, 0.988, teinte="ffda99")
                d.lumiere(q, "ffb865", 4.391, 1.663)

    def travee(self, m, j):
        d, s = self.d, self.s
        a = d.appuis
        angle = pi / 8
        ys = [*self.ys, 20.247 * s]
        rs = [*self.rs, 4.023 * s]
        for n in range(5):
            y, Y = ys[n : n + 2]
            r, R = rs[n : n + 2]
            hauteur = Y - y
            # Porte de la tour ou jour de l'un des trois registres du modèle extérieur.
            galerie = n == 2 and j == (1 if not self.k else 2)
            porte = (n == 0 and j == 0) or galerie
            vitrage = (
                (n == 1 and j in [1, 3, 4, 5, 7] and not (self.k == 0 and j in [1, 7]))
                or (n == 3 and (j != 0 or self.k != 1))
                or (n == 4 and j not in (0, 4) and not (self.k == 0 and j == 2))
            )
            if porte:
                b = y
                h = (10.681 if galerie else 2.848) * s
                demi = 0.147 if galerie else 0.218
            elif vitrage:
                b = (4.177 if n == 1 else 11.496 if n == 3 else 17.506) * s
                h = b + (1.473 if n == 1 else 1.816 if n == 3 else 1.549) * s
                demi = 0.083 if n == 1 else 0.114 if n == 3 else 0.102
            else:
                demi = 0.0

            def rr(v):
                return r + (R - r) * (v - y) / hauteur

            def mur(lo, hi, u, v):
                if v - u < 0.001:
                    return
                for i in range(2):
                    t = lo + (hi - lo) * i / 2
                    f = lo + (hi - lo) * (i + 1) / 2
                    l = [p(t, rr(u), u), p(t, rr(v), v), p(f, rr(v), v), p(f, rr(u), u)]
                    m.face(l, CENDRE if n == 0 else PAPIER, BLOC if n == 0 else CHAUX)
                # Badigeon de couleur en deux filets, sur la corde de chaque face
                # et au-dessus des baies. Laisser intact le passage de la galerie.
                bas = Y - (0.616 if n == 2 else 0.786) * s
                if u <= bas - 0.1 * s and v >= bas + 0.1 * s and not porte:

                    def trace(t, d):
                        a = lo + (hi - lo) * t
                        j = 0 if t < 0.5 else 1
                        q = (hi - lo) * 0.25
                        z = bas + d * s
                        rayon = rr(z) * cos(q) / cos(a - (lo + (2 * j + 1) * q)) - 0.009
                        return p(a, rayon, z)

                    parties = 4 if lo * hi >= 0 else 2
                    for i in range(parties):
                        debut, fin = i / parties, (i + 1) / parties
                        for signe in (-1, 1):
                            m.face(
                                [
                                    trace(debut, 0.077 * signe),
                                    trace(fin, 0.077 * signe),
                                    trace(fin, 0.096 * signe),
                                    trace(debut, 0.096 * signe),
                                ],
                                self.couleur if signe == 1 else BRONZE,
                                CHAUX,
                            )
                        milieu = (debut + fin) * 0.5
                        rayon = (fin - debut) * (0.413 if (j + i) % 2 else 0.251)
                        m.face(
                            [
                                trace(milieu - rayon, 0),
                                trace(milieu, 0.058),
                                trace(milieu + rayon, 0),
                                trace(milieu, -0.058),
                            ],
                            self.couleur if i % 2 else "b08347",
                            CHAUX,
                        )

            for k in (-1, 1):
                l, u = (demi, angle) if k > 0 else (-angle, -demi)
                mur(l, u, y, Y)
                # Encadrement de la pièce et panne entre deux fenêtres.
                p1 = p(k * angle, r - 0.023, y)
                p2 = p(k * angle, R - 0.023, Y)
                if k == 1:
                    m.poutre(p1, p2, 0.158, CHENE, BOIS)
                    with m.repere(a=-angle):
                        for t in (y + 0.343, Y - 0.446):
                            m.bloc((0, t, rr(t) - 0.05), (0.179, 0.081, 0.151), BRONZE, LAITON)
                            m.disque(0, t, rr(t) - 0.137, 0.029, OR, LAITON, 8, 0.028)
                # La baie laisse passer la lumière mais pas la capsule.
                lo = l if porte else 0.0 if k > 0 else -angle
                hi = u if porte else angle if k > 0 else 0.0
                for t in range(3):
                    q = lo + (hi - lo) * t / 3
                    w = lo + (hi - lo) * (t + 1) / 3
                    a.face([p(q, r, y), p(q, R, Y), p(w, R, Y), p(w, r, y)])
            if porte or vitrage:
                mur(-demi, demi, y, b)
                mur(-demi, demi, h, Y)
                prof = rr(h) * cos(demi) - 0.032
                largeur = 2 * rr(b) * sin(demi)
                if porte:
                    if galerie:
                        for k in (-1, 1):
                            m.taille_douce(
                                (k * largeur * 0.511, (b + h) * 0.5, prof + 0.088),
                                (0.171, h - b, 0.436),
                                NOYER,
                                BOIS,
                                coupe=0.021,
                            )
                            m.bloc(
                                (k * largeur * 0.511, h - 0.153, prof + 0.084),
                                (0.212, 0.104, 0.465),
                                BRONZE,
                                LAITON,
                            )
                            a.bloc(
                                (k * largeur * 0.535, (b + h) * 0.5, prof + 0.072), (0.118, h - b, 0.537), NOYER
                            )
                        m.bloc((0, h + 0.053, prof + 0.077), (largeur + 0.394, 0.153, 0.553), NOYER, BOIS)
                        a.bloc((0, h + 0.11, prof + 0.076), (largeur + 0.299, 0.206, 0.541), NOYER)
                    elif not self.k:
                        # Le fournil s'est accolé au mur du moulin, l'ancienne porte est une arcade.
                        m.bloc((0, h + 0.053, prof), (largeur + 0.21, 0.274, 0.617), NOYER, BOIS)
                        for k in (-1, 1):
                            m.taille_douce(
                                (k * largeur * 0.493, h * 0.5, prof), (0.198, h, 0.785), CHENE, BOIS, coupe=0.033
                            )
                            m.poutre(
                                (k * largeur * 0.451, h - 0.639, prof - 0.157),
                                (k * 0.483, h - 0.046, prof - 0.157),
                                0.157,
                                NOYER,
                            )
                        a.bloc((0, h + 0.291, prof), (largeur, 0.589, 0.325), CHENE)
                        m.bloc((0, -0.013, prof + 0.331), (largeur, 0.054, 0.714), NOYER, BOIS)
                        a.bloc((0, -0.079, prof + 0.331), (largeur, 0.158, 0.714), CHENE)
                    else:
                        with m.repere(0, 0, 6.377 * s, pi):
                            battant(m, 2.23 * s, 2.94 * s, teinte=CHENE)
                        a.bloc((0, h * 0.5, 6.416 * s), (largeur, h, 0.179), NOYER)
                        m.bloc((0, 0.018, 6.023 * s), (largeur + 0.047, 0.133, 1.082 * s), NOYER, BOIS)
                        a.bloc((0, -0.074, 6.021 * s), (largeur, 0.148, 1.075 * s), NOYER)
                        for k in (-1, 1):
                            m.bloc(
                                (k * largeur * 0.467, h * 0.5, prof + 0.351 * s),
                                (0.227, h, 1.38 * s),
                                NOYER,
                                BOIS,
                            )
                        m.bloc((0, h, prof + 0.35 * s), (largeur, 0.214, 1.331 * s), NOYER, BOIS)
                        m.bloc((0, h - 0.107, prof + 1.021 * s), (largeur, 0.41, 0.31), CHENE, BOIS)
                        a.bloc((0, h + 0.093, prof + 0.399 * s), (largeur, 0.207, 1.543 * s), NOYER)
                else:
                    self.fenetre(m, b, h, prof, largeur, n)
            for t, ep, ton in (
                (y + 0.11, 0.132, NOYER),
                (y + 0.21, 0.061, self.couleur),
                (Y - 0.223, 0.166, NOYER),
            ):
                if porte and t < y + 0.5:
                    for k in (-1, 1):
                        l, u = (demi, angle) if k > 0 else (-angle, -demi)
                        secteur(m, rr(t) - 0.059, rr(t) + 0.031, t, ep, l, u, ton)
                else:
                    for i in range(4):
                        secteur(
                            m,
                            rr(t) - 0.076,
                            rr(t) + 0.034,
                            t,
                            ep,
                            angle * (i * 0.5 - 1),
                            angle * (i * 0.5 - 0.5),
                            ton,
                        )

    def fenetre(self, m, b, h, z, w, n):
        c = self.couleur
        for k in (-1, 1):
            m.taille_douce(
                (k * w * 0.483, (b + h) * 0.5, z + 0.105),
                (0.131, h - b + 0.246, 0.552),
                NOYER,
                BOIS,
                coupe=0.027,
            )
            m.bloc((k * w * 0.431, (b + h) * 0.5, z - 0.138), (0.047, h - b, 0.045), c, BOIS)
            for t in (b + 0.239, h - 0.219):
                m.disque(k * w * 0.492, t, z - 0.171, 0.036, BRONZE, LAITON, 9, 0.03)
        for t in (b, h):
            m.taille_douce(
                (0, t, z + 0.113), (w + 0.294, 0.122, 0.654), CHENE if t == b else NOYER, BOIS, coupe=0.041
            )
        m.poutre((0, b, z - 0.084), (0, h, z - 0.084), 0.043, NOYER)
        m.poutre(
            (-w * 0.482, b + (h - b) * 0.571, z - 0.077),
            (w * 0.482, b + (h - b) * 0.571, z - 0.077),
            0.047,
            NOYER,
        )
        if n == 3:
            for k in (-1, 1):
                m.poutre((k * w * 0.422, h - 0.231, z - 0.116), (0, h - 0.037, z - 0.116), 0.053, BRONZE, LAITON)

    def couverture(self, m):
        s = self.s
        h = 20.25 * s
        # Sous-face de la charpente au-dessus du dernier sol.
        for i in range(40):
            a = tau * i / 40
            b = tau * (i + 1) / 40
            m.face([p(a, 4.147 * s, h - 0.046), p(b, 4.147 * s, h - 0.046), (0, h + 4.613 * s, 0)], CHENE, BOIS)
            if not i % 4:
                m.poutre(p(a, 4.209 * s, h - 0.156), (0, h + 4.24 * s, 0), 0.224, NOYER)
        for r, y in ((1.443, 2.697), (3.957, -0.131)):
            cercle(m, (0, h + y * s, 0), r * s, 0.136, POUTRE, BOIS, 24, frontal=False, pans=6)
        for i in range(32):
            a, b = i * tau / 32, (i + 1) * tau / 32
            r = 6.416 * s
            for j in range(3):
                debut = a + (b - a) * j / 3
                fin = a + (b - a) * (j + 1) / 3
                secteur(
                    m,
                    4.919 * s,
                    6.58 * s,
                    8.35 * s,
                    0.234 * s,
                    debut + 0.00041,
                    fin - 0.00041,
                    CHENE if (i + j) % 3 else NOYER,
                    BOIS,
                )
                for rayon in (5.106, 6.243):
                    q = p((debut + fin) * 0.5, rayon * s, 8.35 * s)
                    m.couronne(*q, 0.021, 0.018, BRONZE, LAITON, 8)
            secteur(m, 4.79 * s, 6.58 * s, 8.202 * s, 0.114 * s, a, b, POUTRE, BOIS)
            m.poutre(p(a, r, 8.223 * s), p(a, r, 9.443 * s), 0.125 * s, CHENE)
            for t in (8.755, 9.443):
                m.poutre(p(a, r, t * s), p(b, r, t * s), 0.123 * s, NOYER)
