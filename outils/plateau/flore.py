"""Plantations du premier plateau à partir du terrain physique et des registres V2.

Les coordonnées d’auteur restent celles du dessin. Les poses écrites sont en
mètres dans le repère Godot d’Horunka. Les pieds, les collisions et les variantes
de distance d’un même arbre partagent **une seule** ligne en mémoire secondaire.
"""
from __future__ import annotations

import argparse
from array import array
from collections import Counter, defaultdict
from copy import copy
from itertools import chain
import csv
import json
from math import cos, sin, tau, floor, hypot, ceil, pi
from pathlib import Path
import random
import struct
import sys
import zlib

import numpy as np

from flore_especes import ARBRES, SOL, RAYONS, HAUTEURS, PEUPLEMENTS
import flore_col
from flore_prairies import (jardins_et_pres, eloigner_des_toits, placettes, carte_parvis,
                            densite_parvis, recentrer, passages_bati)
from terrain import CARTE, CULEES, MONDE, HORUNKA, Terrain, local, voies
from eaux import RUISSEAUX, retirer_affluents
from eperon import sente
from ouvrages import fabriquer as ouvrages

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from atelier3d.commun import scene_assets  # noqa: E402

PAS = 24
SOL0 = len(ARBRES)
ENTETE = struct.Struct("<4s7I")
INDEX = struct.Struct("<3i3I")
GROUPE = struct.Struct("<2I")
GRAINE = 131207
PIEDS = 335.
NOMS = [a.nom for a in ARBRES] + SOL
ROCHERS = tuple(SOL0 + i for i in range(len(RAYONS)))
TEINTES = [tuple((int(a.fronde[k:k + 2], 16) / 255.)**2.2 for k in (0, 2, 4))
           for a in ARBRES] + [(0., 0., 0.)] * len(SOL)


def hasard(x, y, graine=GRAINE):
    """Avalanche arithmétique déterministe, commune à la pose et au resemis local."""
    n = (round(x * 100) * 517613 + round(y * 100) * 28909 + graine * 853) & 0xFFFFFFFF
    n = (n ^ (n >> 15)) * 0x7FEB352D & 0xFFFFFFFF
    return n ^ (n >> 16)


def origine(x, z):
    return floor(x / PAS), floor(z / PAS)


def milieu(x, z, urbain=False):
    """Le vent et les versants déplacent les lisières. Jamais un tirage par ordre de lecture."""
    if urbain:
        if hypot(x - 25, z + 4058) < 70.:
            return "sylve"
        if hypot(x - 240, z + 3083) < 385. or hypot(x - 825, z + 450) < 140.:
            return "vallee"
        if hypot(x - 994, z - 4056) < 200.:
            return "parc"
        return "cite"
    u = x + 39 * sin(.009 * z + .006 * x) + 11 * cos(.114 * x - .044 * z)
    v = z + 31 * sin(.015 * x - .01 * z)
    if ((u - 35) / 636)**2 + ((v + 3700) / 713)**2 < 1:
        return "sylve"
    if ((u + 3060) / 784)**2 + ((v + 664) / 708)**2 < 1:
        return "racines"
    if abs(u) < 627 and v < -1800:
        return "vallee"
    if v < -1510:
        return "hauts"
    if v < -746 and abs(u) < 580:
        return "canyon"
    if u < -1600 and -192 < v < 1415:
        return "ouest"
    if u > 1640 and -1440 < v < 2180:
        return "lacs"
    if u > 570 and v < 1620:
        return "coteaux"
    if abs(u) < 572 and -821 < v < 1373:
        return "rata"
    return "plaine"


def choisir(x, z, graine, urbain):
    # La teinte automnale, la voûte et les fruits jaunes proviennent de L007.
    # Placer les arbres de la corbeille du château à l'écart de ces fruitiers.
    pays = milieu(x, z, urbain)
    if urbain and ((x - 548) / 115)**2 + ((z - 3847) / 74)**2 < 1:
        return 16, "fruitiers"
    if urbain and hypot(x - 825, z + 450) < 113:
        return 17, "medai"
    if urbain and hypot(x - 25, z + 4058) < 18.:
        return 6 + graine % 2, "sylve"
    if urbain and hypot(x - 193, z + 3075) < 9:
        return 14, "tolbana"
    # La régénération se lit par bouquets et non en damier d'individus.
    essences = PEUPLEMENTS[pays]
    semence = graine
    if graine % 5 == 0:
        semence = hasard(floor((x + 8.73 * cos(z * .132)) / 22), floor((z + 6.72 * sin(x * .23)) / 21))
    return essences[(semence >> 9) % len(essences)], pays


