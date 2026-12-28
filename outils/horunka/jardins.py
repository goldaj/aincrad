"""Murets de pierre sèche, plates-bandes de fleurs et treilles aux abords des venelles."""

from math import sin, cos, atan2, tau, pi, ceil, sqrt
from random import Random

from instances import Serie
from botanique import limbe as limbe_ferme
from maillage import (
    Lot,
    V,
    X,
    Y,
    Z,
    BLANC,
    PLEIN,
    LIMBE,
    PETALE,
    COLLISIONS,
    CUIVRE,
    ÉMAIL,
    BLOC,
    GRÈS,
    LAITON,
    GRAVURE,
    FER,
    LIERRE,
    GLYCINE,
    HETRE_VERT,
    POMMIER,
    rgb,
    melange,
    rotation,
)
from maisons import FONTE, CHENE, NOYER, OR, lampe
from ferronnerie import anneau


# La corolle se colore par pied. Les feuilles et les étamines restent indépendantes.
def limbe(m, p, d, b, hauteur, largeur, base, pointe, mat=LIMBE, recourbe=False):
    """Les roses et les mauves reprennent la géométrie fermée du sous-bois."""
    axe = d.cross(b).normalized()
    longueur = max(0.001, d.length)
    ton = tuple(0.132 * a + 0.868 * z for a, z in zip(rgb(base), rgb(pointe)))
    limbe_ferme(
        m,
        p,
        d,
        axe,
        largeur,
        ton,
        "petale" if recourbe else "ovale",
        0,
        0.376 if recourbe else 0.166,
        hauteur / longueur,
        0.294 if recourbe else 0.181,
        mat,
    )


def corolle(m, o, axe, r, rose, phase, rng):
    # Axe du bouton, deux ou trois étages de pétales qui s'ouvrent en coupe.
    x = axe.cross(Z if abs(axe.z) < 0.92 else X).normalized()
    y = axe.cross(x)
    for k, n in enumerate((7, 6, 5) if rose else (6,)):
        for i in range(n):
            angle = phase + tau * (i + rng.uniform(-0.041, 0.041)) / n + 0.311 * k
            a = x * cos(angle) + y * sin(angle)
            b = axe.cross(a)
            haut = (0.42 + k * 0.204 if rose else 0.295) * r
            direct = a * r * (1.0 - k * 0.296) + axe * haut
            p = o + a * r * 0.071 + axe * r * (0.038 * k)
            limbe(
                m,
                p,
                direct,
                b,
                r * (-0.068 if not rose else 0.119),
                r * (0.538 - k * 0.089),
                "ad4451" if rose else "ff9478",
                melange(BLANC, rng.uniform(0.813, 1)),
                PETALE,
                True,
            )
    m.boule(o + axe * r * (0.59 if rose else 0.241), (0.219 * r,) * 3, "ffd253", PLEIN, 7, 4)
    for i in range(6):
        t = tau * i / 6 + phase
        a = x * cos(t) + y * sin(t)
        limbe(m, o - 0.011 * axe, 0.038 * a + axe * 0.011, axe.cross(a), 0.002, 0.01, "456121", "9ba541")


def fleur(haut=False):
    rng = Random("mauve" if haut else "églantier")
    m = Lot("Modele_" + ("Tremiere" if haut else "Eglantine"), groupe="Pépinière")

    def tige(a):
        return V(
            (0.077 * sin(a * 3.48) - 0.014 * a, a * (1.297 if haut else 0.811), 0.188 * a * a - 0.051 * a)
        )

    m.courbe([tige(i / 8) for i in range(9)], [0.0094 - i * 0.00066 for i in range(9)], "63843c", PLEIN, 5)
    for i in range(10 if haut else 8):
        t = 2.399 * i
        a = X * cos(t) + Z * sin(t)
        b = Y.cross(a)
        o = tige(0.126 + 0.782 * i / 10)
        d = a * rng.uniform(0.102, 0.144) + Y * rng.uniform(0.027, 0.067)
        m.fut(o, o + d, 0.0047, 0.0025, "779837", PLEIN, 4)
        rayon = 0.13 if haut else 0.104
        for s in (-1, 0, 1):
            vect = (a + b * s * 1.17).normalized()
            port = rayon * rng.uniform(0.8, 1.14)
            limbe(
                m,
                o + d * (0.69 if s else 1),
                vect * port + Y * rng.uniform(-0.069, 0.033),
                Y.cross(vect),
                -0.027,
                rayon * (0.522 if haut else 0.296),
                "3d6527",
                rng.choice(["95b642", "7d9d32", "b8c845"]),
            )
    for i in range(6 if haut else 3):
        t = 2.399 * i
        a = X * cos(t) + Z * sin(t)
        f = i / (5 if haut else 2)
        o = tige((0.501 if haut else 0.614) * (1 - f) + f)
        v = (a * (1.0 - 0.742 * f) + Y * (0.393 + 0.533 * f)).normalized()
        q = o + 0.116 * v
        m.fut(o, q, 0.0049, 0.0042, "749537", PLEIN, 5)
        corolle(m, q, v, (0.09 if haut else 0.073) * (1 - f * 0.31), not haut, t, rng)
    return m


