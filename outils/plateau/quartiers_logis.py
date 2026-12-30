"""Faire coïncider une maison ouverte avec son emplacement et sa devanture, dans les deux sens."""

from dataclasses import dataclass
from functools import cached_property
from math import pi, hypot, cos
from maillage import BOIS, GRÈS, LAITON, MOUSSE, BLOC
from bati_maisons import FRONTS, console
from bati_rues import dessin, baies_occupees
from bati_plan import HABITAT
from interieurs_001_blender import Interieur
from fenetres_logis import position, repere, dehors, poses, cour
from mobilier_interieur import CHENE, NOYER, BRONZE, OR
from charpente_logis import Baie, mur, huis


@dataclass(frozen=True)
class Adresse:
    numero: int
    code: str
    x: float
    z: float
    nom: str
    court: str
    rue: str
    matiere: str = "boutique"
    recul: float = 3.032

    @cached_property
    def pose(self):
        return position(self.code + "_0", self.x, self.z)

    @cached_property
    def echelle(self):
        """Longueur des colonnes du bâti. On garde le mobilier et la marche à l'échelle humaine."""
        if not self.code.startswith("Rue"):
            return 1.0, 1.0, 1.0
        t = self.pose
        fx, fy, fz = hypot(t[0], t[8]), t[5], hypot(t[2], t[10])
        if min(fx, fy, fz) <= 0.0 or abs(t[0] * t[2] + t[8] * t[10]) > 1.0e-5 or t[0] * t[10] - t[8] * t[2] <= 0:
            raise ValueError(f"{self.nom} · pose oblique ou miroir")
        return fx, fy, fz

    @cached_property
    def g(self):
        """Pose rigide des ouvrages modélisés en mètres, dégagée des trois étirements."""
        if self.echelle == (1.0, 1.0, 1.0):
            return self.pose
        t = list(self.pose)
        for k, r in enumerate(self.echelle):
            for j in (0, 4, 8):
                t[j + k] /= r
        return tuple(t)

    @cached_property
    def front(self):
        f = dessin(self.code)
        return f if self.echelle[1] == 1.0 else f._replace(rez=f.rez * self.echelle[1])

    @property
    def etage(self):
        return 3.11 * self.echelle[1]

    @property
    def dimensions(self):
        w, d = FRONTS[self.code][1:3] if self.code in FRONTS else HABITAT["Cite"][:2]
        fx, _, fz = self.echelle
        return (w - 1.36) * fx, (d - 1.36) * fz

    @property
    def porte(self):
        return self.echelle[0] * (
            2.636
            if self.code == "Auberge"
            else 2.157
            if self.front.metier in ("Armes", "Occasion", "Cuivre")
            else 1.858
        )

    @property
    def emprise(self):
        w, d = self.dimensions
        return w * 0.5 - 0.129, -d + 0.131, -0.161

    def baies(self, j):
        w = self.dimensions[j % 2]
        n = max(2, round(w / self.echelle[2 * (j % 2)] / (4.8 if self.code in FRONTS else 3.87)))
        if j == 0 and n % 2 == 0:
            n += 1
        if j % 2 and self.code not in FRONTS:
            n = 2
        return n, w / n

    def ouvrir(self, *, porche=None):
        g = self.g
        w, t = self.dimensions
        seuil = repere(g, 0, t * 0.5)
        d = Interieur(self.numero, self.nom, self.rue, seuil, dehors(g), ambiance=self.matiere, recul=self.recul)
        d.plan.update(
            court=self.court,
            largeur_entree=self.porte * 0.5 + 0.308,
            largeur_sortie=self.porte * 0.5 + 0.327,
            superpose=True,
        )
        if porche:
            d.plan["porche"] = porche
        if self.code == "Occasion":
            d.issue(
                "Terrain du district est 5",
                repere(g, 0, -t * 0.5),
                [-a for a in dehors(g)],
                (0.0, 0.0, -t + 0.121),
                (0, -1),
                recul=2.533,
                portee=3.216,
                accueil=2.049,
            )
        return d


