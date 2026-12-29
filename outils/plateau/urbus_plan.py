"""Le seuil du deuxième plateau et Urbus, édition 002-v1. Hauteurs propres à ce plateau."""

from bisect import bisect_right
from pathlib import Path
import csv
import gzip
import json
from math import cos, sin, hypot, radians

import numpy as np

DOSSIER = Path(__file__).resolve().parents[2] / "docs/cartes/002-v1/donnees"
CENTRE = (-1000, 0, -3950)
# Bord intérieur des parois, sens horaire sur le plan (sud en bas).
# Les deux plaines gardent leur repère commun. Une ligne complète de
# sommets assure le raccord entre deux banques, à l'écart de la porte.
COUTURE = -425
LISIERE = 900
LEVANT = 1220
PIED = 2675
GORGE = 4575
LIMITE_BOIS = 7350
CONTOUR = [
    [-244, -463],
    [1094, -463],
    [1094,-80],
    [2760,-80],
    [2760,500],
    [3640,500],
    [3640,1030],
    [4160,1030],
    [4160,1500],
    [4600,1500],
    [4600,1920],
    [4920,1920],
    [4920,2390],
    [5350,2390],
    [5350,2830],
    [5680,2830],
    [5680,4330],
    [5450,4330],
    [5450,4550],
    [5040,4550],
    [5040,5070],
    [4670,5070],
    [4670,5220],
    [4400, 5220],
    [4400, 5380],
    [4280, 5380],
    [4280, 5500],
    [4210, 5500],
    [4210, 5880],
    [4140, 5880],
    [4140, 6035],
    [4035, 6035],
    [4035, 6200],
    [3980, 6200],
    [3980, 6680],
    [3900, 6680],
    [3900, 7000],
    [3760, 7000],
    [3760, 7290],
    [3530, 7290],
    [3530, 7400],
    [3340, 7400],
    [3340, 7480],
    [2990, 7480],
    [2990, 7520],
    [2890, 7520],
    [2890, 7610],
    [2760, 7610],
    [2760, 7720],
    [2680, 7720],
    [2680, 7968],
    [2510, 7968],
    [2510, 8410],
    [2105, 8410],
    [2105, 8210],
    [1680, 8210],
    [1680, 8050],
    [1470, 8050],
    [1470, 8015],
    [1015, 8015],
    [1015, 7740],
    [914, 7740],
    [914, 7605],
    [700, 7605],
    [700, 7530],
    [394, 7530],
    [394, 7330],
    [148, 7330],
    [148, 6880],
    [-204,6880],
    [-204,8490],
    [-925,8490],
    [-925,8270],
    [-1330,8270],
    [-1330,7970],
    [-1780,7970],
    [-1780,7750],
    [-2110,7750],
    [-2110,7430],
    [-2660,7430],
    [-2660,7018],
    [-2735,7018],
    [-2735,6870],
    [-2960,6870],
    [-2960,6580],
    [-3140,6580],
    [-3140,6180],
    [-3410,6180],
    [-3410,5750],
    [-3580,5750],
    [-3580,5490],
    [-3690,5490],
    [-3690,5410],
    [-3738,5410],
    [-3738,5260],
    [-3650,5260],
    [-3650,2980],
    [-3440,2980],
    [-3440,2440],
    [-3120,2440],
    [-3120,1820],
    [-2890,1820],
    [-2890,1300],
    [-2610,1300],
    [-2610,950],
    [-2310,950],
    [-2310,730],
    [-2000,730],
    [-2000,493],
    [-1477, 493],
    [-1477, 303],
    [-1285, 303],
    [-1285, 166],
    [-1090, 166],
    [-1090, 69],
    [-834, 69],
    [-834, -85],
    [-244, -85],
]
# Mètres sur la V1. Garder derrière les limites quelques échantillons de sol
# pour que la piste ne s'interrompe pas sous les yeux du promeneur.
PORTEES = {
    "herbes": 1015,
    "vallon": 700,
    "desert": 1381,
    "croix": 180,
    "ravin": 1129,
    "pont": 114,
    "creux": 321,
    "liaison": 1404,
    "couloir": 929,
    "bassin": 2811,
    "defile": 3330,
    "traverse": 1652,
    "paves": 1017,
    "taran": 128,
    "t-est": 61,
    "corne": 1128,
    "bambou": 1901,
    "brume": 2328,
    "flanc": 4115,
    "rouge": 2030,
    "vergers": 1292,
    "ouest-haut": 1673,
    "oued": 3621,
    "balcon": 2619,
    "ocre": 2650,
    "mont": 1940,
    "eau": 464,
    "jardin": 80,
    "marome": 2873,
    "bazar": 51,
    "mine": 561,
    "relais": 2381,
    "falun": 3549,
    "dorsale": 1452,
}


def bandes(contour):
    # Le bord est orthogonal. Pour une cote z donnée, compter les
    # verticales strictement à droite en conservant la convention [bas, haut[.
    niveaux = sorted({z for _, z in contour})
    tranches = [()]
    for z in niveaux:
        tranches.append(tuple(sorted(
            x for (x, a), (_, b) in zip(contour, contour[1:] + contour[:1])
            if min(a, b) <= z < max(a, b)
        )))
        if len(tranches[-1]) % 2:
            raise ValueError(f"Contour ouvert en Z = {z}")
    return niveaux, tranches


NIVEAUX, TRANCHES = bandes(CONTOUR)


def contient(x, z):
    bords = TRANCHES[bisect_right(NIVEAUX, z)]
    return bool(bisect_right(bords, x) % 2)


EST = np.array(
    sorted(
        set(range(-2350, 2776, 25))
        | set(range(-3960, 5701, 5))
        | set(range(3475,3506,1)) | set(range(3554,3581,1))
        | set(range(-1680, -1570, 2))
        | set(range(-875, -784, 1))
        | {
            *range(-63, -51, 2),
            *range(63, 102, 2),
            *range(107, 121, 2),
            -83 + 1000,
            933,
        }
    )
)
SUD = np.array(
    sorted(
        set(range(-750, 8501, 25))
        | set(range(-470, 2631, 5))
        | set(range(2635, 8501, 5))
        | set(range(1085, 1176))
        | set(range(723, 760))
        | set(range(7009,7036)) | set(range(7115,7142))
        | {27, 29, 31, 33, 37, 39, 41, 43, 46, -379, -403}
    )
)


