"""Monter les tirages de l’atlas sur des feuilles A3 paysage et contrôler les renvois."""
import argparse
import csv
import json
import math
import os
import sys
import unicodedata
from pathlib import Path

import pypdfium2 as pdfium
from pypdf import PdfReader, PdfWriter
from pypdf.generic import ArrayObject, DecodedStreamObject, DictionaryObject, NameObject
from reportlab import rl_config
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A3, landscape
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

from choix import CARTES, RACINE, ORIGINES, PROPOSITIONS, WEB, dossier, editions, lire, ouvrir, table

sys.path.insert(0, str(RACINE / "outils"))
from atelier.plateau import Plateau

rl_config.useA85 = 0
W, H = landscape(A3)
BLEU, NUIT, PIN = "#112d3b", "#0c2532", "#20515a"
EAU, OR, SABLE, CUIVRE = "#9ce0d4", "#e7bb72", "#f5f2e7", "#955131"
ENCRE, VERT, GRIS, FILET = "#163743", "#1a6c66", "#506970", "#b8c5bb"
MAUVE, ROSE = "#e5b4fb", "#f7b19d"
VIGNETTES = {1: "La Cité du Départ", 2: "Urbus"}
COULEURS = {"œuvre": EAU, "fans": MAUVE, "projet": OR, "invention": "#ffa3a7"}
TITRES = {1: "Les trois routes de Tolbana", 2: "Les terres en table"}
ACCROCHES = {
    1: "La tour-horloge donne sur les trois routes du nord. À l’ouest, le chemin glisse sous les branches "
       "d’Horunka. À l’est, la route de Medai longe les lacs. Toutes trois rejoignent les terrasses de Tolbana.",
    2: "Quatre volées de pierre dévalent la falaise. Traversez la prairie puis le quartier du portail "
       "à Urbus. Les falaises se rapprochent au défilé. Les lianes annoncent la forêt de Taran.",
}
PRIORITES = {
    1: ("cite horunka tolbana medai rezeru tour rata place grotte palais ruines prairie lacs eglise "
        "lac-so table foret marais dalhari canyon montagne hauts-no hauts-ne vallee sylve moulins port anse cascade"),
    2: ("seuil urbus marome taran tour jardin defile foret marches champ prairies crete paturon vallon "
        "aride grotte ravin pont pature filon clocher carriere cascade etroit lianes dalles"),
}
TOURS = {4: [3, 3, 3, 3, 3, 3, 2], 6: [3, 3, 4]}


def polices(dossier_polices):
    for nom, fichier in [("G", "georgia"), ("GB", "georgiab"), ("GI", "georgiai"),
                         ("S", "segoeui"), ("D", "seguisb"), ("B", "segoeuib")]:
        pdfmetrics.registerFont(TTFont(nom, str(dossier_polices / (fichier + ".ttf"))))


def fr(x, p=0):
    return f"{x:,.{p}f}".replace(",", " ").replace(".", ",").replace("-", "−")


def exterieur(n):
    return CARTES / f"{n:03}-v{2 if n == 1 else 1}"


def donnees(n):
    d = exterieur(n)
    if n < 3:
        poids = PRIORITES[n].split()
        types = {v: k for k, v in ORIGINES.items()}
        with (d / "donnees/reperes.csv").open("r", encoding="utf-8-sig", newline="") as f:
            lignes = {p["id"]: p for p in csv.DictReader(f, strict=True)}
        sites = []
        for j, k in enumerate(poids):
            p = lignes[k]
            sites.append(dict(id=k, titre=p["nom"], x=float(p["x_est_m"]), y=float(p["y_sud_m"]),
                              rang=1 if j < 8 else 2, origine=types[p["appui_principal"]]))
        itin = json.loads(lire(d / "donnees/itineraires.json"))
        v = next(iter(itin["circuits"].values()))
        points = []
        for cle in v["troncons"]:
            trace = itin["troncons"][cle]["points"]
            points.extend((x, y, z) for _, x, y, z in trace)
        return dict(etage=n, edition=d.name, rayon=float(lignes["plateau"]["rayon_indicatif_m"]),
                    sites=sites, vues=[], accroche=ACCROCHES[n], titre=TITRES[n],
                    trajet=v["nom"], xyz=points, compte=len(lignes))
    a = ouvrir(n)
    v = a["voies"][0]
    relief = Plateau(dossier(n)).relief
    a["xyz"] = [(x, y, relief.altitude(x, y)) for x, y in v["trace"]]
    a["trajet"], a["compte"] = v["titre"], len(a["sites"])
    return a


def lignes(t, font, taille, largeur):
    resultat = []
    courant = ""
    for mot in t.split(" "):
        s = (courant + " " + mot).lstrip()
        if courant and pdfmetrics.stringWidth(s, font, taille) > largeur:
            resultat.append(courant)
            courant = mot
        else:
            courant = s
    if courant:
        resultat.append(courant)
    return resultat


def longueur(points):
    return sum(math.dist(x[:2], y[:2]) for x, y in zip(points, points[1:]))


