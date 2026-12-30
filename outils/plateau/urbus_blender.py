"""Blender 4.5 · vallée, escaliers et quartiers extérieurs d'Urbus."""

from collections import defaultdict
from math import atan2, cos, sin, hypot, pi, tau
from pathlib import Path
from random import Random
import json
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from contacts_002 import produire as produire_contacts
from ensembles_blender import preparer, livrer, ROOT, anneau, radial
from maillage import (
    Lot,
    V,
    X,
    Y,
    Z,
    rotation,
    melange,
    BOIS,
    TUILE,
    ARDOISE,
    CHAUX,
    BLOC,
    PLEIN,
    LAMPE,
    GRÈS,
    VITRE,
    LAITON,
    ROC,
    ÉMAIL,
    TERRE,
    ÉTOFFE,
    CUIVRE,
    FER,
    LIMBE,
    PETALE,
    MOUSSE,
    TRONC,
)
from urbus_plan import Quartier, CENTRE, COUTURE, LISIERE, LEVANT, PIED, GORGE, LIMITE_BOIS, EST, SUD, DOSSIER, local, contient
import urbus_artisans as artisans
import urbus_flore as flore
import urbus_parvis as parvis
import urbus_rues as rues
import urbus_falaise as falaise
import urbus_abords as abords
import urbus_savane as savane
import urbus_pont as pont
import urbus_galerie as galerie
import urbus_nef as nef
import urbus_patine as patine
import urbus_levant as levant
import urbus_boucles as boucles
import marome_blender as marome
import urbus_relief as relief
import urbus_paroi as paroi
import urbus_prairie as herbage
import urbus_couronne as ville
import urbus_metiers as metiers
import urbus_taureau as taureau
import urbus_lacets as lacets


def v(x, y, z):
    return V((x, y, z))