def fonds():
    """Découper le fond à 1 m par pixel, avec un pixel de rappel pour le filtrage."""
    x0,z0 = np.min(CONTOUR,axis=0).tolist()
    x1,z1 = np.max(CONTOUR,axis=0).tolist()
    pas = 4094
    tuiles = []
    for j,z in enumerate(range(z0,z1,pas)):
        for i,x in enumerate(range(x0,x1,pas)):
            a,b = min(x+pas,x1),min(z+pas,z1)
            nom = f"vallee_plan_{i}_{j}" if i or j else "vallee_plan"
            tuiles.append([nom, x,z, a-x,b-z, int(x>x0),int(z>z0),int(a<x1),int(b<z1)])
    return tuiles


def lire(f):
    return json.loads((DOSSIER / f).read_text(encoding="utf-8"))


def local(x, z, *_):
    return [round(x - CENTRE[0], 4), round(z - CENTRE[2], 4)]


def rampe(v):
    t = np.clip(v, 0.0, 1.0)
    return t * t * (3 - 2 * t)


class Quartier:
    def __init__(self):
        # Le découpage par intervalles et les murs d’appui partagent
        # les mêmes segments horizontaux et verticaux non dégénérés.
        for a,b in zip(CONTOUR[-1:]+CONTOUR,CONTOUR):
            if (a[0]==b[0]) == (a[1]==b[1]):
                raise ValueError(f"Vérifier le décrochement du bord du 002 entre {a} et {b}")
        troncons = lire("itineraires.json")["troncons"]
        self.routes = {k: [[*local(x, z), h] for _, x, z, h in v["points"]] for k, v in troncons.items()}
        self.pistes = {}
        self.sillons = {}
        self.largeurs = {}
        for cle, fin in PORTEES.items():
            donnees = troncons[cle]
            self.largeurs[cle] = donnees["largeur_m"]
            abscisses = [p[0] for p in donnees["points"]]
            if cle in ("bambou", "brume", "flanc", "rouge", "vergers"):
                # La V1 atteint la forêt depuis le nord-est. Partir de la rosace.
                self.routes[cle].reverse()
                abscisses = [abscisses[-1] - d for d in reversed(abscisses)]
            self.pistes[cle] = self.routes[cle][: sum(d <= fin for d in abscisses)]
            self.sillons[cle] = self.routes[cle][: sum(d <= fin + 36 for d in abscisses)]
            assert 0 <= fin - abscisses[len(self.pistes[cle]) - 1] < 5
            assert all(contient(x, z) for x, z, _ in self.pistes[cle])
        self.cime = lire("interieurs.json")["interiors"]["couronne"]
        self.rues = [
            [local(*p) for p in rue["points"]]
            for rue in lire("traces.json")["rues"]
            if rue["bourg"] == "urbus"
        ]
        self.ruelles = [
            [local(*p) for p in rue["points"]]
            for rue in lire("traces.json")["rues"]
            if rue["bourg"] == "marome"
        ]
        self.arbres_mare = []
        self.marome = []
        with (DOSSIER / "implantations.csv").open(encoding="utf-8") as f:
            self.ouvrages = []
            for t in csv.DictReader(f):
                x, z = local(float(t["x_est_m"]), float(t["y_sud_m"]))
                if hypot(x - 3470., z - 7050.) < 170 and t["type"]=="arbre":
                    self.arbres_mare.append([x,z,float(t["largeur_m"])])
                if hypot(x - 2121, z - 2121) < 180:
                    self.marome.append([t["type"], x, z, float(t["largeur_m"]), float(t["profondeur_m"]),
                                        radians(float(t["angle_horaire_deg"]))])
                if hypot(x, z) < 150:
                    self.ouvrages.append(
                        [
                            t["type"],
                            x,
                            z,
                            float(t["largeur_m"]),
                            float(t["profondeur_m"]),
                            radians(float(t["angle_horaire_deg"])),
                        ]
                    )
        assert len(self.arbres_mare) == 128
        assert len(self.marome) == 96
        assert len(self.ouvrages) == 162
        self.chemin = self.routes["lacets"] + self.routes["prairie"][1:] + self.routes["entree"][1:]
        assert self.chemin[0] == [917.0, -403.0, 32] and self.chemin[-1] == [0, 0, 3]
        assert self.routes["prairie"][0] == [917.0, -368.0, 0]
        self._profil()

    def _profil(self):
        x, z = np.meshgrid(EST.astype(float), SUD.astype(float))
        relief = (
            np.frombuffer(gzip.decompress((DOSSIER / "hauteurs.r16.gz").read_bytes()), dtype="<u2")
            .reshape(993, 993)
            .astype(float)
        )
        # Interpolation bilinéaire de la grille, jamais de hauteur du 001.
        a = (x + CENTRE[0] + 4960.0) * 0.1
        b = (z + CENTRE[2] + 4960.0) * 0.1
        i, j = np.floor(a).astype(int), np.floor(b).astype(int)
        h = sum(
            np.maximum(-3.0, (relief[j + v, i + u] - 6400.0) * 0.01)
            * (1 - abs(a - i - u))
            * (1 - abs(b - j - v))
            for u in (0, 1)
            for v in (0, 1)
        )
        # La grille de l'atlas inclut la paroi. On libère le pied des volées,
        # la falaise sculptée est dans le lot du seuil.
        h *= 1 - rampe((92 - abs(x - 925)) / 52) * rampe((z + 436) / 25) * rampe((-z - 290) / 54)
        d = np.full_like(h, 1.0e6)
        chemin = np.zeros_like(h)
        cote = np.zeros_like(h)
        # L'ouest utilise le même écart signé que la prairie. Au sud les
        # branches partagent un sommet, on les résout par fragment dans le jeu.
        for voie in (
            self.routes["prairie"],
            self.sillons["herbes"],
            self.sillons["vallon"],
            self.sillons["desert"],
            self.sillons["ravin"][16:],
            self.sillons["marome"][25:],
            self.sillons["falun"],
            self.sillons["dorsale"],
            self.sillons["bazar"],
            self.sillons["mine"],
            self.sillons["relais"],
            self.sillons["pont"],
            self.sillons["creux"],
            self.sillons["liaison"],
            self.sillons["couloir"],
            self.sillons["bassin"],
            self.sillons["defile"],
            self.sillons["traverse"],
            self.sillons["paves"],
            self.sillons["taran"],
            self.sillons["t-est"],
            self.sillons["corne"],
            self.sillons["bambou"],
            self.sillons["brume"],
            self.sillons["flanc"],
            self.sillons["rouge"],
            self.sillons["vergers"],
            self.sillons["ouest-haut"],
            self.sillons["oued"],
            self.sillons["balcon"],
            self.sillons["ocre"],
            self.sillons["mont"],
            self.sillons["jardin"],
        ):
            for (u, v, t), (s, r, w) in zip(voie, voie[1:]):
                a, b = s - u, r - v
                # Rechercher les points du voisinage du tracé dans une fenêtre bornée.
                k = (slice(*SUD.searchsorted([v - 48, v + 48])), slice(*EST.searchsorted([u - 48, u + 48])))
                dx, dz = x[k] - u, z[k] - v
                f = np.clip((dx * a + dz * b) / (a * a + b * b), 0.0, 1.0)
                ecart = np.hypot(dx - f * a, dz - f * b)
                ok = ecart < d[k]
                d[k][ok] = ecart[ok]
                chemin[k][ok] = (t + f * (w - t))[ok]
                cote[k][ok] = np.where(a * dz - b * dx < 0, -1.0, 1.0)[ok]
        h += (chemin - h) * rampe((18.0 - d) / 12.0)
        # Préserver la cote du chemin principal au départ commun sous la porte.
        self.rayons = []
        self.sud = np.full_like(h, 1.0e6)
        for cle in ("croix", "ravin", "marome"):
            voie = np.asarray(self.sillons[cle][:24] if cle == "ravin" else (self.sillons[cle][:33] if cle == "marome" else self.sillons[cle]))
            u, v = voie[0, :2]
            a, b = voie[-1, :2] - voie[0, :2]
            longueur = hypot(a, b)
            # Ces trois tronçons de la V1 sont rectilignes à l'arrondi du mm.
            ecarts = (voie[:, 0] - u) * b - (voie[:, 1] - v) * a
            assert np.max(np.abs(ecarts)) / longueur < 0.003
            self.rayons.append([u, v, a, b])
            f = np.clip(((x - u) * a + (z - v) * b) / longueur**2, 0.0, 1.0)
            ecart = np.hypot(x - u - f * a, z - v - f * b)
            self.sud = np.minimum(self.sud, ecart)
            cote_v1 = np.interp(f, np.linspace(0.0, 1.0, len(voie)), voie[:, 2])
            h += (cote_v1 - h) * rampe((12.0 - ecart) / 8.0) * rampe((d - 4.0) / 6.0)
        # Coupe du pont naturel. Le profil de la marche à +6 m reste sur
        # la pierre. La seconde surface porte le sol du ravin à -4 m.
        self._faille(x, z, h)
        # C037 : les cinq mètres sont mesurés entre le fond du vallon et
        # le replat au nord. Garder une lèvre franche et une rampe libre
        # sur le côté ouest, sans déplacer l'axe du passage.
        replat = rampe((12.0 - abs(x + 1640.0)) / 5.0) * rampe(
            (8.0 - abs(z - 735.0)) / 3.0
        )
        h += (8.0 - h) * replat
        r = np.hypot(x, z)
        h += (np.clip((43 - z) / 4.0, 0.0, 3.0) - h) * rampe((175.0 - r) / 21.0)
        # Le long de la pente, les deux portes de l'auberge se rejoignent à la
        # cote du plancher. Limiter le replat aux abords directs des perrons.
        _, ax, az, _, profondeur, _ = next(t for t in self.ouvrages if t[0] == "auberge")
        replat = rampe((5.5 - abs(x - ax)) / 3.3) * rampe((profondeur * 0.5 + 6.6 - abs(z - az)) / 4.6)
        h += (np.clip((43 - az) / 4.0, 0.0, 3.0) - h) * replat
        # Les seuils des quatre maisons implantées en biais coupent à leur
        # tour la pente. Conserver le profil de la rue au-delà de l'entrée.
        for nom, ax, az, _, profondeur, a in self.ouvrages:
            if nom != "urbus-maison" or not 31.0 < az < 43.0 or abs(cos(a)) < 0.2:
                continue
            u = (x - ax) * cos(a) + (z - az) * sin(a)
            v = (z - az) * cos(a) - (x - ax) * sin(a)
            appui = rampe((4.15 - abs(u)) / 2.95) * rampe((3.75 - abs(abs(v) - profondeur * 0.552)) / 2.55)
            h += (np.clip((43 - az) / 4.0, 0.0, 3.0) - h) * appui
        # Le chemin et la rue partagent exactement le seuil sud.
        h *= 1 - rampe((24.0 - abs(x)) / 10.0) * rampe((41.0 - abs(z - 150)) / 17.0)
        # La voie de l'est laisse la hauteur à sa droite. Aux abords de
        # la piste, la rampe s'arrête pour respecter la cote de chaque pas.
        dx, dz = x - 556., z - 283.
        a = (dx * .89 + dz * .456)
        b = (dz * .89 - dx * .456)
        hauteur = np.hypot((a + 5.7 * np.sin(.12 * b)) * .644, b)
        hauteur += 2.44 * np.cos(.14 * a + .061 * b) + 1.56 * np.sin(.244 * b)
        sommet = 19.8 + np.cos(.096 * a) + .823 * np.sin(.071 * b)
        h += (sommet-h) * rampe((71. - hauteur) / 39.) * rampe((d - 5.7) / 13.)
        # Relever la borne dans l'axe du promeneur. Le replat du disque
        # s'arrête avant le chemin, dont le profil reste celui de la V1.
        distance = np.hypot((x - 672.0) * 0.96, (z - 695.0) * 0.91)
        h += (4.39 - h) * rampe((16.0 - distance) / 10.1) * rampe((d - 4.0) / 6.0)
        # Le plateau d'assise de Marome est à +4 m. La transition
        # respecte les départs du chemin minier et de la voie des relais.
        village = np.hypot(x - 2121., z - 2121.)
        force = rampe((132. - village) / 37.)
        h += (4. - h) * force * np.maximum(rampe((99. - village) / 12.), rampe((d - 4.) / 8.))
        # Le filon affleure dans l'épaulement au nord du chemin. Deux
        # buttes en retrait ferment la vue depuis le front ouest.
        j = slice(*SUD.searchsorted([2310., 2445.]))
        i = slice(*EST.searchsorted([2430., 2635.]))
        a, b = x[j,i]-2540., z[j,i]-2411.
        epaule = np.hypot((a-2.7*np.sin(.22*b))*.63, b+29.+np.cos(.2*a))
        blocs = 2.4*np.sin(.14*a+.063*b)+1.4*np.cos(.24*b-.17*a)
        fond = 14. + blocs + 8.3*rampe((29.-np.hypot(a+22., b+44.))/17.)
        paroi = rampe((51.-epaule)/27.) * rampe((-1.4-b)/15.)
        bord = rampe((42.-np.hypot((a-42.)*.91,b+12.))/32.) * rampe((d[j,i]-6.)/19.)
        h[j,i] += fond*np.maximum(paroi,bord*.68)
        import relief_cuvette
        relief_cuvette.installer(self, EST, SUD, h, d)
        # La paroi ronde et les 47 constructions portent sur le même sol.
        j = slice(*SUD.searchsorted([7725., 8035.]))
        i = slice(*EST.searchsorted([1005., 1315.]))
        rayon = np.hypot(x[j,i]-1160., z[j,i]-7880.)
        bord = np.maximum(rampe((97.-rayon)/4.), rampe((d[j,i]-4.)/6.))
        h[j,i] += (3.-h[j,i])*rampe((137.-rayon)/32.)*bord
        # Le fût porte à la cote du dernier tronçon. Une couronne de
        # raccord conserve la pente d'approche sur les 20 derniers mètres.
        tour = np.hypot(x-2320., z-8220.)
        h *= rampe((tour-135.)/10.)
        import mare_plan
        mare_plan.relief(self, EST, SUD, h, d)
        import craie_plan
        craie_plan.relief(EST, SUD, h, d)
        import sente_sources
        import verger_002
        sente_sources.relief(EST, SUD, h, d)
        verger_002.relief(EST, SUD, h, d)
        for u,v,y in ((4900.,2790.,3.565),(5550.,3850.,2.89)):
            i=slice(*EST.searchsorted([u-100.,u+100.]))
            j=slice(*SUD.searchsorted([v-100.,v+100.]))
            r=np.hypot(x[j,i]-u,z[j,i]-v)
            f=rampe((89.-r)/32.)*rampe((d[j,i]-5.8)/6.7)
            h[j,i]+=(y-h[j,i])*f
        import acces_falun
        import refuge_002
        acces_falun.relief(EST, SUD, h, d)
        refuge_002.relief(EST, SUD, h, d)
        import aqueduc_002, gres_ouest, citerne_ouest
        gres_ouest.relief(EST, SUD, h, d)
        citerne_ouest.relief(EST, SUD, h, d)
        aqueduc_002.rides(EST, SUD, h, d)
        aqueduc_002.relief(EST, SUD, h, d)
        import arche_ouest
        import col_002
        arche_ouest.relief(EST, SUD, h, d)
        col_002.relief(EST, SUD, h, d)
        import karst_002
        karst_002.relief(EST, SUD, h, d)
        self.h = h
        self.d = d
        self.u = np.clip(d * np.where(cote == 0, 1, cote), -13, 13)
        self.u[(d > 12) & (self.u < 0)] = -13
        self.v = np.clip(d, 0, 14)

    def verifier_approches(self, voies):
        """Contrôler la cote de chaque extrémité et les raccords avant le maillage."""
        for cle, ligne in voies.items():
            pire = max((abs(self.mesure(x,z)-y),x,z) for x,z,y in ligne)
            if pire[0] > .09:
                raise ValueError(f"Sente {cle} en ({pire[1]}, {pire[2]}) décalée de {pire[0]:.4f} m")

    def _faille(self, x, z, haut):
        u = ((z-1130) - (x+830)) * 0.7071067811865476
        v = ((z-1130) + (x+830)) * 0.7071067811865476
        # Au sud le fond évite la voie haute et revient au jour
        # à la remontée. Conserver intacte la coupe de l'arche.
        u -= 44.*rampe((v-250.)/240.)
        bord = np.abs(u) + rampe((np.abs(v)-6.5)/14.) * (
            1.28*np.cos(.156*v) + .61*np.sin(.41*v+.12*u))
        influence = rampe((230.-np.abs(v))/65.) * rampe((38.-np.abs(u))/12.)
        roche = -4. + 10.*rampe((bord-9.85)/7.6)
        roche += (3.24-roche)*rampe((v-492.)/106.)
        influence = np.where(v>0.,rampe((608.-v)/18.)*rampe((36.-np.abs(u))/11.),influence)
        haut += (roche-haut)*influence

    def mesure(self, x, z, source=None):
        # Même diagonale que dans le maillage qui porte la capsule du visiteur.
        i, j = int(np.searchsorted(EST, x, side="right") - 1), int(np.searchsorted(SUD, z, side="right") - 1)
        f = (x - EST[i]) / (EST[i + 1] - EST[i])
        g = (z - SUD[j]) / (SUD[j + 1] - SUD[j])
        h = self.h if source is None else source
        if f + g < 1:
            return float((1 - f - g) * h[j, i] + f * h[j, i + 1] + g * h[j + 1, i])
        return float((f + g - 1) * h[j + 1, i + 1] + (1 - g) * h[j, i + 1] + (1 - f) * h[j + 1, i])

    def plan(self):
        from relief_cuvette import montee
        from cours_marome import circulation
        acces = []
        for chemin, _ in circulation(self)[3:]:
            # Départ dans la rue, arrivée au pied du seuil.
            chemin[0] += .72 * (chemin[1]-chemin[0])
            acces.append(chemin[::-1].round(4).tolist())
        chemins = [
            [p[:2] for p in self.routes[k]] for k in ("ouest", "est", "eglise", "nord", "sucre", "cour")
        ]
        # Le trait axial de la V1 passe au milieu des deux piédroits.
        # Le guide de marche les contourne côté marché dès la sortie de l'arche.
        for i, signe in ((0, -1), (2, 1)):
            assert chemins[i][0] == [0, 0] and chemins[i][1] == [signe * 5, 0]
            chemins[i][1:1] = [[signe * 1.4, 1.85], [signe * 4.12, 1.85]]
        with (DOSSIER / "reperes.csv").open(encoding="utf-8-sig", newline="") as entree:
            colonne = next(p for p in csv.DictReader(entree) if p["id"] == "colonne")
        stations = [
            [
                "Porte de la falaise",
                917,
                -403,
                "La porte au front de taureau est à 32 m. À gauche en sortant, descendre les quatre volées.",
            ],
            [
                "Prairie des tables",
                518,
                -80,
                "Chercher Urbus presque plein ouest. La lueur se détache au-dessus de la mesa.",
            ],
            [
                "Porte sud",
                0,
                150,
                "La faille dans la roche donne sur la rue marchande. La place se trouve droit devant.",
            ],
            [
                "Marché et escalier",
                0,
                79,
                "Après les auvents, le grand escalier de pierre donne sur la place de transfert.",
            ],
            [
                "Arche d’Urbus",
                0,
                0,
                "Sept passerelles convergent vers le disque au-dessus du portail. L’ouverture reste libre.",
            ],
            [
                "Temple de l’est",
                43,
                0,
                "À l’est de l’arche. Revenir par le parvis pour retrouver la rue du sud.",
            ],
            [
                "Pâtisserie",
                -63,
                -46,
                "Depuis la rue ouest, suivre la venelle jusqu’à la part de gâteau suspendue.",
            ],
            [
                "Colonne du nord",
                *local(float(colonne["x_est_m"]), float(colonne["y_sud_m"])),
                "Une large colonne abîmée marque le dégagement avant la porte nord.",
            ],
            [
                "Auberge de l’est",
                70,
                35,
                "Depuis le parvis du temple, chercher le pignon bleu au sud-est et les lanternes sous l’auvent.",
            ],
            [
                "Hautes herbes",
                *self.pistes["herbes"][44][:2],
                "Passé la porte ouest, suivre les premières gerbes vers les grandes herbes et la savane.",
            ],
            [
                "Carrefour des pâtures",
                *self.pistes["croix"][-1][:2],
                "Après l’abreuvoir, prendre à droite pour la faille et le pont naturel.",
            ],
            [
                "Les grandes herbes",
                -585,
                115,
                "La piste se faufile entre les épis, avant le grand coude.",
            ],
            [
                "Savane de l’ouest",
                -1070,
                380,
                "Après la plaine, deux masses de grès encadrent la descente dans le vallon.",
            ],
            [
                "Vallon des deux roches",
                -1640,
                750,
                "Au pied du replat, la piste tourne vers les terres nues.",
            ],
            [
                "Replat à cinq mètres",
                -1640,
                735,
                "Depuis la rive nord, regarder le fond du vallon. Remonter par le côté ouest.",
            ],
            ["Pâtures du sud-ouest", -395, 790, "Les deux rives de la faille sont couvertes d’herbes sèches."],
            ["Ravin", -790, 1090, "Le sentier franchit la roche. Le lit du ravin est dix mètres plus bas."],
            ["Pont naturel", -830, 1130, "Depuis le lit, regarder les bancs de pierre se rejoindre au-dessus du passage."],
            ["Creux aux arbustes", -1110, 1380, "Au-delà du pont, la terre descend entre les arbres bas."],
        ]
        # Les plans de marche regardent dans le même sens que la carte V1.
        # Dans l'axe du puits, deux hauteurs se partagent le même point de plan.
        plans = lire("interieurs.json")["interiors"]
        plans_urbus = {}
        for nom in ("galerie", "nef", "chambre", "grotte"):
            fiche = plans[nom]
            plans_urbus[nom] = {
                "ligne": [list(local(x, z)) for x, z, _ in fiche["spine"]],
                "salles": [[*local(x, z), dx, dz] for x, z, dx, dz, _ in fiche["pieces"]],
                "escaliers": fiche["stairs"],
                "largeur": fiche["width"],
            }
        stations.extend(
            [
                [
                    "Maison du nord",
                    -44,
                    -92,
                    "Depuis la rue du nord, prendre à gauche. Le sceau à sept côtés est sur le battant est de la maison.",
                ],
                [
                    "Mur mobile",
                    -50,
                    -95,
                    "Approcher et appuyer sur E. Le passage est bas. Marcher dans l’axe des vingt marches.",
                ],
                [
                    "Coude de pierre",
                    -55,
                    -125,
                    "Six coudes conduisent au puits. Suivre les traverses éclairées à un mètre sous le niveau de la plaine.",
                ],
                [
                    "Puits de la crête",
                    -50,
                    -139,
                    "E pour gravir les 41 m de l’échelle. Une seconde pression inverse le sens. Sur la crête, chercher la trappe à sept côtés.",
                ],
                [
                    "Nef et escalier",
                    37,
                    5,
                    "Entrer à l’est de l’arche. La première volée suit le mur sud, le palier oriental mène à la seconde.",
                ],
                [
                    "Fenêtre sur l’arche",
                    34,
                    0,
                    "De la chambre haute, se tourner vers l’ouest. Regarder la place en contrebas à travers la baie.",
                ],
            ]
        )
        stations.extend([
            ["Bifurcation des fossiles", 673, 670, "La piste de Marome s’infléchit vers le sud-est. Une branche part vers le nord-est, dans la direction des terrasses."],
            ["Rose de la piste", 672, 695, "Au sud du coude, chercher le disque de pierre bleue dans les graminées. Douze traits de laiton entourent le cœur clair."],
            ["Boucles de l’est", 586, 230, "En sortant par la porte est, longer la hauteur. La piste croise la prairie, puis le chemin des terrasses."],
            ["Jonction des deux portes", 1095, 950, "En regardant vers Urbus, la branche du nord ramène à la porte est. À gauche, suivre la route de la rose et des pâtures."],
            ["Route des provisions", 1524, 1560, "Les chemins des portes est et sud se rejoignent avant la descente vers Marome."],
            ["Place de Marome", 2121, 2121, "Peu de commerces. Au levant, le bazar mène à la forge. Au sud, la halle borde le chemin du vallon."],
            ["Échoppe d’outils", 2135, 2110, "Le comptoir donne sur le bazar. Le suivre vers l’est pour gagner l’atelier."],
            ["Halle aux provisions", 2112, 2139, "L’abri de paille longe la voie du sud. Les deux passages restent ouverts."],
            ["Atelier du métal", 2178, 2111, "Depuis le bout du bazar, passer sous la charpente pour approcher l’enclume et le foyer."],
            ["Chemin du vallon", 2121, 2154, "Au sortir du village, se diriger vers le sud-est pour atteindre le vallon du métal."],
            ["Approche du filon", 2345, 2310, "Le chemin minier suit l’inflexion du vallon vers l’est."],
            ["Filon de Marome", 2540, 2411, "Au bout du chemin, la veine se découvre sur le front de taille au nord."],
            ["Rive haute", -790,1090,"Avant le pont, la voie de gauche suit la faille vers la remontée."],
            ["Remontée du ravin",-390,1590,"Pour trouver le pied du pont, descendre au nord-ouest par le fond de la faille."],
            ["Pli des tamaris",-720,1680,"Au sud du creux, un bouquet de tamaris indique le coude de la piste."],
            ["Fourche des prairies",70,1920,"Le chemin vers Marome part au sud-est. À l’opposé, la piste qui descend au sud-ouest mène au bassin."],
            ["Pierre ronde",895,2516,"À l’extrémité sud de la piste des relais, chercher les pierres claires au bord du chemin."],
        ])
        stations.extend([
            ["Prairies centrales",-80,2650,"Au sud de la fourche, suivre la route dans les hautes herbes. Elle décrit deux grands lacets avant la mesa."],
            ["Dents du couchant",670,3320,"À l’est de la piste, une épaule rocheuse borde la prairie."],
            ["Pied de la mesa",151.483,4000.761,"En venant des pâtures, quitter la piste à droite pour monter sur la mesa. Poursuivre tout droit pour gagner le fond de la cuvette."],
            ["Mesa d’observation",66,4179,"Entre les buissons, regarder vers le sud-est. En bas, la prairie se referme à droite contre les falaises."],
            ["Grande cuvette",160,4220,"Suivre la piste vers le sud. À droite, repérer la trouée dans les buissons sur le rebord de la mesa."],
            ["Entrée du défilé",160,4320,"Les parois se rapprochent. La pente du premier coude cache la suite du passage."],
        ])
        stations.extend([
            ["Défilé des tables",223,4616,"La voie s’enfonce vers le sud entre les parois. Les petites corniches changent de rive à chaque lacet."],
            ["Entre les deux tables",173,4873,"Une trouée dans le relief marque la branche occidentale. Depuis le coude de pierre, prendre le sentier de traverse."],
            ["Coude de pierre",379,4980,"À droite en venant de la cuvette, un chemin plus mince part vers l’ouest. Garder la grande piste pour rejoindre la forêt."],
            ["Derniers lacets",110,5650,"Le grès s’interrompt peu à peu. Des arbustes s’installent dans les failles humides."],
            ["Rideau de lianes",40,6400,"Regarder sous les surplombs, à l’entrée du couvert. La piste suit le pied des tables."],
            ["Forêt du sud",360,6995,"Le sentier s’efface sous les frondaisons. Au sud-est, la lumière passe entre les troncs."],
            ["Éclaircie des cornes",460,7170,"Regarder dans la trouée à l’est-sud-est. La tour est à environ 2,1 km. À portée suffisante, ses deux cornes émergent de la brume."],
        ])
        stations.extend([
            ["Chaussée forestière",567,7380,"La pierre prend la relève de la terre au sortir de la forêt. Les deux ouvertures de Taran mènent à la place."],
            ["Porte du bois",1160,7785,"Suivre la chaussée sous la voûte, puis la rue centrale. La source et la taverne sont à droite, la place à gauche."],
            ["Taverne de la source",1146,7843,"Au débouché de la venelle, la façade sud de la taverne donne sur la source."],
            ["Eau vive",1132,7856,"Depuis l’eau, rejoindre la rue principale puis tourner vers le sud. La rue de la place s’ouvre à l’est."],
            ["Place orientale",1194,7880,"Lever les yeux vers les loges au nord, puis chercher les reflets des lampes sur le tapis au nord-ouest."],
            ["Loges",1194,7847,"Au bord de la place, les pièces hautes occupent plusieurs étages sous la crête."],
            ["Atelier sur tapis",1182,7866,"Au nord-ouest, un atelier démontable tient sur le tapis. La fenêtre haute s’ouvre au sud-ouest."],
            ["Réverbères",1209,7895,"À la tombée du jour, les feux dessinent un anneau autour de l’atelier."],
            ["Chambre haute",1171,7903,"Par le passage au sud-ouest, monter l’escalier contre la maison. De la fenêtre, regarder vers le nord, un peu à droite."],
            ["Porte de la tour",1255,7880,"La porte orientale traverse la mesa. La piste de pierre rejoint le bois des lampes."],
            ["Bois des lampes",1501,7950,"Sous les hautes branches, longer les lampes. La route dessine deux coudes avant la clairière."],
            ["Coude des piliers",1820,8090,"Au coude, suivre le sous-bois vers le nord-est, puis redescendre vers la rosace."],
            ["Rosace de la forêt",2140,8060,"Entre les deux piliers, la branche du nord-est gagne les grands roseaux. Continuer en face vers les cornes."],
            ["Sous les branches",2192,7975,"En sortant de la rosace, suivre la piste vers le nord-est et la trouée des grands roseaux."],
            ["Parvis du labyrinthe",2245,8120,"Sur la dernière pente, regarder en hauteur puis suivre les nervures du porche jusqu'au seuil."],
            ["Cornes de la façade",2348,8110,"Le relief couronne le portail. Pour l’embrasser du regard, reculer jusqu’à la rosace ou longer le front en vol."],
            ["Tour du labyrinthe",2320,8220,"Le cylindre mesure 250 m de diamètre. Son accès est au nord-ouest, dans l’axe du parvis."],
        ])
        stations.extend([
            ["Les grands roseaux",2950,7353,"Au nord de la courbe, les tiges blondes se détachent devant le bois."],
            ["Bifurcation des berges",3500,7201,"Suivre la sente sous les arbres pour aborder la mare par le sud."],
            ["Rive sud",3490,7128,"Les premières lames conduisent vers le levant, sous les fanaux."],
            ["Mare des racines",3470,7050,"Une lame d’eau peu profonde occupe la dépression. Regarder les nénuphars depuis le ponton."],
            ["Platelage courbe",3550,7081,"Deux bois alternent sur la courbe de la rive. Les bornes dessinent le retour au sec."],
            ["Rive nord",3567,7022,"À la sortie des planches, repartir vers l’est pour rejoindre le chemin de brume."],
            ["Chemin de brume",3620,7120,"La piste de la rosace s’infléchit vers le nord. Une sente rejoint le bord de l’eau."],
            ["Lisière humide",3741,6879,"La pente conduit au nord vers le ressaut des Filets d’argent. Revenir au sud-ouest pour retrouver la mare."],
        ])
        stations.extend([
            ["Sous les fougères",3888,6382,"La piste file au nord, dans le creux qui sépare la forêt de la falaise claire."],
            ["Filets d’argent",3889,6110,"La cascade tombe en plusieurs ressauts, à gauche du chemin quand on marche vers la spire."],
            ["Haut des filets",3886,6068,"Depuis le haut, suivre les coulées sur les seuils de pierre tendre."],
            ["Gours de craie",4081,5508,"Sept vasques peu profondes bordent le chemin. La sente passe à sec entre la quatrième et la cinquième."],
            ["Arche de la brume",4428,5114,"Le chemin de la mare passe entre les deux premiers groupes de la spire."],
            ["Spire orientale",4450,5090,"Se placer à la fourche et regarder au nord-ouest. L’aiguille la plus haute marque la fin du bois humide."],
            ["Surplomb du flanc",4467,5084,"Laisser l’arche dans le dos. Le chemin tourne vers les roches de droite."],
            ["Pied du flanc",4552,5037,"Le sentier quitte le couvert humide et remonte au nord vers le grand balcon."],
        ])
        stations.extend([
            ["Vers les sources",4944,4493,"Prendre à gauche en montant depuis la spire. La sente s’élève au-dessus de la forêt et passe entre deux parois claires."],
            ["Sous les feuilles d’or",4600,4118,"Le dernier virage de la sente traverse un rideau d’arbres jaunes et donne sur la plus basse des vasques."],
            ["Vasques de travertin",4540,4063,"Trois étages de pierre blonde retiennent les sources. Des rigoles perlent sur leur lèvre sud-est."],
            ["Entrée du grand balcon",5550,3850,"Au coude oriental, regarder les quatre saillies au levant. L’autre direction conduit au bassin des sources."],
            ["Lèvre de l’est",4900,2790,"Les ressauts de la lèvre claire se font face de chaque côté de la piste."],
            ["Vergers du levant",4380,1960,"La piste du flanc rejoint les deux parcelles du verger. Entre les grands arbres, suivre les murets de pierres sèches."],
            ["Pressoir des terrasses",4393,1954,"Le panier à douves se découvre sous le toit de tuiles. La vis en bois applique le plateau sur les fruits."],
            ["Hangar de séchage",4368,1974,"De l’autre côté du chemin, la couverture de paille abrite des clayettes."],
            ["Deux pistes",4211,1960,"À droite, la piste des vergers repart vers la corniche. À gauche, la piste rouge redescend vers Marome."],
        ])
        stations.extend([
            ["Banc de fossiles",2041,228,"Sur le talus sud, observer la grande spirale dans le grès depuis le bord ouest."],
            ["Sente du refuge",2680,606,"Suivre la sente qui quitte la route vers le sud. La haie marque la dernière montée."],
            ["Refuge des roches hautes",2699,718,"Depuis le banc, longer la haie et rentrer par le pignon. Le foyer donne sur la pièce ouverte."],
            ["Toit des clochettes",3130,808,"La piste passe au sud du toit de cuivre. Gravir le socle pour passer sous le bourdon."],
            ["Corniche des arbres clairs",3460,1180,"Observer les rochers au nord du chemin. Vers le sud-est, la piste descend vers le pigeonnier."],
            ["Pigeonnier",3781,1625,"La porte donne sur le nord. En sortant, suivre les cinq arbres vers le verger."],
            ["Carrière des grès rouges",3205,2151,"Le banc de taille s’ouvre au sud. La piste continue jusqu’au filon de Marome."],
        ])
        stations.extend([
            ["Terres nues",-2050,1040,"Quitter le vallon vers le sud-ouest. L’herbe cède aux bandes de sable rouge."],
            ["Aiguilles de grès",-2340,1140,"Le chemin serpente entre les pointes. Lever les yeux au nord pour repérer les gradins."],
            ["Citerne",-2610,1590,"Juste à l’ouest du carrefour, longer la cuve ronde jusqu’au banc. La voie haute ramène au creux."],
            ["Sentier des corniches",-1920,1820,"Sur la voie haute, le rebord de grès fait face à la prairie."],
            ["Puits des dalles rouges",-2737,2175,"L’eau se recueille dans le petit puits au bord du chemin de l’oued."],
            ["Terrasses sèches",-3110,2780,"Observer les bancs ocre sous leurs trois ressauts au sud-ouest du chemin."],
            ["Lit de l’oued",-3350,4810,"La piste du balcon part au sud-est. En face, gagner la seconde arche centrale de l’aqueduc."],
            ["Aqueduc",-3382,4798,"Deux brèches encadrent la section du milieu. Passer sous la voûte pour voir le revers des sept piles."],
        ])
        stations.extend([
            ["Selle des deux tables",-1160,4890,"Vers l’ouest, laisser la piste qui descend vers les trois sources. Les tables se détachent au nord."],
            ["Source des trois ocres",-1375,5474,"Trois petites vasques d’eau claire se suivent entre les bourrelets rouges et dorés."],
            ["Arche du couchant",-1480,6230,"Suivre la sente qui perce le banc de grès sur le côté de la piste."],
            ["Bancs de l’ocre",-1730,6750,"Au nord du col, rejoindre les gradins du grès et regarder vers l’arche."],
            ["La tranche du disque",-3722,5378,"Depuis le premier coude du balcon, gagner à l’ouest le point de vue sur les nervures de métal."],
            ["Chutes sèches",-2680,5860,"Le promontoire descend par gradins vers le bord du plateau."],
            ["Col des clochettes",-2120,6940,"Le kiosque au toit de cuivre marque la jonction de la piste des ocres et du balcon."],
            ["Vers la rampe",-1932.52,7009.635,"La piste du jardin s’élève doucement vers les tables du midi."],
        ])
        import karst_002
        import maisonnette_jardin
        sentes_jardin=karst_002.chemins() | maisonnette_jardin.chemins()
        galerie=plans_urbus["grotte"]
        galerie["branches"]=[sentes_jardin["poche"+str(i)] for i in range(5)]
        galerie["jalons"]=[]
        stations.append(["Rampe du midi",-940,7710,"Depuis le col, suivre le sentier qui grimpe sur la mesa. La pente se calme devant le courant."])
        for t in plans["grotte"]["stations"]:
            u,v,y=t["point"]
            x,z=local(u,v)
            stations.append([t["name"],x,z,t["txt"]])
            galerie["jalons"].append([x,z,y,t["name"]])
        stations.extend([
            ["L’arbre et la source",-404,8348,"À gauche du sentier, l’eau claire longe l’arbre isolé. Plus loin, la porte de la cabane s’ouvre vers l’ouest."],
            ["L’abri de la mesa",-373,8364,"Passer devant le potager ou entrer dans la cabane. Le rocher est à l’extérieur du côté sud."],
        ])
        epaule = [[x, z, round(self.mesure(x,z),5)] for x,z,_ in montee(self)]
        departs = {}
        for cle, i, j in (("herbes", 41, 46), ("croix", -3, -1), ("vallon", 0, 5), ("desert", 0, 6), ("pont", 0, 4), ("liaison", 0, 4), ("falun", 0, 6), ("dorsale", 3, 10), ("bazar", 0, 3), ("mine", -7, -1), ("bassin", 0, 5), ("couloir", 130, 123), ("defile", 0, 7), ("traverse",0,6), ("paves",0,5), ("taran",0,5), ("t-est",0,4), ("corne",-9,-1), ("bambou",0,4), ("roseaux",233,234), ("brume",0,4), ("cascade",214,218), ("flanc",0,4), ("sources",177,182), ("saillie",354,356), ("levre",622,624), ("rouge",0,4)):
            piste=self.pistes[{"roseaux":"bambou","cascade":"brume","sources":"flanc","saillie":"flanc","levre":"flanc"}.get(cle,cle)]
            x, z, _ = piste[i]
            a, b, _ = piste[j]
            departs[cle] = [x, round(self.mesure(x, z) + 0.055, 4), z, a - x, b - z]
        departs["falun"][3:] = [-1., 25.]
        # Depuis le haut, regarder dans l'axe du lit au coude de la remontée.
        x, _, z, *_ = departs["couloir"]
        departs["couloir"][3:] = [-429.4966-x, 1578.0248-z]
        departs["paves"][3:] = [1860.,1050.]
        departs["t-est"][3:] = [-12.,-14.]
        departs["bambou"][3:] = [105.,60.]
        departs["roseaux"][3:] = [2950.-departs["roseaux"][0],7353.-departs["roseaux"][2]]
        departs["brume"] = [3567., 1.355, 7022., -16., 40.]
        departs["cascade"][3:] = [3886.-departs["cascade"][0],6084.-departs["cascade"][2]]
        departs["flanc"][3:] = [-19.17,-17.57]
        import sente_sources
        import travertin_002
        import verger_002
        sente=sente_sources.trace()
        for nom, (u,v) in (("sources",sente[7][:2]),("saillie",(5550.,3850.)),("levre",(4900.,2790.)),("rouge",(4393.,1954.))):
            departs[nom][3:] = [u-departs[nom][0],v-departs[nom][2]]
        import mare_plan
        import craie_plan
        from taran_carte import reseau
        taran = reseau()
        import acces_falun
        import refuge_002
        approches = acces_falun.chemins()
        approches["refuge"] = refuge_002.trace()
        for nom, (u, v) in (("fossiles",(2041.,228.)),("refuge",approches["refuge"][4][:2]),
                            ("clocher",(3130.,808.)),("corniche",(3442.,1198.)),
                            ("pigeonnier",(3781.,1625.)),("carriere",(3205.,2151.))):
            x,z,_ = approches[nom][0]
            departs[nom] = [x, round(self.mesure(x, z)+.055, 4), z, u-x, v-z]
        import citerne_ouest, gres_ouest, aqueduc_002
        oued=citerne_ouest.chemins() | gres_ouest.chemins()
        oued["aqueduc"]=aqueduc_002.chemin(self)
        self.verifier_approches(oued)
        for nom, (u,v) in (("aiguilles",(-2365.,1137.)),("citerne",(-2621.,1581.)),
                           ("puits",(-2737.,2175.)),("aqueduc",(-3382.,4798.))):
            x,z,_=oued[nom][0]
            departs[nom]=[x, round(self.mesure(x,z)+.055,4), z, u-x,v-z]
        import arche_ouest
        import col_002
        confins=arche_ouest.chemins() | col_002.chemins()
        self.verifier_approches(confins)
        for nom, (u,v) in (("selle",(-1174.,4854.)),("vasques",(-1375.,5474.)),
                           ("arc",(-1482.,6226.)),("rebord",(-3295.,5162.)),
                           ("falaises",(-2667.,5855.)),("clochettes",(-2136.,6949.))):
            x,z,_=confins[nom][0]
            departs[nom]=[x, round(self.mesure(x,z)+.055,4), z, u-x,v-z]
        for nom,i in (("rampe",296),("grotte",385)):
            x,z,_=self.pistes["mont"][i]
            u,v,_=self.pistes["mont"][i+3]
            departs[nom]=[x, round(self.mesure(x,z)+.055,4), z, u-x,v-z]
        departs["mesa"] = [66, round(self.mesure(66,4179)+.055, 4), 4179, 94, 62]
        return dict(
            fonds=fonds(),
            falun=approches,
            oued=oued,
            confins=confins,
            jardin=sentes_jardin,
            mare=mare_plan.plan(self),
            craie=craie_plan.bassins(),
            sources=dict(voie=sente,eaux=travertin_002.vasques(),arbres=sente_sources.arbres()),
            verger=[list(t) for t in verger_002.fruitiers()],
            montee=epaule,
            taran=json.loads(json.dumps(taran)),
            contour=CONTOUR,
            ponts=[local(*ligne[0]) for ligne in [self.cime["spine"]] + self.cime["annexes"][1:]],
            pistes=self.pistes,
            rayons=self.rayons,
            largeurs=self.largeurs,
            departs=departs,
            plans_urbus=plans_urbus,
            marome=dict(centre=[2121, 2121], rues=self.ruelles, acces=acces, batiments=[b[1:] for b in self.marome if b[0] != "arbre"]),
            nom="Plateau 002 · Urbus",
            centre=CENTRE,
            axe=[p[:2] for p in self.chemin],
            cotes=[p[2] for p in self.chemin],
            longueur=round(
                sum(hypot(a[0] - b[0], a[1] - b[1]) for a, b in zip(self.chemin, self.chemin[1:])), 2
            ),
            largeur=5.0,
            secondaire=3.0,
            annexes=chemins + self.rues,
            pieces=[[0, 0, 295, 295, "rot"], [0, 0, 67, 67, "nef"]],
            volees=[],
            stations=stations,
            reperes=[],
            lumieres=[],
            motifs={},
            bassins=[],
            batiments=[b[1:] for b in self.ouvrages if b[0] not in ("arbre", "auvent", "portail")],
        )
