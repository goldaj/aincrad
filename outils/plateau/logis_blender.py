"""Les dix bâtiments d'Horunka. Les perrons et les feuillages restent dans le village."""

import json
from math import atan2, ceil, cos, hypot, pi, sin
from pathlib import Path
import random
import sys

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ensembles_blender import ROOT, preparer, livrer
from maisons import maison, CHEVRON, NOYER, CHENE, BOIS_BLOND, LIN, OR
from maillage import Lot, X, Y, Z, V, BLOC, BOIS, CHAUX, GRAVURE, GRÈS, LAITON, ÉTOFFE, melange
from mobilier_logis import amenager, MIEL
from maisons_village import completer

SEUIL = 0.45
LIEUX = {
    "restaurant": ("Restaurant", "Salle du pommier", "Salon de la terrasse", "a3432e"),
    "logement": ("Logement du sud-est", "Foyer du sud-est", "Chambre et herbiers", "96584d"),
    "armes-h": ("Boutique d’armes", "Armurerie d’Horunka", "", "325579"),
    "etable": ("Petite étable", "Stalles et fenil", "", "ac7744"),
    "maison-ouest": ("Maison de l’ouest", "Atelier de poterie", "", "267780"),
    "maison-sud": ("Maison du sud", "Fournil des champs", "Chambre du meunier", "8a5033"),
    "maison-verger": ("Maison du verger", "Pressoir du verger", "", "749047"),
    "maison-est": ("Maison de l’est", "Atelier de tissage", "Chambre et grenier", "8d4351"),
    "objets-h": ("Boutique d’objets", "Comptoir des guides", "Réserve et écritoire", "24747a"),
    "auberge-h": ("Auberge", "Salle commune", "Chambres des voyageurs", "346458"),
}