def feuillage(mat):
    for haut in (False, True):
        fleur(haut).finir(mat)
    corolle_seule = Lot("Modele_Bouton", groupe="Pépinière")
    corolle(corolle_seule, V(), Y, 0.078, True, 0.0, Random("grimpante"))
    corolle_seule.finir(mat)
    # Les touffes restent visibles sous les fleurs. Aucune planche de
    # couronne ne doit être effacée par la proximité du visiteur.
    m = Lot("Modele_Feuillu", groupe="Pépinière")
    rng = Random(311)
    for i in range(12):
        u, _, v = rotation(i * 2.399963)
        t = (i + 1) / 12.0
        bas = Y * -0.023 + u * 0.026
        milieu = Y * (0.146 + 0.08 * (1.0 - t)) + u * 0.152 * t
        p = (
            Y * (0.398 - 0.159 * t + rng.uniform(-0.041, 0.048))
            + u * (0.043 + 0.283 * t)
            + v * rng.uniform(-0.053, 0.048)
        )
        m.courbe([bas, milieu, p], [0.009, 0.006, 0.003], "6e723c", PLEIN, 4, lisser=True)
        for k in range(6):
            w, _, n = rotation(i * 0.71 + k * 2.399963)
            axe = (u * 0.513 + w * 0.813 + Y * rng.uniform(0.067, 0.834)).normalized()
            a = milieu.lerp(p, k / 5.0)
            taille = rng.uniform(0.119, 0.212) * (1.0 if k < 5 else 0.862)
            ton = rng.choice(["92ae3b", "688a33", "a2bf5e", "5c8836", "8fae49"])
            limbe_ferme(
                m,
                a,
                axe * taille,
                Y + n * 0.42,
                taille * 0.438,
                ton,
                "coeur" if i % 3 == 0 else "ovale",
                0,
                0.244,
                0.139,
                rng.uniform(-0.544, 0.487),
            )
    m.finir(mat)


def moellons(mat):
    # Le même profil se retourne et se redimensionne rang par rang.
    for type_, n in [("Moellon", 13), ("Boutisse", 10)]:
        rng = Random(type_)
        m = Lot("Modele_" + type_, groupe="Pépinière")
        cols = []
        for i in range(n):
            t = (i + rng.uniform(-0.135, 0.135)) * tau / n
            a = cos(t)
            b = -sin(t)
            exposant = 0.358 if type_ == "Moellon" else 0.474

            def courbe(w):
                return (-0.5 if w < 0 else 0.5) * abs(w) ** exposant

            c = X * courbe(a) + Z * courbe(b)
            cols.append(
                [
                    c * rng.uniform(s - 0.033, s + 0.039) + Y * (h + rng.uniform(-0.052, 0.052))
                    for h, s in [(-0.516, 0.813), (-0.299, 1.0), (0.248, 1.0), (0.467, 0.863)]
                ]
            )
        for i, rs in enumerate(cols):
            suiv = cols[(i + 1) % n]
            for k, ton in enumerate([0.469, 0.789, 0.932]):
                a, b, c, d = rs[k], suiv[k], suiv[k + 1], rs[k + 1]
                for pts in ((a, b, d), (b, c, d)):
                    m.face(
                        pts,
                        melange(BLANC, ton * rng.uniform(0.872, 1.091)),
                        GRÈS,
                        [(0.134 * (x + z * 0.55), y * 0.09 + 0.044 * z) for x, y, z in pts],
                        5.42,
                    )
            pts = (rs[3], suiv[3], Y * 0.525)
            m.face(pts, BLANC, GRÈS, [(x * 0.171, z * 0.13) for x, y, z in pts], 5.42)
            m.face([suiv[0], rs[0], -Y * 0.521], "967f6d", GRÈS)
        m.finir(mat)


TEINTES = {
    "groseille": ("f57e80", "c9354d", "e5495e", "ffcad3", "ffd1aa"),
    "pervenche": ("ab94e6", "e3d4ff", "b26ad4", "6d76de", "cda4f4"),
    "ambre": ("ffce46", "ff9e38", "ffdb8d", "fff1b6", "ff772b"),
    "nacre": ("ffffde", "c3dde7", "ffe9ca", "ffefe0"),
}


