"""Côté intérieur d'un tableau de façade. Même percement vu dans les deux sens."""

from dataclasses import dataclass, replace
from math import cos, sin, pi, atan2
from maillage import CHAUX, BOIS, GRÈS, LAITON, melange
from mobilier_interieur import NOYER, OR, BRONZE
from charpente_logis import Baie, mur, point, retombe
from bati_tilleul import baie


def emboiture(m, r, h, arc, bois, ton, ep, chaux):
    j = ep * 0.5 + 0.057
    y = h - arc
    for s in (-1, 1):
        m.taille_douce((s * (r + 0.06), y * 0.5, j), (0.144, y + 0.036, 0.123), bois, BOIS, coupe=0.012)
        for t in (0.056, y - 0.048):
            m.taille_douce((s * (r + 0.06), t, j + 0.026), (0.183, 0.092, 0.146), ton, BOIS, coupe=0.008)
            m.disque(s * (r + 0.06), t, j + 0.106, 0.027, BRONZE, LAITON, 10, 0.014)
    if arc > 0.06:
        m.arc(0, y, j, r - 0.008, 0.151, 0.117, bois, BOIS, arc / r, segments=22)
        m.arc(0, y, j + 0.048, r + 0.015, 0.026, 0.057, ton, BOIS, arc / r, segments=22)
        # Fermer le haut du tableau entre l'arc et les deux coins du rectangle.
        for i in range(24):
            u, v = pi * i / 24, pi * (i + 1) / 24
            a, b = r * cos(u), r * cos(v)
            p, q = y + arc * sin(u), y + arc * sin(v)
            vrai = ep * 0.5
            m.face([(a, p, vrai), (a, h + 0.002, vrai), (b, h + 0.002, vrai), (b, q, vrai)], chaux, CHAUX)
        m.taille_douce((0, h + 0.016, j), (0.183, 0.152, 0.162), ton, BOIS, coupe=0.017)
    else:
        m.taille_douce((0, h + 0.056, j), (2 * r + 0.285, 0.137, 0.134), bois, BOIS, coupe=0.01)
        m.bloc((0, h + 0.067, j + 0.066), (2 * r + 0.281, 0.024, 0.021), ton, BOIS)


def ouvrant(m, f, ep, rideau, chaux):
    """Le dormant laisse voir le bourg. Les portes reprennent la découpe et les deux poignées extérieures."""
    w, h = f.w, f.h
    r = w * 0.5
    bois = f.bois
    clair = melange(bois, 1.36)
    y = h - f.fleche
    j = ep * 0.5 + 0.061
    if f.porte:
        baie(m, 0, 0, 0.019, w, h, f.fleche, f.fond, f.bois, True, f.paire, f.bandeau)
        emboiture(m, r, h, f.fleche, bois, clair, ep, chaux)
        for s in (-1, 1):
            for t in (0.31, y - 0.297):
                m.taille_douce((s * r * 0.711, t, 0.112), (0.52 * r, 0.09, 0.055), "554338", LAITON, coupe=0.011)
                for k in (0.518, 0.819):
                    m.disque(s * r * k, t, 0.146, 0.016, BRONZE, LAITON, n=8, h=0.014)
            if f.paire:
                m.taille_douce(
                    (s * r * 0.57, 0.573, 0.081),
                    (0.59 * r, 0.33, 0.041),
                    melange(f.fond, 0.82),
                    BOIS,
                    coupe=0.012,
                )
                for k in (-1, 1):
                    m.bloc((s * r * 0.57, 0.573 + k * 0.162, 0.109), (0.59 * r, 0.022, 0.021), clair, BOIS)
        return
    if w > 0.708:
        emboiture(m, r, h, f.fleche, bois, clair, ep, chaux)
    else:
        for s in (-1, 1):
            m.bloc((s * r, y * 0.5, 0.014), (0.069, y + 0.046, ep + 0.051), bois, BOIS)
        if f.fleche > 0.044:
            m.arc(0, y, 0.024, r - 0.022, 0.061, ep, bois, BOIS, f.fleche / r, segments=17)
        m.taille_douce((0, h + 0.018, 0.057), (w + 0.103, 0.073, ep), clair, BOIS, coupe=0.009)
    for s in (-1, 1):
        m.bloc((s * (r - 0.014), y * 0.5, 0.013), (0.058, y, 0.109), bois, BOIS)
    m.bloc((0, 0.027, 0.014), (w, 0.052, 0.095), bois, BOIS)
    m.bloc((0, y - 0.021, 0.019), (w, 0.045, 0.086), bois, BOIS)
    if f.fleche > 0.06:
        m.arc(0, y, 0.023, r - 0.041, 0.051, 0.098, bois, BOIS, f.fleche / r, segments=18)
        if f.fleche > 0.27:
            for i in (1, 2, 3):
                a = pi * i / 4
                m.poutre((0, y, 0.02), (r * cos(a), y + f.fleche * sin(a), 0.02), 0.023, clair, BOIS)
            m.disque(0, y, 0.055, 0.077, BRONZE, LAITON, 14, 0.034)
    # Battants et verrous. Quatre carreaux comme à l'extérieur.
    m.bloc((0, y * 0.5, 0.04), (0.042, y, 0.06), bois, BOIS)
    m.bloc((0, y * 0.51, 0.034), (w, 0.039, 0.049), bois, BOIS)
    m.bloc((0, y * 0.425, 0.085), (0.055, 0.108, 0.031), BRONZE, LAITON)
    m.fut((0, y * 0.457, 0.104), (0.063, y * 0.404, 0.128), 0.014, 0.011, OR, LAITON, 8)
    m.taille_douce((0, -0.038, 0.052), (w + 0.183, 0.085, ep + 0.239), "c8ae8c", GRÈS, coupe=0.011)
    m.bloc((0, -0.095, j), (w + 0.091, 0.039, 0.123), bois, BOIS)
    if rideau:
        m.fut(
            (-r - 0.286, h + 0.154, j + 0.134), (r + 0.286, h + 0.154, j + 0.134), 0.018, 0.018, NOYER, BOIS, 10
        )
        for s in (-1, 1):
            m.boule((s * (r + 0.292), h + 0.154, j + 0.134), (0.036, 0.036, 0.036), OR, LAITON, 10, 5)
            for i in range(5):
                m.bloc((s * (r - 0.064 + i * 0.078), h + 0.117, j + 0.133), (0.031, 0.134, 0.025), rideau, BOIS)
            retombe(m, (r + 0.071) * s, -0.198, 0.455, h + 0.31, rideau, s, passe=j + 0.157)


