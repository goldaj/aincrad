"""Sol commun du premier plateau, en mètres, X est, Z sud, origine à Horunka.

Le fichier comprimé en simple précision alimente à la fois les sommets, les
appuis physiques, l'implantation des modèles et les sondes d'itinéraires.
La grille fine du village conserve sa priorité dans les 320 m centraux.
"""
from __future__ import annotations

import csv
import gzip
import json
import math
import re
import zlib
from pathlib import Path

import numpy as np
from parcs import passerelles
from eperon import epaulement
from voirie import parcours

ROOT = Path(__file__).resolve().parents[2]
CARTE = ROOT / "docs/cartes/001-v2/donnees"
MONDE = ROOT / "jeu/monde"
ORIGINE = (-2240, -5280)
HORUNKA = (-2834, 218)
PAS, N, TUILE = 2.5, 4096, 64
NX, NZ = ORIGINE[0] + HORUNKA[0], ORIGINE[1] + HORUNKA[1]
INTERIEURS = {"roche", "colonnes", "citerne"}

# Centre, cap, portée, largeur et flèche partagés par le tablier et le
# terrassement. Ne pas déplacer l'axe du passage pour masquer une rive.
CULEES = {
    **passerelles(),
    "Chataigniers": (-2752.27, 999.48, 1.161, 51, 5.1, .77),
    "Tolbana": (240., -3083., 0., 46., 5.4, -.48),
    "TroisArches": (1641.25, 768.79, -.2438024, 54.64, 7.3, .77),
    "Chenaux": (1696., 748., -.424, 36., 4.7, .74),
    "Hauts": (2160., -1746., -2.31, 51., 4.3, .61),
}


def lire(nom):
    return json.loads((CARTE / nom).read_text(encoding="utf-8"))


def local(x, z):
    return x - HORUNKA[0], z - HORUNKA[1]


def lisse(t):
    t = np.clip(t, 0.0, 1.0)
    return t * t * (3 - 2 * t)


def triangle(m, u, v, bilineaire=False):
    """Coordonnées de grille, point ou tableaux diffusables. Diagonale NE–SO."""
    a = np.clip(np.asarray(u), 0, m.shape[1] - 1)
    b = np.clip(np.asarray(v), 0, m.shape[0] - 1)
    i = np.minimum(a.astype(np.int32), m.shape[1] - 2)
    j = np.minimum(b.astype(np.int32), m.shape[0] - 2)
    f = (a - i).astype(np.float32)
    g = (b - j).astype(np.float32)
    if m.ndim == 3:
        f, g = f[..., None], g[..., None]
    h, k, l, q = (m[j + y, i + x].astype(np.float32, copy=False) for x, y in ((0, 0), (1, 0), (0, 1), (1, 1)))
    if bilineaire:
        return (h + (k - h) * f) * (1 - g) + (l + (q - l) * f) * g
    return np.where(f + g <= 1, h + (k - h) * f + (l - h) * g, q + (l - q) * (1 - f) + (k - q) * (1 - g))


def grille_exportee(dossier=MONDE):
    """Relief brut, utilisable aussi depuis Blender sans les outils de dessin."""
    data = zlib.decompress((dossier / "plateau_sol.bin").read_bytes())
    return np.frombuffer(data, "<f4").reshape(N + 1, N + 1)


class Terrain:
    """Lecteur de l'export. Le masque renvoie R route, G pavé, B bois, A eau."""

    def __init__(self, dossier=MONDE):
        self.grille = grille_exportee(dossier)
        self.masque = np.frombuffer(zlib.decompress((dossier / "plateau_sol_rgba.bin").read_bytes()), "u1").reshape(N, N, 4)
        self.fin = np.fromfile(dossier / "terroir.bin", "<f4").reshape(1025, 1025)

    def altitude(self, x, z):
        x, z = np.broadcast_arrays(np.asarray(x), np.asarray(z))
        h = triangle(self.grille, (x - ORIGINE[0]) / PAS, (z - ORIGINE[1]) / PAS)
        pres = (abs(x) <= 160) & (abs(z) <= 160)
        if np.any(pres):
            h[pres] = triangle(self.fin, x[pres] / .3125 + 512, z[pres] / .3125 + 512)
        return float(h) if not h.ndim else h

    def surface(self, x, z):
        u = (np.asarray(x) - ORIGINE[0]) / PAS - .5
        v = (np.asarray(z) - ORIGINE[1]) / PAS - .5
        return triangle(self.masque, u, v, True) / 255.


