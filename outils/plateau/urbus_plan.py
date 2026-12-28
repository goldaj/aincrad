"""Le seuil du deuxième plateau et Urbus, édition 002-v1. Hauteurs propres à ce plateau."""

from pathlib import Path
import csv
import gzip
import json
from math import cos, sin, hypot, radians

import numpy as np

DOSSIER = Path(__file__).resolve().parents[2] / "docs/cartes/002-v1/donnees"
CENTRE = (-1000, 0, -3950)
# L'échantillonnage suit le sol des lacets et les deux nez du grand escalier.
EST = np.array(
    sorted(
        set(range(-1400, 2201, 25))
        | set(range(-250, 1101, 5))
        | {*range(-63, -51, 2), *range(63, 102, 2), *range(107, 121, 2), -83 + 1000, 933}
    )
)
SUD = np.array(
    sorted(
        set(range(-750, 1501, 25)) | set(range(-470, 301, 5)) | {27, 29, 31, 33, 37, 39, 41, 43, 46, -379, -403}
    )
)


def lire(f):
    return json.loads((DOSSIER / f).read_text(encoding="utf-8"))


def local(x, z, *_):
    return [round(x - CENTRE[0], 4), round(z - CENTRE[2], 4)]


def rampe(v):
    t = np.clip(v, 0.0, 1.0)
    return t * t * (3 - 2 * t)


class Quartier:
    def __init__(self):
        troncons = lire("itineraires.json")["troncons"]
        self.routes = {k: [[*local(x, z), h] for _, x, z, h in v["points"]] for k, v in troncons.items()}
        self.cime = lire("interieurs.json")["interiors"]["couronne"]
        self.rues = [
            [local(*p) for p in rue["points"]] for rue in lire("traces.json")["rues"] if rue["bourg"] == "urbus"
        ]
        with (DOSSIER / "implantations.csv").open(encoding="utf-8") as f:
            self.ouvrages = []
            for t in csv.DictReader(f):
                x, z = local(float(t["x_est_m"]), float(t["y_sud_m"]))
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
        voie = self.routes["prairie"]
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
        self.h = h
        self.d = d
        self.u = np.clip(d * np.where(cote == 0, 1, cote), -13, 13)
        self.u[(d > 12) & (self.u < 0)] = -13
        self.v = np.clip(d, 0, 14)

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
        chemins = [[p[:2] for p in self.routes[k]] for k in ("ouest", "est", "eglise", "nord", "sucre", "cour")]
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
                "Depuis le champ, la lueur au-dessus de la mesa annonce Urbus au sud-ouest.",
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
            ["Colonne du nord", -9, -129, "Une large colonne abîmée marque le dégagement avant la porte nord."],
            [
                "Auberge de l’est",
                70,
                35,
                "Depuis le parvis du temple, chercher le pignon bleu au sud-est et les lanternes sous l’auvent.",
            ],
        ]
        return dict(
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