def vue_rue(d, adresse, *, maisons=("ville",), porche=None, nature=False, voisins=()):
    """Conserver les voisines proches à pied de fenêtre et un second rang plus léger au loin."""
    g = adresse.g
    w, t = adresse.dimensions
    ouvrages = []
    if d.plan.get("porche"):
        if not porche:
            raise ValueError("Clé du seuil manquante")
        ouvrages = [(porche, g, 0, t * 0.5)]
        for autre, ad in voisins:
            if autre == porche or hypot(ad.x - adresse.x, ad.z - adresse.z) > 65.0:
                continue
            ouvrages.append((autre, ad.g, 0, ad.dimensions[1] * 0.5))
    # Les boiseries d'une maison sont des instances indépendantes, exclues avec la coque opaque.
    cour(d, g, rayon=65.0, banques=maisons, exceptions=("Saillie", "Logette", "Fanal"), ouvrages=ouvrages)
    abords = d.plan["abords"]
    if not nature:
        abords["arbres"] = 191.0
    lots = abords["lots"]
    for nom, banque, r in poses(g[3], g[11], 97.0, 1):
        if banque not in ("ferrures", "commun") or not nom.startswith(
            ("Grilles", "Passants", "Traverse", "Fanal")
        ):
            continue
        lots.setdefault("bati-" + banque, {}).setdefault(nom, []).append(list(r[:12]))
    for nom, banque, r in poses(g[3], g[11], 219.0, 2):
        if hypot(r[3] - g[3], r[11] - g[11]) <= 65:
            continue
        if banque not in maisons or not nom.startswith(
            ("Cite", "Rue", "Armes", "Auberge", "Occasion", "Echoppe", "Basilique", "Etal")
        ):
            continue
        lots.setdefault("bati-" + banque, {}).setdefault(nom, []).append(list(r[:12]))
    # Limiter les empreintes aux huit façades les plus proches.
    ombres = []
    for nom, banque, r in poses(g[3], g[11], 83.0):
        if banque != "ville" or not nom.startswith(("Cite", "Rue", "Armes", "Auberge", "Occasion")):
            continue
        u, v = FRONTS[nom[:-2]][1:3] if nom[:-2] in FRONTS else HABITAT["Cite"][:2]
        ombres.append(
            [r[3], r[11], abs(r[0]) * u * 0.5 + abs(r[2]) * v * 0.5, abs(r[8]) * u * 0.5 + abs(r[10]) * v * 0.5]
        )
    d.plan["abords"]["ombres"] = sorted(ombres, key=lambda q: hypot(g[3] - q[0], g[11] - q[1]))[:8]
    m = d.lot("Perspective", "Abords")
    if nature:
        m.bloc((0, -0.209, 0), (505.0, 0.348, 505.0), "90a452", MOUSSE)
        for k in (-1, 1):
            m.bloc((0, -0.168, (k - 1) * t * 0.5 + k * 6.0), (143.0, 0.328, 12.284), "ba9978", GRÈS)
    else:
        m.bloc((0, -0.174, 0), (550.0, 0.328, 550.0), "c3ae91", BLOC)
    for x in (-w * 0.5, w * 0.5):
        m.bloc((x, -0.089, -t * 0.5), (0.301, 0.261, t + 0.17), "cdb697", GRÈS)
    n, pas = adresse.baies(0)
    if adresse.code == "Auberge":
        h = adresse.front.rez
        console(m, 0, h + 0.268, -0.053, 11.765, 1.745, NOYER)
        for s in (-1, 1):
            m.banniere(s * 3.614 * pas, h + 5.416, 0.494, 1.419, 4.663, adresse.front.peinture)
            m.lanterne(s * pas, 2.843, 0.168, 1.084)
        for s in (-1, 1):
            m.bloc((0, h + 0.898 + 0.246 * s, 1.626), (2.929, 0.032, 0.031), BRONZE, LAITON)
            m.bloc((s * 1.442, h + 0.899, 1.626), (0.026, 0.508, 0.038), BRONZE, LAITON)
        for k in range(7):
            m.disque(
                (k - 3) * 0.338,
                h + 0.891,
                1.625,
                0.066 if k != 3 else 0.155,
                BRONZE if k else OR,
                LAITON,
                4,
                0.034,
            )
        m.bloc((0, h + 0.896, 1.706), (3.097, 0.658, 0.141), NOYER, BOIS)
        m.bloc((0, h + 0.894, 1.788), (2.916, 0.566, 0.079), adresse.front.peinture, BOIS)
        m.disque(0, h + 0.886, 1.857, 0.218, OR, LAITON, 16, 0.071)
        m.disque(0.081, h + 0.954, 1.909, 0.168, adresse.front.peinture, BOIS, 14, 0.046)
        for s in (-1, 1):
            for i in range(3):
                m.disque(s * (0.483 + i * 0.324), h + 0.898, 1.848, 0.102, OR, LAITON, 4, 0.063)
    elif adresse.code == "Occasion":
        console(m, -2.5 * pas, adresse.front.rez + 0.324, -0.047, w * 0.273, 1.287, NOYER)
    elif adresse.front.metier in ("Drap", "Poterie"):
        fx, fy, fz = adresse.echelle
        x = (1 if adresse.front.metier == "Drap" else -1) * w * 0.231
        h = adresse.front.rez
        console(m, x, h + 0.476 * fy, 0.003, w * 0.387, 1.099 * fz, NOYER)
        if adresse.front.metier == "Drap":
            from maillage import ÉTOFFE

            for i, ton in enumerate(("843547", "c57853", "6a455d")):
                l = (1.217 + 0.153 * cos(i * 2.88)) * fy
                m.bloc(
                    (x + (i - 1) * 1.216 * fx, h + 1.467 * fy - l * 0.5, 1.102 * fz),
                    (1.15 * fx, l, 0.042),
                    ton,
                    ÉTOFFE,
                )