class Jardin:
    def __init__(self, id, sol, depot):
        self.id = id
        self.sol = sol
        self.m = Lot("Jardin_" + id, groupe="Jardins")
        self.v = Lot("Fleurs_Jardin_" + id, groupe="Jardins")
        self.series = {}
        self.depot = depot
        self.r = Random("coteaux/" + id)

    def placer(self, modele, famille):
        if modele not in self.series:
            self.series[modele] = Serie(self.depot, modele, self.id, famille)
        return self.series[modele]

    def lieu(self, x, z):
        return V((x, self.sol(x, z), z))

    def massif(self, x, z, longueur, profondeur, angle, ton, haut=False, taille=1.0, densite=1.0):
        rng = self.r
        u, _, v = rotation(angle)
        centre = self.lieu(x, z)

        def semer(s):
            t = tau * rng.random()
            p = centre + (longueur * u * cos(t) + profondeur * v * sin(t)) * (0.5 * sqrt(rng.random()))
            return self.lieu(p.x, p.z) - Y * s

        feuilles = self.placer("Feuillu", "arbrisseau")
        for _ in range(ceil(longueur * profondeur * 2.83)):
            p = semer(0.029)
            t = rng.random() * tau
            a, y, b = rotation(t)
            s = rng.uniform(0.813, 1.418) * taille
            feuilles.poser(
                p,
                a * s,
                y * s * rng.uniform(0.63, 0.98),
                b * s,
                rng.choice(["fff0dc", "d6ecbe", "fffdd2", "ebe2c6"]),
            )
        lots = [self.placer("Eglantine", "fleurs"), self.placer("Tremiere", "fleurs")]
        for _ in range(ceil(longueur * profondeur * densite * 3.955)):
            h = haut and rng.random() < 0.54
            p = semer(0.061)
            t = rng.random() * tau
            a, y, b = rotation(t)
            k = rng.uniform(-0.193, 0.292)
            s = taille * rng.uniform(0.613, 1.197)
            b, y = b * cos(k) + Y * sin(k), Y * cos(k) - b * sin(k)
            c = rng.choice(TEINTES[ton] if rng.random() < 0.886 else TEINTES["nacre"])
            lots[h].poser(
                p, s * a, y * s, s * b, rng.choice(["fffddc", "f8ffee", "e3f2d4"]), (*rgb(c), rng.random())
            )

    def pan(self, depart, fin, lits=3, grimpant=False):
        rng = self.r
        a = self.lieu(*depart)
        b = self.lieu(*fin)
        u = b - a
        u.y = 0
        d = u.length
        u.normalize()
        v = u.cross(Y)
        angle = atan2(u.z, u.x)
        mur = self.m
        t = 0.229
        ep = 0.452
        h = t * lits
        c = a.lerp(b, 0.5)
        # Reprise de terre plus sombre dans les interstices. Le dessus ne dépasse jamais les dalles.
        mur.bloc(c + Y * (h * 0.441 - 0.033), (d - 0.113, h, ep * 0.58), "766254", BLOC, (u, Y, v))
        mur.obstacle(c + Y * (h * 0.5 + 0.047), (d, h + 0.148, ep), angle, "Muret-" + self.id)

        def bout(i):
            return self.lieu(a.x + i * u.x, a.z + i * u.z)

        for j in range(lits + 1):
            dessus = j == lits
            longueurs = []
            s = 0
            while s < d - 0.036:
                longueur = rng.uniform(0.347, 0.746) if not dessus else rng.uniform(0.306, 0.576)
                if d - s - longueur < 0.248:
                    longueur = d - s
                longueurs.append(longueur)
                s += longueur
            courant = 0
            for i, longueur in enumerate(longueurs):
                x = courant + longueur / 2.0
                largeur = (ep + rng.uniform(-0.042, 0.059)) * (1.12 if dessus else 1.0 - 0.04 * j)
                hauteur = (0.166 if dessus else t + 0.021) * rng.uniform(0.926, 1.081)
                p = bout(x) + (j * t - 0.025 + hauteur * 0.5) * Y
                p += v * rng.uniform(-0.026, 0.028)
                k = rng.uniform(-0.078, 0.086)
                a1 = u * cos(k) + Y * sin(k)
                b1 = Y * cos(k) - u * sin(k)
                s = rng.choice([-1, 1])
                couleur = rng.choice(["ecd7c6", "f4debd", "b9a593", "a78a73", "c09e86", "e4bb92"])
                if dessus:
                    couleur = rng.choice(["fee0bd", "eed1b1", "d1b497"])
                pierre = self.placer("Boutisse" if (i + j) % 3 == 0 else "Moellon", "pierres")
                pierre.poser(
                    p,
                    a1 * s * (longueur + 0.024),
                    b1 * hauteur,
                    v * s * largeur,
                    couleur,
                    (rng.random(), rng.random(), 0.0, 0.0),
                )
                courant += longueur
        if grimpant:
            for i in range(max(1, round(d / 2.63))):
                p = bout(rng.uniform(0.188, d - 0.188)) + Y * (h + 0.116)
                for k in (-1, 1):
                    q = p + v * 0.241 * k
                    for j in range(6):
                        self.v.panneau(
                            q + u * rng.uniform(-0.203, 0.251) + Y * rng.uniform(-0.262, 0.038),
                            0.383 * u + 0.146 * k * v,
                            0.654 * Y + v * rng.uniform(-0.31, -0.102) * k,
                            rng.choice(["d5dc8e", "9fba77", "bfd884"]),
                            LIERRE,
                            0.029,
                            True,
                        )

    def muret(self, points, lits=3, grimpant=False):
        for a, b in zip(points, points[1:]):
            self.pan(a, b, lits, grimpant)

    def degager(self, serie):
        """Garder les pieds dans la terre, y compris au contact d'un muret en biais."""

        def libre(x, z):
            for _, ox, _, oz, angle, *taille in COLLISIONS:
                u, v = x - ox, z - oz
                if len(taille) == 2:
                    if u * u + v * v < (taille[0] + 0.168) ** 2:
                        return False
                else:
                    if abs(u) + abs(v) > taille[0] + taille[2] + 0.382:
                        continue
                    a, b = cos(angle), sin(angle)
                    if (
                        abs(u * a + v * b) < taille[0] * 0.5 + 0.162
                        and abs(v * a - u * b) < taille[2] * 0.5 + 0.162
                    ):
                        return False
            return True

        t = serie.valeurs
        for i in range(0, len(t), 20):
            x, z = t[i + 3], t[i + 11]
            if libre(x, z):
                continue
            # Rester dans la même plate-bande, sans consommer d'autres tirages.
            h = t[i + 7] - self.sol(x, z)
            for k in range(180):
                d = 0.127 * sqrt(k + 1)
                a = 2.399963 * k + i * 0.371
                u, v = x + d * cos(a), z + d * sin(a)
                if libre(u, v):
                    t[i + 3], t[i + 7], t[i + 11] = u, self.sol(u, v) + h, v
                    break
            else:
                raise ValueError(f"{self.id} · pied dans un ouvrage à {x:.2f}, {z:.2f}")

    def liberer_perron(self):
        """Conserver les plants du premier massif et les écarter des vantaux de l'auberge."""
        a, b = cos(-0.45), sin(-0.45)
        for lot in self.series.values():
            if lot.info["modele"] not in ("Feuillu", "Eglantine"):
                continue
            t = lot.valeurs
            for i in range(0, len(t), 20):
                x, z = t[i+3], t[i+11]
                u = (x+41)*a + (z+25)*b
                v = (z+25)*a - (x+41)*b
                if abs(u)>1.782 or not 6.91<v<8.786:
                    continue
                # La table borde l'arcade de gauche. À droite, laisser libre
                # le chevalet de l'entrée et le passage jusqu'au dernier pilier.
                ancrage = t[i+7]-self.sol(x,z)
                if u<0:
                    u, v = -2.251+u*0.924, v+0.638
                else:
                    u, v = 3.905+u*1.103, v+0.196
                x, z = -41+u*a-v*b, -25+u*b+v*a
                t[i+3], t[i+7], t[i+11] = x, self.sol(x,z)+ancrage, z

    def finir(self, mat):
        # Avec une densité partielle, préserver chaque massif, y compris les derniers du lot.
        for nom, serie in self.series.items():
            if nom in ("Tremiere", "Eglantine", "Feuillu"):
                self.degager(serie)
            if nom not in ("Tremiere", "Eglantine", "Bouton"):
                continue
            brut = serie.valeurs
            lignes = [brut[k : k + 20] for k in range(0, len(brut), 20)]
            Random("parterre/" + self.id + nom).shuffle(lignes)
            for i, ligne in enumerate(lignes):
                brut[20 * i : 20 * i + 20] = ligne
        if self.id == "Auberge":
            self.liberer_perron()
        self.m.finir(mat)
        self.v.finir(mat)

    def tonnelle(self, x, z, demi, prof):
        m = self.m
        rng = self.r
        p = self.lieu(x, z)
        h = 2.186
        r = demi * 0.863

        def arc(t, y=0.0, d=0.0):
            a = pi * t
            return p + X * ((demi + y) * cos(a)) + Y * (h + (r + y) * sin(a)) + Z * d

        for sign in (-1, 1):
            t = X * sign
            q = p + t * demi
            m.taille_douce(q + 0.194 * Y, (0.51, 0.576, prof + 0.345), "c4a385", GRÈS, coupe=0.075)
            m.taille_douce(q + 0.47 * Y, (0.576, 0.139, prof + 0.398), "edd0a4", GRÈS, coupe=0.047)
            m.obstacle(q + h * 0.5 * Y, (0.509, h, prof + 0.318), etiquette="Treille")
            for j in (-1, 1):
                o = q + Z * prof * 0.5 * j
                m.taille_douce(o + Y * (1.346), (0.164, 1.763, 0.173), NOYER, GRAVURE)
                for k, ht in enumerate((0.604, 1.947, 2.073, 2.148)):
                    m.taille_douce(
                        o + ht * Y,
                        (0.229 + k * 0.015, 0.083, 0.237 + k * 0.013),
                        OR if k == 2 else CHENE,
                        LAITON if k == 2 else GRAVURE,
                        coupe=0.028,
                    )
            for i in range(5):
                m.poutre(
                    q + (0.768 + 0.283 * i) * Y - prof * 0.491 * Z,
                    q + (0.768 + 0.283 * i) * Y + prof * 0.491 * Z,
                    0.065,
                    CHENE,
                    GRAVURE,
                )
            for s in (-1, 1):
                m.poutre(
                    q + Y * 0.563 + Z * prof * 0.427 * s,
                    q + Y * 2.183 - Z * prof * 0.427 * s,
                    0.05,
                    NOYER,
                    GRAVURE,
                )
            for i in range(4):
                o = q + Z * (rng.random() - 0.5) * prof
                pts = [
                    o + t * (0.154 * cos(0.813 * j + i)) + 0.146 * sin(0.713 * j) * Z + Y * (j * h / 17)
                    for j in range(18)
                ]
                m.courbe(pts, [0.036 - 0.00141 * j for j in range(18)], "794828", GRAVURE, 6)
            self.massif(
                x + sign * (demi + 0.29), z, 1.347, prof + 0.986, 0.056, "groseille", True, 0.944, 1.31
            )
        for k in (-1, 1):
            d = k * prof * 0.5
            m.courbe([arc(i / 40, 0.0, d) for i in range(41)], 0.094, NOYER, GRAVURE, 10)
            m.courbe([arc(i / 40, -0.166, d) for i in range(41)], 0.037, "bd7232", GRAVURE, 8)
            for i in range(16):
                m.poutre(arc(i / 15, 0.031, d), arc(i / 15, -0.189, d), 0.044, "957158", GRAVURE)
        for i in range(14):
            t = i / 13
            m.poutre(arc(t, 0.124, -prof * 0.681), arc(t, 0.124, prof * 0.681), 0.116, CHENE, GRAVURE)
            for s in (-1, 1):
                a = arc(t, 0.124, prof * 0.684 * s)
                m.fut(a, a + Z * 0.022 * s, 0.057, 0.048, OR, LAITON, 8)
        # Sarments et fleurs prennent appui sur la treille.
        fleur = self.placer("Bouton", "rose")
        for i in range(7):
            d = prof * ((i + 0.5) / 7 - 0.5)
            t0 = rng.random() * 0.32 if i % 2 == 0 else 0.99
            t1 = t0 + (0.73 if i % 2 == 0 else -0.76) * rng.uniform(0.341, 0.991)
            pts = []
            for j in range(26):
                t = t0 + (t1 - t0) * j / 25
                o = arc(t, 0.169 + 0.108 * sin(j * 0.976), d + 0.106 * cos(j * 0.697))
                pts.append(o)
                u = (o - p - h * Y).normalized()
                b = u.cross(Z)
                e = rng.uniform(-0.814, 0.814)
                v = (u * cos(e) + Z * sin(e)).normalized()
                self.v.panneau(
                    o - 0.113 * Y,
                    b * rng.uniform(0.421, 0.718),
                    v * 0.46 - Y * 0.261,
                    rng.choice(["cdefa2", "e1e6a8", "aed489"]),
                    POMMIER if j % 3 else HETRE_VERT,
                    0.037,
                )
                if j % 3 == 0:
                    self.v.panneau(
                        o - 0.226 * Y,
                        0.41 * b,
                        Y * 0.776 + Z * rng.uniform(-0.423, 0.482),
                        "efd3ea" if i % 2 else "cadc83",
                        GLYCINE if i % 2 else LIERRE,
                        0.061,
                        True,
                    )
                if rng.random() < 0.673:
                    q = o + v * 0.132 - 0.097 * Y
                    r = rng.uniform(0.718, 1.413)
                    color = rgb(rng.choice(TEINTES["groseille"]))
                    fleur.poser(q, b * r, v * r, b.cross(v) * r, "ffefda", (*color, rng.random()))
            m.courbe(pts, 0.017, "774f2b", GRAVURE, 6)
        for s in (-1, 1):
            q = arc(0.5, -0.161, s * prof * 0.5)
            m.fut(q, q - Y * 0.287, 0.013, 0.013, FONTE, FER, 8)
            anneau(m, q - 0.287 * Y, X, Y, 0.073, 0.012, OR)
            lampe(m, q - 0.551 * Y, 0.749)