class Emprises:
    """Accès, bâtis et obstacles tournés. Le rayon d'une couronne n'est pas celui du fût."""
    def __init__(self, obstacles):
        self.batis = defaultdict(list)
        self.blocs = defaultdict(list)
        self.voies = defaultdict(list)
        self.formes = []
        self.ellipses = []
        for _, x, z, w, h, a in obstacles:
            self.ajouter(x, z, w, h, a)
        # Le plan des ouvrages ouverts ne voyait que les pieds des charpentes.
        self.ajouter(2535., 1098., 10.667, 8.194, .1)
        self.ajouter(-140., 4061., 49., 22., 0.)
        # Les falaises et vestiges sont livrés en mètres locaux, demi-axes
        # compris. Garder les couronnes à l'aplomb des blocs si le pied passe.
        for u, v, rx, rz, a in self.bancs():
            x, z = u + HORUNKA[0], v + HORUNKA[1]
            q = x, z, rx, rz, cos(a), sin(a)
            self.ellipses.append(q)
            for cle in self.secteurs(x, z, x, z, max(rx, rz) + 4):
                self.blocs[cle].append(q)
        # Sur chaque rive garder les deux approches et 5 m dégagés de part
        # et d'autre du tablier, y compris les embarcadères et le jardin.
        self.tabliers = ouvrages()["tabliers"]
        for pont in self.tabliers:
            x,z,a = pont["x"]-2834.,pont["z"]+218.,pont["a"]
            longueur,largeur = pont["longueur"],pont["largeur"]
            souple = (pont["genre"]=="jardin" or pont["nom"].startswith("Boulevard")
                      or pont["nom"] in {"Chataigniers","Joncs","Brumes","TroisArches",
                                         "Chenaux","Hauts","Peche","Barques"})
            self.ajouter(x,z,longueur+10.,largeur+10.,a,gazon=not souple)
            if souple:
                # Seul le gazon bas peut reprendre sur l'accotement. Les
                # semis, les arbres et les pierres gardent les cinq mètres.
                self.formes.append((x,z,longueur*.5+.993,largeur*.5+.622,cos(a),sin(a)))
        from parcs import allees
        from cour_est import obstacles as cour
        from placette import BACS
        for x, z, largeur, epaisseur, _ in BACS:
            self.ajouter(x, z, largeur, epaisseur, 0.)
        for volume in cour():
            self.ajouter(*volume)
        for parc in placettes():
            self.ajouter(*parc, gazon=False)
        jardins = ((pts, largeur, True) for pts, largeur in allees())
        portes = ((pts, 5.6, True) for nom,pts in passages_bati() if nom in ("PNO","PN","PNE"))
        sentier = [(x+HORUNKA[0], z+HORUNKA[1]) for x,z in sente()]
        for points, largeur, _ in chain(voies(), jardins, portes, [(sentier,1.88,False)]):
            for (x, z), (u, v) in zip(points, points[1:]):
                dx, dz = u - x, v - z
                den = dx * dx + dz * dz
                if den <= .0001:
                    continue
                r = largeur * .5
                q = x, z, dx, dz, 1. / den, r
                for cle in self.secteurs(min(u, x), min(v, z), max(u, x), max(v, z), r + 4):
                    self.voies[cle].append(q)

    @staticmethod
    def bancs():
        for relief in ("dalhari.json", "tables.json"):
            donnees = json.loads((MONDE / relief).read_text(encoding="utf-8"))
            yield from donnees["exclusions"]
        # La végétation rase peut rejoindre le pied des aiguilles. Préserver
        # les autres fragments et les plantations indépendantes de Rēzeru.
        bancs = json.loads((MONDE / "rocailles.json").read_text(encoding="utf-8"))
        for _, _, u, v, w, d, h, a, *_ in bancs["lots"]["Eperon"]["pieces"]:
            if h>.09:
                yield u, v, 1.13*w, 1.13*d, a

    @staticmethod
    def secteurs(x0, z0, x1, z1, marge):
        for i in range(floor((x0 - marge) / 18), floor((x1 + marge) / 18) + 1):
            for j in range(floor((z0 - marge) / 18), floor((z1 + marge) / 18) + 1):
                yield i, j

    def ajouter(self, x, z, w, h, angle, gazon=True):
        q = x, z, w * .5, h * .5, cos(angle), sin(angle)
        if gazon:
            self.formes.append(q)
        for cle in self.secteurs(x, z, x, z, .5 * hypot(w, h) + 4):
            self.batis[cle].append(q)

    def gazon(self):
        """Champ de distance au bâti, aux blocs, aux tabliers et à la tour.

        Chaque texel partage le centre de celui du masque du sol. Le retrait
        absorbe les demi-diagonales et le débord de la plante au-delà du pied.
        """
        from terrain import N, NX, NZ, PAS as pas
        couvre = np.full((N, N), 255, dtype="u1")
        large = pas * 1.36
        ronds = [(-83., -4283., 153.5, 0., 1., 0.)]
        for k, (x, z, w, h, c, s) in enumerate(self.ellipses + self.formes + ronds):
            a = (abs(c)*w + abs(s)*h if h else w) + large
            b = (abs(s)*w + abs(c)*h if h else w) + large
            i = max(0, floor((x-a-NX)/pas))
            j = max(0, floor((z-b-NZ)/pas))
            u = min(N, ceil((x+a-NX)/pas))
            v = min(N, ceil((z+b-NZ)/pas))
            if i >= u or j >= v:
                continue
            dx = NX + (np.arange(i, u) + .5) * pas - x
            dz = NZ + (np.arange(j, v)[:, None] + .5) * pas - z
            if k < len(self.ellipses):
                d = (np.hypot((dx*c + dz*s)/w, (dz*c - dx*s)/h) - 1.) * min(w, h)
                # Sur les roches la prairie revient au bord de l'affleurement.
                d += 1.21
            elif h:
                d = np.maximum(abs(dx*c + dz*s) - w, abs(dz*c - dx*s) - h)
            else:
                d = np.hypot(dx, dz) - w
            champ = np.clip((d - 1.32) * 157., 0, 255).astype("u1")
            np.minimum(couvre[j:v, i:u], champ, out=couvre[j:v, i:u])
        return couvre

    def sous_bloc(self, x, z, marge):
        for u, v, w, h, c, s in self.blocs.get((floor(x / 18), floor(z / 18)), ()):
            dx, dz = x - u, z - v
            rx, rz = (dx * c + dz * s) / w, (dz * c - dx * s) / h
            d = hypot(rx, rz)
            # La distance au plan tangent en direction du pied borne par
            # dessous la distance à l'ellipse, même pour les blocs allongés.
            if d <= 1. or d * (d - 1.) < marge * hypot(rx / w, rz / h):
                return True
        return False

    def sous_toit(self, x, z, marge):
        for u, v, w, h, c, s in self.batis.get((floor(x / 18), floor(z / 18)), ()):
            dx, dz = x - u, z - v
            if h == 0:
                if dx * dx + dz * dz < (w + marge)**2:
                    return True
            elif abs(dx * c + dz * s) < w + marge and abs(dz * c - dx * s) < h + marge:
                return True
        return False

    def sur_voie(self, x, z, marge):
        for u, v, dx, dz, inv, r in self.voies.get((floor(x / 18), floor(z / 18)), ()):
            t = max(0., min(1., ((x - u) * dx + (z - v) * dz) * inv))
            if (x - u - dx * t)**2 + (z - v - dz * t)**2 < (r + marge)**2:
                return True
        return False


def vallon_tolbana(x, z):
    """Les deux talus du pont, selon la coupe de relief.cjs."""
    return abs(z + 3083) < 123. and abs(x - 240 - .00136 * (z + 3083)**2) < 22.


def ecarte(x, z, vallon=False):
    # Garder les vues sur le parvis de Rēzeru, le fût et les têtes des ouvrages.
    return (x*x + z*z > 4996**2 or abs(hypot(x, z - 4200) - 2852.05096) < 21.
            or hypot(x + 83, z + 4283) < 153.5 or hypot(x + 4072, z - 2726) < 148.
            or hypot(x + 3275, z + 1142) < 15.8 or (abs(x + 3275) < 7.2 and -1142 <= z < -1123)
            or hypot(x + 3117, z + 1483) < 29.
            or hypot(x - 2292, z + 1592) < 43. or hypot(x - 2130, z + 1791) < 26.
            or vallon_tolbana(x, z) != vallon)