def contour(d, adresse, *, niveaux=None, tons=(), couleur=None, hublot=None, lambris=0.77):
    """Reprendre le nombre de travées et les rythmes de fenêtres du générateur de la rue."""
    front = adresse.front
    bord, fond, rue = adresse.emprise
    largeur, profondeur = adresse.dimensions
    fx, fy, fz = adresse.echelle
    if niveaux is None:
        niveaux = [0.0] + [front.rez + adresse.etage * i for i in range(front.niveaux - 1)]
    if d.plan["ambiance"] == "boutique":
        d.plan["eclats"] = {
            "gabarit": [bord, profondeur, front.rez, 0.0],
            "rythmes": [*adresse.baies(0), *adresse.baies(3)],
            "ouvertures": [0, 0, 0, 0],
        }
        if adresse.code.startswith("Rue"):
            d.plan["eclats"]["echelle"] = [fx, fy, fz]
            if len(niveaux) > 2:
                d.plan["eclats"]["gabarit"][3] = niveaux[2]
                d.plan["eclats"]["ouvertures"].extend([0, 0])
    for b, y in enumerate(niveaux):
        haut = front.rez - 0.281 if b == 0 else adresse.etage - 0.261
        if b == len(niveaux) - 1:
            haut += 0.133
        coloris = (couleur or front.peinture) if b else front.volets
        pigment = tons[b % len(tons)] if tons else front.enduit
        for j, (x, z, a, w) in enumerate(
            (
                (0, rue, pi, bord * 2),
                (bord, -profondeur * 0.5, pi * 0.5, rue - fond),
                (0, fond, 0, bord * 2),
                (-bord, -profondeur * 0.5, -pi * 0.5, rue - fond),
            )
        ):
            n, pas = adresse.baies(j)
            baies = []
            h = (1.376 if b else 1.481) * fy
            l = min(1.37 * (fx if j % 2 == 0 else fz), pas * 0.426)
            v = (1.548 if b else 1.937) * fy
            for i in range(n):
                u = (i + 0.5 - n * 0.5) * pas
                if not b and i == n // 2 and (j == 0 or j == 2 and adresse.code == "Occasion"):
                    baies.append(
                        huis(
                            0,
                            adresse.porte if j == 0 else 2.127,
                            2.669 * fy if j == 0 else 2.553,
                            ferme=True,
                            couleur=NOYER if b or adresse.code == "Auberge" else front.peinture,
                        )
                    )
                    continue
                if not j and not b and i - n // 2 in baies_occupees(front):
                    continue
                if not j and b == 1 and i == n // 2 and front.metier in ("Armes", "Cadran"):
                    continue
                variante = int(adresse.code[3:]) if adresse.code.startswith("Rue") else 0
                typ = "rideau" if b else "vue"
                if (b or j) and (i + variante * 4 + j * 5 + b * 3) % 11 == 3:
                    typ = "clos"
                if hublot:
                    typ = hublot(b, j, i, n, typ)
                    if typ is None:
                        continue
                if "eclats" in d.plan and b < 3 and j in (0, 3) and typ != "clos":
                    if i >= 30:
                        raise ValueError(f"{adresse.nom} · trop de travées pour le masque de lumière")
                    indice = (4 + int(j == 3)) if b == 2 else b + (2 if j == 3 else 0)
                    d.plan["eclats"]["ouvertures"][indice] |= 1 << i
                if typ == "jour" and not b:
                    coloris_jour = "597677"
                else:
                    coloris_jour = coloris
                # Le regard intérieur est opposé à celui de la façade. Inverser le numéro de travée.
                ident = f"B{b}{typ.capitalize()}{int(round(l * 1000))}"
                baies.append(Baie(-u, l, v, h, typ, ident, coloris_jour))
            mur(d, x, z, w, haut, y=y, a=a, baies=baies, lambris=lambris, ton=pigment)
            m = d.lot("Chainage")
            with m.repere(x, y, z, a):
                m.bloc((0, haut - 0.024, 0.063), (w + 0.089, 0.227, 0.28), NOYER, BOIS)
                if b:
                    m.bloc((0, -0.166, 0.0), (w + 0.037, 0.345, 0.342), CHENE, BOIS)
                for k in range(1, n):
                    c = (k - n * 0.5) * pas
                    m.taille_douce((c, haut * 0.5, 0.135), (0.134, haut, 0.201), CHENE, BOIS)
                    for position in (0.327, haut - 0.276):
                        m.bloc((c, position, 0.163), (0.177, 0.083, 0.237), NOYER, BOIS)
                        m.disque(c, position, 0.279, 0.027, BRONZE, LAITON, 8, 0.021)
    return niveaux