def jardins(mat, depot, sol, plan):
    feuillage(mat)
    moellons(mat)
    jardin = Jardin("Treille", sol, depot)
    jardin.tonnelle(*plan["treille"])
    sphere(jardin, *plan["sphere"])
    pas_du_jardin(jardin, plan["allees"], plan["sphere"])
    jardin.massif(27.588, 10.711, 2.618, 1.144, 1.189, "ambre", False, 0.892)
    jardin.massif(26.491, 14.151, 2.471, 1.477, -0.421, "groseille", False, 0.863)
    jardin.massif(18.731, 10.174, 2.474, 2.625, 0.281, "nacre", True, 0.814)
    jardin.muret([(14.949, 12.433), (15.273, 6.158), (19.512, 6.158)], 3, True)
    jardin.muret([(23.119, 6.158), (29.716, 6.479), (30.58, 11.38)], 3, True)
    jardin.muret([(15.431, 17.093), (19.943, 17.719)], 2)
    jardin.muret([(25.713, 17.264), (29.513, 16.82), (30.226, 14.883)], 2, True)
    for x, z, d, a in [
        (17.418, 6.953, 3.8, 0.072),
        (26.712, 7.196, 6.23, 0.019),
        (15.942, 10.168, 5.62, 1.609),
        (29.034, 9.538, 4.36, 1.421),
        (17.287, 16.254, 4.0, 0.082),
        (27.66, 16.106, 4.0, -0.084),
    ]:
        jardin.massif(x, z, d, 1.3, a, "pervenche" if z > 10 else "groseille", True)
    jardin.massif(26.622, 5.9, 5.473, 0.81, 0.048, "nacre", False, 0.751)
    jardin.massif(17.62, 5.427, 3.487, 0.856, 0.041, "groseille", True, 0.771)
    jardin.finir(mat)
    j = Jardin("MaisonSud", sol, depot)
    j.muret([(-35.55, 27.038), (-34.268, 21.79), (-24.499, 22.476)], 3, True)
    j.muret([(-20.214, 23.124), (-11.594, 24.928)], 2, False)
    for x, z, w, k in [
        (-29.873, 22.913, 7.948, "ambre"),
        (-15.377, 24.953, 6.655, "groseille"),
        (-28.93, 25.841, 5.764, "nacre"),
        (-15.16, 28.27, 5.713, "ambre"),
    ]:
        j.massif(x, z, w, 1.31, 0.153, k, True, 0.878, 0.828)
    j.finir(mat)
    j = Jardin("Auberge", sol, depot)
    j.massif(-37.474, -17.937, 2.926, 1.358, -0.461, "ambre")
    j.massif(-46.631, -12.982, 3.168, 1.638, -0.461, "groseille", True)
    j.massif(-50.978, -15.638, 2.697, 1.967, -0.381, "pervenche", True)
    j.massif(-42.698, -32.584, 5.617, 1.166, -0.447, "nacre", True)
    j.finir(mat)
    j = Jardin("Pommiers", sol, depot)
    j.muret([(10.633, -24.767), (14.198, -24.722)], 2)
    j.muret([(19.356, -25.393), (22.778, -25.183), (25.996, -29.53)], 3, True)
    j.massif(11.947, -25.934, 4.186, 1.224, -0.136, "pervenche", True)
    j.massif(21.166, -26.136, 3.7, 1.265, 0.051, "ambre")
    j.massif(23.39, -24.818, 2.372, 1.492, -0.359, "groseille", True)
    j.finir(mat)
    j = Jardin("Chemin", sol, depot)
    j.massif(-11.894, 11.59, 2.583, 0.973, 0.344, "nacre", False, 0.651)
    j.massif(11.862, 9.586, 2.147, 0.784, 0.433, "ambre", False, 0.848)
    # Laisser libre le tour de l’enclume et de la forge.
    j.massif(-16.651, 12.342, 2.0, 1.273, 0.384, "groseille", True, 0.751)
    j.massif(-10.262, -7.811, 2.691, 1.43, -0.477, "pervenche", True, 0.897)
    j.massif(8.546, -7.623, 1.672, 1.212, -0.077, "ambre", True, 0.824)
    j.massif(27.875, -3.46, 3.34, 1.012, -0.24, "nacre", True, 0.813)
    j.finir(mat)
    # Pignons de pierre de la lisière des champs. La circulation nord-sud reste ouverte.
    for s in (-1, 1):
        j = Jardin("Prairie" + str(s), sol, depot)
        j.muret([(s * 12.438, 54.181), (s * 3.48, 53.42), (s * 3.453, 60.679)], 2, True)
        j.muret([(s * 3.711, 74.18), (s * 3.644, 81.97)], 3, s < 0)
        j.massif(
            s * 7.61, 52.517, 6.233, 1.126, 0.04 * s, "ambre" if s < 0 else "groseille", True, 0.874, 0.531
        )
        j.massif(s * 2.85, 78.160, 5.426, 0.88, 1.543, "pervenche", False, 0.84, 0.761)
        j.finir(mat)