class Semis:
    def __init__(self, terrain, emprises):
        # Conserver le tirage des massifs de tout le plateau. L'eau des deux
        # petits vallons est contrôlée lors de l'inscription de chaque pied.
        self.terrain = terrain
        self.parvis = carte_parvis(MONDE)
        self.sol = copy(terrain)
        self.sol.masque = terrain.masque.copy()
        retirer_affluents(self.sol.masque[..., 3])
        self.ruisseaux = {}
        for nom, (_, _, du, dv) in RUISSEAUX.items():
            u, v = local(*CULEES[nom][:2])
            r = hypot(du, dv) + 10.
            i, j = origine(u-r, v-r)
            k, fin_z = origine(u+r, v+r)
            for a in range(i, k+1):
                for b in range(j, fin_z+1):
                    self.ruisseaux[a, b] = nom
        self.exclusions = emprises
        self.prise = defaultdict(list)
        self.secteurs = defaultdict(lambda: defaultdict(lambda: array("f")))
        self.quantite = Counter()
        self.regions = defaultdict(Counter)
        self.refus = Counter()
        self.fixes = Counter()
        self.variantes = []
        self.perches = {}
        self.fourches = []
        self.arcs_fleuris = []
        self.appliquer_bord()

    def appliquer_bord(self):
        # Le rayon et les sections des anciens cylindres font foi à la couture.
        with (MONDE / "horunka-001.bin").open("rb") as f:
            signature, etage, blocs, n = ENTETE.unpack(f.read(32))[:4]
            if (signature, etage) != (b"HC01", 1):
                raise ValueError("Format des plantations du pilote incompatible")
            f.seek(32 + blocs * 24)
            points = np.frombuffer(f.read(n * 20), "<f4").reshape(-1, 5)
        for x, _, z, r, _ in points:
            if hypot(x, z) > PIEDS - 10:
                self.prendre(float(x) + HORUNKA[0], float(z) + HORUNKA[1], float(r))

    def prendre(self, x, z, rayon):
        i, j = floor(x / 5.), floor(z / 5.)
        for k in (i - 1, i, i + 1):
            for case_z in (j - 1, j, j + 1):
                for a, b, r in self.prise.get((k, case_z), ()):
                    if (a - x)**2 + (b - z)**2 < (rayon + r + .338)**2:
                        return False
        self.prise[i, j].append((x, z, rayon))
        return True

    def placer(self, genre, x, h, z, angle, r, haut, large, region, greffe=None):
        """Une transformation et une couleur pour tous les relais de visibilité."""
        u, v = local(x, z)
        i, j = origine(u, v)
        affluent = self.ruisseaux.get((i, j))
        if affluent and self.terrain.surface(u, v)[3] > .24:
            self.refus["ruisseau_" + affluent] += 1
            return
        arbre = genre < SOL0
        racine = (u, h, v)
        c, s = cos(angle), sin(angle)
        # Conserver les appuis du relief à leur précision d'origine. Une
        # graduation de 1/4096 sur les échelles et les directions suffit aux
        # maillages de la pépinière et améliore le regroupement des octets.
        axe_x = (round(r*c*4096)/4096, 0., round(r*s*4096)/4096)
        axe_z = (round(-large*s*4096)/4096, 0., round(large*c*4096)/4096)
        haut = round(haut*4096)/4096
        taille = haut * ARBRES[genre].hauteur if arbre else haut
        perso = (*TEINTES[genre], round(taille*4096)/4096)
        if greffe is not None:
            perso = (-1., 0., 0., greffe)
        ligne = scene_assets.transform_row(racine, axe_x, (0., haut, 0.), axe_z, perso)
        self.secteurs[int(not arbre), i, j][genre].extend(ligne)
        self.quantite[NOMS[genre]] += 1
        self.regions[region][NOMS[genre]] += 1
        return perso[3]

    def arbres(self, couronnes, origine_, angle_fixe=None):
        from flore_prairie import eclaircir
        parc = origine_.startswith("parc-")
        urbain = parc or origine_ in ("bourg", "voute")
        combe = origine_ == "vallon"
        choisi = (angle_fixe is not None or parc or origine_ in ("compose", "vallon", "rive-iris", "voute") or
                  origine_.startswith("lisiere-"))
        x, z, rayons, variantes = couronnes.T
        parvis = densite_parvis(self.parvis, x, z)
        u, v = local(x, z)
        altitudes = self.sol.altitude(u, v)
        taches = self.sol.surface(u, v)
        pente = np.maximum(abs(self.sol.altitude(u + .87, v) - self.sol.altitude(u - .87, v)),
                           abs(self.sol.altitude(u, v - .87) - self.sol.altitude(u, v + .87)))
        retenus, seuils = [], []
        for (x, z, r, var), h, (route, pave, _, eau), pente0, dalle in zip(
                couronnes.tolist(), altitudes.tolist(), taches.tolist(), pente.tolist(), parvis.tolist()):
            a, b = local(x, z)
            if a*a + h*h + b*b < PIEDS**2 or ecarte(x, z, combe) or pente0 > 1.072:
                self.refus[origine_ + "_site"] += 1
                continue
            if eau >= .19 or (not urbain and max(route, pave) > .114):
                self.refus[origine_ + "_eau_route"] += 1
                continue
            cle = hasard(x, z, int(var))
            if choisi:
                genre = int(var)
                pays = "vallon-tolbana" if combe else origine_
            else:
                genre, pays = choisir(x, z, cle, urbain)
            mod = ARBRES[genre]
            xn, zn = eloigner_des_toits(x, z)
            if (xn, zn) != (x, z):
                x, z = xn, zn
                h = self.sol.altitude(*local(x, z))
                dalle = float(densite_parvis(self.parvis, x, z))
            r = min(r, 10.15)
            if -1524 < a < -664 and 1054 < b < 1944 and not parc and angle_fixe is None and origine_ != 'rive-iris':
                part = eclaircir(a, b, cle)
                if part == 0.:
                    self.refus[origine_ + "_clairieres_sources"] += 1
                    continue
                r *= part
            tronc = mod.tronc * r
            if self.exclusions.sur_voie(x, z, tronc + .38):
                self.refus[origine_ + "_voie"] += 1
                continue
            # Le tilleul de la fontaine pousse dans le retrait des dalles.
            # L'emprise de la cour tient son tronc à 1,80 m du pavement.
            place = pays == "tolbana" and hypot(x - 193.2, z + 3074.65) < .02
            marge = 1.13 if place else min(2.6, .247 * r)
            if self.exclusions.sous_toit(x, z, tronc + marge):
                self.refus[origine_ + "_bati"] += 1
                continue
            if self.exclusions.sous_bloc(x, z, tronc * 1.162 + .16):
                self.refus[origine_ + "_bloc"] += 1
                continue
            if parc and dalle>=.169:
                self.refus[origine_ + "_parvis"] += 1
                continue
            if hypot(x - 25., z + 4058.) < max(7.85, .79 * r + 3.75):
                self.refus[origine_ + "_clairiere"] += 1
                continue
            if not self.prendre(x, z, tronc * 1.162):
                self.refus[origine_ + "_contact"] += 1
                continue
            angle = tau * (cle % 737) / 737.
            # Au retour vers Horunka, deux trembles de tailles différentes
            # projetaient la même fourche sur le ciel. Présenter l'autre flanc
            # du second sans déplacer son pied ni modifier sa hauteur.
            if mod.nom == "Tremble" and abs(x+2964.5) < .02 and abs(z-610.3) < .02:
                angle += 75. * tau / 360.
            large = r * (.839 + .286 * ((cle >> 11) % 256) / 255.)
            hauteur = r * (.817 + .34 * ((cle >> 17) % 256) / 255.)
            if pays in ("lisiere-sillage", "lisiere-aiguilles", "lisiere-arriere-berge"):
                if genre in (8, 10, 18):
                    # Ports élancés du contre-jour. Le diamètre physique suit le fût.
                    r *= .613 if pays == "lisiere-aiguilles" else .737
                    large *= .617 if pays == "lisiere-aiguilles" else .751
                    hauteur *= 1.24 if pays == "lisiere-aiguilles" else 1.128
                hauteur = min(hauteur, (88.5 - h) / mod.hauteur)
            if pays == "lisiere-perches":
                # Sous la futaie, la branche la plus basse s'élève au-dessus
                # du sentier. Les troncs restent à leur diamètre d'origine.
                hauteur = (18.71 + 2.67 * min(r, 4.) + 5.12 * ((cle >> 5) % 97)/96.) / mod.hauteur
            if pays == "sylve":
                hauteur *= 1.142
            if parc or pays in ("cite", "fruitiers", "medai", "parc", "voute"):
                hauteur *= .857
            if combe:
                # Des cépées basses et larges dégagent la lecture des moulins.
                hauteur *= .861
                large *= 1.084
            if pays == "parc-colonnes":
                # Ports fastigiés du jardin. L'appui physique suit le pied réel.
                r *= .337
                large *= .386
                # Rester sous les quarante mètres codés par la carte des ombres.
                hauteur = min(hauteur * 1.53, (38.46 + .79*sin(cle)) / mod.hauteur)
            if angle_fixe is not None:
                # Silhouette dessinée à l'échelle du sujet et des roches d'appui.
                angle, hauteur, large = angle_fixe, r, r
            if choisi:
                self.fixes[mod.nom] += 1
            if dalle>=.169 and not place:
                seuils.append((x,z,r,genre,angle,hauteur,large,pays))
                continue
            taille = self.placer(genre, x, h, z, angle, r, hauteur, large, pays)
            if pays == "lisiere-perches" and taille is not None:
                self.perches[tuple(round(q, 3) for q in local(x, z))] = taille
            retenus.append((x, z, r, genre, taille) if pays == "voute" else (x, z, r, genre))
        # Déplacer les pieds en conflit avec le nouveau seuil de façade après
        # avoir réservé tous les autres, sans leur faire perdre le moindre sujet.
        for x,z,r,genre,angle,hauteur,large,pays in seuils:
            a,b = recentrer(self, x, z, r, ARBRES[genre].tronc*r)
            taille = self.placer(genre, a, self.sol.altitude(*local(a,b)), b, angle, r, hauteur, large, pays)
            retenus.append((a, b, r, genre, taille) if pays == "voute" else (a, b, r, genre))
        return retenus

    def variante(self, genre, nom, x, z, r, angle, pays):
        """Un maillage local, avec les appuis et les cimes du gabarit parent."""
        poses = self.arbres(np.asarray([[x, z, r, genre]]), pays, angle)
        if not poses or poses[0][:2] != (x, z):
            raise ValueError(f"Emplacement de {nom} indisponible")
        u, v = local(x, z)
        self.variantes.append({"nom": nom, "parent": genre, "x": u, "z": v})

    def verifier_variantes(self):
        # Au plein détail, un lot réunit jusqu'à 8 × 8 cellules de 24 m de côté.
        # Le trajet de lecture et les collisions gardent les identifiants FL01.
        for forme in self.variantes:
            i, j = origine(forme["x"], forme["z"])
            x0, z0 = (i//8)*8, (j//8)*8
            n = sum(len(self.secteurs.get((0, x, z), {}).get(forme["parent"], ())) // 16
                    for x in range(x0, x0+8) for z in range(z0, z0+8))
            if n != 1:
                raise ValueError(f"Le lot de {forme['nom']} comporte {n} sujets dans 192 m")

    def installer_plantes(self, semis, pays, fixe=False):
        if not semis:
            return
        parc = pays.startswith("parc-")
        pose = np.asarray(semis, dtype=float)
        x, z, rayons, genres, angles = pose.T
        parvis = densite_parvis(self.parvis, x, z)
        u, v = local(x, z)
        altitudes = self.sol.altitude(u, v)
        taches = self.sol.surface(u, v)
        pente = np.maximum(abs(self.sol.altitude(u + .8, v) - self.sol.altitude(u - .8, v)),
                           abs(self.sol.altitude(u, v - .8) - self.sol.altitude(u, v + .8)))
        for (x, z, r, genre, angle), h, (route, pave, _, eau), pente0, dalle in zip(
                pose.tolist(), altitudes.tolist(), taches.tolist(), pente.tolist(), parvis.tolist()):
            if hypot(*local(x, z)) < PIEDS or ecarte(x, z, pays == "vallon-tolbana") or pente0 > 1.12:
                if parc:
                    self.refus[pays+"_fleur_site"] += 1
                continue
            genre = int(genre)
            roche = genre < 4
            # Les seuls blocs du bassin peuvent mordre sur le premier filet d'eau.
            seuil = .863 if roche and pays == "rive-iris" else .24
            if eau > seuil or (not fixe and max(route, pave) > (.11 if roche else .264)):
                if parc:
                    self.refus[pays+"_fleur_eau"] += 1
                continue
            marge = r * RAYONS[genre] + .438 if roche else r * 1.362 if genre == 17 else .287
            if self.exclusions.sous_toit(x, z, marge):
                if parc:
                    self.refus[pays+"_fleur_bati"] += 1
                continue
            if self.exclusions.sur_voie(x, z, marge):
                if parc:
                    self.refus[pays+"_fleur_voie"] += 1
                continue
            if dalle>=.169:
                if parc:
                    self.refus[pays+"_fleur_parvis"] += 1
                continue
            if self.exclusions.sous_bloc(x, z, marge if roche else .04):
                if parc:
                    self.refus[pays+"_fleur_bloc"] += 1
                continue
            if not fixe and hypot(x - 25, z + 4058) < 5.85:
                continue
            if roche and not self.prendre(x, z, r * RAYONS[genre]):
                continue
            if fixe:
                self.fixes[SOL[genre]] += 1
            if not roche and pays in ("lisiere-revers","lisiere-rejets","lisiere-frondes"):
                # À l'abri des grands hêtres, les rosettes descendent au ras
                # des racines. Conserver la ligne haute sur la bordure ouest.
                a, b = local(x, z)
                dist = hypot(a-2867.12,b+3913.)
                if dist < 12.36:
                    taille = min(1., (dist/11.38)**1.712)
                    r *= .517 + .417*taille
                    if 5.8 < dist < 11.59 and abs((a-2867.)*.677-(b+3913.)*.736) < 1.31:
                        r *= .687
            if pays == "filon-hauts" and genre == 0 and abs(x-1158.46) < .01 and abs(z+887.25) < .01:
                # Un seul éclat de la route des hauteurs présentait ses deux
                # fentes sur le même axe que les grandes dalles à l'arrière.
                angle += 73.*tau/360.
            if pays.startswith("filon-") or (pays == flore_col.COL and genre == 0):
                self.placer(SOL0 + genre, x, h, z, angle, r, 1.49*r, .713*r, pays)
            else:
                self.placer(SOL0 + genre, x, h, z, angle, r, r, r, pays)

    def ecrire(self, sortie):
        self.verifier_variantes()
        taille = ENTETE.size + INDEX.size * len(self.secteurs)
        index = bytearray()
        paquets = bytearray()
        for cle, groupes in sorted(self.secteurs.items()):
            donnees = bytearray()
            for genre, nombres in sorted(groupes.items()):
                n = len(nombres) // 16
                donnees += GROUPE.pack(genre, n)
                donnees += scene_assets.encode_rows(nombres, 16)
            paquet = zlib.compress(donnees, level=4)
            if len(paquet) >= len(donnees):
                paquet = donnees
            index += INDEX.pack(*cle, taille + len(paquets), len(paquet), len(donnees))
            paquets += paquet
        arbres = sum(self.quantite[a.nom] for a in ARBRES)
        roches = sum(self.quantite[NOMS[i]] for i in ROCHERS)
        entete = ENTETE.pack(b"FL01", 1, len(self.secteurs), PAS, len(NOMS),
                             arbres, roches, self.quantite.total() - arbres - roches)
        sortie.mkdir(parents=True, exist_ok=True)
        fichier = sortie / "flore.bin"
        fichier.write_bytes(entete + index + paquets)
        gazon = self.exclusions.gazon()
        (sortie / "flore_gazon.bin").write_bytes(zlib.compress(gazon.tobytes(), level=7))
        info = {
            "schema": "aincrad.flore/1", "plateau": 1, "secteurs": len(self.secteurs),
            "octets": fichier.stat().st_size, "pas": PAS, "noms": NOMS,
            "gazon": {"cote": gazon.shape[0], "format": "R8"},
            "troncs": [s.tronc for s in ARBRES], "rochers": RAYONS, "hauteurs_rochers": HAUTEURS,
            "variantes": self.variantes,
            "fourches": self.fourches,
            "arcs_fleuris": self.arcs_fleuris,
            "quantites": self.quantite, "regions": self.regions, "compositions": self.fixes,
            "exclusions": self.refus,
        }
        (sortie / "flore.json").write_text(
            json.dumps(info, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
            encoding="utf-8", newline="\n")
        print(f"{arbres:,} arbres, {roches:,} pierres, {self.quantite.total() - arbres - roches:,} plantes. "
              f"{len(self.secteurs):,} cellules, {fichier.stat().st_size:,} octets.", flush=True)


def compositions():
    # Premier coude de la lisière sud. Le vide entre les deux groupes ménage
    # au retour une échappée sur les champs, avec un hêtre clair sur la gauche.
    poses = [(-3007.61, 558.15, 5.86, 0), (-3008.98, 565.3, 3.78, 13),
             (-2993.22, 543.51, 4.86, 2), (-2991.37, 546.41, 2.45, 19),
             (-3014.65, 558.22, 5.98, 5), (-2988.77, 574.80, 5.65, 1),
             (-2983.15, 567.17, 3.17, 19), (-3005.36, 532.34, 3.44, 13)]
    # Au seuil nord, la bande herbeuse reste nettement plus courte que les
    # autres clairières. Quelques fûts et rejets cachent la base de la paroi.
    # Cotes des deux couples de feuillus reprises du dessin V2, sites.cjs.
    poses.extend([(-3284., -1123., 4.36, 3), (-3266., -1123., 4.11, 0),
                  (-3289., -1120., 5.34, 4), (-3261., -1120., 5.23, 2)])
    r = random.Random(7389)
    for k in range(182):
        h = r.uniform(16.1, 81.7)
        x = -3274.61 - .169 * h + (-1 if k % 2 else 1) * r.uniform(3.88, 52.3)
        poses.append((x, -1142 + h, r.uniform(2.07, 6.39), r.choice((3, 3, 4, 19, 2))))
    # La mousse d'or et la ronce ceinturent le tapis de 7,5 m de dessin.
    for d, angle, genre in [(13., .17, 6), (11.4, .94, 7), (15., 2.16, 6),
                            (12., 3.28, 7), (14.2, 4.97, 7), (12., 5.61, 6)]:
        poses.append((25. + d * cos(angle), -4058. + d * sin(angle), 7.38, genre))
    return np.array(poses, dtype=float)


def arbres_bourg():
    with (CARTE / "implantations.csv").open("r", encoding="utf-8-sig", newline="") as f:
        # Le sujet du terrain vague est posé par cour_est, au bord du trottoir.
        # Deux arbres reportés sur les flancs du même mail. Respecter la
        # percée entre horloge et dôme, ainsi que l'axe du buis dans son bac.
        flancs = {(-28.03, 3113.34): (-85.4, 3134.1), (26.42, 3113.08): (83.6, 3132.6)}
        def pied(r):
            p = float(r["x_est_m"]), float(r["y_sud_m"])
            return flancs.get(p, p)
        return np.array([(*pied(r), float(r["largeur_m"]) * .5, 283)
                         for r in csv.DictReader(f) if r["type"] == "arbre"
                         and (float(r["x_est_m"]), float(r["y_sud_m"])) != (1145., 3601.)], dtype=float)


def traiter_lots(semis, table, genre):
    for i in range(0, len(table), 28000):
        arbres = semis.arbres(table[i:i+28000], genre)
        if genre == "bourg":
            continue
        pieds = []
        for x, z, r, k in arbres:
            sel = hasard(x, z, 871)
            if sel % 7 > 1:
                continue
            rng = random.Random(sel)
            famille = (4, 4, 16, 6) if k not in (6, 7) else (6, 6, 4)
            for _ in range(1 + sel % 3):
                d = r * rng.uniform(.241, .547)
                angle = rng.uniform(-pi, pi)
                p = (x + cos(angle) * d, z + sin(angle) * d)
                pieds.append((*p, rng.uniform(.43, 1.18), rng.choice(famille), angle))
        semis.installer_plantes(pieds, "sous-bois")


def rives(semis):
    # Suivre les contours d'eau réellement affichés et laisser des trous de
    # lumière. Les tranches n'empiètent jamais sur les platelages ni la rivière.
    masque = semis.sol.masque[..., 3]
    bords = (masque < 40) & (np.maximum.reduce([np.roll(masque, (i, j), (0, 1))
                                             for i, j in ((-1, 0), (1, 0), (0, 1), (0, -1))]) >= 94)
    j, i = np.nonzero(bords)
    import terrain
    plantes, arbres = [], []
    for x, z in zip(terrain.NX + (i + .5) * terrain.PAS, terrain.NZ + (j + .5) * terrain.PAS):
        x, z = float(x), float(z)
        graine = hasard(x, z, 13879)
        rose = ((x + 310) / 450)**2 + ((z + 338) / 273)**2 < 1.
        if graine % (2 if rose else 4):
            continue
        rng = random.Random(graine)
        if not rose and hypot(x, z - 4200) < 2877 and z < 3720.:
            continue
        angle = rng.random() * tau
        if not rose and rng.random() < .136 and hypot(x, z - 4200) > 2877:
            arbres.append((x + cos(angle) * 5, z + sin(angle) * 5, rng.uniform(2.5, 6.97),
                           rng.choice(PEUPLEMENTS["ripisylve"])))
        for k in range(rng.randint(6, 17) if rose else rng.randint(2, 8)):
            u, v = x + rng.gauss(0, 2.4), z + rng.gauss(0, 2.1)
            g = rng.choice((7, 7, 7, 8, 8, 2) if rose else (2, 2, 7, 8, 4, 7))
            plantes.append((u, v, rng.uniform(.52, 1.262), g, angle + k * 2.39))
    if arbres:
        traiter_lots(semis, np.asarray(arbres), "compose")
    semis.installer_plantes(plantes, "berges")


def ilots(semis):
    # Une tache se développe à l'échelle de ses voisines. Un semis plus dense
    # au pied du marcheur est ajouté par le shader à chaque parcelle visible.
    for j in range(-128, 128, 4):
        graines = []
        for z0 in range(j, j + 4):
            for x0 in range(-128, 128):
                x = 40 * x0 + 20
                z = 40 * z0 + 20
                if x*x + z*z > 5028**2 or hypot(x, z - 4200) < 2829:
                    continue
                graine = hasard(x, z, 1003)
                rng = random.Random(graine)
                milieu0 = milieu(x, z)
                roc = milieu0 in ("hauts", "canyon", "coteaux")
                humide = ((x + 310) / 457)**2 + ((z + 338) / 254)**2 < 1.
                for k in range(8 + graine % 8 if humide else 2 + graine % 4):
                    u = x + rng.uniform(-19.713, 21.74)
                    v = z + rng.uniform(-20.317, 19.43)
                    r = rng.random()
                    if humide:
                        g = rng.choice((7, 7, 8, 8, 4, 13))
                    elif r < (.55 if roc else .173):
                        g = rng.choice((0, 3, 3, 0, 1) if roc else (0, 1, 1, 2, 3))
                    elif milieu0 == "racines":
                        g = rng.choice((4, 4, 16, 16, 17, 6))
                    elif milieu0 == "sylve":
                        g = rng.choice((4, 6, 6, 17, 6, 16))
                    elif milieu0 == "ouest":
                        g = rng.choice((4, 4, 6, 5, 16, 10))
                    elif roc:
                        g = rng.choice((9, 14, 14, 15, 5, 4))
                    elif milieu0 == "lacs":
                        g = rng.choice((8, 10, 4, 13, 6, 14))
                    elif milieu0 == "plaine":
                        g = rng.choice((10, 10, 11, 12, 12, 13, 13, 15))
                    else:
                        g = rng.choice((4, 5, 10, 11, 14, 15, 9, 13))
                    e = .491 + rng.random() * .823
                    if g < 4 and roc:
                        e *= 1.443
                    n = 2 if g == 17 else rng.randint(2, 6)
                    angle = rng.random() * tau
                    for rang in range(n):
                        phi = angle + rang * 2.4
                        rayon = .0 if rang == 0 else rng.uniform(.61, 3.117) * e
                        size = e * (1. if rang == 0 else rng.uniform(.391, .926))
                        graines.append((u + rayon * cos(phi), v + rayon * sin(phi), size, g, phi))
        semis.installer_plantes(graines, "massifs")


def chemins(semis):
    # Revenir à la géométrie des voies, même si les masques adoucis ne
    # représentent plus leur vraie largeur au bord de la forêt.
    bordures = []
    for ligne, largeur, est_pave in voies():
        if est_pave:
            continue
        for (x, z), (x1, z1) in zip(ligne, ligne[1:]):
            d = hypot(x1 - x, z1 - z)
            if d <= .01 or hypot(x, z - 4200.) < 2840.:
                continue
            rng = random.Random(hasard(x, z, 1901))
            pays = milieu(x, z)
            for s in (-1, 1):
                if rng.random() < .16 + .14 * sin(x * .171 + z * .063):
                    continue
                for _ in range(ceil(d / 4.2)):
                    t = rng.random()
                    w = s * (.5 * largeur + rng.uniform(1.25, 4.388))
                    u = x + (x1 - x) * t - w * (z1 - z) / d
                    v = z + (z1 - z) * t + w * (x1 - x) / d
                    if pays == "ouest":
                        palette = (2, 4, 5, 5, 16, 4, 10)
                    elif pays == "racines":
                        palette = (2, 4, 4, 17, 6, 16, 14)
                    elif pays == "sylve":
                        palette = (4, 6, 6, 6, 4, 2)
                    elif pays in ("hauts", "canyon", "coteaux"):
                        palette = (0, 9, 14, 14, 2, 3, 12)
                    elif pays == "lacs":
                        palette = (8, 8, 5, 4, 10, 2)
                    elif ((x + 310) / 420.)**2 + ((z + 338) / 247.)**2 < 1:
                        palette = (7, 7, 8, 8, 4, 2)
                    else:
                        palette = (1, 11, 10, 15, 15, 13, 12)
                    g = rng.choice(palette)
                    taille = rng.uniform(.413, 1.231)
                    caillou = g < 4 and pays in ("rata", "plaine", "vallee", "coteaux", "hauts", "lacs")
                    if caillou:
                        # Ne pas consommer la suite des tirages de l'accotement.
                        # Quelques éclats restent au bord. Les blocs plus hauts
                        # affleurent sur des veines courtes, souvent en retrait.
                        bloc = random.Random(hasard(u, v, 6631))
                        fond = bloc.uniform(4.17, 22.6) if bloc.random()<.924 else .0
                        avance = bloc.uniform(-15.829, 17.31) if fond else .0
                        a = u + (avance*(x1-x) - s*fond*(z1-z))/d
                        b = v + (avance*(z1-z) + s*fond*(x1-x))/d
                        az = .569*sin(.0171*a+.039*b) + .732*cos(.026*a-.0061*b)
                        az += bloc.uniform(-.91,.91)
                    for k in range(1 if g == 17 else rng.randint(2, 6)):
                        theta = rng.uniform(-pi, pi)
                        rayon = rng.random() * 1.923
                        echelle = taille * rng.uniform(.631, 1.17)
                        if caillou:
                            r = (k-1.6)*bloc.uniform(.826, 1.741)
                            x0 = a+r*cos(az)+.578*rayon*cos(theta)
                            z0 = b+r*sin(az)+.578*rayon*sin(theta)
                            echelle *= (1.189 if k<2 else .607) if fond else .398
                            bordures.append((x0, z0, echelle, g, az+.16*theta))
                        else:
                            bordures.append((u + rayon*cos(theta), v + rayon*sin(theta), echelle, g, theta))
    semis.installer_plantes(bordures, "accotements")


def abords(semis):
    """Repos et reprise des peuplements après chaque appui. Laisser voir l'eau."""
    graines = []
    for pont in semis.exclusions.tabliers:
        nom = pont["nom"]
        if nom not in ("Chataigniers", "Chenaux", "Hauts", "Joncs", "Brumes", "Peche", "Barques"):
            continue
        humide = nom in ("Joncs", "Brumes", "Peche", "Barques")
        roche = nom == "Hauts"
        palette = ((7, 7, 8, 8, 4, 13) if humide else
                   (9, 9, 4, 14, 14, 14, 5) if roche else
                   (4, 4, 4, 16, 16, 6, 14, 5))
        x, z = pont["x"] - 2834., pont["z"] + 218.
        rng = random.Random(hasard(x, z, 4087))
        c, s = cos(pont["a"]), sin(pont["a"])
        for rive in (-1, 1):
            for cote in (-1, 1):
                for i in range(7):
                    d = rive * (pont["longueur"]*.5 + 6.32*(i-2) + rng.uniform(-1.73, 1.463))
                    recul = cote * rng.uniform(.5*pont["largeur"]+6.78, 17.72)
                    px, pz = x + d*c - recul*s, z + d*s + recul*c
                    genre = rng.choice(palette)
                    taille = rng.uniform(.971, 1.621)
                    for k in range(rng.randint(9, 21)):
                        r = rng.uniform(.03, 1.17) * k**.613
                        a = 2.4 * k + d
                        g = genre if k % 3 else rng.choice(palette)
                        if not humide and k == 1 and not roche:
                            g = 17
                        e = taille * rng.uniform(.54, 1.21) * (1.245 if g == 4 else 1.)
                        graines.append((px + r*cos(a), pz + r*sin(a), e, g, a + .724))
    semis.installer_plantes(graines, "tabliers")


def ourlets(semis):
    """Ourlets de fleurs au-delà des cinq mètres libres du chemin de rive."""
    palettes = {
        "Boulevard02": ("pavots", (11,11,11,10,20,21)),
        "Boulevard04": ("graminees", (21,21,21,21,10,20)),
        "Boulevard07": ("asters", (12,12,12,8,10,10,13,15)),
        "Boulevard09": ("dorees", (13,13,13,10,15,20)),
        "Nenuphars1": ("iris-du-jardin", (8,8,22,10)),
        "Nenuphars2": ("epilobes", (23,23,8,20)),
        "Nenuphars3": ("aigrettes", (22,22,7,8,10)),
    }
    for pont in semis.exclusions.tabliers:
        if pont["nom"] not in palettes:
            continue
        ton,choix = palettes[pont["nom"]]
        x,z = pont["x"]-2834., pont["z"]+218.
        c,s = cos(pont["a"]),sin(pont["a"])
        g = random.Random(hasard(x,z,73241))
        graines = []
        jardin = pont["genre"]=="jardin"
        for rive in (-1,1):
            for cote in (-1,1):
                # De larges trouées entre les massifs laissent descendre à l'eau.
                n = g.randint(2,5) if jardin else 7 if ton=="asters" else g.randint(1,4)
                for j in range(n):
                    u = rive*(pont["longueur"]*.5+g.uniform(-6.,3.)-(0. if jardin else 3.6*j))
                    v = cote*(pont["largeur"]*.5+g.uniform(5.72,10.96))
                    aspect = g.choice(choix)
                    echelle = g.uniform(.746,1.251)
                    for i in range(g.randint(9,19)):
                        a = 2.4*i+u
                        d = u+cos(a)*g.uniform(.16,.51)*i**.716
                        b = v+sin(a)*g.uniform(.071,.376)*i**.69
                        genre = g.choice(choix) if i%4==0 else aspect
                        taille = echelle*g.uniform(.663,1.23)
                        graines.append((x+d*c-b*s,z+d*s+b*c,taille,genre,a))
        semis.installer_plantes(graines,"rive-"+ton)


def fourres(semis):
    """Maintenir les trouées, densifier localement les abords boisés des sentiers."""
    candidats = []
    rng = random.Random(38561)
    for ligne, largeur, est_pave in voies():
        if est_pave:
            continue
        depuis = rng.uniform(-12., 1.)
        for (x, z), (u, v) in zip(ligne, ligne[1:]):
            d = hypot(u - x, v - z)
            if d <= .01:
                continue
            depuis += d
            while depuis > 0.:
                t = 1. - depuis/d
                depuis -= rng.uniform(4.716, 13.42)
                w = rng.choice((-1, 1)) * (.5 * largeur + rng.uniform(5.42, 16.863))
                px = x + (u - x) * t - w * (v - z) / d
                pz = z + (v - z) * t + w * (u - x) / d
                if hypot(px, pz - 4200.) < 2840.:
                    continue
                candidats.append((px, pz))
    # Les grandes clairières n'ont pas la même distribution que les bords
    # de voie. Le masque bleu de l'atlas règle l'ouverture de chaque groupe.
    graines = []
    a, b = np.asarray(candidats).T
    bois = semis.sol.surface(*local(a, b))[:, 2]
    for (x, z), ombre in zip(candidats, bois):
        if ombre < .17 or rng.random() > .36 + .76 * ombre:
            continue
        genre = rng.choice((4, 4, 4, 4, 16, 16, 17, 17, 6, 14))
        phi = rng.uniform(-pi, pi)
        n = rng.randint(8, 18)
        for k in range(n):
            angle = phi + k * 2.4
            rayon = rng.uniform(.048, .43) * k
            u, v = x + cos(angle) * rayon, z + sin(angle) * rayon
            g = genre if k == 0 else rng.choice((4, 4, 4, 16, 6, 10, 5))
            taille = rng.uniform(.707, 1.74) * (1.21 - k / n * .316)
            graines.append((u, v, taille, g, angle + rng.random()))
    semis.installer_plantes(graines, "fourres")


def clairiere(semis):
    ronde = []
    rng = random.Random(8358)
    for i in range(55):
        angle = tau * i / 55
        d = 4.37 + rng.uniform(-.041, .249)
        ronde.append((25. + d * cos(angle), -4058. + d * sin(angle),
                      rng.uniform(.716, .997), SOL.index("Ronce"), angle))
    semis.installer_plantes(ronde, "clairiere", fixe=True)


def parterres(semis):
    # Segment courbe de 141 m de rayon d'axe. Les coupures laissent les voies
    # et leurs deux accotements visibles sur toute la largeur de la plate-bande.
    rng = random.Random(43216)
    for arc in range(12):
        for j in range(16):
            angle = arc * pi / 6 + .08 + .35 * (j + .5) / 16
            u, v = cos(angle), sin(angle)
            if any(semis.exclusions.sur_voie(r * u, 3280 + r * v, 2.32)
                   or semis.exclusions.sous_toit(r * u, 3280 + r * v, 1.97)
                   for r in (134., 138., 141., 144., 148.)):
                continue
            x, z = 141. * u, 3280 + 141. * v
            # Évasement vers le palais. Le cadre bas de la cour se prolonge
            # en pavé sans entamer les massifs de la ceinture extérieure.
            # Cinq tirages par plante, même en dehors de la partie fleurie.
            if v < -.93 and abs(x) < 33.25:
                for _ in range(35 * 5):
                    rng.random()
                continue
            h = semis.sol.altitude(*local(x, z))
            semis.placer(SOL0 + SOL.index("PlateBande"), x, h, z, angle, 1., 1., 1., "parterres")
            semis.arcs_fleuris.append(16*arc+j)
            # Les fleurs alternent par vagues radiales, pas à l'unité.
            for k in range(35):
                a = angle + rng.uniform(-.0107, .0107)
                r = 141. + rng.uniform(-5.66, 5.66)
                u0, v0 = r * cos(a), 3280 + r * sin(a)
                choix = (j * 3 / 4 + .31 * sin(r * .83 + angle) + rng.uniform(-.131, .131))
                genre = (11, 13, 10)[floor(choix) % 3]
                taille = rng.uniform(.84, 1.61)
                h = semis.sol.altitude(*local(u0, v0)) + .061
                semis.placer(SOL0 + genre, u0, h, v0, rng.random() * tau,
                             taille, taille, taille, "parterres")


def pont_tolbana(semis):
    """Un vallon sec. Garder la percée des deux porches et le fond praticable.

    sites.cjs dépose surtout des arbres à l'ouest et des pierres à l'est.
    Reprendre les pieds dessinés qui laissent de l'air aux couronnes, puis
    composer les entrées et les affleurements sur les pentes du vrai sol.
    """
    rng = random.Random(841177)
    sujets, pierres, bouquets = [], [], []

    def cepee(x, t, rayon, essence):
        z = -3083. + t
        if not vallon_tolbana(x, z):
            return
        if any(hypot(x - u, z - v) < .734 * (rayon + r) for u, v, r, _ in sujets):
            return
        sujets.append((x, z, rayon, essence))

    # Ouest. Le feuillage clair près du sentier cadre la rangée de façades.
    # Un petit érable dépasse les sujets taillés, en retrait du tablier.
    for pose in [(223.6, -10.6, 2.64, 15), (231.5, -12.4, 2.23, 19),
                 (226.5, 11.6, 2.22, 19), (232.1, 16.9, 2.84, 15),
                 (225.4, 19.6, 2.47, 5)]:
        cepee(*pose)
    for x, z, rayon, _ in arbres_bourg():
        if vallon_tolbana(x, z) and abs(z + 3083.) > 13.:
            cepee(x, z + 3083., min(3.79, rayon), rng.choice((15, 15, 19, 19, 5, 14)))

    # Est. Trois ressauts de la pente, interrompus pour les marches.
    for pose in [(254.8, -11.8, 3.04, 15), (249.8, -15.6, 2.44, 19),
                 (251.7, 10.1, 2.37, 19), (255.6, 14.8, 2.76, 15),
                 (251.2, 20.5, 3.63, 5), (252.9, -23.6, 3.28, 19)]:
        cepee(*pose)
    for signe in (-1, 1):
        for t in (29., 48., 66., 84., 104.):
            t = signe * (t + rng.uniform(-5., 5.))
            rive = 240. + .00136 * t*t
            cepee(rive + rng.uniform(8.7, 13.), t, rng.uniform(2.15, 3.31),
                  rng.choice((15, 15, 19, 5)))

    semis.arbres(np.asarray(sujets), "vallon")
    # Une assise claire et quelques éclats. Des feuilles plus hautes
    # s'installent sur le côté ouvert, les fleurs débordent en éventail.
    def talus(x, t, echelle, calcaire, genets):
        z = t - 3083.
        axe = rng.uniform(-.48, .47) + (.16 if t > 0 else -.12)
        pierres.append((x, z, echelle, 1 if calcaire else 0, axe))
        cote = -1 if x > 240 + .00136*t*t else 1
        for k in range(5):
            d = echelle * rng.uniform(.86, 1.436)
            a = axe + rng.uniform(-2.2, 2.2)
            rayon = echelle * rng.uniform(.186, .654)
            pierres.append((x + cote * d * cos(a), z + 1.35 * d * sin(a),
                            rayon, (1 if calcaire else 0) if k < 2 else 2, axe + .3*a))
        couleur = (9, 9, 13, 10, 4) if genets else (14, 14, 12, 12, 10, 5)
        for k in range(21):
            a = axe + rng.uniform(-1.59, 1.59)
            d = echelle * rng.uniform(.79, 1.724)
            genre = rng.choice(couleur) if k > 4 else rng.choice((4, 16))
            taille = rng.uniform(.721, 1.452) * (1.3 if genre in (9, 14) else 1.)
            bouquets.append((x + cote * d * cos(a), z + 1.28 * d * sin(a), taille, genre, a + k))

    for x, t, r, calcaire, genets in [
            (223.8, 10.2, 1.94, True, True), (228.9, -9.83, 1.87, False, False),
            (235.6, 10.6, 1.57, True, True), (233.7, -13.27, 1.38, False, False),
            (247.4, -10.4, 1.38, True, True), (252.5, -10.35, 2.33, True, True),
            (256.8, -15.56, 1.73, True, False), (255.58, 10.51, 2.24, False, False),
            (249.56, 12.62, 1.96, False, True), (254.32, 18.17, 1.89, True, False)]:
        talus(x, t, r, calcaire, genets)
    for cote in (-1, 1):
        for signe in (-1, 1):
            for k in range(14 if cote > 0 else 8):
                t = signe * rng.uniform(19., 115.)
                x = 240 + .00136*t*t + cote * rng.uniform(7.7, 17.45)
                talus(x, t, rng.uniform(.737, 2.766), k % 5 < 3, (k + signe) % 4 < 2)

    semis.installer_plantes(pierres + bouquets, "vallon-tolbana")


def lac_iris(semis):
    """Laisser l'eau ouverte vers les Sources depuis la halte au sud."""
    from escales import BASSIN
    cx, cz, rx, rz, _, _, biais = BASSIN
    rng = random.Random(199708)

    def berge(a, d):
        u, v = (rx + d) * cos(a), (rz + d) * sin(a)
        return cx + u*cos(biais) - v*sin(biais), cz + u*sin(biais) + v*cos(biais)

    # La lèvre des Sources a déplacé l'écume sur les deux anciens saules.
    # Les reprendre sur la langue de terre, au nord-ouest du bassin.
    semis.arbres(np.asarray([(cx - 38., cz - 17., 3.34, 11),
                            (cx - 29., cz - 25., 2.43, 11)]), "rive-iris")
    # Deux petits bosquets asymétriques sur la rive opposée, un aulne isolé.
    # Le centre et le côté gauche restent bas pour laisser paraître l'arc.
    semis.arbres(np.asarray([
        (*berge(a*pi/180., d), rayon, essence) for a, d, rayon, essence in
        [(194., 10.1, 3.9, 11), (202., 14.5, 3.3, 13), (212., 13.6, 2.8, 1),
         (312., 13.1, 3.2, 12), (321., 10.8, 4.1, 11), (329., 15.4, 3.7, 13),
         (336., 9.2, 2.2, 19), (10., 8.6, 3.5, 12)]]), "rive-iris")
    pierres, plantes = [], []
    # Des éboulis forment trois pointes. Les massettes les plus hautes
    # viennent sur leurs flancs, puis des iris et quelques fleurs basses.
    for degres, d, echelle, rocher in [
            (9, 2.1, 1.53, 3), (29, 2.8, 1.2, 0), (59, 3.3, .83, 2),
            (110, 4.1, .67, 2), (142, 4.1, 1.38, 0), (169, 3.5, 1.8, 1),
            (199, 3.2, 2.38, 0), (209, 3.2, 1.23, 3), (233, 2.7, .8, 2),
            (285, 2.6, .84, 0), (309, 2.7, 1.77, 3), (322, 2.6, 1.55, 1),
            (330, 2.3, 1.94, 0), (349, 2.7, 1.8, 1)]:
        a = degres*pi/180.
        axe = a + biais + 1.26
        pierres.append((*berge(a, d), echelle, rocher, axe))
        for k in range(7):
            etendue = rng.uniform(.72, 1.96) * echelle
            angle = a + (-1 if k < 4 else 1) * etendue / 29.
            rayon = echelle * rng.uniform(.204, .61)
            pierres.append((*berge(angle, d + rng.uniform(-.35, 1.36)),
                            rayon, rocher if k < 3 else 2, axe + .28*k))
        for k in range(43):
            cote = -1 if k < 14 else 1
            angle = a + cote * rng.uniform(.022, .117) * min(echelle, 1.54)
            retrait = d + rng.uniform(-.66, 1.13)
            genre = rng.choice((7, 7, 7, 8))
            taille = rng.uniform(.734, 1.385)
            if k > 28:
                retrait += rng.uniform(1.46, 3.7)
                genre = rng.choice((4, 8, 8, 12, 10, 10, 13))
                taille *= 1.28
            plantes.append((*berge(angle, retrait), taille, genre, axe + k))
    for degres, d, echelle, genre in [
            (159, .4, 1.53, 0), (164, .06, 1.12, 2), (165, 1.55, .81, 2),
            (203, -1.9, 1.77, 3), (207, -.3, 1.14, 0), (209, .8, .74, 2),
            (304, -.88, 1.43, 3), (308, -.21, 1.18, 2), (309, -1.86, .9, 2),
            (349, -1.72, 1.98, 0), (353, .22, 1.34, 2), (356, -.72, .85, 2)]:
        angle = degres*pi/180.
        pierres.append((*berge(angle, d), echelle, genre, angle + biais + 1.15))
    semis.installer_plantes(pierres + plantes, "rive-iris")


def fontaine_tolbana(semis):
    # Les plates-bandes de Verger portent désormais les fleurs et l'herbe.
    # Les deux anciens Ilot dépassaient du dallage devant la petite tente.
    from gazon_tilleul import lits
    pays = "fontaine-tolbana"
    parterre = []

    rng = random.Random(303781)
    def plante(x, z, genre, taille):
        if not (188.85 < x < 194.72 or 200.28 < x < 211.43):
            return
        if not -3080.25 < z < -3065.16 or hypot(x - 204., z + 3073.) < 4.66:
            return
        if hypot(x - 193.2, z + 3074.65) < 1.69:
            return
        # Le bord du banc ancien reste dégagé pour longer le bassin.
        if (abs(x - 202.7) < 2.71 and abs(z + 3066.) < 1.09) or (x > 209.25 and z > -3066.1):
            return
        parterre.append((x, z, SOL0 + genre, rng.random()*tau, taille))

    # Les quatre groupes du dessin V2 mêlent feuillage, hampes et fleurs.
    for i, (x, z) in enumerate([(191., -3068.), (193.58, -3069.),
                                (210.1, -3078.54), (210.08, -3067.)]):
        for k in range(51):
            a = tau*k*.38196
            r = .214*(k**.5)
            if k < 8:
                genre = (16, 6, 9, 14)[(i + k//4) % 4]
                e = rng.uniform(.98, 1.39)
            else:
                genre = rng.choice((10, 10, 11, 13) if i % 2 else (12, 12, 10, 15))
                e = rng.uniform(.68, 1.34)
            plante(x + r*cos(a), z + r*sin(a), genre, e * (.46 if i < 2 else .63))
    for k in range(162):
        a = rng.uniform(-pi, pi)
        r = rng.uniform(1.71, 2.51)
        plante(193.2 + r*cos(a), -3074.65 + r*sin(a), rng.choice((15, 15, 10, 13)), rng.uniform(.52, 1.))
    for k in range(260):
        plante(rng.uniform(188.85, 211.4), rng.uniform(-3080., -3065.3), 15, rng.uniform(.173, .41))

    # Garder les mêmes tirages et appliquer le contour commun après le semis.
    xs, zs = np.array(parterre).T[:2]
    for (x, z, genre, a, taille), haut in zip(parterre, lits(xs, zs)):
        if haut > 0.:
            semis.placer(genre, x, 13.4 + haut, z, a, taille, taille, taille, pays)


def greves(semis):
    """Petits éventails sur les deux affluents. Garder les autres rives ouvertes."""
    for nom, angles, feuillage, roches in (
            ("Chataigniers", ((-33, -8, 24), (-27, 11, 32)), (4, 4, 10, 4, 6), (0, 0, 2)),
            ("Chenaux", ((-26, 13, 33), (-31, -8, 15)), (7, 7, 8, 8, 13), (2, 1, 2))):
        cx, cz, az, _, largeur, _ = CULEES[nom]
        niveau, pente, du, dv = RUISSEAUX[nom]
        rng = random.Random(GRAINE + len(nom) * 349)
        pierres, plantes = [], []
        for cote, rayons in zip((-1, 1), angles):
            for angle in rayons:
                # Le rayon oblique suit le lit jusqu'au premier sol sec.
                a = angle * pi / 180.
                sx, sz = sin(a), cote*cos(a)
                distance = np.arange(.1, dv + 2., .1)
                u, v = sx*distance, sz*distance
                x, z = local(cx + u*cos(az) - v*sin(az), cz + u*sin(az) + v*cos(az))
                sec = (semis.terrain.surface(x, z)[:, 3] < .22) & (
                    semis.terrain.altitude(x, z) > niveau + pente*v + .065)
                if not sec.any():
                    continue
                d = distance[np.argmax(sec)]
                for i in range(24):
                    roche = i < 9
                    le_long = rng.uniform(-1.6, 1.6) if i else 0.
                    recul = rng.uniform(-.17, .87 if roche else 1.55) if i else 0.
                    u, v = (d+recul)*sx - le_long*sz, (d+recul)*sz + le_long*sx
                    if abs(v) < largeur*.5 + 5.25 or abs(v) > dv+3. or abs(u) > du+2.:
                        continue
                    x, z = cx + u*cos(az) - v*sin(az), cz + u*sin(az) + v*cos(az)
                    p = local(x, z)
                    if semis.terrain.surface(*p)[3] > .22 or semis.terrain.altitude(*p) < niveau + pente*v + .055:
                        continue
                    if roche:
                        r = rng.uniform(.72, 1.08) if not i else rng.uniform(.19, .49)
                        pierres.append((x, z, r, rng.choice(roches), rng.random()*tau))
                    else:
                        plantes.append((x, z, rng.uniform(.53, 1.14), rng.choice(feuillage), rng.random()*tau))
        semis.installer_plantes(pierres + plantes, "greve-" + nom)


def construire(sortie, plan):
    if plan:
        obstacles = json.loads(plan.read_text(encoding="utf-8"))["obstacles"]
    else:
        import bati
        obstacles = bati.exclusions(bati.plan())["obstacles"]
    s = Semis(Terrain(), Emprises(obstacles))
    traiter_lots(s, compositions(), "compose")
    from flore_bassin import jardin, berges
    traiter_lots(s, jardin(s, arbres_bourg()), "bourg")
    print("Sujets de composition et arbres des lieux habités", s.quantite.total(), flush=True)
    traiter_lots(s, np.loadtxt(CARTE / "foret.csv.gz", delimiter=",", skiprows=1), "atlas")
    rives(s)
    clairiere(s)
    parterres(s)
    chemins(s)
    fourres(s)
    abords(s)
    print("Rives, clairière, parterres et accotements", s.quantite.total(), flush=True)
    ilots(s)
    # Dernier passage local. Les groupes existants gardent leur ordre binaire.
    pont_tolbana(s)
    lac_iris(s)
    fontaine_tolbana(s)
    greves(s)
    jardins_et_pres(s)
    from cour_est import ORME, herbes
    s.arbres(np.asarray([ORME], dtype=float), "parc-cour")
    s.installer_plantes(list(herbes()), "parc-cour")
    from placette import graines
    s.installer_plantes(list(graines()), "parc-banc", fixe=True)
    ourlets(s)
    # La fourche et la croupe passent après tous les autres semis du plateau.
    s.variante(flore_col.PARENT, flore_col.SORBIER.nom, *flore_col.CRETE,
               flore_col.RAYON, flore_col.ANGLE, flore_col.COL)
    s.installer_plantes(list(flore_col.accotements()), flore_col.COL)
    from flore_bordures import abords_locaux
    abords_locaux(s)
    from flore_prairie import peupler as planter_ouest
    planter_ouest(s)
    from flore_trouee import peupler as planter_trouee
    planter_trouee(s)
    berges(s)
    s.ecrire(sortie)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sortie", type=Path, default=MONDE)
    parser.add_argument("--obstacles", type=Path, help="Exclusions matérialisées par bati.py")
    a = parser.parse_args()
    construire(a.sortie, a.obstacles)