def arc(o, p, a, ray, mur, profondeur, ton, n=17, mat=BLOC, depart=0.0, fin=pi):
    """Claveaux distincts dans le plan (a, Y)."""
    t = a.cross(Y)
    for i in range(n):
        angle = depart + (i + 0.5) * (fin - depart) / n
        b = a * cos(angle) + Y * sin(angle)
        d = Y * cos(angle) - a * sin(angle)
        grand = int(i == n // 2)
        ep = mur * (1 + 0.27 * grand)
        o.bloc(
            p + b * (ray + ep * 0.5),
            (
                ep,
                (ray + mur * 0.38) * (fin - depart) / n * 0.995,
                profondeur + 0.14 * grand,
            ),
            melange(ton, 0.92 + 0.16 * sin(71.3 * i)),
            mat,
            (b, d, t),
        )


def chanfrein(o, p, taille, ton, mat=GRÈS, axes=(X, Y, Z), coupe=0.037):
    o.taille_douce(p, taille, ton, mat, axes, 1, coupe)


class Urbus:
    def __init__(self):
        self.carte = Quartier()
        self.plan = self.carte.plan()
        self.plan["motifs"] = defaultdict(list)
        self.plan["masques"] = []
        self.r = Random(45803)
        self.lots = {}
        self.modeles = {}
        self.appuis = self.lot("Appuis", "Contacts")

    def lot(self, nom, groupe="Urbus"):
        if nom not in self.lots:
            self.lots[nom] = Lot(nom, CENTRE, groupe=groupe)
        return self.lots[nom]

    def modele(self, nom):
        self.modeles[nom] = Lot(nom, groupe="Formes")
        return self.modeles[nom]

    def poser(self, nom, p, a=0, e=1.0):
        if isinstance(e, (int, float)):
            e = [e] * 3
        self.plan["motifs"][nom].append([round(float(t), 4) for t in (*p, a, *e)])

    def corps(self, p, taille, angle=0):
        self.appuis.bloc(p, taille, "cccccc", PLEIN, rotation(angle))

    def masque(self, p, taille, a=0.0):
        """Un volume conservateur, rentré dans les murs pleins uniquement."""
        self.plan["masques"].append([round(float(t), 5) for t in (*p, a, *taille)])

    def sol(self, x, z, h=0.0):
        return v(x, self.carte.mesure(x, z) + h, z)

    def terrain(self):
        # Les trois banques se partagent les mêmes lignes à leur jonction.
        # Chaque cellule appartient à une seule pièce, sans bande superposée.
        for nom, colonnes in (
            ("Prairie", EST[(EST >= COUTURE) & (EST <= LEVANT)]),
            ("Ouest", EST[(EST>=-1800) & (EST <= COUTURE)]),
        ):
            self._nappe(nom, colonnes, 0, int(SUD.searchsorted(LISIERE)))
        self._nappe("Sud", EST[(EST>=-1800) & (EST <= LEVANT)], int(SUD.searchsorted(LISIERE)), int(SUD.searchsorted(PIED)))
        self._limites()

    def _nappe(self, nom, colonnes, nord, sud):
        from disque_002 import cellules, decouper

        q = self.carte
        debut = int(EST.searchsorted(colonnes[0]))
        visites = {}
        for j in range(nord, sud):
            z, fin = float(SUD[j]), float(SUD[j + 1])
            selection, bord = cellules(colonnes, z, fin)
            for i in selection.tolist():
                cle = f"{nom}_{i // 96}_{j // 88}"
                if cle not in visites:
                    visites[cle] = (self.lot("Relief_" + cle, "Prairie"), {}, [])
                o, indices, uv = visites[cle]
                coins = ((j, i), (j + 1, i), (j, i + 1), (j + 1, i + 1))
                if bord[i]:
                    # Le plan du triangle régulier détermine aussi le bord.
                    # Interpoler les UV avec les mêmes poids que le relief.
                    a, b, c, d = [
                        (float(colonnes[u]), float(SUD[v]), float(q.h[v, debut+u]),
                         float(q.u[v, debut+u]), 1.0-float(q.v[v, debut+u]))
                        for v, u in coins
                    ]
                    for tri in ((a,b,c),(d,c,b)):
                        for morceau in decouper(tri):
                            face=[]
                            for x, t, y, s, r in morceau:
                                if (x,t,y) not in indices:
                                    indices[x,t,y]=len(o.sommets)
                                    o.sommets.append((x,-t,y))
                                    uv.append((s,r))
                                face.append(indices[x,t,y])
                            o.faces.append(tuple(face))
                            o.uv.extend(uv[k] for k in face)
                    continue
                sommets = []
                for v, u in coins:
                    if (v, u) not in indices:
                        k = debut + u
                        indices[v, u] = len(o.sommets)
                        o.sommets.append((float(colonnes[u]), -float(SUD[v]), float(q.h[v, k])))
                        uv.append((float(q.u[v, k]), 1.0 - float(q.v[v, k])))
                    sommets.append(indices[v, u])
                a, b, c, d = sommets
                for face in [(a, b, c), (d, c, b)]:
                    o.faces.append(face)
                    o.uv.extend(uv[k] for k in face)
        for o, _, _ in visites.values():
            o.types = [PLEIN] * len(o.faces)
            o.col = [(1.0, 1.0, 1.0, 1.0)] * len(o.uv)
            o.uv2 = [(0.0, 1.0)] * len(o.uv)

    def _limites(self):
        # Une bande tangente par corde. Le léger recouvrement porte sur
        # la longueur seule. Les angles n'empiètent pas sur la promenade.
        from math import atan2
        contour = self.plan["contour"]
        for (x, z), (a, b) in zip(contour, contour[1:] + contour[:1]):
            u, w = a - x, b - z
            longueur = hypot(u, w)
            p = v((x + a) / 2 + w / longueur, 58., (z + b) / 2 - u / longueur)
            self.corps(p, (longueur+.24, 196., 2.), atan2(w,u))

    def paroi(self):
        paroi.sculpter(self, self.lot("Roches", "Falaise"))
        # Tablier de départ, porte au taureau et pilastres jumelés.
        p = v(917, 32, -403)
        taureau.installer(self, p)
        self.escalier(p)
        o = self.lot("Strates", "Couronne")
        for i in range(38):
            a = self.r.uniform(-1.15, 1.15)
            d = self.r.uniform(32, 94)
            u = 925 + sin(a) * d * 1.9
            z = -435 + cos(a) * d * 0.89
            if 903 < u < 948:
                continue
            p = self.sol(u, z, -0.11)
            s = self.r.uniform(0.44, 2.1)
            o.boule(p, (1.28 * s, s, 0.87 * s), "9f896e", ROC, 7, 4, 0.21)
            self.appuis.fut(p - Y, p + Y * s * 0.71, 0.81 * s, 0.51 * s, "ffffff", n=6)

    def escalier(self, p):
        o = self.lot("Lacets", "Falaise")
        # Le sol physique est une pente continue inscrite sous les marches.
        for j in range(4):
            s = 1 if j % 2 == 0 else -1
            u = X * s
            t = p + Z * j * 8 - Y * j * 8 + (X * 16 if s < 0 else X * 0)
            q = t - u * 2.18 - (Z * 4 if j else Z * 0.31)
            d = 12.52 if j else 5.16
            falaise.piles(self, o, t, q, j)
            o.bloc(q - Y * 0.41, (4.36, 0.82, d), "ae9580", BLOC)
            self.corps(q - Y * 0.44, (4.36, 0.88, d))
            retrait = d * 0.5 - 0.12 if j else 1.251
            self.garde(o, q - u * 2.08 - Z * retrait, q - u * 2.08 + Z * (d * 0.5 - 0.12))
            for k in range(48):
                a = t + u * ((k + 0.5) / 3) - Y * ((k + 0.5) / 6)
                o.bloc(a - Y * 0.244, (0.337, 0.611, 4.48), self.r.choice(["cfb894", "c1aa89", "b9a489"]), GRÈS)
                if k % 4 == 0:
                    o.bloc(a - Y * 0.086, (0.113, 0.285, 4.54), "98704a", CUIVRE)
            b = t + 16 * u - 8 * Y
            for signe in (-1, 1):
                a = t + Z * 2.127 * signe
                # L'axe du palier passe par le dernier nez. Laisser la largeur
                # d'un coude du côté où le visiteur quitte la volée.
                # Au premier palier le retour s'arrête sur le dé du pilastre.
                deb = a + (b - t) * ((0.084 if j else 0.128) if signe < 0 else 0.0)
                fin = a + (b - t) * (0.916 if signe > 0 else 1.0)
                self.garde(o, deb, fin)
                c = t - Y * 0.73 + Z * signe * 2.05
                o.poutre(c, c + b - t, 0.387, "9c7e5d", GRÈS)
                self.appuis.poutre(deb + Y * 0.49, fin + Y * 0.49, 1.09, "ffffff", PLEIN, 0.16)
            a = t - Z * 2.24
            # Un appui éditable par volée. Dans Godot sa face porte une
            # seule boîte inclinée, sans diagonale sous la capsule.
            rampe = self.lot(f"AppuisVolee{j + 1}", "Contacts")
            rampe.face([a, a + Z * 4.48, a + Z * 4.48 + b - t, a + b - t])
            if j:
                for k in (-1, 1):
                    a = t - Z * (4 + 6.148 * k)
                    self.garde(o, a, a - u * 4.22)
            else:
                self.garde(o, t + Z * 2.147, t + Z * 2.147 - u * 4.22)
            self.corps(q - u * 2.149 + Y * 0.47, (0.131, 1.07, d))
            # Massifs de soutien couronnés de tablettes.
            for k in (0, 1):
                a = q - u * 1.69 + Z * (1.67 if k else -1.67)
                o.fut(v(a.x, -2, a.z), a - Y * 0.55, 0.84, 0.59, "967657", BLOC, 10)
                o.bloc(a - Y * 0.96, (1.89, 0.52, 1.89), "c1a47d", GRÈS)
                self.corps(v(a.x, t.y * 0.5 - 1.0, a.z), (1.22, t.y + 1.6, 1.22))
        # Appui terminal au pied de la falaise.
        for j in (0, 1, 2):
            s = (1, -1, 1)[j]
            t = p + Z * j * 8 - Y * (j + 1) * 8 + X * (16 if s == 1 else 0)
            for k in (-1, 1):
                self.corps(t + X * s * 2.13 + Z * (4 + k * 6.148) + Y * 0.48, (4.24, 1.09, 0.11))
        lacets.orner(self, o, p)

    def garde(self, o, a, b):
        n = max(1, round((b - a).length / 2.2))
        for i in range(n + 1):
            p = a.lerp(b, i / n)
            o.fut(p - Y * 0.18, p + Y * 1.06, 0.104, 0.079, "5e4941", FER, 8)
            o.bloc(p + Y * 0.124, (0.271, 0.241, 0.271), "94816c", GRÈS)
            o.fut(p + Y * 0.879, p + Y * 0.968, 0.159, 0.128, "cb9145", LAITON, 8)
            if i in (0, n):
                o.boule(p + Y * 1.142, (0.14, 0.176, 0.14), "f4cb77", LAITON, 16, 8)
        for h in (0.57, 1.04):
            o.poutre(a + Y * h, b + Y * h, 0.094 if h < 0.6 else 0.14, "885233", BOIS)

    def couronne(self):
        o = self.lot("Mesa", "Couronne")
        r = self.r
        # Quatre brèches axiales, sommet praticable de quatre mètres.
        count = 124
        for i in range(count):
            if i % (count // 4) == 0:
                continue
            a = i * tau / count
            u, _, n = rotation(a)
            col = r.choice(["bd815d", "b97c57", "ca916b", "cc9e72", "c68768", "ac7760"])
            p = u * 148
            for k, (b, h) in enumerate(
                zip((-3, 5.4, 8.2, 15.2, 24, 32.2, 37.8), (5.4, 8.2, 15.2, 24, 32.2, 37.8, 40))
            ):
                off = r.uniform(-0.45, 0.42) if k != 6 else 0
                t = 4 if k == 6 else r.uniform(4.41, 6.11)
                q = p + Y * (b + h) * 0.5 + u * off
                ton = melange(col, [0.78, 1.14, 0.91, 0.96, 1.08, 0.94, 1.24][k])
                o.bloc(q, (t, h - b, 7.99), ton, ROC, (u, Y, n))
                if k in [1, 3, 5] and r.random() < 0.78:
                    o.fut(
                        q + u * (t * 0.45) - Y * (h - b) * 0.51,
                        q + u * (t * 0.45) + Y * (h - b) * 0.51,
                        3.8,
                        2.7,
                        melange(ton, 1.04),
                        ROC,
                        6,
                        nuance=0.155,
                        angle=a,
                    )
                if k == 6:
                    o.bloc(q + Y * 1.075, (4.11, 0.07, 7.77), "eac894", GRÈS, (u, Y, n))
            self.corps(p + Y * 18, (5.57, 44, 7.78), a)
            self.masque(p + Y * 18.933, (3.18, 41.08, 7.728), a)
        for i in range(4):
            a = i * pi / 2
            n = radial(a)
            u = radial(a - pi / 2)
            p = n * 148 + (Y * 0 if i == 1 else Y * 3)
            # Les portes sont des ouvertures dans la table, sans portail rapporté.
            o.bloc(p + Y * 23.37, (8.11, 27.05 - (0 if i == 1 else 3), 4.09), "bc805c", ROC, (u, Y, n))
            o.bloc(p + Y * (38.36 if i == 1 else 35.36), (8.0, 3.28, 4.0), "c79470", ROC, (u, Y, n))
            # Le cintre est libre jusqu'à 8,77 m. Aucune dalle horizontale
            # ne doit couper les claveaux vus depuis la rue.
            o.bloc(p + Y * 10.161, (9.1, 2.194, 5.19), "cb9367", ROC, (u, Y, n))
            # Du sommet du cintre à la crête, y compris au-dessus de la
            # porte sud, trois mètres plus basse que les autres ouvertures.
            h = 40 - p.y - 8.8
            self.corps(p + Y * (8.8 + h * 0.5), (8.07, h, 4.9), a - pi / 2)
            for s in (-1, 1):
                for k in range(5):
                    a0 = pi * (k + 0.5) / 12
                    x0 = 3.73 * cos(a0)
                    h = 5.45 + 3.68 * sin(a0)
                    o.bloc(
                        p + u * s * (x0 + 4.41) * 0.5 + Y * (h + 9.59) * 0.5,
                        (4.41 - x0, 9.59 - h, 5.08),
                        "bc805c",
                        ROC,
                        (u, Y, n),
                    )
            arc(o, p + Y * 5.45, u, 3.32, 0.93, 6.15, "e1bd88", n=23)
            for s in (-1, 1):
                q = p + s * u * 3.79
                o.bloc(q + Y * 2.235, (1.13, 6.49, 6.31), "c8aa82", BLOC, (u, Y, n))
                for h in (0.28, 0.77, 4.56, 5.28):
                    o.bloc(q + Y * h, (1.32, 0.311, 6.58), "f3ce96", GRÈS, (u, Y, n))
                for side in (-1, 1):
                    self.poser("Fanal", q + side * n * 4.938 + u * s * 0.12, a)
        p = Y * 40
        o.fut(p - Y, p, 5, 5, "cfbba7", BLOC, 48)
        self.appuis.fut(p - Y, p, 5, 5, "ffffff", n=40)
        for h in (39.14, 39.82):
            anneau(o, Y * h, X, Z, 5.0, 0.126, "e6bb65", LAITON, 48)
        self.rayons = []
        for x, z in self.plan["ponts"]:
            a = atan2(z, x)
            u, _, n = rotation(a)
            q = p + 148 * u
            self.rayons.append((u, n))
            relief.jonction(o, q, u, n)
            o.poutre(p + u * 4.85 - Y * 0.205, q - Y * 0.205, 0.41, "caad82", GRÈS, 1.65)
            self.appuis.poutre(p + u * 4.85 - Y * 0.205, q - Y * 0.205, 0.41, "ffffff", PLEIN, 1.65)
            for s in (-1, 1):
                b = p + n * 0.756 * s - Y * 0.47
                o.poutre(b + 4.9 * u, b + 148 * u, 0.17, "805f4d", CUIVRE)
                for j in range(6, 146, 8):
                    o.bloc(b + u * j, (0.59, 0.48, 0.26), "c0a266", LAITON, (u, Y, n))

    def arche(self):
        o = self.lot("Arche", "Place")
        p = Y * 3
        for radius, ep, ton in [
            (5.9, 0.09, "c39251"),
            (6.6, 0.18, "68605c"),
            (7.1, 0.073, "d4ad58"),
            (17, 0.135, "cea572"),
        ]:
            anneau(o, p, X, Z, radius, ep, ton, LAITON, 96)
        for i in range(36):
            u, _, n = rotation(i * tau / 36)
            q = p + u * 6.28
            o.bloc(q, (0.37, 0.066, 0.32 if i % 3 == 0 else 0.094), "efc66c", LAITON, (u, Y, n))
        arc(o, p + Y * 3.4, X, 2.5, 1.03, 1.65, "e2d6bd", n=19)
        parvis.arche(o, p)
        for s in (-1, 1):
            t = p + 3.015 * X * s
            self.corps(t + Y * 1.71, (1.03, 3.42, 1.66))
            for j in range(6):
                o.bloc(
                    t + Y * (j + 0.5) * 3.4 / 6,
                    (1.03, 0.55, 1.65),
                    self.r.choice(["dfcbae", "e4d6be", "baae94"]),
                    GRÈS,
                )
            for h in (0.22, 2.98, 3.28):
                o.bloc(t + X * (s * .12) + Y * h, (1.27, 0.232, 1.87), "b09065", GRÈS)
            for side in (-1, 1):
                q = t + Z * 0.85 * side
                o.fut(q + Y * 0.42, q + Y * 2.828, 0.104, 0.104, "6ccdfb", LAMPE, 9)
                o.boule(q + Y * 1.71, (0.267, 0.488, 0.143), "c8a05a", LAITON, 8, 4)
                o.boule(q + Y * 1.71 + Z * side * 0.101, (0.156, 0.335, 0.106), "8cffff", LAMPE, 8, 4)
                for a in (2.65, 3.39):
                    anneau(
                        o,
                        p + Z * side * 0.845 + Y * 3.4,
                        X,
                        Y,
                        a,
                        0.054,
                        "87f4ff" if a < 3 else "e5b562",
                        LAMPE if a < 3 else LAITON,
                        42,
                        0,
                        pi,
                    )
        for j in range(7):
            a = pi * (j + 1) / 8
            q = p + Y * 3.4 + (X * cos(a) + Y * sin(a)) * 3.07
            for k in (-1, 1):
                o.boule(q + Z * 0.837 * k, (0.157, 0.205, 0.117), "94f5ff", LAMPE, 8, 4)
        self.appuis.bloc(p + Y * 5.91, (5.62, 1.89, 1.61), "ffffff")
        self.plan["lumieres"].append([0, 8.3, 1.32, "69d7ff", 14.0, 3.2, 0.0])
        # Dix-huit marches sur 12 m. Nez sous le pas et grandes joues ouvragées.
        for j in range(18):
            q = v(0, (j + 0.62) / 6, 43 - (j + 0.5) * 2 / 3)
            o.bloc(q - Y * 0.122, (11.52, 0.244, 0.67), "efca97" if j % 3 == 0 else "cfb99f", GRÈS)
            o.bloc(q + Z * 0.285 - Y * 0.018, (11.48, 0.06, 0.085), "ac8355", GRÈS)
        for s in (-1, 1):
            a = v(5.71 * s, 0.605, 43)
            b = v(5.71 * s, 3.605, 31)
            o.poutre(a - Y * 0.35, b - Y * 0.35, 0.88, "af9073", BLOC, 0.69)
            o.poutre(a + Y * 0.163, b + Y * 0.163, 0.21, "e8ce9e", GRÈS, 0.87)
            self.appuis.poutre(a - Y * 0.15, b - Y * 0.15, 0.78, "ffffff", PLEIN, 0.76)
            for q in (a, b):
                self.poser("Fanal", q - Y * 0.43, 0, 1.33)

    def eclairage(self):
        o = self.modele("Fanal")
        o.fut(-Y * 0.24, Y * 0.435, 0.341, 0.249, "c59d6f", GRÈS, 8)
        o.fut(Y * 0.422, Y * 2.634, 0.082, 0.054, "65594d", FER, 8)
        for h in (0.41, 0.62, 2.28, 2.52, 3.21):
            o.fut(
                Y * h,
                Y * (h + 0.077),
                0.146 if h < 2.5 else 0.347,
                0.154 if h < 2.5 else 0.354,
                "bf8c50",
                LAITON,
                8,
            )
        o.fut(Y * 2.61, Y * 3.226, 0.218, 0.268, "ffce79", LAMPE, 8)
        o.fut(Y * 3.264, Y * 3.62, 0.45, 0.048, "317679", ÉMAIL, 8)
        for i in range(4):
            u = radial(i * pi / 2 + pi / 4)
            o.poutre(Y * 2.59 + u * 0.231, Y * 3.264 + u * 0.287, 0.046, "6f5842", FER)
        for i in range(8):
            a = i * pi / 4 + 0.21
            self.poser("Fanal", Y * 3 + radial(a) * 21.0, a)
        for z in [24, 47, 59, 94, 112, 139]:
            for s in (-1, 1):
                self.poser("Fanal", self.sol(5.15 * s, z))

    def habitat(self, i, boutique=False):
        o = self.modele(("Echoppe" if boutique else "Maison") + str(i))
        col = ["edd5aa", "e5b97b", "d9845e", "ebbb93", "cba074", "f0c699", "efdda5", "e1bd9b"][i % 8]
        ton = ["835233", "654532", "76483a", "936641"][i % 4]
        laque = ["34676a", "934640", "596936", "45617a", "ad6946"][i % 5]
        tuile = ["c05333", "ac483a", "d8793e", "53707b", "c26142", "cf764e"][i % 6]
        h = 6.15 + 0.21 * (i % 4)
        toit = 2.64 + 0.32 * (i % 3)
        w, d = 10.0, 8.0
        # Sur le versant sud, une même façade traverse jusqu'à trois mètres de dénivelé.
        o.bloc(v(0, -0.91, 0), (w + 0.08, 4.37, d + 0.08), "b29773", BLOC)
        o.bloc(v(0, h * 0.5 + 0.56, 0), (w, h - 1.11, d), col, CHAUX)
        for t in (1.23, 3.36, h - 0.14):
            o.bloc(v(0, t, 0), (w + 0.16, 0.17, d + 0.19), ton, BOIS)
        for s in (-1, 1):
            o.face([v(-5 * s, h, s * 4), v(5 * s, h, s * 4), v(0, h + toit, s * 4)], col, CHAUX)
            for x in (-4.886, 4.886):
                o.bloc(v(x, h / 2, 3.96 * s), (0.256, h + 0.03, 0.293), ton, BOIS)
            for x in [-3.22, -1.61, 0, 1.61, 3.22]:
                haut = h + toit * (1 - abs(x) / 5.0)
                o.bloc(v(x, (h + haut) / 2, s * 4.05), (0.129, haut - h + 0.06, 0.167), ton, BOIS)
            a, b = v(0, h + toit + 0.152, 0), v(s * 5.57, h - 0.213, 0)
            o.poutre(a, b, 0.241, tuile, ARDOISE if i % 6 == 3 else TUILE, 9.12)
            o.poutre(b - Z * 4.58, b + Z * 4.58, 0.243, ton, BOIS)
            for k in (-1, 1):
                o.poutre(a + Z * 4.545 * k, b + Z * 4.545 * k, 0.194, "a05d3f", BOIS)
            for k in range(1, 7):
                t = a.lerp(b, k / 7)
                o.poutre(t + Z * 4.53, t - Z * 4.53, 0.088, "86482d", BOIS)
        o.fut(v(0, h + toit + 0.21, -4.66), v(0, h + toit + 0.21, 4.66), 0.212, 0.212, tuile, TERRE, n=8)
        chem = v(2.96, h + toit * 0.51, -1.89)
        o.bloc(chem, (0.91, 3.92, 0.88), "b28664", BLOC)
        o.bloc(chem + 1.91 * Y, (1.13, 0.321, 1.08), "d7c390", GRÈS)
        for j in range(4):
            u, _, n = rotation(j * pi / 2)
            l = 4 if j % 2 == 0 else 5
            nb = 3 if l == 4 else 2

            def cadre(x, y, z, dx, dy, dz, c, m=BOIS):
                o.bloc(u * x + Y * y + n * (l + z), (dx, dy, dz), c, m, (u, Y, n))

            for k in range(nb):
                x = (k - (nb - 1) * 0.5) * 3.12
                for etage in (0, 1):
                    y = 1.94 if etage == 0 else 4.78
                    if k == 1 and j in [0, 2] and not etage:
                        cadre(x, 1.21, 0.06, 1.69, 2.52, 0.194, ton)
                        cadre(x, 1.14, 0.186, 1.26, 2.27, 0.082, laque)
                        for a in range(-2, 3):
                            cadre(x + a * 0.246, 1.154, 0.236, 0.018, 2.29, 0.033, ton)
                        cadre(x, -0.924, 0.279, 1.92, 2.312, 0.74, "b6a384", GRÈS)
                        o.boule(
                            u * (x + 0.381) + Y * 1.07 + n * (l + 0.31), (0.088, 0.09, 0.092), "dbab5b", LAITON
                        )
                        continue
                    cadre(x, y, 0.04, 1.54, 1.72, 0.142, ton)
                    cadre(x, y, 0.13, 1.207, 1.38, 0.054, "77a0af", VITRE)
                    cadre(x, y, 0.192, 0.066, 1.37, 0.061, ton)
                    cadre(x, y + 0.153, 0.188, 1.25, 0.062, 0.059, ton)
                    cadre(x, y - 0.88, 0.165, 1.797, 0.166, 0.428, "bd9364", GRÈS)
                    if j % 2 == 0 or i % 2 == 0:
                        for s in (-1, 1):
                            cadre(x + s * 0.938, y, 0.085, 0.324, 1.459, 0.114, laque)
                            for a in (-0.47, 0.47):
                                cadre(x + s * 0.938, y + a, 0.151, 0.323, 0.063, 0.033, ton)
                    if etage and ((j == 0 and (k + i) % 2 == 0) or (j % 2 and (k + i) % 3 == 0)):
                        cadre(x, y - 0.706, 0.319, 1.544, 0.289, 0.419, ton)
                        for a in range(7):
                            f = u * (x + (a - 3) * 0.204) + Y * (y - 0.52 + 0.062 * sin(a * 7)) + n * (l + 0.412)
                            o.boule(f, (0.224, 0.156, 0.198), "57733f", LIMBE, n=5, etages=3)
                            o.boule(
                                f + n * 0.139 + Y * 0.099,
                                (0.105, 0.091, 0.115),
                                "ffac79" if i % 2 else "ffd981",
                                PETALE,
                                5,
                                3,
                            )
            for a in (-1, 1):
                cadre(a * (3.92 if j % 2 == 0 else 2.88), 4.82, 0.044, 0.138, 2.86, 0.132, ton)
            if j in (0, 2) and (boutique or i % 3 == 0):
                for a in range(-7, 8):
                    p = u * a * 0.424 + Y * 3.1 + n * l
                    b = p + n * 1.09 - Y * 0.611
                    c = laque if a % 2 else "f9dfa1"
                    o.poutre(p, b, 0.083, c, ÉTOFFE, 0.437)
                    cadre(a * 0.424, 2.41, 1.082, 0.432, 0.228, 0.076, c, ÉTOFFE)

        artisans.pignon(o, i, h, toit, ton, tuile, col, laque, boutique)
        if boutique and i == 1:
            artisans.boulange(o)
        if boutique and i == 3:
            # Tasse de l'auberge, lisible de biais depuis la rue.
            p = v(-2.528, 3.54, 5.411)
            o.poutre(p - Z * 1.516, p + Z * 0.653, 0.116, "59402d", FER)
            o.poutre(p - Z * 1.409 - Y * 0.59, p - Z * 0.516, 0.078, "59402d", FER)
            for s in (-1, 1):
                q = p + Z * 0.353 * s
                o.fut(q, q - Y * 0.461, 0.026, 0.026, "ab7442", LAITON, 6)
            p -= Y * 0.842
            o.fut(p - X * 0.07, p + X * 0.07, 0.616, 0.616, "235575", BOIS, n=20)
            for s in (-1, 1):
                b = p + X * 0.074 * s
                anneau(o, b, Z, Y, 0.583, 0.042, "d99854", LAITON, 20)
                o.fut(b - Y * 0.223, b + Y * 0.114, 0.146, 0.23, "ffddb4", LAMPE, n=8)
                anneau(o, b + Z * 0.226 - Y * 0.057, Z, Y, 0.114, 0.046, "ffddb4", LAMPE, 9)
                for k in (-1, 1):
                    q = b + Z * 0.069 * k + Y * 0.188
                    o.courbe(
                        [q, q + Y * 0.096 + Z * 0.047, q + Y * 0.183 + Z * 0.015], 0.019, "f5e1ba", ÉMAIL, n=4
                    )
        ville.couverture(o, i, h, toit, tuile)
        rues.ferrures(o, i)
        # Les feuilles des jardinières restent solidaires de la façade. La
        # variante par défaut du matériau les dépose au sol du premier plateau.
        o.uv2 = [(t, -12.0 if t == LIMBE else y) for t, y in o.uv2]

    def marche(self):
        for i, col in enumerate(("b44932", "407e79", "cc8f3d")):
            o = self.modele("Marche" + str(i))
            rues.auvent(o, i, col)
            for x in (-3.46, 3.46):
                for z in (-1.53, 1.53):
                    o.bloc(v(x, 1.32, z), (0.164, 2.91, 0.163), "95673a", BOIS)
                for s in (-1, 1):
                    o.poutre(v(x, 2.29, s * 1.52), v(x, 3.361, 0), 0.126, "755138", BOIS)
            for j in range(18):
                x = (j - 8.5) * 0.427
                c = col if j % 2 == 0 else "ffebba"
                for s in (-1, 1):
                    o.poutre(v(x, 3.38, 0), v(x, 2.465, s * 1.994), 0.062, c, ÉTOFFE, 0.438)
                    o.bloc(v(x, 2.363, s * 1.997), (0.427, 0.21, 0.062), c, ÉTOFFE)
            for j in range(3):
                x = (j - 1) * 2.12
                o.bloc(v(x, 0.472, 0.19), (1.975, 0.922, 1.39), "996339", BOIS)
                o.bloc(v(x, 0.94, 0.19), (2.075, 0.126, 1.57), "d8a565", BOIS)
                for s in (-1, 1):
                    o.bloc(v(x, 1.062, 0.193 + s * 0.701), (2.001, 0.187, 0.062), "895631", BOIS)
                    o.bloc(v(x + s * 0.979, 1.062, 0.193), (0.063, 0.187, 1.472), "946039", BOIS)
                for k in range(7):
                    o.bloc(
                        v(x + (k - 3) * 0.286, 0.541, 0.914),
                        (0.258, 0.708, 0.067),
                        "a77643" if k % 2 else "8c5c37",
                        BOIS,
                    )
                for k in range(24):
                    p = v(
                        x + (k % 6 - 2.5) * 0.274, 1.133 + 0.078 * sin(k * 0.66), 0.193 + (k // 6 - 1.5) * 0.297
                    )
                    c = ["dc6735", "a7b94f", "eda34b", "852f4c", "d5aa64"][(j + i) % 5]
                    if i == 0:
                        o.boule(p, (0.138, 0.161, 0.141), c, TERRE, 7, 4, 0.161)
                        o.fut(p + Y * 0.151, p + Y * 0.216 + X * 0.028, 0.026, 0.008, "687336", TRONC, 4)
                    elif i == 1:
                        for k2 in range(5):
                            u = radial(k2 * tau / 5)
                            o.boule(p + u * 0.068, (0.079, 0.122, 0.083), c, PETALE, 5, 3)
                        o.boule(p + Y * 0.096, (0.057, 0.069, 0.061), "ffbb56", PETALE)
                    else:
                        o.boule(p, (0.116, 0.114, 0.166), "dca76e", TERRE, 8, 4, 0.21)
                        o.poutre(
                            p + Y * 0.11 - X * 0.044,
                            p + Y * 0.109 + X * 0.063 + Z * 0.069,
                            0.028,
                            "f7cf94",
                            TERRE,
                        )
            for s in (-1, 1):
                for h in (0.18, 1.06, 2.47) if s == 1 else (2.47,):
                    o.bloc(v(0, h, s * -1.611), (7.13, 0.11, 0.098), "7c513e", BOIS)
                for j in range(4):
                    o.fut(
                        v(s * 3.276, 0.098, j * 0.52 - 0.76),
                        v(s * 3.276, 0.71, j * 0.52 - 0.76),
                        0.182,
                        0.286,
                        "af6c44",
                        TERRE,
                        10,
                    )

    def temple(self, p):
        o = self.lot("Sanctuaire", "Place")
        # Portail et fenêtre occidentale conservent leur dégagement jusque
        # dans les moulures. L'intérieur et ses appuis sont dans urbus_nef.
        assert (p - v(43, 3, 0)).length < .01
        for s in (-1, 1):
            o.bloc(p + Z * 6.94 * s + Y * 5.6, (19, 11.38, .12), "f2d5a5", CHAUX)
            for h in (.62, 4.99, 10.99):
                o.bloc(p + Z * 7.087 * s + Y * h, (19.71, .56, .433), "c69d6a", GRÈS)
            for bas, haut, demi in [(-.09,4.5,2.1),(4.5,8.76,0.),(8.76,10.55,1.32),(10.55,11.29,0.)]:
                o.bloc(p-X*9.44+Z*s*(7+demi)*.5+Y*(bas+haut)*.5,
                       (.12,haut-bas,7-demi),"f2d5a5",CHAUX)
            o.bloc(p-X*9.618+Y*.62+Z*s*4.55,(.472,.56,4.9),"c69d6a",GRÈS)
        o.bloc(p+X*9.44+Y*5.6,(.12,11.38,14),"f2d5a5",CHAUX)
        for h in (.62, 4.99, 10.99):
            o.bloc(p+X*9.618+Y*h,(.472,.56,14.61),"c69d6a",GRÈS)
        for h in (4.99,10.99):
            o.bloc(p-X*9.618+Y*h,(.472,.56,14.61),"c69d6a",GRÈS)
        for s in (-1, 1):
            o.poutre(p + Y * 15.32, p + Z * s * 7.77 + Y * 11.37, 0.46, "486478", ARDOISE, 20.36)
            o.face(
                [
                    p + X * 9.5 * s + Z * 7 * s + Y * 11,
                    p + X * 9.5 * s - Z * 7 * s + Y * 11,
                    p + X * 9.5 * s + Y * 15.117,
                ],
                "dcaa77",
                CHAUX,
            )
            q = p + Z * s * 6.19 - X * 8.21
            o.fut(q, q + Y * 15.48, 1.62, 1.489, "d1b188", BLOC, 10)
            o.fut(q + Y * 15.42, q + Y * 19.8, 2.09, 0.076, "397175", ÉMAIL, 10)
            for h in (1.11, 4.86, 11.21, 15.37):
                o.fut(q + Y * h, q + Y * (h + 0.39), 1.81, 1.88, "deb465", GRÈS, 10)
            for j in range(1, 5):
                t = p + Z * s * 7.133 + X * (j - 2) * 3.38
                arc(o, t + Y * 8.89, X, 0.943, 0.253, 0.57, "d9b06d", n=9)
        q = p - X * 9.71
        for s in (-1, 1):
            # Vantaux ouverts contre les joues de l'entrée.
            t = q - X * 1.098 + Z * s * 2.208
            o.bloc(t + Y * 2.22, (2.173, 4.41, .16), "724738", BOIS)
            self.corps(t + Y * 2.22, (2.173, 4.41, .155))
            for h in (.35, 1.78, 4.09):
                o.bloc(t + Y*h, (2.189, .119, .197), "c6974a", LAITON)
        arc(o, q + Y * 4.517, Z, 2.147, 0.62, 1.28, "f8dc9c")
        for s in (-1, 1):
            t = q + Z * 2.41 * s
            o.fut(t, t + Y * 4.69, 0.418, 0.319, "deb076", GRÈS, 12)
        parvis.sanctuaire(self, o, p)

    def quartiers(self):
        for i in range(8):
            self.habitat(i)
        self.habitat(1, True)
        self.habitat(3, True)
        self.marche()
        for i, (type_, x, z, w, d, a) in enumerate(self.carte.ouvrages):
            p = self.sol(x, z)
            if type_ == "portail":
                continue
            if type_ == "arbre":
                self.poser("Bosquet" + str(i % 3), p - Y * 0.062, a + i * 1.34, w / 6.1)
                self.corps(p + Y * 1.46, (0.48, 3.3, 0.48))
            elif type_ == "temple":
                self.temple(p)
            elif type_ == "auvent":
                # Les deux rangées présentent leur comptoir à l'allée centrale.
                if x < 0:
                    a += pi
                self.poser("Marche" + str((i + int(x > 0)) % 3), p, a)
                u, _, n = rotation(a)
                for s in (-1, 1):
                    q = p + u * s * 2.153 + n * 0.965 + Y * 2.148
                    self.plan["lumieres"].append([*q, "ffdfb2", 3.9, 1.917, 0.0])
                self.corps(p + Y, (7.12, 2.17, 3.24), a)
            else:
                sy = self.r.uniform(0.961, 1.112)
                if type_ == "urbus-maison":
                    sy *= (1.0, 0.959, 1.097, 1.256, 1.071, 0.914, 1.197, 1.029)[(i * 5 + i // 8) % 8]
                elif type_ == "auberge":
                    sy = 1.311
                elif type_ == "patisserie":
                    self.corps(p + X * 5.451 + Y * 0.524, (0.984, 1.057, 7.71))
                nom = {"patisserie": "Echoppe1", "auberge": "Echoppe3", "maison-cachee": "Maison6"}.get(
                    type_, "Maison" + str(i % 8)
                )
                u, _, n = rotation(a)
                if n.dot(p) > 0:
                    a += pi
                self.poser(nom, p, a, (w / 10.0, sy, d / 8.0))
                self.masque(p + Y * (2.51 * sy), (w * 0.972, 6.641 * sy, d * 0.961), a)
                # Contrôler les deux perrons et l'appui des quatre angles sur
                # les mêmes triangles que les contacts du visiteur.
                u, _, n = rotation(a)
                for s in (-1, 1):
                    seuil = p + n * s * d * 0.528
                    ecart = abs(self.carte.mesure(seuil.x, seuil.z) - p.y)
                    assert ecart < 0.093, (nom, seuil, ecart)
                    for k in (-1, 1):
                        angle = p + n * s * d * 0.505 + u * k * w * 0.504
                        prise = self.carte.mesure(angle.x, angle.z) - p.y + 3.095 * sy
                        assert prise > 0.051, (nom, angle, prise)
                # Les murs et les pans des toits sont posés ensemble par ville.combles.

    def prairie(self):
        import csv
        import gzip

        r = self.r
        for i in range(5):
            flore.arbre(self, i)
        # Plusieurs strates au bord de la piste. Chaque touffe est un petit massif.
        for i in range(7):
            o = self.modele("Herbes" + str(i))
            for j in range(62):
                a = r.random() * tau
                u, _, n = rotation(a)
                p = radial(a + 2) * r.uniform(0.024, 1.113) - Y * 0.051
                h = r.uniform(0.102, 0.363)
                b = p + Y * h + u * h * r.uniform(0.26, 0.88)
                l = r.uniform(0.009, 0.026)
                ton = r.choice(["92ae4b", "737e34", "60843a", "a6b646", "a79853"])
                a = p.lerp(b, 0.453) + Y * 0.056
                o.face([p + n * l, p - n * l, a - n * l * 0.72, a + n * l * 0.72], ton, LIMBE)
                o.face([a + n * l * 0.72, a - n * l * 0.72, b], melange(ton, 1.26), LIMBE)
                if i < 4 and j % 5 == 0 or i in (4, 5) and j % 9 == 0:
                    flore.fleurs(o, i, p, u, n, j)
        for i in range(3):
            o = self.modele("Gres" + str(i))
            flore.garenne(o, i)
            o.boule(-Y * 0.11, (0.81, 0.438, 0.741), ["a48362", "b8885e", "998367"][i], ROC, 7, 4, 0.196)
            for j in range(7):
                a = j * 0.891
                o.boule(radial(a) * 0.69, (0.244, 0.162, 0.187), "91785d", ROC, 5, 3, 0.18)
        with gzip.open(DOSSIER / "foret.csv.gz", "rt", encoding="utf-8") as f:
            lignes = csv.reader(f)
            next(lignes)
            for ligne in lignes:
                x, z, rayon, s = map(float, ligne)
                x, z = local(x, z)
                if not (-486 < x < 1240 and -508 < z < 495) or hypot(x, z) < 159:
                    continue
                if x > 760 and z < -346:
                    continue
                if self.carte.mesure(x, z, self.carte.v) < 5.2:
                    continue
                if (abs(x) < 7 or abs(z) < 7) and hypot(x, z) < 245:
                    continue
                if z > 155 and self.carte.mesure(x, z, self.carte.sud) < 6.4:
                    continue
                if abords.reserve(x, z, s):
                    continue
                angle = s * 0.379
                p = self.sol(x, z, -0.11)
                u = max(0.51, rayon * 0.29)
                self.poser("Bosquet" + str(int(s * 7) % 5), p, angle, (u, 0.54 + u * 0.44 + 0.21 * sin(s), u))
                if contient(x, z) and not herbage.trouee(round(p.x,4),round(p.z,4)):
                    self.appuis.fut(p - Y * 0.58, p + Y * 2.16, 0.33 * u, 0.24 * u, "ffffff", n=5)
        for i in range(22):
            p = self.carte.routes["prairie"][9 + i * 9]
            for j in range(13):
                a = i * 5.61 + j * 0.97
                x, z = p[0] + sin(a) * r.uniform(8.0, 23.0), p[1] + cos(a) * r.uniform(8.0, 23.0)
                if hypot(x, z) < 158 or self.carte.mesure(x, z, self.carte.v) < 4.69:
                    continue
                self.poser("Gres" + str((j + i) % 3), self.sol(x, z), a, r.uniform(0.224, 2.211))
        for a, b in zip(self.carte.routes["prairie"], self.carte.routes["prairie"][1:]):
            axe = v(b[0] - a[0], 0, b[1] - a[1])
            n = axe.cross(Y).normalized()
            for s in (-1, 1):
                for _ in range(16):
                    p = v(a[0], 0, a[1]) + axe * r.random() + s * n * (2.88 + 15 * r.random() ** 2)
                    if hypot(p.x, p.z) < 154 or (abs(p.x - 918) < 23 and p.z < -373):
                        continue
                    herbage.bouquet(self, p, n * s, r.randrange(7), r.random() * tau, r.uniform(0.63, 1.384))

        # Quelques bouquets entre le sentier et les premiers arbres.
        # Les bandes de couleur restent liées aux replis du terrain de la V1.
        prairie = Random(49031)
        chemin = self.carte.routes["prairie"]
        for j in range(101):
            x, z, _ = chemin[prairie.randrange(len(chemin))]
            x += prairie.uniform(-79.0, 79.0)
            z += prairie.uniform(-54.0, 54.0)
            if hypot(x, z) < 163 or abs(x - 919) < 40 and z < -326:
                continue
            if self.carte.mesure(x, z, self.carte.v) <= 12.0:
                continue
            espece = prairie.randrange(4)
            for k in range(20):
                f = k * 2.39
                a, b = x + cos(f) * 0.83 * k, z + sin(f) * 0.329 * k
                if self.carte.mesure(a, b, self.carte.v) < 3.24 or hypot(a, b) < 152:
                    continue
                q = self.sol(a, b)
                self.poser("Herbes" + str(espece if k % 4 else 6), q, f, prairie.uniform(0.764, 1.391))

    def parure(self):
        # À l'abri des passerelles, un cadran octogonal s'ouvre au-dessus des passants.
        o = self.lot("Horloge", "Place")
        a = Y * 39
        for k, r in enumerate((0.39, 1.43, 1.82, 3.8, 4.52)):
            anneau(
                o, a - Y * 0.087, X, Z, r, 0.083, "ffd591" if k % 2 else "91f0fd", LAITON if k % 2 else LAMPE, 48
            )
        o.fut(a - Y * 0.148, a, 0.74, 1.96, "457e7d", ÉMAIL, n=12)
        o.boule(a - Y * 0.176, (0.69, 0.591, 0.69), "8bfcff", LAMPE, 16, 6)
        for i in range(24):
            u, _, n = rotation(i * tau / 24)
            r = 1.84 if i % 2 else 1.26
            q = a + u * (2.84 if i % 2 else 3.09) - Y * 0.051
            o.bloc(q, (r, 0.137, 0.231 if i % 2 else 0.111), "eec272", LAITON, (u, Y, n))
            if i % 2:
                o.boule(q - Y * 0.086, (0.219, 0.253, 0.219), "9af2ff", LAMPE)
        # Repos, pavés fleuris et kiosques donnent une échelle à la place.
        o = self.modele("Parterre")
        o.fut(-Y * 0.141, Y * 0.462, 1.47, 1.62, "b59c76", BLOC, 16)
        o.fut(Y * 0.462, Y * 0.496, 1.58, 1.58, "755c48", TERRE, 16)
        for h in (0.101, 0.483):
            anneau(o, Y * h, X, Z, 1.579, 0.089, "ceab78", GRÈS, 24)
        for i in range(29):
            n = radial(i * 2.39)
            q = n * (1.15 + 0.16 * sin(i * 1.78)) + Y * 0.557
            o.boule(q, (0.33, 0.241, 0.287), ["539050", "739141", "92a553"][i % 3], LIMBE, 6, 3, 0.18)
            for k in range(4):
                t = q + Y * (0.166 + 0.08 * k) + radial(k * 2.36 + i) * 0.239
                o.boule(
                    t,
                    (0.114, 0.126, 0.136),
                    ["e5a84e", "fff0ac", "db7753", "f3b1ab"][(i // 4 + k // 3) % 4],
                    PETALE,
                    5,
                    3,
                )
        o = self.modele("Banc")
        for j in range(5):
            o.bloc(v(0, 0.485, (j - 2) * 0.131), (2.83, 0.083, 0.117), "b67941", BOIS)
        for j in range(3):
            o.bloc(v(0, 0.748 + j * 0.167, -0.294), (2.779, 0.127, 0.067), "a06a34", BOIS)
        for s in (-1, 1):
            p = X * 0.965 * s
            o.bloc(p + Y * 0.212, (0.24, 0.488, 0.561), "95745b", GRÈS)
            o.bloc(p + Y * 0.594 - Z * 0.29, (0.083, 1.135, 0.083), "614c3e", FER)
            o.bloc(p + Y * 0.691, (0.092, 0.079, 0.591), "805236", BOIS)
        for j in range(8):
            a = (j // 2) * pi / 2 + (0.524 if j % 2 == 0 else 1.047)
            n = radial(a)
            t = Y * 3 + n * 25
            self.poser("Parterre", t, a)
            self.appuis.fut(t - Y * 0.32, t + Y * 0.719, 1.635, 1.555, "ffffff", n=12)
            b = Y * 3 + n * 22.21
            self.poser("Banc", b, a + pi / 2)
            self.corps(b + Y * 0.39, (2.86, 0.97, 0.74), a + pi / 2)
        # Un portail ouvragé remplace le grand panneau de bois au pied de la nef.
        p = v(33, 3, 0)
        o = self.lot("Menuiseries", "Place")
        for s in (-1, 1):
            # Les lames suivent maintenant les vantaux ouverts de la nef.
            t = v(32.192, 3., s*2.208)
            for i in range(6):
                q = t + X * (i-2.5)*.352 - Z*s*.081
                o.bloc(q+Y*2.195,(.343,4.369,.028),"76503b" if i%3 else "673c28",BOIS)
            for h in (.35,1.78,4.09):
                o.bloc(t - Z*s*.103 + Y*h,(2.149,.124,.046),"624536",FER)
                for k in range(6):
                    o.boule(t-Z*s*.133+Y*h+X*(k-2.5)*.343,
                            (.051,.047,.046),"d4ad63",LAITON,6,3)
            for x in (-1.015,1.015):
                o.bloc(t+X*x-Z*s*.101+Y*2.203,(.128,4.39,.102),"b18041",LAITON)
            t = t - Z*s*.172 - X*.64 + Y*1.41
            anneau(o,t,X,Y,.187,.041,"e4bd7a",LAITON,18)
            o.boule(t+Y*.187,(.151,.116,.122),"d3a454",LAITON)
            t = p - X * 1.663 + Z * s * 4.186
            self.poser("Parterre", t, 0, 0.786)
            self.appuis.fut(t - Y * 0.157, t + Y * 0.538, 1.281, 1.236, "ffffff", n=12)
        # Les colonnes de la rue principale portent des enseignes, simples et mobiles.
        for j in range(8):
            s = 1 if j % 2 else -1
            t = self.sol(4.61 * s, 61 + (j // 2) * 12.73)
            o.fut(t - Y * 0.09, t + Y * 4.29, 0.078, 0.057, "795234", BOIS, 9)
            o.fut(t, t + Y * 0.631, 0.224, 0.182, "c19f6c", GRÈS, 8)
            o.boule(t + Y * 4.37, (0.146, 0.21, 0.146), "c58b3a", LAITON)
            o.poutre(t + Y * 4.1 - X * s * 0.167, t + Y * 4.1 + X * s * 1.481, 0.091, "70442f", BOIS)
            a = t + Y * 3.493 + X * s * 0.788
            teinte = ["80404a", "257a78", "924535", "3b6862"][j % 4]
            for k in range(9):
                q = a + X * (k - 4) * 0.143
                l = 1.304 - 0.112 * abs(k - 4)
                o.bloc(q + Y * (0.593 - l * 0.5), (0.146, l, 0.057), "dfbd78" if k in (0, 8) else teinte, ÉTOFFE)
            for k in (-1, 1):
                anneau(o, a + Z * 0.05 * k, X, Y, 0.29, 0.037, "ffd887", LAITON, 16)
                o.boule(a + Z * 0.051 * k, (0.155, 0.187, 0.041), "ffdf95", LAITON, 7, 4)

    def erosion(self):
        r = self.r
        o = self.lot("Strates", "Couronne")
        # Veines calcaires, éboulis et plantes pendantes sur les deux faces de la mesa.
        for i in range(196):
            a = i * tau / 196
            u, _, n = rotation(a)
            if min(abs(cos(a)), abs(sin(a))) < 0.043:
                continue
            h = r.uniform(8.1, 34.2)
            q = u * (145.83 - r.uniform(0.17, 1.1))
            ton = r.choice(["b4794f", "bc885e", "d69b69", "956950", "cf936c"])
            t = q + Y * h
            o.fut(q - Y, t, r.uniform(1.37, 3.56), r.uniform(0.91, 2.47), ton, ROC, 7, nuance=0.198, angle=a)
            b = t + u * 0.44
            o.boule(b, (2.44, 1.28, 2.32), "d29160", ROC, 7, 3)
            if i % 3 == 0:
                o.boule(b + Y * 0.941, (2.36, 0.511, 2.21), "808136", MOUSSE, 8, 4)
            if i % 2 == 0:
                for s in (-1, 1):
                    q = u * (148 + 3.1 * s) + Y * 39.96
                    t = q + n * r.uniform(-3.0, 3.0)
                    longueurs = [r.uniform(0.413, 1.584) for _ in range(4)]
                    relief.rive(self, o, i, a, s, t, longueurs)
        paroi.placer_lianes(self)
        for i in range(3):
            flore.rideau(self, i)

    def _finition(self,mat):
        if not hasattr(self, "_normales"):
            pente_z, pente_x = np.gradient(self.carte.h, SUD, EST)
            self._normales = np.stack((-pente_x, pente_z, np.ones_like(pente_z)), axis=-1)
            self._normales /= np.linalg.norm(self._normales, axis=-1, keepdims=True)
        normales = self._normales

        def finir(o):
            objet = o.finir(mat)
            if o.nom.startswith("Relief_"):
                mesh = objet.data
                v = np.asarray(o.sommets, dtype=np.float64)
                i = EST.searchsorted(v[:, 0])
                j = SUD.searchsorted(-v[:, 1])
                n = np.asarray(normales[j, i], dtype=np.float32)
                mesh.polygons.foreach_set("use_smooth", np.ones(len(mesh.polygons), dtype=bool))
                mesh.update()
                mesh.normals_split_custom_set_from_vertices(n.tolist())
                mesh.update()
            return objet

        return finir

    def generer(self):
        mat = preparer()
        self.terrain()
        self.paroi()
        self.eclairage()
        self.couronne()
        self.arche()
        self.quartiers()
        self.prairie()
        self.parure()
        self.erosion()
        artisans.parement(self)
        falaise.gorge(self)
        falaise.corniche(self)
        artisans.mobilier(self)
        rues.prevoir(self)
        rues.installer(self)
        abords.installer(self)
        relief.touffes(self)
        relief.versants(self)
        herbage.installer(self)
        ville.installer(self)
        metiers.installer(self)
        savane.installer(self)
        pont.installer(self)
        galerie.installer(self)
        patine.patiner(self)
        levant.installer(self)
        boucles.installer(self)
        nef.installer(self)
        import foret_blender
        foret_blender.modeles(self)
        import verger_002, travertin_002
        verger_002.modeles(self)
        travertin_002.modeles(self)
        absents = set(self.plan["motifs"]) - set(self.modeles)
        assert not absents, absents
        ouest = {
            k
            for k in self.lots
            if k.startswith(
                ("Relief_Ouest", "AppuisOuest", "GresSavane", "Echalier_desert")
            )
        }
        sud = {k for k in self.lots if k.startswith(
            ("Relief_Sud", "AppuisSud", "GresSud", "PatureSud", "Echalier_traverse", "Echalier_ouest-haut", "TablierSud")
        )}
        # Calculer les normales une fois sur la grille continue. Deux lots
        # voisins, y compris au raccord des trois bandes, partagent ainsi
        # la pente du même point. Les arêtes des volumes sculptés restent vives.
        finir = self._finition(mat)

        lots = {
            "sud": [finir(o) for k, o in self.lots.items() if o.faces and k in sud],
            "vallee": [
                finir(o) for k, o in self.lots.items() if o.faces and k not in ouest and k not in sud
            ],
            "ouest": [
                finir(o) for k, o in self.lots.items() if o.faces and k in ouest
            ],
            "quartiers": [o.finir(mat) for o in self.modeles.values()],
        }
        livrer("Urbus", "urbus", lots, (-1000, 3950, 8), 162.0, ("Contacts", "Formes"))
        # Deuxième scène éditable, avec le même repère. Libérer les
        # tableaux Python des lots déjà exportés avant la bande suivante.
        self.lots.clear()
        mat = preparer()
        finir = self._finition(mat)
        self._nappe("Levant", EST[(EST >= LEVANT) & (EST <= 2775)], 0, int(SUD.searchsorted(PIED)))
        self.appuis = self.lot("AppuisMarome", "Contacts")
        marome.installer(self)
        absents = set(self.plan["motifs"]) - set(self.modeles)
        assert not absents, absents
        lots = {
            "levant": [finir(o) for k, o in self.lots.items() if o.faces and k.startswith("Relief_")],
            "marome": [finir(o) for k, o in self.lots.items() if o.faces and not k.startswith("Relief_")],
        }
        livrer("Marome", "urbus", lots, (1121, 1829, 8), 111., ("Contacts",))
        self.lots.clear()
        mat = preparer()
        finir = self._finition(mat)
        self._nappe("Bassin", EST[(EST>=-1800) & (EST <= LEVANT)], int(SUD.searchsorted(PIED)), int(SUD.searchsorted(GORGE)))
        import cuvette_blender
        cuvette_blender.installer(self)
        absents = set(self.plan["motifs"]) - set(self.modeles)
        assert not absents, absents
        lots = {
            "bassin": [finir(o) for k, o in self.lots.items() if o.faces and k.startswith("Relief_")],
            "cuvette": [finir(o) for k, o in self.lots.items() if o.faces and not k.startswith("Relief_")],
        }
        livrer("Bassin", "urbus", lots, (-840, -270, 15), 185., ("Contacts",))
        self.lots.clear()
        mat = preparer()
        finir = self._finition(mat)
        self._nappe("Defile", EST[(EST>=-1800) & (EST <= LEVANT)], int(SUD.searchsorted(GORGE)), int(SUD.searchsorted(LIMITE_BOIS)))
        foret_blender.installer(self)
        absents = set(self.plan["motifs"]) - set(self.modeles)
        assert not absents, absents
        lots = {
            "defile": [finir(o) for k,o in self.lots.items() if o.faces and k.startswith("Relief_")],
            "foret": [finir(o) for k,o in self.lots.items() if o.faces and not k.startswith("Relief_")],
        }
        livrer("Foret", "urbus", lots, (-540, -3220, 15), 185., ("Contacts",))
        self._taran()
        self._mare()
        self._brume()
        self._craie()
        # Le lot de terrasses est le dernier à ajouter des plantations.
        # Une reprise locale peut les remplacer sans réexporter les villages.
        self.plan["avant_terrasses"]={k:len(l) for k,l in self.plan["motifs"].items()}
        if "--jalon-terrasses" in sys.argv:
            # Sauvegarde de travail privée, absente des livraisons.
            jalon = Path(sys.argv[sys.argv.index("--jalon-terrasses")+1])
            jalon.write_text(json.dumps([self.plan,list(self.modeles)],ensure_ascii=False,separators=(",",":")),encoding="utf-8")
        self._terrasses()
        self._oued()
        self._jardin()
        self._bord()
        sortie = Path(sys.argv[sys.argv.index("--") + 1]) if "--" in sys.argv else ROOT
        self._registre(sortie)

    def _registre(self, sortie):
        from troncs_002 import patrons
        self.plan["futs"] = patrons()
        produire_contacts(sortie, plan=self.plan)
        d = sortie / "jeu/monde"
        d.mkdir(parents=True, exist_ok=True)
        (d / "urbus.json").write_text(
            json.dumps(self.plan, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8"
        )


    def _terrasses(self):
        import verger_002, travertin_002, balcon_levant, marome_blender
        self.lots.clear()
        mat = preparer()
        finir = self._finition(mat)
        self._nappe("Rouge", EST[EST >= 2775], 0, int(SUD.searchsorted(PIED)))
        livrer("Falun", "urbus", {"falun": [finir(o) for o in self.lots.values() if o.faces]},
               (2380, 2900, 15), 180., ())
        self.lots.clear()
        mat = preparer()
        finir = self._finition(mat)
        self._nappe("Centre", EST[(EST >= LEVANT) & (EST <= 2775)], int(SUD.searchsorted(PIED)), int(SUD.searchsorted(GORGE)))
        self._nappe("Flanc", EST[EST >= 2775], int(SUD.searchsorted(PIED)), int(SUD.searchsorted(GORGE)))
        self._nappe("Saillie", EST[EST >= 4650], int(SUD.searchsorted(GORGE)), len(SUD)-1)
        self.appuis = self.lot("AppuisTerrasses","Contacts")
        verger_002.installer(self)
        travertin_002.installer(self)
        balcon_levant.installer(self)
        self.plan["balcons"]=[list(t) for t in balcon_levant.sommets(self)]
        import refuge_002, clocher_falun, pierres_falun
        refuge_002.installer(self)
        clocher_falun.installer(self)
        pierres_falun.installer(self)
        marome_blender.taillis_est(self)
        import finition_levant
        finition_levant.degager(self.plan)
        absents = set(self.plan["motifs"])-set(self.modeles)
        assert not absents, absents
        lots = {
            "centre": [finir(o) for k,o in self.lots.items() if o.faces and k.startswith("Relief_Centre")],
            "flanc": [finir(o) for k,o in self.lots.items() if o.faces and k.startswith(("Relief_Flanc","Relief_Saillie"))],
            "terrasses": [finir(o) for k,o in self.lots.items() if o.faces and not k.startswith("Relief_")],
        }
        livrer("Terrasses", "urbus", lots, (3540, -113, 15), 180., ("Contacts",))

    def _oued(self):
        import gres_ouest, citerne_ouest, aqueduc_002
        self.lots.clear()
        mat = preparer()
        finir = self._finition(mat)
        x = EST[EST<=-1800]
        self._nappe("Dunes", x, 0, int(SUD.searchsorted(PIED)))
        self._nappe("Sables", x, int(SUD.searchsorted(PIED)), int(SUD.searchsorted(GORGE)))
        self._nappe("Talweg", x, int(SUD.searchsorted(GORGE)), len(SUD)-1)
        self.appuis = self.lot("AppuisOued","Contacts")
        gres_ouest.installer(self)
        citerne_ouest.installer(self)
        aqueduc_002.installer(self)
        aqueduc_002.affleurements(self)
        gres_ouest.bords(self)
        import col_002
        import arche_ouest
        col_002.installer(self)
        arche_ouest.installer(self)
        self.plan["tables_col"]=[list(t) for t in arche_ouest.sommets(self)]
        self.plan["tables_ouest"]=[list(t) for t in gres_ouest.sommets(self)]
        lots = {k.lower():[finir(o) for nom,o in self.lots.items() if o.faces and nom.startswith("Relief_"+k)]
                for k in ("Dunes","Sables","Talweg")}
        lots["oued"]=[finir(o) for nom,o in self.lots.items() if o.faces and not nom.startswith("Relief_")]
        livrer("Oued","urbus",lots,(-3770,-840,10),158.,("Contacts",))

    def _bord(self):
        import tranche_002
        self.lots.clear()
        mat = preparer()
        finir = self._finition(mat)
        tranche_002.installer(self)
        self.appuis=self.lot("AppuisTranche","Contacts")
        import belvedere_002
        belvedere_002.installer(self)
        lots = {"tranche":[finir(o) for o in self.lots.values() if o.faces]}
        livrer("Tranche","urbus",lots,(0.,0.,48.),5075.,("Contacts",))

    def _jardin(self):
        import voute_002
        import jardin_002
        self.lots.clear()
        mat = preparer()
        finir = self._finition(mat)
        self.appuis = self.lot("AppuisJardin","Contacts")
        voute_002.voute(self)
        voute_002.decor(self)
        jardin_002.installer(self)
        lots = {"jardin":[finir(o) for o in self.lots.values() if o.faces]}
        livrer("Jardin","urbus",lots,(-1400,-4410,48),183.,("Contacts",))

    def _brume(self):
        import foret_blender
        self.lots.clear()
        mat = preparer()
        finir = self._finition(mat)
        self._nappe("Brume", EST[(EST >= LEVANT) & (EST <= 4650)], int(SUD.searchsorted(GORGE)), int(SUD.searchsorted(6800)))
        self._nappe("Delta", EST[(EST >= 3850) & (EST <= 4650)], int(SUD.searchsorted(6800)), len(SUD)-1)
        foret_blender.brume(self)
        absents = set(self.plan["motifs"]) - set(self.modeles)
        assert not absents, absents
        livrer("Brume", "urbus", {"brume": [finir(o) for o in self.lots.values() if o.faces]},
               (2900, -2350, 15), 180., ())

    def _craie(self, ancien=None):
        import craie_blender
        self.lots.clear()
        mat = preparer()
        craie_blender.installer(self)
        if ancien is not None:
            for cle in ("cimes_spire","contour","pistes","fonds","plans_urbus"):
                if self.plan[cle] != ancien[cle]:
                    raise RuntimeError(f"Reconstruction intégrale nécessaire · {cle}")
        objets = [o.finir(mat) for o in self.lots.values() if o.faces]
        livrer("Craie", "urbus", {"craie":objets}, (2889, -2160, 8), 85., ("Contacts",))

    def _mare(self, ancien=None):
        import mare_blender
        self.lots.clear()
        mat = preparer()
        self.appuis = self.lot("AppuisMare", "Contacts")
        mare_blender.installer(self)
        if ancien is not None:
            for cle in ("mare","contour","pistes","fonds","plans_urbus"):
                if self.plan[cle] != ancien[cle]:
                    raise RuntimeError(f"Reconstruction intégrale nécessaire · {cle}")
        objets = [o.finir(mat) for o in self.lots.values() if o.faces]
        livrer("Mare", "urbus", {"mare":objets}, (2470, -3100, 5), 85., ("Contacts",))

    def _taran(self, ancien=None):
        self.lots.clear()
        mat = preparer()
        finir = self._finition(mat)
        self._nappe("Chaussee", EST[(EST>=-1800) & (EST <= LEVANT)], int(SUD.searchsorted(LIMITE_BOIS)), len(SUD)-1)
        self._nappe("Orient", EST[(EST >= LEVANT) & (EST <= 3850)], int(SUD.searchsorted(6800)), len(SUD)-1)
        self.appuis = self.lot("AppuisTaran", "Contacts")
        import taran_blender
        taran_blender.installer(self)
        if ancien is None:
            absents = set(self.plan["motifs"]) - set(self.modeles)
            assert not absents, absents
        else:
            for cle in ("taran","contour","pistes","fonds","plans_urbus"):
                if self.plan[cle]!=ancien[cle]:
                    raise RuntimeError(f"Reconstruction intégrale nécessaire · {cle}")
            for cle, valeurs in self.plan["motifs"].items():
                if valeurs != ancien["motifs"][cle][-len(valeurs):]:
                    raise RuntimeError(f"Les poses de {cle} ont changé. Refaire le plateau.")
            masques=self.plan["masques"]
            if not masques or masques!=ancien["masques"][-len(masques):]:
                raise RuntimeError("Les masques ont changé. Refaire le plateau.")
        lots = {
            "chaussee": [finir(o) for k,o in self.lots.items() if o.faces and k.startswith("Relief_")],
            "taran": [finir(o) for k,o in self.lots.items() if o.faces and not k.startswith("Relief_")],
        }
        livrer("Taran", "urbus", lots, (160, -3930, 15), 115., ("Contacts",))


if __name__ == "__main__":
    atelier = Urbus()
    if "--terrasses-seules" in sys.argv:
        racine = Path(sys.argv[sys.argv.index("--") + 1])
        if "--jalon-terrasses" in sys.argv:
            jalon = Path(sys.argv[sys.argv.index("--jalon-terrasses")+1])
            avant, formes = json.loads(jalon.read_text(encoding="utf-8"))
        else:
            avant = json.loads((racine/"jeu/monde/urbus.json").read_text(encoding="utf-8"))
            formes = list(avant["motifs"])
        for k in ("contour","pistes","fonds","verger","sources","falun","oued","confins","jardin","belvedere","craie","plans_urbus"):
            if avant[k] != atelier.plan[k]:
                raise RuntimeError(f"Reconstruction intégrale nécessaire · {k}")
        atelier.modeles = {k:None for k in formes}
        avant["motifs"] = defaultdict(list,{k:avant["motifs"][k][:n] for k,n in avant["avant_terrasses"].items()})
        atelier.plan = avant
        atelier._terrasses()
        atelier._oued()
        atelier._jardin()
        atelier._bord()
        atelier._registre(racine)
    elif "--craie-seule" in sys.argv:
        racine = Path(sys.argv[sys.argv.index("--") + 1])
        registre = racine/"jeu/monde/urbus.json"
        avant = json.loads(registre.read_text(encoding="utf-8"))
        atelier._craie(avant)
        produire_contacts(racine)
        # Seule la hauteur d'eau peut varier sans modifier la carte.
        for a,b in zip(avant["craie"],atelier.plan["craie"],strict=True):
            if a["bord"] != b["bord"] or a["centre"] != b["centre"]:
                raise RuntimeError("Reconstruction intégrale nécessaire · rives")
            a["eau"] = b["eau"]
        registre.write_text(json.dumps(avant,ensure_ascii=False,separators=(",",":"))+"\n", encoding="utf-8")
    elif "--mare-seule" in sys.argv:
        racine = Path(sys.argv[sys.argv.index("--") + 1])
        atelier._mare(json.loads((racine/"jeu/monde/urbus.json").read_text(encoding="utf-8")))
        produire_contacts(racine)
    elif "--taran-seul" in sys.argv:
        racine = Path(sys.argv[sys.argv.index("--") + 1])
        atelier._taran(json.loads((racine/"jeu/monde/urbus.json").read_text(encoding="utf-8")))
        produire_contacts(racine)
    else:
        atelier.generer()