def lignes(d):
    """Sous-ensemble SVG absolu de traces.json. Ne jamais joindre deux M."""
    morceaux = re.findall(r"([A-Za-z])([^a-zA-Z]*)", d)
    chemin = []
    avant = None
    for op, args in morceaux:
        xy = [float(t) for t in args.replace(",", " ").split()]
        if op == "M":
            if chemin:
                yield chemin
            chemin = [tuple(xy)]
        elif op == "Z":
            chemin.append(chemin[0])
        elif op == "V":
            chemin.append((chemin[-1][0], xy[0]))
        elif op == "H":
            chemin.append((xy[0], chemin[-1][1]))
        elif op == "L":
            chemin.append(tuple(xy))
        elif op in ("Q", "C", "S"):
            points = [np.array(chemin[-1])]
            if op == "S":
                points.append(2 * points[0] - avant if avant is not None else points[0])
            points.extend(np.array(xy).reshape(-1, 2))
            avant = points[-2] if op != "Q" else None
            pas = max(4, math.ceil(sum(math.dist(p, q) for p, q in zip(points, points[1:])) / 4))
            t = np.linspace(0, 1, pas + 1)[1:, None]
            while len(points) > 1:
                points = [p + (q - p) * t for p, q in zip(points, points[1:])]
            chemin.extend(map(tuple, points[0].tolist()))
        else:
            raise ValueError(f"Commande SVG {op} non interprétée")
        if op not in ("C", "S"):
            avant = None
    if chemin:
        yield chemin


def voies():
    """Axes du dessin, y compris les rues secondaires et les accès de quartier."""
    trac = lire("traces.json")
    for nom, r in lire("itineraires.json")["troncons"].items():
        if nom in INTERIEURS:
            continue
        yield [(p[1], p[2]) for p in r["points"]], r["largeur_m"] * 1.16, nom in {"districts", "venelles", "armurerie", "oratoire", "dessous"}
    for _, voie, points in parcours(trac["rues"], lignes):
        yield points, voie["width"], True
    # Chaussées de liaison, affectées au dessin du jeu uniquement.
    for p, l in [
        ([(-120, 3120), (-15, 3260)], 22), ([(120, 3120), (18, 3262)], 19),
        ([(0, 3305), (0, 3520)], 68), ([(200, -3083), (200, -3177)], 7),
        ([(825, -450), (841, -452), (849, -453)], 4), ([(0, 4978), (0, 4994)], 14),
        ([(-4027.57, 2696.68), (-4072, 2726), (-4099, 2745), (-4114, 2755), (-4145, 2775)], 5),
    ]:
        yield p, l, True


def chaussees():
    """Suréchantillonnage des axes par bandes. Le budget ne dépend pas du nombre de rues."""
    from PIL import Image, ImageDraw

    chemins = list(voies())
    zoom, bande, marge = 4, 256, 8
    for pave in (False, True):
        sortie = np.zeros((N, N), dtype="u1")
        for j in range(0, N, bande):
            w, h = N * zoom, (bande + marge * 2) * zoom
            image = Image.new("L", (w, h))
            plume = ImageDraw.Draw(image)
            k = zoom / PAS

            def point(x, z):
                return (round((x - NX) * k - .5), round((z - NZ) * k - .5) - (j - marge) * zoom)

            for pts, largeur, est_pave in chemins:
                if pave and not est_pave:
                    continue
                si = (NZ + (j - marge) * PAS - largeur, NZ + (j + bande + marge) * PAS + largeur)
                if min(p[1] for p in pts) > si[1] or max(p[1] for p in pts) < si[0]:
                    continue
                plume.line([point(*p) for p in pts], 255, max(3, round(largeur * k)), joint="curve")
            for x, z, rx, rz in [(0, 3280, 213, 211), (200, -3083, 21, 21), (825, -450, 15, 15),
                                  (-4072, 2726, 19, 17), (-4138, 2770, 16, 11), (429, -3106, 15, 14),
                                  (-83, -4133, 15, 10), (0, 1348, 46, 26), (-2106, 2277, 24, 21),
                                  (1810, 1996, 24, 21), (-250, 4728, 24, 26)]:
                plume.ellipse([point(x - rx, z - rz), point(x + rx, z + rz)], 255)
            petite = image.resize((N, bande + 2 * marge), Image.Resampling.BOX)
            sortie[j:j + bande] = np.asarray(petite)[marge:-marge]
        yield sortie