@dataclass(frozen=True)
class Tableau(Baie):
    jour: object = None
    drap: str = ""
    chaux: str = "e9c995"

    def poser(self, d, origine, a, ep):
        d.serie(
            self.modele, point(origine, a, self.u, self.bas, 0), a, ouvrant, self.jour, ep, self.drap, self.chaux
        )


class Parements:
    """Rapprocher chaque baie d'une seule paroi. Détecter les doublons, oublis et croisements de plancher."""

    def __init__(self, d, jours):
        self.d = d
        self.jours = jours
        self.pris = set()
        self.registre = {}

    def paroi(
        self,
        debut,
        fin,
        bas,
        sommet,
        teinte,
        *,
        bois="715039",
        lambris=0.716,
        drap="",
        ep=0.248,
        retrait=0.385,
        lisse=True,
    ):
        x, z = (debut[0] + fin[0]) * 0.5, (debut[1] + fin[1]) * 0.5
        a = atan2(fin[1] - debut[1], fin[0] - debut[0])
        c, s = cos(a), sin(a)
        w = (fin[0] - debut[0]) * c + (fin[1] - debut[1]) * s
        baies = []
        for i, f in enumerate(self.jours):
            u = (f.x - x) * c + (f.z - z) * s
            if (
                abs(u) > w * 0.5
                or cos(f.angle - a) > -0.9999
                or abs(-(f.x - x) * s + (f.z - z) * c) > retrait
                or f.haut <= bas
                or f.bas >= sommet
            ):
                continue
            if i in self.pris:
                raise ValueError(f"Baie en double {f}")
            self.pris.add(i)
            tissu = drap if not f.porte and f.w > 0.76 and f.bas > bas + 0.35 and f.haut < sommet - 0.36 else ""
            traits = (
                f.w,
                f.h,
                f.fleche,
                f.fond,
                f.bois,
                f.porte,
                f.paire,
                f.bandeau,
                tissu,
                ep,
                teinte if f.fleche > 0.06 else "",
            )
            mod = self.registre.setdefault(traits, "Tableau" + str(len(self.registre)))
            baies.append(
                Tableau(
                    u,
                    f.w,
                    f.bas + 0.5 * f.h - bas,
                    f.h,
                    "seuil" if f.porte else "vue",
                    mod,
                    f.bois,
                    f,
                    tissu,
                    teinte,
                )
            )
            if not f.porte:
                lambris = min(lambris, max(0.0, f.bas - bas - 0.138))
        # Couper entre les étages, jamais au milieu d'un percement. Une
        # fenêtre d'imposte et celle de sa chambre peuvent partager un axe.
        niveaux = [0.0]
        dernier = -1.0
        for f in sorted(baies, key=lambda f: f.bas):
            if dernier >= 0 and f.bas > dernier + 0.003:
                niveaux.append((f.bas + dernier) * 0.5)
            dernier = max(dernier, f.haut)
        niveaux.append(sommet - bas)
        for k, (u, v) in enumerate(zip(niveaux, niveaux[1:])):
            rang = [replace(f, y=f.y - u) for f in baies if u <= f.y < v]
            mur(
                self.d,
                x,
                z,
                w,
                v - u,
                y=bas + u,
                a=a,
                baies=rang,
                ton=teinte,
                bois=bois,
                lambris=lambris if not k and lambris > 0.19 else 0.0,
                ep=ep,
                lisse=lisse and k == len(niveaux) - 2,
            )

    def verifier(self, limite):
        oublis = [f for i, f in enumerate(self.jours) if i not in self.pris and f.bas < limite]
        if oublis:
            raise ValueError(f"Jours disparus en {self.d.plan['nom']} · {oublis}")
        print(self.d.plan["nom"], len(self.pris), "tableaux mesurés,", len(self.registre), "dessins")