def pas_du_jardin(jardin, allees, centre):
    rng = jardin.r
    vus = []
    # Une dalle se pose sur le même triangle que le pied. Garder les joints de terre apparents.
    for ligne in allees:
        reste = 0.15
        for a, b in zip(ligne, ligne[1:]):
            p = jardin.lieu(*a)
            q = jardin.lieu(*b)
            d = q - p
            longueur = d.length
            dir = d.normalized()
            angle = atan2(dir.z, dir.x)
            while reste < longueur:
                pas = rng.uniform(0.431, 0.593)
                a, y, c = rotation(angle + rng.uniform(-0.213, 0.217))
                o = p + dir * reste + c * rng.uniform(-0.139, 0.139)
                o = jardin.lieu(o.x, o.z)
                reste += pas
                if (
                    any((o - lieu).length < 0.43 for lieu in vus)
                    or (o - jardin.lieu(*centre)).length < 1.53
                ):
                    continue
                vus.append(o)
                t = rng.choice(["e3cab0", "cebdaf", "e1c4a0", "bda08a"])
                jardin.placer(rng.choice(["Gres", "GresBrise"]), "pierres").poser(
                    o + 0.007 * Y,
                    a * (pas - 0.041),
                    y * 0.967,
                    c * rng.uniform(0.611, 0.934),
                    t,
                    (rng.random(), rng.random(), 0.0, 0.0),
                )