class Logis:
    """Conserver les pivots, le sol et toutes les travées du modèle d'origine."""

    def __init__(self, plan):
        self.plan = plan
        self.id = plan["id"]
        self.nom, self.bas, self.haut, self.ton = LIEUX[self.id]
        x, z, w, d, self.angle = plan["plan"]
        self.centre = (x, plan["sol"], z)
        self.a, self.b = w / 2 - 0.62, d / 2 - plan.get("retrait", 0.68)
        self.e = plan["egout"]
        self.f = plan["facade"]
        if self.f < 0:
            self.angle += pi
        assert bool(self.haut) == (self.e > 5.5)
        self.etage = self.e * 0.51 + 0.155 if self.haut else self.e
        self.porte = 1.65 if plan["type"] in ("maison", "logement") else 2.3
        self.double = self.porte > 2.0 or self.id in ("maison-sud", "logement")
        self.demi_volee, self.axe = 0.0, 0.0
        self.rng = random.Random("Logis/" + self.id)
        self.trous = {(flanc, f): [] for f in (-1, 1) for flanc in (False, True)}
        self.trous[(False, self.f)].append((0, self.porte / 2, SEUIL, 2.81))
        self.formes, self.feux = [], []
        self.atre = []
        self.salles = self.lot("Pieces")
        self.vitres = self.lot("Verre")
        self.ombres = self.lot("Contacts")
        self.meubles = self.lot("Meubles")
        gauche = self.lot("Gauche")
        self.battants = {-self.f: gauche, self.f: self.lot("Droite") if self.double else gauche}

    def lot(self, nom):
        return Lot(nom + "_" + self.id, self.centre, self.angle, self.nom)

    def collision(self, p, taille, couche=2, pente=0.0, angle=0.0):
        assert min(taille) > 0
        self.formes.append([round(x, 5) for x in (*p, *taille, couche, pente, angle)])

    def lumiere(self, p, couleur, portee, energie):
        self.feux.append([*(round(x, 4) for x in p), couleur, portee, energie])

    def fenetre(self, m, p, f, flanc=False):
        n = X * f if flanc else Z * f
        u = Y.cross(n)
        r = 0.453 if flanc else 0.535
        self.trous[flanc, f].append((p.dot(u), r, p.y - 0.66, p.y + 0.66))
        axes = (u, Y, n)
        for t in (-1, 1):
            m.bloc(p + n * 0.052 + u * t * (r + 0.065), (0.13, 1.63, 0.14), NOYER, BOIS, axes)
            m.bloc(p + n * 0.052 + Y * t * 0.737, (2 * r, 0.154, 0.14), NOYER, BOIS, axes)
            m.bloc(p - n * 0.206 + u * t * (r + 0.033), (0.078, 1.43, 0.134), CHENE, GRAVURE, axes)
            m.bloc(p - n * 0.206 + Y * t * 0.687, (2 * r + 0.23, 0.079, 0.216), BOIS_BLOND, BOIS, axes)
        self.vitres.bloc(p + n * 0.142, (2 * r, 1.32, 0.008), LIN, axes=axes)
        # La feuillure côté pièce rejoint la traverse extérieure à travers l'épaisseur du mur.
        m.bloc(p - n * 0.101, (0.035, 1.321, 0.066), BOIS_BLOND, GRAVURE, axes)
        m.bloc(p - n * 0.101 + Y * 0.121, (2 * r, 0.038, 0.066), BOIS_BLOND, GRAVURE, axes)
        m.bloc(p - n * 0.156 + Y * 0.092, (0.114, 0.035, 0.038), OR, LAITON, axes)
        # Tringle et plis froncés côté pièce. Le bord laisse la vue sur le village.
        if not flanc and f == self.f:
            q = p - n * 0.348
            self.salles.fut(q + 0.84 * Y - u * 0.91, q + 0.84 * Y + u * 0.91, 0.023, 0.023, NOYER, BOIS)
            for s in (-1, 1):
                self.salles.boule(q + 0.84 * Y + u * s * 0.92, (0.054,) * 3, OR, LAITON)
                for i in range(7):
                    haut = q + u * s * (0.374 + 0.062 * i) + n * 0.042 * (i % 2) + 0.832 * Y
                    bas = q + u * s * (0.523 + 0.044 * i) + n * 0.033 * (i % 2) - 0.781 * Y
                    pli = haut.lerp(bas, 0.68) + u * s * (0.114 - 0.008 * i)
                    teinte = melange(self.ton, 1.58 if i % 2 else 1.16)
                    self.salles.poutre(haut, pli, 0.061, teinte, ÉTOFFE, 0.076)
                    self.salles.poutre(pli, bas, 0.053, teinte, ÉTOFFE, 0.064)
                    self.salles.boule(pli, (0.057, 0.039, 0.059), OR, LAITON)

    def arcade(self, m, p, f, r, haut, montee):
        """Évider l'imposte suivant les mêmes quatorze segments que sa menuiserie."""
        n = Z * f
        self.trous[False, f].append((p.x * f, r, p.y, p.y + haut + montee))
        c = p + haut * Y
        # Quarts de voûte raccordés au rectangle, épaisseur de l'enduit et vitrage.
        arc = [c + X * f * r * cos(pi * i / 14) + Y * montee * sin(pi * i / 14) for i in range(15)]
        for a, b in zip(arc, arc[1:]):
            bord = [a, b]
            for q in (b, a):
                if q.y < c.y + montee - 1e-4:
                    bord.append(q + Y * (c.y + montee - q.y))
            m.face(bord, "ffecc9", CHAUX)
            m.face([q - n * 0.2 for q in reversed(bord)], "ffecc9", CHAUX)
            m.face([b, a, a - n * 0.2, b - n * 0.2], CHENE, BOIS)
            m.poutre(a - n * 0.2, b - n * 0.2, 0.093, NOYER, GRAVURE)
        for s in (-1, 1):
            m.bloc(p + X * s * r + Y * (haut / 2) - n * 0.2, (0.117, haut, 0.153), NOYER, BOIS)
        m.bloc(p - n * 0.19, (r * 2 + 0.29, 0.091, 0.295), CHENE, BOIS)
        self.vitres.face([q + n * 0.131 for q in (p - X * f * r, p + X * f * r, *arc)], LIN)

    def lambris(self, u, n, distance, largeur, flanc, trous):
        """Araser les panneaux au droit des baies, sans masquer les fenêtres basses."""
        m = self.salles
        axes = (u, Y, n)
        champs = 4 if flanc else 7 if self.a > 8.5 else 5
        paroi = n * (distance - 0.2)

        def planche(x, y, z, w, h, d, c, mat=BOIS):
            m.bloc(paroi + x * u + y * Y - z * n, (w, h, d), c, mat, axes)

        for sol in [SEUIL, self.etage] if self.haut else [SEUIL]:
            plafond = self.etage if sol == SEUIL else self.e
            ton = {
                "restaurant": "914d35",
                "auberge-h": "794028",
                "objets-h": "79513d",
                "armes-h": "4e3c39",
                "maison-ouest": "9b6343",
                "logement": "b47c51",
            }.get(self.id, "905136")
            bas = sol + 0.223
            haut = sol + (0.829 if self.id in ("armes-h", "auberge-h", "restaurant") else 0.694)
            h = plafond - sol
            # Le bord du panneau se cale sous l'appui ou au nu du jambage.
            jours = [
                (x - r - 0.122, x + r + 0.122, max(bas, min(haut, y - 0.137)))
                for x, r, y, t in trous
                if t > bas and y < haut + 0.137
            ]
            bords = sorted({-largeur + 0.08, largeur - 0.08} | {t for jour in jours for t in jour[:2]})
            for a, b in zip(bords, bords[1:]):
                milieu = (a + b) / 2
                top = min([haut] + [t for gauche, droite, t in jours if gauche < milieu < droite])
                if top <= bas + 0.128 or self.id == "etable":
                    continue
                w = b - a
                planche(milieu, (top + bas) / 2, 0.019, w, top - bas, 0.05, ton)
                planche(milieu, top - 0.036, 0.045, w, 0.067, 0.097, CHENE, GRAVURE)
                planche(milieu, top - 0.079, 0.058, w, 0.017, 0.024, self.ton if sol == SEUIL else MIEL)
                nombre = max(1, round(w / 0.716))
                for i in range(nombre):
                    x = a + (i + 0.5) * w / nombre
                    planche(
                        x,
                        (bas + top - 0.078) / 2,
                        0.052,
                        w / nombre - 0.047,
                        top - bas - 0.119,
                        0.021,
                        melange(ton, 1.18 if i % 2 else 1.058),
                    )
            for i in range(champs + 1):
                x = (2 * largeur - 0.16) * (i / champs - 0.5)
                if any(abs(x - c) < r + 0.13 and t > sol + 0.241 and y < plafond for c, r, y, t in trous):
                    continue
                planche(x, sol + h / 2, 0.055, 0.139, h, 0.131, NOYER)
                planche(x, sol + h / 2, 0.12, 0.064, h, 0.019, CHENE, GRAVURE)
                for k in (0.222, h - 0.294):
                    planche(x, sol + k, 0.063, 0.177, 0.104, 0.159, MIEL, GRAVURE)
                if i in (0, champs):
                    continue
                for s in (-1, 1):
                    q = paroi + u * x - n * 0.069 + Y * (plafond - 0.259)
                    if any(
                        abs(x + 0.282 * s - c) < r + 0.338 and t > plafond - 0.771 and y < plafond
                        for c, r, y, t in trous
                    ):
                        continue
                    m.poutre(q - Y * 0.525, q + u * s * 0.574, 0.113, CHENE, BOIS)
            planche(0, plafond - 0.189, 0.048, 2 * largeur, 0.113, 0.123, NOYER, GRAVURE)

    def mur(self, m, flanc, f, enduit):
        """Diviser le mur aux montants. La paroi physique continue protège les fenêtres."""
        n = f * (X if flanc else Z)
        u = Y.cross(n)
        axes = (u, Y, n)
        largeur, distance = (self.b - 0.2, self.a) if flanc else (self.a, self.b)
        trous = self.trous[flanc, f]
        cotes = sorted({-largeur, largeur} | {x + k * r for x, r, _, _ in trous for k in (-1, 1)})
        for a, b in zip(cotes, cotes[1:]):
            x = (a + b) / 2
            bornes = [0.0, self.e]
            for milieu, demi, bas, haut in trous:
                if abs(x - milieu) < demi:
                    bornes.extend([bas, haut])
            bornes.sort()
            for y, h in zip(bornes[::2], bornes[1::2]):
                if h - y > 0.0001 and b - a > 0.0001:
                    m.bloc(
                        u * x + n * (distance - 0.1) + Y * ((h + y) / 2),
                        (b - a, h - y, 0.2),
                        enduit,
                        BOIS if self.id == "etable" else CHAUX,
                        axes,
                    )
        # Solin, lisses et plinthe intérieure arrêtés aux jambages.
        for h, ep, saillie, ton, mat in self.bandeaux:
            ouverture = self.porte / 2 if not flanc and f == self.f and h < 2.81 else 0.0
            spans = [(-largeur, -ouverture), (ouverture, largeur)] if ouverture else [(-largeur, largeur)]
            for a, b in spans:
                m.bloc(
                    n * (distance + saillie / 2) + u * ((a + b) / 2) + Y * h,
                    (b - a, ep, saillie),
                    ton,
                    mat,
                    axes,
                )
        debut = self.porte / 2 if not flanc and f == self.f else 0.0
        for a, b in [(-largeur, -debut), (debut, largeur)] if debut else [(-largeur, largeur)]:
            p = n * (distance - 0.1) + u * ((a + b) / 2)
            self.collision(p + Y * (self.e / 2), (0.31, self.e, b - a) if flanc else (b - a, self.e, 0.31))
            for sol in [SEUIL, self.etage] if self.haut else [SEUIL]:
                self.salles.bloc(p - n * 0.116 + Y * (sol + 0.102), (b - a, 0.204, 0.073), NOYER, BOIS, axes)
                self.salles.bloc(p - n * 0.134 + Y * (sol + 0.21), (b - a, 0.044, 0.087), CHENE, BOIS, axes)
        self.lambris(u, n, distance, largeur, flanc, trous)
        if debut:
            self.collision((0, (self.e + 2.81) / 2, self.b * f), (self.porte, self.e - 2.81, 0.45))

    def menuiserie(self, m):
        # Tenon, loquet intérieur et panneaux du revers suivent le gond extérieur.
        double = self.double
        w = self.porte / 2 if double else self.porte
        for s in (-1, 1):
            m.bloc((s * (self.porte / 2 + 0.086), 1.59, self.b - 0.037), (0.193, 2.58, 0.486), NOYER, BOIS)
            m.bloc((s * (self.porte / 2 + 0.114), 1.59, self.b - 0.252), (0.109, 2.59, 0.115), CHENE, GRAVURE)
            if s > 0 and not double:
                continue
            l = self.battants[s]
            o = V((s * w / 2 if double else 0.0, 0, self.b + 0.212))
            l.bloc(o + 1.63 * Y, (w - 0.012, 2.353, 0.041), NOYER, BOIS)
            for i in (-1, 1):
                l.bloc(o + 1.63 * Y + i * X * (w / 2 - 0.09), (0.123, 2.326, 0.076), CHENE, BOIS)
            for h in (0.597, 1.46, 2.666):
                l.bloc(o + Y * h - Z * 0.024, (w - 0.092, 0.135, 0.096), CHENE, GRAVURE)
            for h, taille in ((1.02, 0.636), (2.058, 0.977)):
                l.taille_douce(o + Y * h - Z * 0.012, (w - 0.34, taille, 0.08), self.ton, BOIS)
                l.taille_douce(o + Y * h - Z * 0.052, (w - 0.416, taille - 0.081, 0.024), NOYER, BOIS)
            q = o - s * X * (w / 2 - 0.184) + Y * 1.488 - Z * 0.092
            l.fut(q + 0.05 * Z, q - 0.037 * Z, 0.09, 0.05, OR, LAITON, 12)
            l.boule(q - 0.066 * Z, (0.078,) * 3, OR, LAITON, 12, 6)
            for k in (-1, 1):
                for h in (0.597, 2.666):
                    p = o + X * (w / 2 - 0.121) * k + Y * h - Z * 0.082
                    l.fut(p + Z * 0.019, p - Z * 0.018, 0.033, 0.027, OR, LAITON, 8)
            # Petit écu et losange gravé sur le panneau du haut.
            c = o + Y * 2.045 - Z * 0.066
            l.fut(c, c - Z * 0.017, 0.137, 0.129, self.ton, BOIS, 8)
            for i in range(4):
                t = pi * i / 2
                l.poutre(c - Z * 0.024, c - Z * 0.024 + (X * cos(t) + Y * sin(t)) * 0.113, 0.019, OR, LAITON)
        m.bloc((0, 2.894, self.b - 0.05), (self.porte + 0.485, 0.181, 0.501), CHENE, GRAVURE)
        m.bloc((0, SEUIL - 0.057, self.b + 0.016), (self.porte + 0.091, 0.113, 0.437), "e1c49f", GRÈS)
        self.collision((0, SEUIL - 0.068, self.b + 0.017), (self.porte, 0.136, 0.419), 4)
        # Les trois dalles restent visibles. Relier leur ligne de foulée par un
        # plan continu jusque sous le sol afin de ne pas perdre l'appui en sortie.
        large = self.porte + 0.88
        self.collision((0, SEUIL / 2, self.b + 0.298), (large, SEUIL, 0.225))
        run, rise = 1.147, SEUIL + 0.033
        pente = atan2(rise, run)
        self.collision(
            (0, SEUIL - rise / 2 - cos(pente) * 0.064, self.b + 0.41 + run / 2 - sin(pente) * 0.064),
            (hypot(rise, run), 0.128, large),
            2,
            pente,
            -pi / 2,
        )

    def plancher(self, x0, x1, z0, z1, h, plafond=False):
        m = self.salles
        largeur, profondeur = x1 - x0, z1 - z0
        p = V(((x1 + x0) / 2, h, (z1 + z0) / 2))
        m.bloc(p - 0.086 * Y, (largeur, 0.132, profondeur), NOYER, BOIS)
        self.collision(p - 0.077 * Y, (largeur, 0.154, profondeur), 2 if plafond else 4)
        rangs = ceil(profondeur / 0.254)
        for j in range(rangs):
            z = z0 + (j + 0.5) * profondeur / rangs
            x = x0
            while x < x1 - 1e-4:
                fin = x + self.rng.uniform(1.58 if x == x0 else 2.57, 4.23)
                if x1 - fin < 0.8:
                    fin = x1
                ton = melange("ba7d50" if self.id != "maison-est" else "cf935f", self.rng.uniform(0.82, 1.15))
                m.taille_douce(
                    ((x + fin) / 2, h - 0.026, z),
                    (fin - x - 0.003, 0.052, profondeur / rangs - 0.004),
                    ton,
                    BOIS,
                    k=0,
                    coupe=0.005,
                )
                x = fin
        if h <= SEUIL:
            return
        n = ceil(largeur / 2.44)
        for i in range(n):
            x = x0 + (i + 0.5) * largeur / n
            m.taille_douce((x, h - 0.208, p.z), (0.168, 0.128, profondeur), CHEVRON, BOIS, k=2, coupe=0.018)
            for z in (z0, z1):
                # Contrefiche uniquement si la panne porte effectivement sur le mur.
                if abs(z) < self.b - 0.3:
                    continue
                signe = 1 if z < 0 else -1
                m.poutre(
                    (x, h - 0.66, z + signe * 0.054), (x, h - 0.237, z + signe * 0.572), 0.127, CHENE, BOIS
                )

    def rampe(self, p, q):
        m = self.salles
        n = ceil((q - p).length / 0.311)
        for i in range(n + 1):
            o = p.lerp(q, i / n)
            if i in (0, n):
                m.taille_douce(o + 0.46 * Y, (0.149, 1.055, 0.149), CHENE, GRAVURE)
                m.boule(o + 1.037 * Y, (0.092, 0.104, 0.092), BOIS_BLOND, BOIS, 9, 5)
                for h in (0.174, 0.804, 0.941):
                    m.taille_douce(
                        o + Y * h,
                        (0.171, 0.049, 0.171),
                        OR if h > 0.9 else NOYER,
                        LAITON if h > 0.9 else BOIS,
                    )
            else:
                m.fut(o, o + Y * 0.93, 0.036, 0.033, CHENE, BOIS, 7)
                for h in (0.174, 0.718):
                    m.fut(o + Y * h, o + Y * (h + 0.09), 0.061, 0.037, BOIS_BLOND, BOIS, 7)
        for h, ep, c in ((0.09, 0.096, NOYER), (0.89, 0.069, NOYER), (0.952, 0.106, CHENE)):
            m.poutre(p + Y * h, q + Y * h, ep, c, BOIS)
        self.collision(
            (p + q) / 2 + 0.46 * Y, (abs(q.x - p.x) + 0.123, abs(q.y - p.y) + 1.0, abs(q.z - p.z) + 0.123)
        )

    def escalier(self):
        m = self.salles
        hauteur = self.etage - SEUIL
        marches = ceil(hauteur / 0.171)
        giron = 0.282
        pas = hauteur / marches
        x = self.demi_volee = giron * marches / 2
        z = self.axe = -self.b + 1.272
        cote = z + 0.934
        self.plancher(-self.a + 0.18, self.a - 0.18, cote, self.b - 0.18, self.etage)
        for a, b in ((-self.a + 0.18, -x), (x, self.a - 0.18)):
            self.plancher(a, b, -self.b + 0.18, cote, self.etage)
        for i in range(marches):
            u, h = -x + (i + 0.5) * giron, SEUIL + (i + 1) * pas
            m.bloc(
                (u, h - 0.039, z),
                (giron + 0.009, 0.078, 1.829),
                melange(CHENE, self.rng.uniform(1.0, 1.24)),
                BOIS,
            )
            m.bloc((u - giron / 2 + 0.021, h - 0.1, z), (0.058, 0.147, 1.815), NOYER, BOIS)
            m.taille_douce(
                (u - giron / 2, h - 0.025, z), (0.052, 0.053, 1.824), BOIS_BLOND, BOIS, k=2, coupe=0.009
            )
            # Placard lambrissé fermé sous le limon.
            if i:
                m.bloc(
                    (u, (h + SEUIL - 0.116) / 2, z), (giron - 0.004, h - SEUIL - 0.116, 1.78), CHEVRON, BOIS
                )
        p, q = V((-x, SEUIL, z)), V((x, self.etage, z))
        for dz in (-0.879, 0.879):
            m.poutre(p + dz * Z, q + dz * Z, 0.151, NOYER, BOIS)
        self.rampe(p + 0.879 * Z, q + 0.879 * Z)
        self.rampe(V((-x, self.etage, cote + 0.059)), V((x, self.etage, cote + 0.059)))
        self.rampe(V((-x - 0.085, self.etage, -self.b + 0.295)), V((-x - 0.085, self.etage, cote - 0.101)))
        # La paroi du fond et le limon interdisent de couper par le flanc.
        self.collision((0, (SEUIL + self.etage) / 2, z + 0.894), (2 * x, hauteur, 0.108))
        # Fermer le dessous côté palier, en retrait du nez de la dernière marche.
        self.collision((x + 0.079, (SEUIL + self.etage - 0.179) / 2, z), (0.157, hauteur - 0.179, 1.826))
        pente = atan2(hauteur, 2 * x)
        self.collision(
            (sin(pente) * 0.07, (SEUIL + self.etage) / 2 - cos(pente) * 0.07, z),
            (hypot(hauteur, 2 * x), 0.14, 1.93),
            2,  # Pente ordinaire. Ne pas déclencher l'aide au franchissement des perrons.
            pente,
        )

    def retourner(self, m):
        """Les façades du nord ont les mêmes cotes de circulation dans le repère du visiteur."""
        if self.f > 0:
            return
        # Lot conserve déjà ses points au repère Blender (X, -Z, Y).
        # Tourner le décor existant autour de sa verticale avant de meubler.
        m.angle = self.angle
        for lot in (m, self.vitres, self.salles, *dict.fromkeys(self.battants.values())):
            lot.sommets[:] = [(-x, -y, z) for x, y, z in lot.sommets]
            for i, normales in lot.normales.items():
                lot.normales[i] = [(-x, -y, z) for x, y, z in normales]
        self.battants = {-s: lot for s, lot in self.battants.items()}
        for forme in self.formes:
            forme[0] *= -1
            forme[2] *= -1

    def coque(self, m, enduit, soubassement):
        self.bandeaux = [(0.243, 0.805, 0.162, "dfc6aa", BLOC), (0.064, 0.178, 0.192, "9b8c80", BLOC)]
        for h in [soubassement, self.e - 0.27] + ([self.e * 0.51] if self.haut else []):
            self.bandeaux.extend([(h, 0.198, 0.121, CHEVRON, BOIS), (h + 0.091, 0.046, 0.145, CHENE, BOIS)])
        for flanc, f in self.trous:
            self.mur(m, flanc, f, enduit)
        self.retourner(m)
        self.menuiserie(m)
        self.plancher(-self.a + 0.18, self.a - 0.18, -self.b + 0.18, self.b - 0.18, SEUIL)
        self.plancher(-self.a + 0.18, self.a - 0.18, -self.b + 0.18, self.b - 0.18, self.e, True)
        if self.haut:
            self.escalier()
        if self.id in ("maison-est", "objets-h", "auberge-h"):
            amenager(self)
        completer(self)

    def exporter(self, mats):
        objets = [maison(self.plan, mats, [], self)]
        # Les pierres d'angle, la vigne et les jardinières sont déjà chargées par le village.
        bpy.data.objects.remove(bpy.data.objects["Patine_" + self.id], do_unlink=True)
        for lot in (
            self.salles,
            self.meubles,
            self.vitres,
            self.ombres,
            *dict.fromkeys(self.battants.values()),
        ):
            objets.append(lot.finir(mats))
        fiche = {
            "nom": self.nom,
            "pieces": [self.bas, self.haut],
            "etage": round(self.etage, 4),
            "murs": [self.a, self.b],
            "porte": self.porte,
            "double": self.double,
            "escalier": [round(self.demi_volee, 4), round(self.axe, 4)] if self.haut else [],
            "formes": self.formes,
            "lumieres": self.feux,
            "atre": self.atre,
        }
        return objets, fiche


def produire():
    sortie = Path(sys.argv[sys.argv.index("--") + 1]) if "--" in sys.argv else ROOT
    plans = json.loads((ROOT / "jeu/monde/quartier.json").read_text(encoding="utf-8"))["batis"]
    mats = preparer()
    lots, fiches = {}, {}
    for plan in plans:
        ident = plan["id"]
        if ident not in LIEUX:
            continue
        assert plan["facade"] in (-1, 1)
        lots[ident.replace("-", "_")], fiches[ident] = Logis(plan).exporter(mats)
    assert set(fiches) == set(LIEUX)
    livrer("LogisHorunka", "logis", lots, lots["maison_est"][0].location.copy(), 18.0, masques=())
    fichier = sortie / "jeu/monde/logis.json"
    fichier.parent.mkdir(parents=True, exist_ok=True)
    fichier.write_text(json.dumps(fiches, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    produire()
