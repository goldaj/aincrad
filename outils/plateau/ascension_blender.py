"""Blender 4.5 · volumes éditables des paliers 02 à 20, une banque par niveau."""

from math import atan2, tau, pi
from pathlib import Path
from random import Random
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ensembles_blender import preparer, livrer, ROOT, anneau, radial
from maillage import Lot, V, X, Y, Z, rotation, melange, BOIS, CHAUX, BLOC, LAMPE, GRÈS, LAITON, FER, ÉMAIL
from ascension_plan import niveaux
from passages_plan import coord
from ouvrages_tour import famille, seuil, rampe, verriere


def v(x, y, z):
    return V((x, y, z))


def point(q, h=0.0):
    return v(q[0], h, q[1])


def cap(u):
    return atan2(-u.x, u.z)


def numero_romain(num):
    romain = ""
    for valeur, lettre in ((10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while num >= valeur:
            romain += lettre
            num -= valeur
    return romain


def chiffre(o, p, u, num, teinte):
    """Cartouches en chiffres romains coulés dans la gorge du linteau."""
    romain = numero_romain(num)
    for j, c in enumerate(romain):
        a = p + u * 0.44 * (j - (len(romain) - 1) * 0.5)
        for s in (0,) if c == "I" else (-1, 1):
            t = a + u * (s * 0.154) + Y * 0.269
            b = a - (u * (s * 0.154) if c == "X" else u * 0) - Y * 0.269
            o.poutre(t, b, 0.067, teinte, LAMPE)
            # Les deux branches du V ont le même pied. Les extrémités du X sont distinctes.
            bouts = (t,) if c == "V" and s == 1 else (t, b)
            for x in bouts:
                o.poutre(x - u * 0.061, x + u * 0.061, 0.04, teinte, LAITON)


class Niveau:
    def __init__(self, p):
        self.p = p
        self.d = p.plan()
        self.r = Random(170314 + p.n * 139)
        self.objets = []
        self.contact = self.lot("Appuis", "Contacts")
        self.base = self.lot("Relief")
        self.decor = self.lot("Sculptures")
        self.bas, self.haut = point(p.bas), point(p.haut)
        self.ton = p.pierre
        self.metal = p.metal
        self.col = p.lueur
        self.famille = str(famille(p.n))

    def lot(self, nom, groupe=None):
        o = Lot(nom + "_" + self.p.id, self.p.centre, groupe=groupe or self.p.id)
        self.objets.append(o)
        return o

    def poser(self, nom, q, angle=0.0, taille=1.0):
        if isinstance(taille, (float, int)):
            taille = (taille,) * 3
        self.d["motifs"][nom].append(coord([*q, angle, *taille]))

    def eclairer(self, q, couleur, portee, energie=2.0, frequence=0.0):
        self.d["lumieres"].append([*coord(q), couleur, *coord((portee, energie, frequence))])

    def panneau_du_repos(self, q, n, sens):
        self.poser("Panneau" + self.famille, q, cap(n))

    def coque(self):
        p, r = self.p, self.r
        sols, murs = p.decouper()
        o = self.base
        for x, z, u, t, h in sols:
            m = [v(x, 0, z), v(x, 0, t), v(u, 0, t), v(u, 0, z)]
            o.face(m, melange("a1b0c1", r.uniform(0.91, 1.083)), BLOC)
            o.face([a + Y * h for a in reversed(m)], melange(self.ton, 0.79), GRÈS)
        for i, (a, b, base, h) in enumerate(murs):
            debut, fin = point(a, base), point(b, base)
            u = (fin - debut).normalized()
            n = u.cross(Y)
            cote = (fin - debut).length
            f = Y * (h - base)
            o.face(
                [debut, fin, fin + f, debut + f],
                mat=CHAUX,
                tons=[melange(self.ton, k) for k in (0.67, 0.67, 1.08, 1.08)],
                vent=[base, base, h, h],
            )
            if base > 0.1:
                continue
            # Les corniches et les socles laissent intact le gabarit d'origine.
            for hauteur, ep, c in ((0.176, 0.352, "566579"), (h - 0.211, 0.21, "788ca7")):
                q = n * 0.072 + Y * hauteur
                self.decor.face(
                    [
                        debut + q - Y * ep * 0.5,
                        fin + q - Y * ep * 0.5,
                        fin + q + Y * ep * 0.5,
                        debut + q + Y * ep * 0.5,
                    ],
                    c,
                    GRÈS,
                )
                self.decor.face(
                    [
                        debut + q + Y * ep * 0.5,
                        fin + q + Y * ep * 0.5,
                        fin + q + Y * ep * 0.5 - n * 0.077,
                        debut + q + Y * ep * 0.5 - n * 0.077,
                    ],
                    self.metal,
                    LAITON,
                )
            if cote < 3.12 or h > 5.0:
                continue
            centre = point(p.stations[1][1:3])
            # Réserver une bande sur les murs avérés autour de la halte.
            # Ne jamais tendre un panneau devant une bifurcation.
            z = centre - debut
            d = abs(z.dot(n))
            panneau = False
            if 6.42 <= d <= 8.13:
                for s in (-1, 1):
                    f = z.dot(u) + s * (4.04 if d < 7 else 3.42)
                    if 1.53 < f < cote - 1.53:
                        self.panneau_du_repos(debut + u * f, n, s)
                        panneau = True
                        if self.famille == "2":
                            self.poser("Jardin" + str(p.n), debut + u * f + n * 0.451, cap(n))
                        self.eclairer(debut + u * f + n * 2.35 + Y * 2.921, self.col, 5.25, 1.682)
            if panneau and cote < 18:
                continue
            compte = max(1, int(cote / 8.1))
            # Les ressauts sont placés entre les appliques, uniquement le
            # long d'un segment de mur entier. Préserver les angles libres.
            for k in range(compte):
                t = debut.lerp(fin, k / compte) if k else debut + u * 0.833
                if cote > 7.4 and not panneau and not self.special(t):
                    self.poser("Contrefort" + self.famille, t, cap(n))
            if cote > 9.0 and not panneau and not self.special(fin - u * 0.833):
                self.poser("Contrefort" + self.famille, fin - u * 0.833, cap(n))
            for k in range(compte):
                q = debut.lerp(fin, (k + 0.5) / compte)
                if self.special(q):
                    continue
                choix = r.random()
                lum = choix < 0.47
                if lum:
                    chaud = (i + p.n) % 3 == 1
                    self.poser("Flamme" if chaud else "Lanterne", q + Y * 2.186, cap(n), 0.85)
                    self.eclairer(
                        q + Y * 2.412 + n * 1.12,
                        "ffb36b" if chaud else self.col,
                        7.56,
                        2.1,
                        1.09 if chaud else 0,
                    )
                elif cote > 4.0 and (choix < 0.666 or p.n == 11):
                    self.poser("Panneau" + self.famille, q, cap(n))
                    if self.famille == "2":
                        self.poser("Jardin" + str(p.n), q + n * 0.377, cap(n))
                elif choix < 0.732:
                    self.poser("Fanion" + str((p.n + i) % 3), q + Y * 3.776, cap(n), 1.054)
                elif choix < 0.85 and cote > 4:
                    self.poser("Lancette" + str((p.n + i) % 3), q, cap(n))
                    self.eclairer(q + Y * 2.38 + n * 1.24, self.col, 5.68, 0.78)
                elif choix < 0.946:
                    self.poser("Cadran" if (k + p.n) % 2 else "Niche1", q + Y * 0.099, cap(n))
        return murs

    def special(self, q):
        if self.p.n == 20:
            return -77.0 < q.z < 54.0 and abs(q.x) < 12.0
        return (q - point(self.p.axe[-1])).length < 10 or (q - point(self.p.axe[0])).length < 8.0

    def axes(self):
        p = self.p
        for i, (a, b, w) in enumerate(p.trajets):
            trajet = i < len(p.axe) - 1
            q, t = point(a), point(b)
            if p.n == 20 and trajet and i >= 5:
                continue
            u = (t - q).normalized()
            milieu = (q + t) * 0.5
            l = (t - q).length
            lateral = Y.cross(u)
            # Une travée sur trois varie de section selon la famille de galerie.
            if l >= 13:
                baies = max(1, round(l / 10.7))
                precedente = None
                for j in range(baies):
                    b = q.lerp(t, (j + 0.5) / baies)
                    if self.special(b) or any(
                        abs(b.x - x) < dx * 0.5 + 0.8 and abs(b.z - z) < dz * 0.5 + 0.8
                        for x, z, dx, dz, _ in p.pieces
                    ):
                        continue
                    forme = "Travee" + self.famille if (j + p.n) % 3 != 0 else ("Arc1" if i % 2 else "Liernes")
                    self.poser(forme, b, cap(u), (w / 2.63, 1.0, 1.0))
                    if precedente is not None and (b - precedente).length < 1.05 * l / baies:
                        centre = b.lerp(precedente, 0.5)
                        if (trajet or i % 3 == 0) and not self.special(centre):
                            self.poser(
                                "Plafond" + self.famille, centre, cap(u), (w / 2.63, 1.0, (l / baies) / 9.0)
                            )
                            if trajet and (j + p.n) % 2 == 0:
                                self.eclairer(centre + Y * 3.55, self.col, 6.943, 1.493)
                    precedente = b
                if (trajet or i % 4 == 0) and not self.special(milieu):
                    self.eclairer(milieu + Y * 3.21, self.col, 8.85, 1.079)
            if trajet:
                # Deux filets de cuivre accompagnent la voie principale.
                if p.n != 20 and i == len(p.axe) - 2:
                    t -= u * 5.2
                for s in (-1, 1):
                    a = q + lateral * 1.134 * s
                    b = t + lateral * 1.134 * s
                    self.decor.face(
                        [
                            a - lateral * 0.024 + Y * 0.018,
                            b - lateral * 0.024 + Y * 0.018,
                            b + lateral * 0.024 + Y * 0.018,
                            a + lateral * 0.024 + Y * 0.018,
                        ],
                        self.metal,
                        LAITON,
                    )
                if l > 9.0:
                    for m in [3.54, l - 3.54] if l > 16 else [l * 0.5]:
                        self.chevron(q + u * m, u)
                    self.eclairer(q + Y * 2.97, self.col, 8.35, 1.55)

        for j, (x, z, w, d, typ) in enumerate(p.pieces):
            m = v(x, 0, z)
            if typ in ("up", "down", "trone", "spirale", "repos") or (typ == "vest" and p.n == 1):
                continue
            self.poser("Caissons" if (j + p.n) % 3 else "Coupole", m, 0, (w / 11.73, 1.0, d / 11.7))
            if typ == "rot" or j % 5 == 1:
                self.poser("Medaillon", m, 0, self.r.uniform(0.78, 1.18))
            for sx in (-1, 1):
                for sz in (-1, 1):
                    t = m + v(sx * (w / 2 - 0.985), 0, sz * (d / 2 - 0.985))
                    # Toujours à plus de 1,4 m de l'axe des bifurcations.
                    if min(abs(t.x - x), abs(t.z - z)) < 2.66:
                        continue
                    self.poser("Colonne1", t, 0, (0.74, 0.852, 0.74))
                    self.contact.fut(t - Y * 0.161, t + Y * 4.25, 0.515, 0.413, "ffffff", n=6)
                    if (j + sx * 2 + sz + p.n) % 4:
                        continue
                    self.poser(
                        ["Reliquaire1", "Fronde0", "Druse1", "Eclats0", "Borne"][(j + p.n) % 5],
                        m.lerp(t, 0.774),
                        j * 0.614,
                        0.8,
                    )
            self.eclairer(m + Y * 3.2, "ffc187" if j % 3 == 0 else self.col, 9.0, 1.88)
            if j % 3 == 0:
                self.poser("Suspendu" + str(p.n % 4), m + Y * 4.18, j * 0.48, 0.744)

    def chevron(self, q, u):
        lateral = Y.cross(u)
        for k in range(2):
            f = q - u * k * 0.39 + Y * 0.047
            for signe in (-1, 1):
                a = f - u * 0.371 + lateral * 0.53 * signe
                self.decor.face(
                    [f, a, a - u * 0.127, f - u * 0.127],
                    self.col if k == 0 else self.metal,
                    LAMPE if k == 0 else LAITON,
                )

    def inscription(self, origine, u, n, numero, teinte):
        chiffre(self.decor, origine, u, numero, teinte)

    def montants(self, f, g, montee):
        o = self.decor
        pas = 8 if montee else 2
        for i in range(1 + pas):
            x = f.lerp(g, i / pas)
            o.fut(x - Y * 0.122, x + Y * 0.976, 0.084, 0.061, "465472", FER, 8)
            o.fut(x + Y * 0.676, x + Y * 0.744, 0.112, 0.12, self.metal, LAITON, 8)

    def porte(self, q, n, numero, haut):
        # Le cartouche est lisible depuis la salle, pendant la montée et au retour.
        o = self.decor
        u = Y.cross(n)
        t = q - n * 1.27
        axes = u, Y, n
        for s in (-1, 1):
            b = t + u * 1.79 * s
            o.fut(b, b + Y * 3.35, 0.227, 0.153, "8692a9", GRÈS, 12)
            for y in (0.16, 0.62, 2.74, 3.151):
                o.bloc(b + Y * y, (0.593, 0.174, 0.555), self.metal, LAITON, axes)
            self.poser("Lanterne", b + Y * 1.854 + n * 0.201, cap(n), 0.72)
        o.bloc(t + Y * 3.566, (4.44, 1.04, 0.74), "34495b", GRÈS, axes)
        for h in (3.136, 3.947):
            o.bloc(t + Y * h + n * 0.376, (4.62, 0.132, 0.194), self.metal, LAITON, axes)
        self.inscription(t + Y * 3.513 + n * 0.41, u, n, numero, self.col if haut else "ffcb87")
        seuil(self, t, u, n, haut)
        self.eclairer(q + Y * 2.74, self.col if haut else "ffbf6c", 7.58, 2.22)
        anneau(o, q + Y * 0.047, X, Z, 0.973, 0.036, self.col if haut else "efab59", LAMPE, 30)
        for k in range(12):
            b = radial(k * pi / 6)
            a = q + Y * 0.022 + b * 0.68
            o.poutre(a, a + 0.19 * b, 0.054, self.metal, LAITON)

    def pilier_montee(self, axe, cote):
        return point(self.p.axe[-1]) + axe * 4.56 * cote

    def escalier(self):
        p = self.p
        o = self.decor
        self.porte(self.bas, -point(p.entree), p.n - 1, False)
        if p.n == 20:
            return
        self.porte(self.haut + Y * 4.6, -point(p.sortie), p.n + 1, True)
        u = point(p.sortie)
        axe = Y.cross(u)
        a = point(p.axe[-1]) - u * 4.81
        b = a + Y * 4.6 + u * 9.62
        arriere = b + u * 2.61
        aile = axe * 1.99
        for k in range(26):
            t = a.lerp(b, (k + 0.5) / 26)
            o.bloc(
                t - Y * 0.167,
                (3.99, 0.486, 0.371),
                melange("aab7ca", self.r.uniform(0.843, 1.044)),
                GRÈS,
                (axe, Y, u),
            )
            o.bloc(
                t + Y * 0.052 - u * 0.181,
                (4.02, 0.068, 0.074),
                self.metal if k % 4 == 0 else "c2cde1",
                LAITON if k % 4 == 0 else GRÈS,
                (axe, Y, u),
            )
        o.poutre(a - Y * 0.374, b - Y * 0.374, 0.486, "4d5569", BLOC, 3.92)
        o.bloc(b + u * 1.308 - Y * 0.28, (3.98, 0.56, 2.62), "929db3", BLOC, (axe, Y, u))
        for q, t in ((a, b), (b, arriere)):
            self.contact.face([q - aile, q + aile, t + aile, t - aile])
            for s in (-1, 1):
                f = q + aile * s
                g = t + aile * s
                o.poutre(f + Y * 0.133, g + Y * 0.133, 0.386, "747a98", GRÈS, 0.216)
                o.poutre(f + Y * 0.963, g + Y * 0.963, 0.118, self.metal, LAITON)
                self.contact.face([f - Y * 0.416, f + Y * 1.07, g + Y * 1.07, g - Y * 0.416])
                self.montants(f, g, q == a)
        self.contact.face(
            [
                arriere - aile - Y * 0.41,
                arriere + aile - Y * 0.41,
                arriere + aile + Y * 2.7,
                arriere - aile + Y * 2.7,
            ]
        )
        # En dessous de la volée, préserver les branches qui traversent la rotonde.
        for s in (-1, 1):
            t = a + s * aile
            self.contact.face([t - Y * 0.12, t, t + u * 6.0 + Y * 2.866, t + u * 6.0 - Y * 0.12])
        self.contact.face(
            [
                a - aile + u * 6.0,
                a + aile + u * 6.0,
                a + aile + u * 6.0 + Y * 2.861,
                a - aile + u * 6.0 + Y * 2.861,
            ]
        )
        o.bloc(a + u * 5.641 + Y * 1.21, (3.884, 2.44, 0.718), "525674", BLOC, (axe, Y, u))
        for s in (-1, 1):
            t = self.pilier_montee(axe, s)
            self.poser("Colonne1", t, 0, (1.13, 1.777, 1.13))
            self.contact.fut(t - Y * 0.161, t + Y * 8.81, 0.81, 0.71, "ffffff", n=9)
            self.poser("Fanion" + str((p.n + (s + 1) // 2) % 3), t + Y * 6.034 - u * 0.655, cap(-u), 1.21)
            self.eclairer(t + Y * 4.18 - u * 2.1, self.col, 9.37, 3.32)
        rampe(self, a, b, u, axe)
        verriere(self, point(p.axe[-1]))
        self.eclairer(a + Y * 2.57, "ffbc83", 8.6, 2.71)

    def second_ouvrage(self, t, q):
        self.poser("Signature" + str(self.p.n), q, cap((t - q).normalized()), 0.97)

    def assise(self, t, q, i, forme):
        self.poser(forme, q, cap((t - q).normalized()))

    def repos(self):
        p = self.p
        o = self.decor
        t = point(p.stations[1][1:3])
        self.pavage(t)
        self.poser("Mosaique" + self.famille, point(p.axe[0]), p.n * 0.214, 0.734)
        depart = point(p.axe[0])
        u = (point(p.axe[1]) - depart).normalized()
        self.chevron(depart + u * 1.6, u)
        self.eclairer(depart + Y * 3.09, self.col, 9.0, 2.05)
        # Lignes de charpente propres à chaque salle.
        for s in (-1, 1):
            a = t + Z * s * 4.348
            b = t + X * s * 5.438
            mat, ton = (BOIS, "725142") if p.n in (4, 11, 12) else (GRÈS, p.pierre)
            for x, vect, long in [(a, X, 5.52), (b, Z, 4.412)]:
                m = x + Y * 3.968
                o.poutre(m + vect * long, m - vect * long, 0.354, ton, mat, 0.489)
                o.poutre(m + vect * long - Y * 0.18, m - vect * long - Y * 0.18, 0.092, self.metal, LAITON)
                for k in (-1, 1):
                    q = m + vect * k * (long - 0.012)
                    o.poutre(q - Y * 1.36, q - vect * k * 1.57, 0.246, ton, mat)
                    if self.famille == "2":
                        self.poser("Jardin" + str(p.n), x + vect * k * 2.643, cap((t - x).normalized()), 0.978)
                    elif self.famille in ("1", "5"):
                        self.poser(
                            "Fanion" + str((p.n + k) % 3),
                            x + vect * k * 3.714 + Y * 3.835,
                            cap((t - x).normalized()),
                            0.738,
                        )
                    elif self.famille in ("0", "3", "4"):
                        h = 0.412 + 0.177 * (p.n % 3)
                        for j in range(3):
                            b = m + vect * k * (2.584 + j * 0.32) - Y * 0.166
                            o.fut(b, b - Y * (h + 0.139 * j), 0.112, 0.014, self.col, LAMPE, 6)
                            o.fut(b, b - Y * 0.141, 0.166, 0.132, self.metal, LAITON, 8)
        self.poser("Caissons" if p.n % 2 else "Coupole", t, 0, (1.31, 1.0, 1.078))
        for i in range(4):
            a = pi * 0.5 * i
            u, _, n = rotation(a)
            sx = 1 if i in (0, 1) else -1
            sz = 1 if i in (0, 3) else -1
            b = t + v(5.43 * sx, 0, 4.34 * sz)
            self.poser("Colonne1", b, 0, (0.886, 0.851, 0.886))
            self.contact.fut(b - Y * 0.18, b + Y * 4.29, 0.696, 0.593, "ffffff", n=8)
            q = t + v(3.92 * sx, 0, 3.54 * sz)
            if i == (p.n % 4) or i == (p.n + 2) % 4:
                if i == (p.n + 2) % 4:
                    self.second_ouvrage(t, q)
                else:
                    self.poser("Signature" + str(p.n), q, cap((t - q).normalized()), 0.97)
                self.eclairer(q + Y * 2.311 + (t - q).normalized() * 1.04, self.col, 6.34, 2.4)
                self.contact.fut(q - Y * 0.13, q + Y * 2.34, 1.09, 0.881, "ffffff", n=8)
            else:
                forme = "Pupitre" if p.n == 11 or (p.n in (6, 13) and i < 2) else "Banc" + str(p.n % 3)
                self.assise(t, q, i, forme)
                self.contact.fut(q - Y * 0.15, q + Y * 0.96, 1.22, 0.91, "ffffff", n=7)
                self.eclairer(q + Y * 1.72, "ffb774", 5.91, 1.812, 0.91)
        self.eclairer(t + Y * 3.18, self.col, 8.68, 1.94)
        self.suspension(t)

    def pavage(self, t):
        self.poser("Mosaique" + self.famille, t, self.p.n * 0.317)

    def suspension(self, t):
        p, o = self.p, self.decor
        if self.famille in ("0", "5"):
            for s in (-1, 1):
                self.poser("Suspendu" + str((p.n + 1) % 4), t + Y * 4.216 + X * 2.679 * s, 0.671 * s, 0.718)
        elif self.famille == "4":
            for j in range(3):
                a = t + Y * (3.92 - 0.34 * j)
                anneau(o, a, X, Z, 1.561 - 0.119 * j, 0.054, self.metal, LAITON, 32)
                for k in range(5 + j * 3):
                    b = a + radial(k * tau / (5 + j * 3) + j * 0.34) * (1.56 - 0.119 * j)
                    o.boule(b, (0.11, 0.12, 0.11), self.col, LAMPE, 8, 4)
                    o.fut(b, b + Y * (0.3 + 0.34 * j), 0.019, 0.016, self.metal, FER, 6)
        else:
            self.poser("Suspendu" + str((p.n + 1) % 4), t + Y * 4.216, 0, 1.03)

    def fabriquer(self):
        self.coque()
        self.axes()
        self.repos()
        self.escalier()
        if self.p.n == 20:
            from couronnement import grande_salle

            grande_salle(self)
        return self


class TourDuPremier(Niveau):
    """Le dernier vestibule et les générateurs des autres tours gardent leur équipement."""

    def panneau_du_repos(self, q, n, sens):
        from emaux_repos import EMAUX, baie

        if self.p.n not in EMAUX:
            return super().panneau_du_repos(q, n, sens)
        baie(self, q, n, sens)

    def pavage(self, t):
        if self.p.n == 20:
            return super().pavage(t)
        from paves_001 import pierre_du_repos

        pierre_du_repos(self, t)

    def suspension(self, t):
        if self.p.n == 20:
            return super().suspension(t)
        from lumiere_haltes import suspendre

        suspendre(self, t)

    def second_ouvrage(self, t, q):
        if self.p.n == 20:
            return super().second_ouvrage(t, q)
        from revers_haltes import console_du_repos

        console_du_repos(self, t, q)

    def assise(self, t, q, i, forme):
        if self.p.n == 20 or (forme == "Pupitre" and i < 2):
            return super().assise(t, q, i, forme)
        from revers_haltes import siege_du_repos

        siege_du_repos(self, t, q, i)

    def inscription(self, origine, u, n, numero, teinte):
        # Un fond en émail et deux rangs de pointes convergent vers le cartouche.
        o = self.decor
        texte = numero_romain(numero)
        rayon = 0.22 * len(texte) + 0.067
        p = origine + n * 0.024
        o.taille_douce(
            p - n * 0.038, (2 * rayon + 0.083, 0.653, 0.074), "21364a", ÉMAIL, (u, Y, n), k=2, coupe=0.058
        )
        for s in (-1, 1):
            t = p + u * s * (rayon + 0.041)
            v = u * s
            o.poutre(p + v * rayon - Y * 0.321, p + v * rayon + Y * 0.321, 0.018, self.metal, LAITON)
            for k in (-1, 1):
                o.poutre(t + Y * 0.217 * k, t + v * 0.269, 0.036, self.metal, LAITON)
            o.boule(t + v * 0.088, (0.046, 0.064, 0.046), self.col, LAMPE, n=8)
            o.poutre(t + v * 0.217, p + v * 1.779, 0.023, self.metal, LAITON)
        for j, c in enumerate(texte):
            a = p + u * 0.44 * (j - (len(texte) - 1) * 0.5)
            for s in (0,) if c == "I" else (-1, 1):
                t = a + u * (s * 0.154) + Y * 0.269
                b = a - (u * (s * 0.154) if c == "X" else u * 0) - Y * 0.269
                o.poutre(t, b, 0.078, self.metal, LAITON)
                o.poutre(t + n * 0.038, b + n * 0.038, 0.043, teinte, LAMPE)
                # Les deux branches d'un V se partagent le même empattement.
                for pied in (t,) if c == "V" and s > 0 else (t, b):
                    o.poutre(pied - u * 0.061, pied + u * 0.061, 0.05, self.metal, LAITON)

    def montants(self, f, g, montee):
        # Les trois piliers de la rampe ajourée tiennent les deux extrémités
        # et le centre. La main courante du palier se reprend sur le dernier.
        o = self.decor
        for i in (1, 2, 3, 5, 6, 7) if montee else (1, 2):
            x = f.lerp(g, i / (8 if montee else 2))
            o.fut(x - Y * 0.122, x + Y * 0.976, 0.081, 0.057, "465472", FER, 8)
            for y, r, t in ((0.253, 0.119, 0.081), (0.678, 0.083, 0.109), (0.801, 0.109, 0.071)):
                o.fut(x + Y * y, x + Y * (y + 0.071), r, t, self.metal, LAITON, 8)
            o.fut(x + Y * 0.741, x + Y * 0.809, 0.085, 0.085, self.col if i % 2 else self.ton, ÉMAIL, 8)


def main():
    from haltes import modeles

    mat = preparer()
    pieces = modeles()
    lots = {"parures": [o.finir(mat) for o in pieces]}
    d = {"format": "aincrad.ascension/1", "niveaux": {}}
    for p in niveaux():
        g = TourDuPremier(p).fabriquer()
        d["niveaux"][str(p.n)] = g.d
        lots[p.id] = [o.finir(mat) for o in g.objets if o.faces]
        print(p.id, p.titre, sum(map(len, g.d["motifs"].values())), "poses", flush=True)
        del g
    livrer("Ascension", "ascension", lots, (2751, 4501, 91.0), 148.0, ("Contacts", "Formes"))
    sortie = Path(sys.argv[sys.argv.index("--") + 1]) if "--" in sys.argv else ROOT
    monde = sortie / "jeu/monde"
    monde.mkdir(parents=True, exist_ok=True)
    (monde / "ascension.json").write_text(
        json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