def sphere(jardin, x, z):
    """Ornement de parterre, sans relation avec l'horloge du jeu."""
    p = jardin.lieu(x, z)
    m = jardin.m
    cuivre = "a56633"
    email = "268e94"
    bronze = "618375"
    calcaire = "e8d2a6"
    fonce = "91755c"
    # Pavement radial avec filet extérieur et quatre pointes cardinales.
    for j in range(32):
        a, b = tau * j / 32 + 0.007, tau * (j + 1) / 32 - 0.007
        u, w = X * cos(a) + Z * sin(a), X * cos(b) + Z * sin(b)
        teinte = jardin.r.choice(["dfc198", "cda687", "e4cbb4", "efcea2"])
        for r0, r1, h, c, t in [
            (0.5, 1.256, 0.019, teinte, GRÈS),
            (1.262, 1.323, 0.023, bronze, CUIVRE),
            (1.33, 1.53, 0.022, fonce, GRÈS),
        ]:
            grille = [p + Y * h + v * r for v, r in [(u, r0), (w, r0), (w, r1), (u, r1)]]
            m.face(grille, c, t)
            m.face([grille[-1], grille[-2], grille[-2] - Y * 0.041, grille[-1] - Y * 0.041], c, t)
        if j % 4 == 0:
            b = Y.cross(u)
            m.face(
                [
                    p + 0.027 * Y + v
                    for v in (
                        u * 0.571 + b * 0.127,
                        u * (1.498 if j % 8 == 0 else 1.184),
                        u * 0.571 - b * 0.127,
                    )
                ],
                OR,
                LAITON,
            )
    # Piédestal mouluré avec fût nervuré et médaillons en émail.
    m.obstacle(p + 0.769 * Y, (0.51, 1.611), etiquette="Sphère")
    m.obstacle(p + 1.866 * Y, (0.678, 1.374), etiquette="Couronne")
    profil = [
        (-0.03, 0.572, fonce, GRÈS),
        (0.104, 0.572, calcaire, GRÈS),
        (0.143, 0.51, fonce, GRÈS),
        (0.208, 0.469, calcaire, GRÈS),
        (0.239, 0.433, bronze, CUIVRE),
        (0.296, 0.423, calcaire, GRÈS),
        (0.372, 0.344, calcaire, GRÈS),
        (0.437, 0.323, bronze, CUIVRE),
        (0.478, 0.264, calcaire, GRÈS),
        (0.809, 0.231, calcaire, GRÈS),
        (0.912, 0.255, bronze, CUIVRE),
        (0.989, 0.381, fonce, GRÈS),
        (1.066, 0.411, calcaire, GRÈS),
        (1.097, 0.41, bronze, CUIVRE),
        (1.128, 0.382, calcaire, GRÈS),
        (1.16, 0.299, bronze, CUIVRE),
        (1.273, 0.24, cuivre, CUIVRE),
        (1.321, 0.14, bronze, CUIVRE),
    ]
    for (h, r, _, _), (h1, r1, c, t) in zip(profil, profil[1:]):
        m.fut(p + Y * h, p + Y * h1, r, r1, c, t, 24)
    for h, r, e in [
        (0.144, 0.496, 0.012),
        (0.404, 0.347, 0.019),
        (0.869, 0.254, 0.013),
        (1.094, 0.413, 0.023),
        (1.187, 0.296, 0.009),
    ]:
        anneau(m, p + h * Y, X, Z, r, e, OR, n=44)
    for j in range(16):
        t = tau * j / 16
        u = X * cos(t) + Z * sin(t)
        m.fut(p + u * 0.247 + Y * 0.453, p + u * 0.223 + Y * 0.852, 0.037, 0.026, calcaire, GRÈS, 7)
        if j % 2 == 0:
            o = p + Y * 0.672 + u * 0.295
            anneau(m, o, Y, u.cross(Y), 0.066, 0.011, OR, n=14)
            m.fut(o - u * 0.031, o + u * 0.012, 0.065, 0.059, email, ÉMAIL, 16)
    o = p + Y * 1.973
    polaire = (0.684 * Y - 0.729 * Z).normalized()
    eq = polaire.cross(X)

    def ruban(u, v, r, larg, ep, c, mat):
        n = u.cross(v)

        def coin(i):
            t = tau * i / 64
            a = u * cos(t) + v * sin(t)
            return [o + (r + x * ep) * a + y * n * larg for x, y in [(1, -1), (1, 1), (-1, 1), (-1, -1)]]

        for j in range(64):
            p1, p2 = coin(j), coin(j + 1)
            for i in range(4):
                k = (i + 1) % 4
                m.face([p1[i], p2[i], p2[k], p1[k]], c if i % 2 == 0 else OR, mat if i % 2 == 0 else LAITON)
        for t in (-1, 1):
            anneau(m, o + n * t * larg, u, v, r + ep, 0.006, OR, n=64)

    ruban(Y, Z, 0.695, 0.036, 0.014, cuivre, CUIVRE)
    ruban(X, Z, 0.682, 0.034, 0.011, bronze, CUIVRE)
    ruban(X, eq, 0.588, 0.063, 0.017, bronze, CUIVRE)
    ruban(X, polaire, 0.554, 0.018, 0.011, OR, LAITON)
    ruban((X + eq).normalized(), polaire, 0.547, 0.012, 0.008, OR, LAITON)
    # Repères gravés, cabochons sur les douzièmes. Aucune prétention horaire.
    for j in range(96):
        t = tau * j / 96
        a = X * cos(t) + eq * sin(t)
        b = polaire.cross(a)
        q = o + a * 0.607
        if j % 8 == 0:
            m.fut(q - a * 0.013, q + a * 0.02, 0.042, 0.034, OR, LAITON, 14)
            m.fut(q + a * 0.016, q + a * 0.031, 0.029, 0.019, email if j % 24 else "d9552e", ÉMAIL, 12)
        else:
            long = 0.061 if j % 4 == 0 else (0.043 if j % 2 == 0 else 0.024)
            m.taille_douce(
                q + polaire * (0.054 - long * 0.5),
                (0.011, long, 0.008),
                OR,
                LAITON,
                (b, polaire, a),
                1,
                0.002,
            )
    m.fut(o - 0.891 * polaire, o + 0.919 * polaire, 0.023, 0.021, OR, LAITON, 12)
    m.fut(o + 0.824 * polaire, o + 1.046 * polaire, 0.069, 0.0031, OR, LAITON, 9)
    for i in (-1, 1):
        m.boule(o + polaire * 0.718 * i, (0.047, 0.047, 0.047), email, ÉMAIL, 12, 8)
    m.boule(o, (0.105, 0.105, 0.105), "faaf32", LAITON, 20, 12)
    for j in range(14):
        t = tau * (j + 0.319) / 14
        a = X * cos(t) + eq * sin(t)
        m.fut(o + a * 0.092, o + a * (0.206 if j % 2 else 0.162), 0.024, 0.003, OR, LAITON, 8)