def bois():
    """Densité des couronnes de l'atlas, sans transformer une couronne en arbre de collision."""
    from PIL import Image, ImageFilter

    with gzip.open(CARTE / "foret.csv.gz", "rt", encoding="utf-8") as f:
        x, z, r = np.loadtxt(f, delimiter=",", skiprows=1, usecols=(0, 1, 2), dtype="f4", unpack=True)
    i = ((x - NX) / PAS).astype("i4")
    j = ((z - NZ) / PAS).astype("i4")
    sol = np.zeros((N, N), "f4")
    np.add.at(sol, (j, i), np.minimum(1.0, (r / 4.8) ** 2))
    taches = Image.fromarray(np.minimum(255, sol * 228).astype("u1"))
    del sol
    reg = np.asarray(taches.filter(ImageFilter.GaussianBlur(2.2)))
    pres = np.asarray(taches.filter(ImageFilter.GaussianBlur(.97)))
    return np.minimum(245, 4.12 * reg + 2.59 * pres).astype("u1")


def atlas():
    with gzip.open(CARTE / "hauteurs.r16.gz", "rb") as f:
        brut = np.frombuffer(f.read(), "<u2").reshape(1001, 1001)
    z = (brut.astype("f4") - 6400) * .01
    # Prolonger seulement la marge des triangles intersectés par le cercle.
    # Le fragment, la navigation et la physique s'arrêtent au rebord.
    zz, xx = np.where(brut == 0)
    d = 498.7 / np.hypot(xx - 500, zz - 500)
    z[zz, xx] = z[np.rint(500 + (zz - 500) * d).astype(int), np.rint(500 + (xx - 500) * d).astype(int)]
    return z


def talus(masque):
    """L’emprise visuelle mesure la route au centre des cellules.
    Le remblai se raccorde sur une emprise plus large et aux sommets."""
    from PIL import Image, ImageFilter

    surface = Image.fromarray(masque[..., 0])
    nappe = np.asarray(surface.filter(ImageFilter.GaussianBlur(2.45)))
    large = np.pad(nappe, 1, mode="edge").astype("u2")
    sommet = large[:-1, :-1] + large[1:, :-1] + large[:-1, 1:] + large[1:, 1:]
    return np.minimum(sommet, 4*99).astype("f4") / (4*99)


def versant(x, z):
    """Dernier pli de la prairie au-dessus du lac, dans l'emprise du repère V2."""
    u, v = x + 3528., z - 2448.
    # Étirer l'épaule au nord-est. La surface retourne tangentiellement au
    # terrain commun avant la bifurcation de Rēzeru et le chemin de pêche.
    a = .9285*u - .3714*v
    b = .3714*u + .9285*v
    crete = np.hypot(a/103., (b + 3.8*np.sin(a*.058))/71.)
    epaule = np.hypot((a-83.)/104., (b-5.)/61.)
    return 9.3 * lisse((1.-crete)/.91) + 2.71 * lisse(1.-epaule)