class Livre:
    """Toutes les cotes graphiques sont mesurées depuis le coin haut gauche."""
    def __init__(self, dossier_presse):
        self.base = dossier_presse
        self.fichier = self.base / "montage.pdf"
        self.c = Canvas(str(self.fichier), pagesize=(W, H), pageCompression=1, invariant=True, lang="fr")
        self.c.setTitle("Aincrad · Atlas des plateaux")
        self.c.setAuthor("Aincrad · Atelier de cartographie")
        self.c.setSubject("Reconstitution 2D et coupes de projet du premier Aincrad")
        self.c.setCreator("Aincrad · Édition de travail")
        self.c.showOutline()
        self.montage = []
        self.table = {}
        self.pages = []
        self.compteur_liens = 0
        self.compteur_externes = 0
        self.fonds = {}
        self.texte_hors_page = []
        self.sans_glyphe = set()
        self.noms = {}
        self.cahier = json.loads(lire(self.base / "planches.json"))
        self.paliers = json.loads(lire(self.base / "niveaux.json"))
        self.visites = [1, 2] + [n for n in editions() if n != 58] + [58]
        self.a = {n: donnees(n) for n in self.visites}
        self.suivantes = {}
        self.feuille("couverture", "Aincrad", 0)
        self.feuille("sommaire", "Choisir un étage", 0)
        for n in self.visites:
            self.suivantes[n] = []
            self.feuille(f"m{n}", f"{n:03} · " + self.a[n]["titre"], 0, n=n)
            for i, p in enumerate(self.cahier):
                if p["n"] != n:
                    continue
                q = f"p{i}"
                self.suivantes[n].append(q)
                self.feuille(q, p["titre"], 1, n=n, dessin=i)
            debut = 1
            for nombre in TOURS.get(n, []):
                fin = debut + nombre - 1
                q = f"t{n}-{debut}"
                self.suivantes[n].append(q)
                self.feuille(q, f"Tour · Niveaux {debut:02} à {fin:02}", 1, n=n, serie=range(debut, fin+1))
                debut += nombre
            if n in TOURS:
                assert debut - 1 == len(self.a[n]["interieurs"])
        attendues = 2 + len(self.visites) + len(self.cahier) + sum(map(len, TOURS.values()))
        assert len(self.table) == len(self.pages) == attendues
        assert {p["n"] for p in self.cahier} == set(editions())

    def feuille(self, cle, titre, rang, **kwargs):
        self.table[cle] = len(self.pages) + 1
        self.pages.append(dict(cle=cle, titre=titre, rang=rang, **kwargs))

    def rect(self, x, y, w, h, teinte, filet=None, ep=.6, courbe=0):
        c = self.c
        c.setLineWidth(ep)
        if teinte:
            c.setFillColor(HexColor(teinte))
        if filet:
            c.setStrokeColor(HexColor(filet))
        c.roundRect(x, H-y-h, w, h, courbe, stroke=int(bool(filet)), fill=int(bool(teinte)))

    def disque(self, x, y, r, teinte, filet=None, ep=.8):
        if teinte:
            self.c.setFillColor(HexColor(teinte))
        if filet:
            self.c.setStrokeColor(HexColor(filet))
        self.c.setLineWidth(ep)
        self.c.circle(x, H-y, r, stroke=int(bool(filet)), fill=int(bool(teinte)))

    def trait(self, x, y, u, v, couleur=FILET, ep=.7):
        self.c.setStrokeColor(HexColor(couleur))
        self.c.setLineWidth(ep)
        self.c.line(x, H-y, u, H-v)

    def courbe(self, pts, teinte=None, filet=None, ep=.8):
        chemin = self.c.beginPath()
        chemin.moveTo(pts[0][0], H-pts[0][1])
        for x, y in pts[1:]:
            chemin.lineTo(x, H-y)
        if teinte:
            chemin.close()
            self.c.setFillColor(HexColor(teinte))
        if filet:
            self.c.setStrokeColor(HexColor(filet))
            self.c.setLineWidth(ep)
        self.c.drawPath(chemin, stroke=int(bool(filet)), fill=int(bool(teinte)))

    def txt(self, x, y, t, font="S", taille=12, couleur=ENCRE, align="g", largeur=None, minimum=8):
        t = unicodedata.normalize("NFC", t)
        f = pdfmetrics.getFont(font)
        t = t.replace(" ", " ")
        longueur_t = pdfmetrics.stringWidth(t, font, taille)
        if largeur and longueur_t > largeur:
            taille = max(minimum, taille*largeur/longueur_t)
            longueur_t = pdfmetrics.stringWidth(t, font, taille)
        x -= {"g": 0, "m": .5, "d": 1}[align] * longueur_t
        if x < -1 or x+longueur_t > W+1 or y-taille < -1 or y > H-2 or (largeur and longueur_t > largeur+1):
            self.texte_hors_page.append((self.c.getPageNumber(), t, x, y, longueur_t, largeur))
        for ch in set(t):
            if ord(ch) not in f.face.charWidths:
                self.sans_glyphe.add((font, ch))
        self.c.setFont(font, taille)
        self.c.setFillColor(HexColor(couleur))
        self.c.drawString(x, H-y, t)
        return longueur_t

    def paragraphe(self, x, y, w, h, t, font="S", taille=14, couleur=ENCRE, avance=1.38, mini=11):
        while True:
            ls = lignes(t, font, taille, w)
            if taille*(1+(len(ls)-1)*avance) < h:
                break
            taille -= .25
            if taille < mini:
                raise ValueError(f"{self.c.getPageNumber()} · place insuffisante pour « {t} »")
        for i, s in enumerate(ls):
            self.txt(x, y+taille*(1+i*avance), s, font, taille, couleur, largeur=w)
        return y + taille*(1+avance*(len(ls)-1))

    def lien(self, cle, x, y, w, h):
        assert min(x, y) >= -.1 and x+w < W+.1 and y+h < H+.1, (cle, x, y, w, h)
        cadre = (x, H-y-h, x+w, H-y)
        if cle.startswith("https://"):
            assert cle.startswith(WEB + "/")
            self.c.linkURL(cle, cadre, thickness=0)
            self.compteur_externes += 1
        else:
            assert cle in self.table, cle
            self.c.linkAbsolute("", cle, Rect=cadre, thickness=0)
            self.compteur_liens += 1

    def vue(self, n, i, x, y, w, h, axe=.5):
        if n not in self.fonds:
            self.fonds[n] = ImageReader(str(self.base / f"{n:03}-vues.jpg")).getSize()
        pw, ph = self.fonds[n]
        r = (pw-12)/(ph-12)
        a = max(w, h*r)
        b = a/r
        X = x+(w-a)/2 - (i%2)*(a*pw/(pw-12)) - a*6/(pw-12)
        Y = y+(h-b)*axe - (i//2)*(b*ph/(ph-12)) - b*6/(ph-12)
        self.c.saveState()
        masque = self.c.beginPath()
        masque.rect(x, H-y-h, w, h)
        self.c.clipPath(masque, stroke=0)
        self.c.drawImage(str(self.base / f"{n:03}-vues.jpg"), X, H-Y-2*b*ph/(ph-12),
                         2*a*pw/(pw-12), 2*b*ph/(ph-12))
        self.c.restoreState()

    def losange(self, x, y, r, teinte=OR):
        self.courbe([(x-r, y), (x, y-r), (x+r, y), (x, y+r)], teinte)

    def fronton(self, cx, cy, scale):
        # Insigne de la carte. La silhouette de la page suivante est à l’échelle des diamètres.
        self.c.saveState()
        self.c.translate(cx, H-cy)
        self.c.scale(scale, scale)
        self.c.translate(0, -H)
        for r in (90, 94):
            self.disque(0, 0, r, None, "#48656a", 1.1)
        for i in range(60):
            a = math.tau*i/60
            x, y = math.cos(a), math.sin(a)
            r = 104 if i % 5 == 0 else 98
            self.trait(94*x, 94*y, r*x, r*y, OR if i % 5 == 0 else "#557174", 1.3)
        for i in range(4):
            x, y = [(-1, 0), (1, 0), (0, 1), (0, -1)][i]
            self.trait(82*x, 82*y, 121*x, 121*y, OR, 1.3)
            self.losange(109*x, 109*y, 4)
        self.courbe([(-33, -30), (0, -79), (33, -30)], None, OR, 2.4)
        self.trait(-33, -30, 33, -30, OR, 2.4)
        self.courbe([(0, -66), (-14, -38), (14, -38)], OR)
        for i, (w, y, w2) in enumerate([(41, -21, 33), (59, -1, 47), (49, 20, 33), (21, 44, 0)]):
            b = y+12 if i != 3 else 73
            self.courbe([(-w, y), (w, y), (w2, b), (-w2, b), (-w, y)], None, OR, 2.3)
            if i < 3:
                self.trait(-w+11, y+5, w-11, y+5, "#a78559", 1.2)
        self.c.restoreState()

    def couverture(self):
        self.rect(0, 0, W, H, NUIT)
        self.rect(21, 21, W-42, H-42, None, "#b2925e", .65)
        self.fronton(229, 207, 1.05)
        for x in (86, 372):
            self.losange(x, 392, 3.4)
        self.txt(229, 398, "A I N C R A D", "GB", 40, SABLE, "m", 258)
        self.txt(229, 451, "Atlas des plateaux", "GI", 29, OR, "m")
        self.trait(146, 492, 312, 492, "#6a766d")
        self.losange(229, 492, 3)
        self.txt(229, 544, "Du portail de la Cité", "G", 19, SABLE, "m")
        self.txt(229, 574, "aux arcades du palais rouge", "G", 19, SABLE, "m")
        self.txt(229, 636, "CARTES   /   COUPES   /   PLANS DE TOURS", "D", 10.5, EAU, "m")
        self.rect(113, 686, 232, 46, OR, None, courbe=2)
        self.txt(229, 715, "Choisir un étage", "B", 15, NUIT, "m")
        self.lien("sommaire", 113, 685, 232, 48)
        self.txt(229, 780, f"Interprétation du premier Aincrad   ·   {len(self.pages)} pages", "S", 11.6, "#c8d8d6", "m")
        x0, larg = 442, W-480
        for n, t, i, x, y, w, h in (
                (66, "La rose des trois gouttes", 1, x0, 38, larg, 376),
                (10, "Le grand étendage", 1, x0, 422, (larg-8)/2, 187),
                (36, "Les sept bouches", 1, x0+(larg+8)/2, 422, (larg-8)/2, 187),
                (65, "Les cours englouties", 0, x0, 617, larg, H-655)):
            self.vue(n, i, x, y, w, h, .38 if n == 66 else .55)
            legende = f"{n:03}   /   {t}"
            self.rect(x, y+h-28, pdfmetrics.stringWidth(legende, "D", 11.5)+27, 28, NUIT)
            self.txt(x+12, y+h-10, legende, "D", 11.5, SABLE)
            self.lien(f"m{n}", x, y, w, h)

    def sommaire(self):
        self.rect(0, 0, W, H, SABLE)
        self.rect(0, 0, 310, H, NUIT)
        self.txt(155, 60, "LA MONTÉE", "B", 13, OR, "m")
        self.txt(155, 86, "Diamètres du projet", "GI", 16, SABLE, "m")
        for a in table("superficies"):
            n = int(a["etage"])
            y = 625 - 4.93*(n-1)
            w = float(a["diametre_equivalent_m"])*.0113
            col = MAUVE if n == 58 else OR if n in self.visites else "#486469"
            self.trait(155-w, y, 155+w, y, col, 2.4 if n in self.visites else 1)
            if n in self.visites:
                self.lien(f"m{n}", 155-w, y-2, w*2, 4)
            if n in [1, 9, 22, 35, 40, 50, 58, 61, 75, 100]:
                self.txt(144-w, y+3, f"{n:03}", "D", 9.5, col, "d")
        self.txt(155, 652, "Espacement vertical schématique", "S", 10.5, "#acc8c8", "m")
        self.txt(155, 703, f"{len(self.visites)-1} disques retenus", "G", 19, SABLE, "m")
        self.txt(155, 733, "1 ancienne lecture à part", "G", 16, MAUVE, "m")
        self.txt(155, 791, "A I N C R A D    /    0 2", "D", 11, OR, "m")
        self.lien("couverture", 55, 768, 200, 39)
        self.txt(352, 68, "Choisir un étage", "G", 36, ENCRE)
        self.txt(W-43, 65, "ATLAS   /   PREMIER SAO", "B", 11.2, VERT, "d")
        self.txt(352, 103, "Chaque ligne ouvre la carte et les pages qui la suivent. Les numéros à droite sont les pages du livre.", "S", 14)
        largeur = (W-352-42-34)/2
        rangs = math.ceil(len(self.visites)/2)
        for i, n in enumerate(self.visites):
            x = 352 + (largeur+34)*(i//rangs)
            y = 147 + (i % rangs)*558/rangs
            col = "#833b6f" if n == 58 else CUIVRE if n in (9, *PROPOSITIONS) else VERT
            cle = f"m{n}"
            self.trait(x, y+11, x+largeur, y+11)
            self.txt(x, y, f"{n:03}", "B", 13, col)
            self.txt(x+42, y, self.a[n]["titre"], "G", 14.3, col if n in (9, 58, *PROPOSITIONS) else ENCRE, largeur=largeur-90)
            self.txt(x+largeur, y, str(self.table[cle]), "D", 12, col, "d")
            self.lien(cle, x, y-18, largeur, 28)
        self.txt(352, 724, "COMMENT LIRE CES CARTES", "B", 11.2, VERT)
        self.paragraphe(352, 734, W-397, 79,
            "Le cuivre signale le 009 exploratoire et quatre cartes libres. Sur les 010, 036, 065 et 066, le carré rose désigne une invention, "
            "le triangle une extrapolation. Toutes les positions et peintures sont proposées. Le 058 reste hors série. "
            "Le japonais réédité situe sa montagne au 055.",
            taille=13.4)
        self.lien(WEB+"/tree/main/docs/cartes", 352, 708, 215, 23)


    def navigation(self, indice, n, retour=False):
        self.rect(0, H-42, W, 42, NUIT)
        self.trait(0, H-42, W, H-42, "#9d8b63", .85)
        y = H-16.5
        self.losange(39, y-4, 4)
        self.txt(55, y, "AINCRAD   /   SOMMAIRE", "B", 11.6, OR)
        self.lien("sommaire", 20, H-40, 196, 38)
        if retour:
            self.txt(240, y, f"CARTE DU {n:03}", "B", 11.2, EAU)
            self.lien(f"m{n}", 225, H-40, 132, 38)
        t = "Ancienne attribution · hors série" if n == 58 else "Plateau "+f"{n:03}"
        self.txt(W/2, y, t, "GI", 13, MAUVE if n == 58 else SABLE, "m")
        feuille = self.pages[indice]
        passage = None
        if n == 58:
            passage = ("Voir le 055 retenu", "m55")
        elif "dessin" in feuille:
            plan = self.cahier[feuille["dessin"]]
            liens = {(3, "racines"): ("Monter au 004", "m4"), (4, "granit"): ("Monter au 005", "m5"),
                     (5, "cristal"): ("Monter au 006", "m6"), (6, "pentagone"): ("Monter au 007", "m7")}
            passage = liens.get((n, plan["id"]))
            voisins = {(4, "dix"): (7, "froid"), (7, "froid"): (4, "dix"),
                       (65, "cage"): (66, "palier"), (66, "palier"): (65, "cage")}
            if (n, plan["id"]) in voisins:
                autre = voisins[n, plan["id"]]
                j = next(j for j, p in enumerate(self.cahier) if (p["n"], p["id"]) == autre)
                passage = (f"Vers le {autre[0]:03}", f"p{j}")
        elif "serie" in feuille:
            if n == 4 and 18 in feuille["serie"]:
                j = next(j for j, p in enumerate(self.cahier) if (p["n"], p["id"]) == (4, "dix"))
                passage = ("La porte cachée", f"p{j}")
            elif sum(TOURS[n]) in feuille["serie"]:
                passage = (f"Monter au {n+1:03}", f"m{n+1}")
        if passage:
            self.txt(875, y, passage[0], "D", 11.6, OR, "d")
            self.lien(passage[1], 746, H-40, 144, 38)
        for i, t, x in [(-1, "Précédente", W-276), (1, "Suivante", W-178)]:
            if 0 <= indice+i < len(self.pages):
                self.txt(x, y, t, "D", 11.5, SABLE)
                self.lien(self.pages[indice+i]["cle"], x-10, H-40, 84, 38)
        self.txt(W-32, y, f"{indice+1:02}  /  {len(self.pages)}", "B", 11.8, OR, "d")

    def signe(self, x, y, r, origine):
        self.disque(x, y, r+1.5, NUIT, SABLE, .45)
        if origine == "œuvre":
            self.disque(x, y, r*.76, EAU)
        elif origine == "fans":
            self.losange(x, y, r, MAUVE)
        elif origine == "invention":
            self.rect(x-r*.68, y-r*.68, 1.36*r, 1.36*r, COULEURS[origine])
        else:
            self.courbe([(x, y-r), (x+.95*r, y+.72*r), (x-.95*r, y+.72*r)], OR)

    def echelle(self, a, s, cx, cy, r):
        n = a["etage"]
        for rayon, teinte, poids in [(r, NUIT, 1.15), (r+3, "#af9667", .9), (r+14, "#b8b7a3", .4)]:
            self.disque(cx, cy, rayon, None, teinte, poids)
        for i in range(120):
            t = math.tau*i/120
            x, y = math.cos(t), math.sin(t)
            q = r+(14 if i % 10 == 0 else 10 if i % 5 == 0 else 7)
            self.trait(cx+(r+3)*x, cy+(r+3)*y, cx+q*x, cy+q*y, PIN, .8 if i % 5 == 0 else .44)
        self.txt(cx, cy-r-20, "N", "GB", 11.6, ENCRE, "m")
        self.txt(cx, cy+r+27, "S", "G", 9.2, GRIS, "m")
        for x, t in [(cx-r-23, "O"), (cx+r+23, "E")]:
            self.txt(x, cy+3, t, "G", 9.2, GRIS, "m")
        self.txt(33, 72, f"{n:03}", "G", 44, "#804876" if n == 58 else ENCRE)
        self.txt(36, 94, "HORS SÉRIE" if n == 58 else "PLATEAU", "B", 11.4, VERT)
        self.txt(758, 54, "DIAMÈTRE", "B", 10.2, VERT, "d")
        self.txt(758, 78, fr(2*a["rayon"])+" m", "G", 16.4, ENCRE, "d")
        self.txt(758, 98, fr(math.pi*(a["rayon"]/1000)**2, 2)+" km²", "S", 12.6, GRIS, "d")
        m = min((100, 200, 500, 1000), key=lambda v: abs(s*v-78))
        x, y = 41, 743
        for i in range(4):
            self.rect(x+s*m*i/4, y, s*m/4, 5, SABLE if i % 2 else ENCRE, ENCRE, .7)
        self.txt(x, y-7, "0", "D", 10, ENCRE, "m")
        self.txt(x+m*s, y-7, "1 km" if m == 1000 else f"{m} m", "D", 10, ENCRE, "m")
        self.txt(41, 771, "Échelle du plan", "S", 10.8, GRIS)
        legende = [("œuvre", "Motif des œuvres"), ("fans", "Apport de lecteurs"), ("projet", "Extrapolation")]
        if n in PROPOSITIONS:
            legende.append(("invention", "Invention"))
        for i, (k, t) in enumerate(legende):
            y = 773 - (len(legende)-i)*(18 if n in PROPOSITIONS else 21)
            self.signe(643, y, 4.65, k)
            self.txt(658, y+4, t, "D", 11.4)
        self.trait(637, 773, 649, 773, CUIVRE, 3.2)
        self.txt(658, 777, "Parcours tracé", "D", 11.4)

    def noms_du_plan(self, a, s, cx, cy):
        n, sites = a["etage"], a["sites"]
        priorite = lambda p: (p["rang"], p["id"] not in a["vues"], p["origine"] == "projet")
        possibles = []
        for p in sorted(sites, key=priorite):
            if p["rang"] > 2 and p["id"] not in a["vues"]:
                continue
            x, y = cx+p["x"]*s, cy+p["y"]*s
            if any(math.hypot(x-u, y-v) < 14 for _, u, v in possibles):
                continue
            possibles.append((p, x, y))
        interdits = [(0, 0, 160, 105), (640, 0, 155, 110), (0, 712, 180, 75), (620, 695, 165, 95),
                     (cx-12, 0, 24, 43), (cx-10, 758, 20, 32), (0, cy-14, 33, 28), (758, cy-14, 37, 28)]
        for p, x, y in possibles:
            interdits.append((x-6.2, y-6.2, 12.4, 12.4))
        labels = []
        def place(x, y, w, h):
            if x < 21 or y < 24 or x+w > 773 or y+h > 782:
                return False
            return all(x+w+1.3 < u or u+l+1.3 < x or y+h+1.4 < v or v+b+1.4 < y for u, v, l, b in interdits)
        for p, x, y in possibles:
            t = p["titre"]
            majeur = p["rang"] <= 1
            font = "GB" if majeur else "D"
            taille = 12.3 if majeur else 10.7
            taille = min(taille, 155/pdfmetrics.stringWidth(t, font, 1))
            w, h = pdfmetrics.stringWidth(t, font, taille)+10, taille+6.9
            def essai():
                for j in [9, 17, 26, 39, 55]:
                    a1 = [(j, -h/2), (-w-j, -h/2), (-w/2, -h-j), (-w/2, j),
                          (j, -h-j+4), (-w-j, -h-j+4), (j, j-4), (-w-j, j-4)]
                    for u, v in a1:
                        if place(x+u, y+v, w, h):
                            return x+u, y+v
            depart = essai()
            if not depart:
                if majeur:
                    raise ValueError(f"{n} · pas de place pour {t}")
                continue
            u, v = depart
            interdits.append((u, v, w, h))
            labels.append((p, x, y, t, font, taille, u, v, w, h))
        self.noms[n] = [p["id"] for p, *_ in labels]
        for p, x, y, _, __, ___, u, v, w, h in labels:
            b, d = min(max(x, u), u+w), min(max(y, v), v+h)
            if math.hypot(b-x, d-y) > 10:
                self.trait(x, y, b, d, NUIT, 1.9)
                self.trait(x, y, b, d, SABLE, .84)
        for p, x, y, t, f, taille, u, v, w, h in labels:
            self.signe(x, y, 5.2 if p["rang"] == 1 else 4.3, p["origine"])
            self.rect(u, v, w, h, NUIT, SABLE, .36, 2.4)
            self.txt(u+5, v+h-5, t, f, taille, "#fff9e8" if f == "GB" else "#e2f0ec")
            ref = next((i for i, q in enumerate(self.cahier) if q["n"] == n and p["id"] in q["points"]), None)
            if ref is not None:
                self.lien("p"+str(ref), u, v, w, h)

    def profil(self, a, x, y, w):
        pts = a["xyz"]
        cumuls = [0]
        for p, q in zip(pts, pts[1:]):
            cumuls.append(cumuls[-1]+math.dist(p[:2], q[:2]))
        assert all(q[2] is not None for q in pts)
        z0, z1 = min(q[2] for q in pts), max(q[2] for q in pts)
        pts = [(x+w*d/cumuls[-1], y+52-(z-z0)*39/max(1, z1-z0)) for d, (_, __, z) in zip(cumuls, pts)]
        self.txt(x, y, a["trajet"], "D", 12.1, EAU, largeur=w-86)
        self.txt(x+w, y, fr(cumuls[-1]/1000, 2)+" km", "B", 12.7, OR, "d")
        self.courbe([(x, y+54), *pts, (x+w, y+54)], "#225463")
        self.courbe(pts, None, OR, 1.25)
        self.trait(x, y+54, x+w, y+54, "#598187", .45)
        legende = "Relief en surface, y compris au-dessus des galeries" if a["etage"] == 65 else "Relief du projet le long du tracé"
        self.txt(x, y+71, legende, "S", 10.2, "#c8dbda", largeur=w-92)
        self.txt(x+w, y+71, fr(z0, 1)+" à "+fr(z1, 1)+" m", "D", 10.8, SABLE, "d")


    def carte(self, n):
        a = self.a[n]
        r, cx, cy = 350, 396, 402
        s = r/a["rayon"]
        self.rect(0, 0, W, H-42, SABLE)
        self.rect(792, 0, W-792, H-42, BLEU)
        self.trait(792, 0, 792, H-42, OR, 1)
        self.c.drawImage(str(self.base / f"{n:03}.jpg"), cx-r, H-cy-r, 2*r, 2*r)
        self.echelle(a, s, cx, cy, r)
        trace = [(cx+x*s, cy+y*s) for x, y, _ in a["xyz"]]
        self.c.saveState()
        self.c.setLineJoin(1)
        self.c.setLineCap(1)
        self.courbe(trace, None, "#fff2c6", 3.65)
        self.courbe(trace, None, "#9d4929", 2.15)
        self.c.restoreState()
        self.noms_du_plan(a, s, cx, cy)
        x, w = 820, W-848
        col = MAUVE if n == 58 else OR
        titre = a["titre"].removeprefix("Hors série · ")
        drapeau = {9: "ÉTUDE EXPLORATOIRE", 58: "HORS SÉRIE   /   ATTRIBUTION ÉCARTÉE"}.get(n, "VUE DU PLATEAU")
        self.txt(x, 34, "CARTE LIBRE" if n in PROPOSITIONS else drapeau, "B", 11.3, col)
        self.txt(x+w, 34, f"{a['compte']} repères", "D", 10.9, "#cee4df", "d")
        self.paragraphe(x, 47, w, 62, titre, "G", 27, SABLE, 1.13, 20)
        self.vue(n, 0, x, 122, w, 173)
        for i in [1, 2, 3]:
            self.vue(n, i, x+(i-1)*(w+5)/3, 300, (w-10)/3, 61)
        legende = VIGNETTES[n] if n <= 2 else next(q["titre"] for q in a["sites"] if q["id"] == a["vues"][0])
        self.txt(x, 380, legende+"   /   Interprétation", "GI", 11.4, col, largeur=w)
        self.paragraphe(x, 393, w, 107, a["accroche"], "S", 14.5, SABLE, 1.34, 11)
        self.trait(x, 513, x+w, 513, "#5e7779")
        self.profil(a, x, 538, w)
        self.trait(x, 625, x+w, 625, "#5e7779")
        suite = [q for q in self.suivantes[n] if not q.startswith("t")]
        self.txt(x, 647, "PLANS DE DÉTAIL" if suite else "DANS LE LECTEUR", "B", 10.6, OR)
        if n in TOURS:
            suite.append(f"t{n}-1")
        if not suite:
            t = ("Zoomez sur les quartiers de la Cité, ouvrez les passages et entrez dans les vingt niveaux de la tour."
                 if n == 1 else "De la porte au jardin caché, le lecteur sépare le plan des rues d’Urbus et celui de sa couronne.")
            self.paragraphe(x, 662, w, 64, t, "S", 13.5, SABLE)
        for i, cle in enumerate(suite):
            y = 670 + i*min(24, 93/max(1, len(suite)-1))
            page = self.table[cle]
            nom = self.pages[page-1]["titre"]
            if cle.startswith("t"):
                nom = f"Tour · Les {sum(TOURS[n])} niveaux"
            self.txt(x, y, nom, "D", 12.35, EAU, largeur=w-48)
            self.txt(x+w, y, f"p. {page}", "D", 11.7, EAU, "d")
            self.lien(cle, x, y-13, w, 17)
        t = "Fiche du plateau et sources en ligne"
        self.txt(x, 785, t, "D", 11.4, col)
        self.txt(x+w, 785, "GitHub", "S", 10.8, "#c8dcd8", "d")
        self.lien(WEB+f"/blob/main/etages/{n:03}.md", x, 771, w, 22)

    def ajouter(self, nom, i, x, y, largeur, hauteur):
        self.montage.append((self.c.getPageNumber()-1, nom, i, x, y, largeur, hauteur))

    def plan(self, i):
        self.rect(0, 0, W, H-42, NUIT)
        h = H-42
        w = h*1240/880
        self.ajouter("planches", i, (W-w)/2, 0, w, h)
        # Les cartouches reliant les étages, dans les coordonnées de la planche.
        p = self.cahier[i]
        passages = {(4, "dix"): ((7, "froid"), [(606, 200, 136, 42), (585, 261, 140, 158), (875, 515, 316, 52)]),
                    (7, "froid"): ((4, "dix"), [(570, 223, 202, 76), (612, 323, 180, 180), (875, 449, 316, 52)]),
                    (65, "cage"): ((66, "palier"), [(563, 149, 193, 42)]),
                    (66, "palier"): ((65, "cage"), [(597, 626, 193, 42)])}
        if (p["n"], p["id"]) in passages:
            autre, cadres = passages[p["n"], p["id"]]
            j = next(j for j, q in enumerate(self.cahier) if (q["n"], q["id"]) == autre)
            for x, y, a, b in cadres:
                self.lien(f"p{j}", (W-w)/2+x*w/1240, y*h/880, a*w/1240, b*h/880)

    def tour(self, n, intervalle):
        a = self.a[n]
        self.rect(0, 0, W, H-42, SABLE)
        self.rect(0, 0, W, 119, BLEU)
        self.txt(39, 39, f"AINCRAD    /    PLATEAU {n:03}    /    INTÉRIEUR", "B", 11, OR)
        self.txt(38, 89, "La tour du canyon" if n == 4 else "La tour du désert", "G", 31.5, SABLE)
        self.txt(W-40, 50, f"Niveaux {intervalle[0]:02} à {intervalle[-1]:02}", "G", 23, OR, "d")
        self.txt(W-40, 84, "Plans de projet   /   Altitudes depuis la base de la tour", "S", 13.3, SABLE, "d")
        m = len(intervalle)
        pas = (W-44)/m
        for j, niveau in enumerate(intervalle):
            p = a["interieurs"][f"tour-{niveau:02}"]
            numero = next(i for i, q in enumerate(self.paliers) if q["n"] == n and q["numero"] == niveau)
            x, w = 42+j*pas, pas-40
            cote = min(w, 371)
            if j:
                self.trait(x-20, 144, x-20, 700)
            self.txt(x, 166, f"{niveau:02}", "GB", 21, CUIVRE)
            self.txt(x+42, 166, p["name"], "G", 17.25, ENCRE, largeur=w-42)
            self.ajouter("niveaux", numero, x+(w-cote)/2, 180, cote, cote)
            y = 197+cote
            self.txt(x, y, f"Sol +{fr(p['h'], 1)} m", "B", 11.8, VERT)
            self.txt(x+w, y, "Tracé de "+fr(p["distance"], 1)+" m", "D", 11.8, VERT, "d")
            self.trait(x, y+12, x+w, y+12)
            y2 = self.paragraphe(x, y+22, w, 655-y, p["dessin"], "S", 13.55, ENCRE, 1.32)
            if m == 4 and niveau == 10:
                self.paragraphe(x, y2+11, w, 669-y2, p["appui"], "S", 12, GRIS, 1.34)
            cles = p["dims"] + [f"L{k:03}" for k in p["sources"]]
            self.txt(x, 693, "Appuis    "+ "   ".join(cles), "D", 10.6, GRIS, largeur=w)
        self.trait(39, 715, W-39, 715, "#8da59c")
        self.disque(46, 751, 5, None, VERT, 2.2)
        self.txt(61, 755, "Entrée", "D", 12.3, VERT)
        self.losange(137, 751, 7, CUIVRE)
        self.txt(153, 755, "Sortie", "D", 12.3, CUIVRE)
        self.trait(220, 751, 242, 751, CUIVRE, 2.25)
        self.txt(252, 755, "Trajet en plan", "D", 12.3)
        cle = "tour-10" if n == 4 and 10 in intervalle else "tour-18" if n == 4 and 18 in intervalle else "tour-01"
        if n == 4 and 20 in intervalle:
            cle = "tour-20"
        note = a["interieurs"][cle]["appui"]
        if n == 6 and 10 in intervalle:
            note = "Le décor de la salle est décrit au niveau 10. Le choix de terminer la tour à ce niveau et l’emplacement précis de la sortie vers le 007 relèvent du projet."
        self.paragraphe(413, 730, W-456, 58, note, "S", 12.7, GRIS, 1.34)

    def produire(self):
        for i, q in enumerate(self.pages):
            self.c.bookmarkPage(q["cle"], fit="Fit")
            self.c.addOutlineEntry(q["titre"], q["cle"], q["rang"], closed=not q["rang"])
            if i == 0:
                self.couverture()
            elif i == 1:
                self.sommaire()
            else:
                n = q["n"]
                if "dessin" in q:
                    self.plan(q["dessin"])
                elif "serie" in q:
                    self.tour(n, q["serie"])
                else:
                    self.carte(n)
                self.navigation(i, n, q["rang"] == 1)
            self.c.showPage()
        if self.texte_hors_page or self.sans_glyphe:
            raise ValueError((self.texte_hors_page, self.sans_glyphe))
        self.c.save()
        print("Pages", len(self.pages), "· libellés", sum(map(len, self.noms.values())),
              "· liens", self.compteur_liens, "· adresses", self.compteur_externes, flush=True)

    def assembler(self, sortie):
        ouvrages = {nom: PdfReader(self.base/(nom+".pdf")) for nom in ("planches", "niveaux")}
        assert len(ouvrages["planches"].pages) == len(self.cahier)
        assert len(ouvrages["niveaux"].pages) == len(self.paliers)
        src = PdfReader(self.fichier)
        dest = PdfWriter(clone_from=src)
        dest.metadata = {k: str(v) for k, v in src.metadata.items() if k not in ("/CreationDate", "/ModDate")}
        # Chaque planche conserve ses ressources et ses coordonnées. Un objet Form
        # évite de reparcourir les milliers de segments de tous les jardins.
        for j, (feuille, type_plan, i, x, y, w, h) in enumerate(self.montage):
            p = ouvrages[type_plan].pages[i]
            plan = p.mediabox
            assert not plan.left and not plan.bottom and not p.rotation
            dessin = DecodedStreamObject()
            dessin.set_data(p.get_contents().get_data())
            dessin[NameObject("/Type")] = NameObject("/XObject")
            dessin[NameObject("/Subtype")] = NameObject("/Form")
            dessin[NameObject("/BBox")] = plan
            dessin[NameObject("/Resources")] = p["/Resources"].clone(dest)
            page = dest.pages[feuille]
            code = NameObject(f"/Dessin{j}")
            dessins = page["/Resources"].setdefault(NameObject("/XObject"), DictionaryObject())
            dessins[code] = dest._add_object(dessin.flate_encode())
            sx, sy = w/float(plan.width), h/float(plan.height)
            ajout = DecodedStreamObject()
            ajout.set_data(f"q {sx:.9f} 0 0 {sy:.9f} {x:.7f} {H-y-h:.7f} cm {code} Do Q\n".encode())
            flux = page.raw_get("/Contents")
            if not isinstance(flux, ArrayObject):
                flux = ArrayObject([flux])
                page[NameObject("/Contents")] = flux
            flux.append(dest._add_object(ajout))
        dest.write(sortie)
        dest.close()
        print("Assemblage", len(self.montage), "planches et niveaux ·", sortie.stat().st_size, "octets", flush=True)

    def verifier(self, sortie):
        d = PdfReader(sortie)
        if len(d.pages) != len(self.pages):
            raise ValueError(f"{len(d.pages)} pages montées pour {len(self.pages)} attendues")
        textes = []
        with pdfium.PdfDocument(sortie) as epreuve:
            for page in epreuve:
                t = page.get_textpage()
                textes.append(t.get_text_bounded())
                t.close()
                page.close()
        if len(textes) != len(d.pages):
            raise ValueError("Pages illisibles")
        pages = {p.indirect_reference.idnum: i for i, p in enumerate(d.pages)}
        liens, adresses, cibles = 0, 0, set()
        portes = {j: [] for j, q in enumerate(self.pages) if "dessin" in q and self.cahier[q["dessin"]]["id"] in {"dix", "froid"}}
        escalier = {j: [] for j, q in enumerate(self.pages) if "dessin" in q and
                    (q["n"], self.cahier[q["dessin"]]["id"]) in {(65, "cage"), (66, "palier")}}
        for i, p in enumerate(d.pages):
            attendu = self.pages[i]
            assert abs(float(p.mediabox.width)-W) < .02 and abs(float(p.mediabox.height)-H) < .02
            for annotation in p.get("/Annots", []):
                action = annotation.get_object()
                if action.get("/Subtype") != "/Link":
                    continue
                x, y, u, v = map(float, action["/Rect"])
                assert -.1 <= x < u <= W+.1 and -.1 <= y < v <= H+.1
                if "/Dest" in action:
                    destination = pages[action["/Dest"][0].idnum]
                    assert 0 <= destination < len(d.pages)
                    cibles.add(destination)
                    if i in portes and destination in portes and destination != i:
                        portes[i].append(destination)
                    if i in escalier and destination in escalier and destination != i:
                        escalier[i].append(destination)
                    liens += 1
                else:
                    assert action["/A"]["/URI"].startswith(WEB+"/")
                    adresses += 1
            if "dessin" in attendu or "serie" in attendu:
                noms = [] if "dessin" in attendu else [self.a[attendu["n"]]["interieurs"][f"tour-{j:02}"]["name"] for j in attendu["serie"]]
                if "dessin" in attendu:
                    noms = [self.cahier[attendu["dessin"]]["titre"]]
            elif i < 2:
                noms = ["Choisir un étage"]
            else:
                noms = [self.a[attendu["n"]]["titre"].removeprefix("Hors série · ")]
            def plat(t):
                return "".join(unicodedata.normalize("NFC", t).lower().split()).replace("ﬁ", "fi").replace("ﬂ", "fl")
            texte = plat(textes[i])
            for t in noms:
                if plat(t) not in texte:
                    raise ValueError(f"Page {i+1} · titre perdu « {t} »")
        def reperes(entrees):
            for e in entrees:
                if isinstance(e, list):
                    yield from reperes(e)
                else:
                    yield d.get_destination_page_number(e)
        if list(reperes(d.outline)) != list(range(len(self.pages))):
            raise ValueError("Arborescence incomplète")
        if len(portes) != 2 or not all(len(cadres) == 4 for cadres in portes.values()):
            raise ValueError("Renvoi à revoir entre les deux portes")
        if len(escalier) != 2 or not all(len(cadres) == 2 for cadres in escalier.values()):
            raise ValueError("Renvoi à revoir entre les deux faces du château")
        if cibles != set(range(len(self.pages))):
            raise ValueError("Page sans lien entrant")
        if self.compteur_liens and (liens != self.compteur_liens or adresses != self.compteur_externes):
            raise ValueError("Liens perdus pendant l'assemblage")
        print(f"{len(self.pages)} titres et signets · {liens} liens internes · {adresses} liens d’archives", flush=True)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("presse", type=Path, help="Fonds et planches vectorielles de tirages.cjs")
    cli.add_argument("sortie", type=Path)
    cli.add_argument("--verifier", action="store_true", help="Relire le PDF sans le régénérer")
    cli.add_argument("--polices", type=Path, default=Path(os.environ.get("WINDIR", "")) / "Fonts")
    opts = cli.parse_args()
    livre = Livre(opts.presse)
    if opts.verifier:
        livre.verifier(opts.sortie)
    else:
        polices(opts.polices)
        livre.produire()
        cible = opts.presse / "assemblage.pdf"
        livre.assembler(cible)
        livre.verifier(cible)
        opts.sortie.parent.mkdir(parents=True, exist_ok=True)
        if opts.sortie.resolve() != cible.resolve():
            import shutil
            shutil.copyfile(cible, opts.sortie)