def collines_ouest(u, v):
    """Croupes herbeuses du 001 en coordonnées du joueur. Appui compact C1."""
    # Chaque épaule mourant horizontalement, les secteurs hors du tracé et
    # les sols porteurs du bassin et des grandes aiguilles restent identiques.
    croupes = np.zeros(np.broadcast_shapes(u.shape, v.shape), dtype="f4")
    for x, z, w, d, h, a in (
        (-1261, 1426, 201, 111, 29.6, -.43), (-1345, 1594, 137, 161, 17.83, .4),
        (-1049, 1522, 124, 156, 17.3, .36), (-984, 1681, 102, 80, 14.06, -.26),
        (-1245, 1862, 179, 147, 30.71, .21), (-1007, 1954, 121, 92, 14.55, .81),
        (-848, 1426, 186, 128, 18.54, .48), (-701, 1553, 111, 118, 11.48, -.6),
        (-633, 1343, 97, 166, 14.4, .608), (-457, 1378, 118, 103, 11.95, .19),
        (-509, 1711, 141, 72, 6.83, -.08), (-365, 1675, 101, 57, 5.94, .36),
        (-284, 1545, 76, 64, 4.77, .35), (-449, 1912, 131, 95, 6.42, -.14),
        (-274, 1916, 74, 81, 4.89, -.73),
        # Les trois plans de la trouée de lumière. L'échine la plus proche
        # coupe la lisière des collines, le pli nord reste à l'arrière.
        (-1222, 1196, 265, 150, 43.1, -.56), (-1012, 1185, 147, 106, 20.86, .174),
        (-1432, 1285, 163, 205, 41.16, -.71), (-1475, 1529, 128, 192, 34.18, -.56),
        # Les sommets de l'arrière-plan s'étagent en profondeur. Laisser
        # entièrement libre le vallon où les deux flèches traversent les prés.
        (-1331, 1376, 148, 127, 14.24, -.813), (-1080, 1294, 176, 88, 14.82, -.52),
        (-1146, 1337, 86, 108, 13.42, -.092), (-1011, 1282, 109, 71, 16.25, .038),
        (-903, 1258, 151, 129, 23.79, -.054), (-812, 1275, 195, 169, 43.34, .29),
        (-782, 1278, 114, 125, 16.894, .313), (-713, 1280, 97, 121, 13.43, .29),
        (-1333, 1606, 139, 162, 12.62, .189), (-1129, 1496, 134, 83, 11.87, .291),
        (-1196, 1658, 94, 95, 14.17, .624), (-1108, 1696, 73, 89, 11.78, .553),
        (-1157, 1640, 142, 106, 10.281, -.523), (-1006, 1572, 115, 64, 8.44, .134),
        (-1242, 1844, 175, 75, 12.98, .704), (-1301, 1820, 106, 143, 9.612, .472),
        (-1215, 1586, 135, 80, 19.1, -.88), (-1152, 1771, 142, 65, 24.44, -.018),
        (-1026, 1799, 82, 59, 9.56, .96), (-1030, 1594, 151, 59, 8.19, -.46),
        (-961, 1427, 136, 88, 17.12, -.531), (-755, 1439, 112, 90, 14.56, .342),
        (-718, 1600, 91, 52, 9.63, -.381), (-787, 1545, 119, 71, 10.384, .357),
    ):
        dx, dz = u - x, v - z
        p = dx*math.cos(a)+dz*math.sin(a)
        q = dz*math.cos(a)-dx*math.sin(a)+.045*d*np.sin(p*(3./w))
        bosse = np.maximum(0., 1.-(p/w)**2-(q/d)**2)
        croupes += h*bosse*bosse
    # Un vallon sépare le pied de la Luciole de l'échine nord. La rive du
    # bassin est modelée ensuite à partir du même contour que la nappe.
    # Le retour du coteau reste sous le lit incliné du soubassement.
    emprise = np.hypot(u+1302., v-1677.9)
    croupes *= .689+.311*lisse((emprise-49.)/51.)
    gorges = np.hypot((u+1001.)/88.,(v-1699.)/69.)
    croupes *= .117+.883*lisse((gorges-.396)/.539)
    # Les crêtes les plus au nord rejoignent le relief commun sans marche.
    croupes *= lisse((v-1104.)/124.)
    # Conserver la berge du bassin et les cinq bouquets minéraux.
    from escales import AIGUILLES, BASSIN
    for x, z, r in [(*BASSIN[:2], 62.), *AIGUILLES]:
        x, z = local(x, z)
        croupes *= lisse((np.hypot(u-x, v-z)-r-8.)/35.)
    return croupes

def relief(masque):
    base = atlas()
    raccord = talus(masque)
    ancien = np.fromfile(MONDE / "relief.bin", "<f4").reshape(385, 385)
    hauteurs = np.empty((N + 1, N + 1), dtype="<f4")
    for j in range(0, N + 1, 64):
        x = np.arange(N + 1, dtype="f4")[None, :] * PAS + NX
        z = np.arange(j, min(N + 1, j + 64), dtype="f4")[:, None] * PAS + NZ
        h = triangle(base, (x + 5000) / 10, (z + 5000) / 10, True)
        u, v = local(x, z)
        d = np.hypot(u, v)
        # Reprendre la diagonale et les talus locaux jusqu'aux derniers pieds du pilote.
        bord = lisse((d - 343) / 113)
        if d.min() < 456:
            h = h * bord + triangle(ancien, u / 10 + 192, v / 10 + 192) * (1 - bord)
        route = raccord[j:j + len(z)]
        # Microrelief de construction. Aucune modification du disque documentaire.
        ville = lisse((np.hypot(x, z - 4200) - 2852.05096) / 150)
        libre = np.minimum(1., ville)
        for cx, cz, r in [(200, -3083, 160), (429, -3100, 130), (-83, -4283, 163), (825, -450, 133),
                          (-4072, 2726, 120), (-3275, -1142, 31), (-3117, -1483, 33),
                          (2292, -1592, 67), (2130, -1791, 60), (25, -4058, 13)]:
            libre = np.minimum(libre, lisse((np.hypot(x - cx, z - cz) - r) / 59))
        rythme = (np.sin(x * .103 + z * .093) + .47 * np.sin(.184 * x - .26 * z) +
                  .26 * np.cos(x * .42 + z * .159) + .188 * np.cos(z * .49 - x * .317))
        onde = (.74 * np.cos(x * .029 - z * .017) + np.sin(z * .048 + x * .008) +
                .53 * np.cos(x * .067 + z * .038))
        bois_ouest = np.exp(-((x + 2790) / 480) ** 2 - ((z - 755) / 673) ** 2)
        h += bord * libre * (.165 * rythme + (.45 + .85 * bois_ouest) * onde) * (1 - .93 * route)
        if v.max() > 1100 and v.min() < 2280:
            h += collines_ouest(u, v)
        if v.max()>1685 and v.min()<2295:
            from coteaux_ouest import ondulations
            h+=ondulations(u,v)
        if v.max() > -1830 and v.min() < -1757:
            h = epaulement(u, v, h)
        if z.max() > 2270 and z.min() < 2600:
            h += versant(x, z)
        # Détails d’altitude au centimètre hors du raccord millimétrique.
        h = np.where(d < 350, h, np.rint(h * 100) * .01)
        hauteurs[j:j + len(z)] = np.where(x * x + z * z <= 5040 ** 2, h, -8.)
    return hauteurs


def entailler(h):
    """Descendre le terrain sous la pierre, dans les emprises des seuils.

    Les premiers pavés et les jambages recouvrent le raccord entre la grille
    de 2,5 m et les marches. Le canal conserve ses berges et son lit séparé.
    """
    from vestiges import SEUILS
    for nom,seuil in SEUILS.items():
        i,j=(seuil.x-NX)/PAS,(seuil.z-NZ)/PAS
        if abs(triangle(h,i,j)-seuil.cote)>.004:
            raise ValueError(f"{nom}, vérifier la cote avant de creuser")
        r,c=round(j),round(i)
        x=NX+np.arange(c-10,c+11)[None,:]*PAS-seuil.x
        z=NZ+np.arange(r-10,r+11)[:,None]*PAS-seuil.z
        banc=h[r-10:r+11,c-10:c+11]
        co,si=math.cos(seuil.angle),math.sin(seuil.angle)
        u,v=x*co+z*si,z*co-x*si+seuil.recul
        part=lisse((7.98-abs(u))/1.68)*lisse((v+9.51)/2.49)
        pas=np.clip((.51-v)/seuil.giron+1.195,0.,seuil.marches+3.1)
        trou=part*pas*seuil.hauteur
        banc-=np.round(trou,2)


def save_bin(path, a):
    path.write_bytes(zlib.compress(memoryview(np.ascontiguousarray(a)), 6))


def sente_ouest(masque):
    """Trace de terre dans l'herbe du 001. Elle n'aplanit pas les coteaux."""
    # Du chemin entre Cité et vallon à la dernière haie. Les deux lectures du
    # terrain (pied et couvert) partagent cette usure. Les routes restent fixes.
    axe = [(-203,1807.6),(-201.3,1789),(-199.6,1766),(-193,1747),
           (-189,1722),(-192,1699),(-201,1684),(-216,1675),
           (-229,1671),(-254,1666),(-273,1660),(-284,1654),
           (-300,1642),(-327,1629),(-348,1621),(-373,1617),(-385,1613)]
    def pixel(x, z):
        return math.floor((x - ORIGINE[0]) / PAS), math.floor((z - ORIGINE[1]) / PAS)
    for k, ((a, b), (c, d)) in enumerate(zip(axe, axe[1:])):
        i, j = pixel(min(a,c)-5, min(b,d)-5)
        l, m = pixel(max(a,c)+5, max(b,d)+5)
        x = (np.arange(i, l)+.5)*PAS + ORIGINE[0] - a
        z = (np.arange(j, m)[:,None]+.5)*PAS + ORIGINE[1] - b
        dx, dz = c-a, d-b
        t = np.clip((x*dx+z*dz)/(dx*dx+dz*dz), 0., 1.)
        dist = np.hypot(x-dx*t, z-dz*t)
        r = 1.8 + .33*np.sin(.32*x+.178*z+k)
        passage = lisse((r+.98-dist)/1.96)*lisse((len(axe)-1-k-t)/2.5)
        # La voie de terre se perd dans le pré avant le premier col.
        # Son empreinte résiduelle étroite continue à guider le marcheur.
        passage *= 1. - .916*lisse((z+b-1724.)/33.6)
        masque[j:m,i:l,0] = np.maximum(masque[j:m,i:l,0], np.rint(247*passage))

def construire():
    print("Voirie et ombres du plateau", flush=True)
    masque = np.zeros((N, N, 4), "u1")
    for i, voie in enumerate(chaussees()):
        masque[..., i] = voie
    masque[..., 2] = bois()
    print("Altitudes et raccords de relief", flush=True)
    h = relief(masque)
    from eaux import creuser
    eau, plein_lac = creuser(h, masque)
    entailler(h)
    sente_ouest(masque)
    print("Compression des grilles", flush=True)
    save_bin(MONDE / "plateau_sol.bin", h)
    save_bin(MONDE / "plateau_sol_rgba.bin", masque)
    tiles = []
    for z in range(0, N, TUILE):
        for x in range(0, N, TUILE):
            a, b = NX + x * PAS, NZ + z * PAS
            if math.hypot(a + 80, b + 80) > 5114:
                continue
            t = h[z:z + TUILE + 1, x:x + TUILE + 1]
            tiles.append([x // TUILE, z // TUILE, math.floor(t.min()), math.ceil(t.max())])
    desc = dict(format="aincrad.plateau/1", etage=1, pas=PAS, origine=ORIGINE, horunka=HORUNKA,
                n=N, tuile=TUILE, tuiles=tiles, eau=eau, plein_lac=plein_lac)
    (MONDE / "plateau.json").write_text(json.dumps(desc, ensure_ascii=False, separators=(",", ":"), allow_nan=False) + "\n", encoding="utf-8")
    print(f"{len(tiles)} tuiles du disque, {np.min(h):.2f} à {np.max(h):.2f} m (marge incluse)")


if __name__ == "__main__":
    construire()
