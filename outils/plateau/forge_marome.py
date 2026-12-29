"""Marome, atelier du métal. V1, repère forge et rue bazar, L010 et D07.

Le minerai et les lingots évoquent le récit. Le bâti, la ventilation haute
et l'outillage relèvent du dessin de la promenade. Aucun service de vente,
d'entretien ou de fabrication d'armures n'est supposé.
"""

import csv
from math import ceil, cos, hypot, pi, radians, sin, tau
from random import Random

from maillage import Y, BOIS, BLOC, CUIVRE, FER, FEU, GRÈS, LAITON, LAMPE, PLEIN, ROC, TRONC, ÉMAIL, melange, rotation
from urbus_plan import DOSSIER, local

CHENE = "995e38"
NOYER = "603826"
PIN = "c4894d"
FER_NOIR = "3b3940"
FONTE = "55555c"
ACIER = "96a3a8"
BRONZE = "b47c48"
CHAUD = "cd7543"
TERRE_CUITE = "b5603f"
CUIVRE_ROUGE = "a55230"
PATINE = "327972"
OR = "e4a95c"
PIERRE = "cb9566"
BASALTE = "68544d"


class _Parcelle:
    """Tout exprimer dans les axes de la parcelle, y compris les appuis."""

    def __init__(self, g):
        with (DOSSIER / "implantations.csv").open(encoding="utf-8-sig", newline="") as entree:
            (ligne,) = (r for r in csv.DictReader(entree) if r["type"] == "forge")
        x, z = local(float(ligne["x_est_m"]), float(ligne["y_sud_m"]))
        w, d, a = (float(ligne[k]) for k in ("largeur_m", "profondeur_m", "angle_horaire_deg"))
        assert (x, z, w, d, a) == (2178, 2111, 13, 10, 2.29)
        self.origine = g.sol(x, z)
        assert abs(self.origine.y - 4) < 0.01
        self.axes = rotation(radians(a))
        self.u, _, self.v = self.axes
        self.appuis = g.appuis
        self.g = g

    def __call__(self, x, h, z):
        return self.origine + self.u * x + Y * h + self.v * z

    def lot(self, nom):
        return self.g.lot("Forge" + nom, "Marome")

    def contact(self, p, taille):
        self.appuis.bloc(self(*p), taille, "ffffff", PLEIN, self.axes)

    def bloc(self, o, p, taille, ton, mat, contact=False):
        o.bloc(self(*p), taille, ton, mat, self.axes)
        if contact:
            self.contact(p, taille)

    def foyer(self, p, teinte, rayon, energie, vitesse=0.0):
        self.g.plan["lumieres"].append([round(float(i), 4) for i in self(*p)] + [teinte, rayon, energie, vitesse])


def _assises(a, o, x, h, z, dims, rangs, n, tons):
    """Petit appareil à joints alternés, orienté vers le pignon ouvert."""
    dx, dy, dz = dims
    pas = dz / n
    a.bloc(o, (x, h + dy / 2, z), (dx - 0.058, dy, dz - 0.068), "5e4336", BLOC, True)
    for j in range(rangs):
        for i in range(n + j % 2):
            lo = max(0, i - 0.5 * (j % 2))
            hi = min(n, i + 1 - 0.5 * (j % 2))
            p = (x - 0.014, h + (j + 0.5) * dy / rangs, z + ((lo + hi) * 0.5 - n * 0.5) * pas)
            a.bloc(
                o, p, (dx, dy / rangs - 0.014, pas * (hi - lo) - 0.014), tons[(i * 5 + j * 7 + i * j) % len(tons)], BLOC
            )


def _sol(a):
    o = a.lot("Dalles")
    # Seuil sans marche, les joints restent en creux de quelques millimètres.
    a.bloc(o, (0.125, -0.096, 0), (12.73, 0.206, 9.98), "684b3f", BLOC)
    a.contact((0.125, -0.017, 0), (12.73, 0.082, 9.98))
    # Le chanfrein démarre sous le sol de la rue et porte les deux sens.
    seuil = [a(-6.49, -0.008, -4.99), a(-6.49, -0.008, 4.99), a(-6.24, 0.024, 4.99), a(-6.24, 0.024, -4.99)]
    a.appuis.face(seuil)
    o.face(seuil, "a57852", GRÈS)
    for j in range(13):
        for i in range(15 + j % 2):
            lo = max(0, i - 0.5 * (j % 2))
            hi = min(15, i + 1 - 0.5 * (j % 2))
            x = -6.235 + (lo + hi) * 0.424
            z = (j - 6) * 0.766
            t = hypot(x - 2, z + 0.33)
            teinte = "816254" if t < 2.1 else "bc916b" if t < 4 else "ca9e73"
            dx = 0.848 * (hi - lo) - 0.012
            # Le fond du joint et le contact sont communs. Une seule face
            # supérieure par dalle, avec la bordure du côté de l'entrée.
            p = a(x, 0.024, z)
            u, v = a.u * (dx / 2), a.v * 0.376
            o.face(
                [p - u - v, p - u + v, p + u + v, p + u - v], melange(teinte, 1 + 0.106 * sin(14 * i + 8.37 * j)), GRÈS
            )
            if not i:
                o.face([p - u - v - Y * 0.026, p - u + v - Y * 0.026, p - u + v, p - u - v], TERRE_CUITE, GRÈS)
    _assises(a, o, 6.123, 0, -0.02, (0.524, 3.184, 9.496), 11, 13, ("ca9464", "ba845d", "ae7450", "d3a571", "bc8353"))
    for s in (-1, 1):
        a.bloc(o, (0, 0.472, s * 4.54), (12.11, 0.952, 0.394), BASALTE, BLOC, True)
        a.bloc(o, (0, 0.984, s * 4.54), (12.16, 0.142, 0.467), PIERRE, GRÈS, True)
        for k in range(17):
            a.bloc(
                o,
                (-5.65 + k * 0.704, 0.514, s * 4.54),
                (0.687, 0.727, 0.423),
                melange(PIERRE, 0.83 + 0.13 * sin(3 * k + s)),
                BLOC,
            )


def _fermes(a):
    o = a.lot("Fermes")
    u, v = a.u, a.v
    for x in (-5.916, -2.083, 1.547, 5.654):
        for s in (-1, 1):
            z = s * 4.345
            a.bloc(o, (x, 0.314, z), (0.685, 0.636, 0.678), BASALTE, GRÈS, True)
            a.bloc(o, (x, 0.687, z), (0.752, 0.152, 0.735), PIERRE, GRÈS)
            a.bloc(o, (x, 1.982, z), (0.384, 2.503, 0.389), CHENE, BOIS, True)
            for h in (0.887, 1.132, 2.94):
                a.bloc(o, (x, h, z), (0.421, 0.084, 0.419), FER_NOIR, FER)
                p = a(x - 0.212, h, z)
                o.fut(p, p - u * 0.029, 0.035, 0.025, OR, LAITON, 6)
            q = a(x, 2.122, z)
            r = a(x, 3.092, z - s * 1.122)
            o.poutre(q, r, 0.184, PIN, BOIS, 0.216)
            a.appuis.poutre(q, r, 0.182, "ffffff", PLEIN, 0.21)
            for d in (-1, 1):
                if abs(x + d * 1.084) < 6.27:
                    r = a(x + d * 1.084, 3.28, z)
                    o.poutre(q + Y * 0.097, r, 0.177, NOYER, BOIS)
                    a.appuis.poutre(q + Y * 0.097, r, 0.172, "ffffff", PLEIN)
            o.poutre(a(x, 3.256, 4.619 * s), a(x, 5.203, 0.615 * s), 0.205, PIN, BOIS, 0.257)
            o.poutre(a(x, 3.243, 2.687 * s), a(x, 4.826, 0.082 * s), 0.144, CHENE, BOIS)
            a.appuis.poutre(a(x, 3.243, 2.687 * s), a(x, 4.826, 0.082 * s), 0.144, "ffffff", PLEIN)
            a.bloc(o, (x, 3.608, s * 1.679), (0.153, 1.133, 0.146), NOYER, BOIS)
        a.bloc(o, (x, 3.143, 0), (0.286, 0.244, 9.365), NOYER, BOIS, True)
        a.bloc(o, (x, 4.14, 0), (0.231, 2.108, 0.264), CHENE, BOIS)
        for z in (-3.82, -1.69, 0, 1.69, 3.82):
            a.bloc(o, (x, 3.145, z), (0.31, 0.263, 0.151), FER_NOIR, FER)
        a.contact((x, 4.122, 0), (0.23, 1.966, 0.265))
    for s in (-1, 1):
        a.bloc(o, (0, 3.264, s * 4.342), (12.855, 0.274, 0.273), PIN, BOIS)
        a.bloc(o, (0, 4.993, s * 0.798), (12.896, 0.241, 0.219), NOYER, BOIS, True)
        for x in (-5.92, -3.14, -0.14, 2.56, 4.81, 6.13):
            a.bloc(o, (x, 5.351, 0.802 * s), (0.141, 1.017, 0.146), CHENE, BOIS)
    # Pignon d'entrée, œil de fer tenu par deux tirants. Le foyer reste visible dessous.
    p = a(-6.105, 3.946, 0)
    for j in range(16):
        r = v * cos(j * pi / 8) + Y * sin(j * pi / 8)
        d = v * cos((j + 1) * pi / 8) + Y * sin((j + 1) * pi / 8)
        o.poutre(p + r * 0.571, p + d * 0.571, 0.081, BRONZE, CUIVRE)
        if j % 2 == 0:
            o.poutre(p + r * 0.107, p + r * 0.58, 0.057, FER_NOIR, FER)
    o.fut(p + u * 0.113, p - u * 0.092, 0.174, 0.123, OR, LAITON, 8)
    a.appuis.fut(p + u * 0.069, p - u * 0.049, 0.60, 0.60, "ffffff", n=12)
    for s in (-1, 1):
        o.poutre(p + v * (0.57 * s), a(-6.062, 3.237, s * 2.35), 0.062, FER_NOIR, FER)


def _toit(a):
    """Pureau, recouvrement et départ décalé des rangs. Faîtage ventilé."""
    o = a.lot("Toiture")
    u, v = a.u, a.v
    for s in (-1, 1):
        for x0, x1, z0, z1, h0, h1, n, large in (
            (-6.5, 6.5, 0.69, 4.953, 5.246, 3.232, 10, 0.469),
            (-6.49, 3.075, 0, 1.411, 6.232, 5.731, 4, 0.411),
            (4.726, 6.49, 0, 1.411, 6.232, 5.731, 4, 0.411),
        ):
            tangente = (v * (z1 - z0) + Y * ((h1 - h0) * s)).normalized()
            normale = tangente.cross(u)
            longueur = hypot(z1 - z0, h1 - h0)
            axes = (u, normale, tangente)
            q = a((x0 + x1) / 2, (h0 + h1) / 2, s * (z0 + z1) / 2) - normale * 0.081
            taille = (x1 - x0, 0.141, longueur)
            o.bloc(q, taille, NOYER, BOIS, axes)
            a.appuis.bloc(q + normale * 0.031, taille, "ffffff", PLEIN, axes)
            m = ceil((x1 - x0) / large)
            pas = (x1 - x0) / m
            for j in range(n):
                base = a(x0, h0, s * z0) + tangente * (s * j * longueur / n)
                for k in range(m + j % 2):
                    g = max(k - (j % 2) * 0.5, 0)
                    d = min(k + 1 - (j % 2) * 0.5, m)
                    tete = base + u * (0.5 * (g + d) * pas)
                    bord = tete + tangente * (s * longueur / n) + normale * 0.048
                    moitie = u * (0.5 * (d - g) * pas - 0.004)
                    col = melange("41736f" if n == 4 else "3e5264", 1 + 0.16 * sin(j * 9 + k * 2.51 + s))
                    o.face([tete - moitie, bord - moitie, bord + moitie, tete + moitie][::s], col, ÉMAIL)
                    o.face(
                        [
                            bord - moitie,
                            bord - moitie - normale * 0.055,
                            bord + moitie - normale * 0.055,
                            bord + moitie,
                        ][::s],
                        "273746",
                        FER,
                    )
            # Pannes et larmiers. Les abouts de cuivre contrastent avec la tuile sombre.
            a.bloc(o, ((x0 + x1) / 2, h1 - 0.089, s * (z1 - 0.085)), (x1 - x0, 0.182, 0.142), CUIVRE_ROUGE, CUIVRE)
            for x in (x0 + 0.072, x1 - 0.072):
                o.poutre(a(x, h0 - 0.038, s * z0), a(x, h1 - 0.038, s * z1), 0.179, PIN, BOIS, 0.138)
        for x0, x1 in ((-6.46, 3.075), (4.726, 6.46)):
            a.contact(((x0 + x1) / 2, 5.465, s * 0.801), (x1 - x0, 0.508, 0.183))
            for h in (5.303, 5.492, 5.681):
                a.bloc(o, ((x0 + x1) / 2, h, s * 0.801), (x1 - x0, 0.092, 0.223), PATINE, ÉMAIL)
    for x0, x1 in ((-6.489, 3.09), (4.712, 6.488)):
        a.appuis.fut(a(x0, 6.198, 0), a(x1, 6.198, 0), 0.126, 0.126, "ffffff", n=8)
        o.fut(a(x0, 6.198, 0), a(x1, 6.198, 0), 0.126, 0.126, BRONZE, CUIVRE, 10)


def _hotte(a, o):
    """Jupe en tôle repliée, frettée aux quatre pans, puis conduit en brique."""

    def cercle(h, dx, dz, b):
        return [
            a(3.9 + x, h, z)
            for x, z in (
                (-dx + b, -dz),
                (dx - b, -dz),
                (dx, -dz + b),
                (dx, dz - b),
                (dx - b, dz),
                (-dx + b, dz),
                (-dx, dz - b),
                (-dx, -dz + b),
            )
        ]

    bas = cercle(2.411, 1.429, 1.709, 0.221)
    haut = cercle(4.202, 0.843, 0.741, 0.093)
    for i in range(8):
        f = [bas[i - 1], haut[i - 1], haut[i], bas[i]]
        o.face(f, FONTE if i % 2 else "383435", FER)
        a.appuis.face(f)
        o.poutre(bas[i], haut[i], 0.083, BRONZE, CUIVRE)
        for t in (0.125, 0.501, 0.852):
            p = bas[i].lerp(haut[i], t)
            o.boule(p, (0.063, 0.069, 0.063), OR, LAITON, 6, 3)
        for r in (bas, haut):
            o.poutre(r[i - 1], r[i], 0.137, FER_NOIR, FER)
    _assises(a, o, 3.90, 4.163, 0, (1.661, 3.456, 1.398), 14, 3, ("ae6445", "ae6847", "8e4632", "cb8053"))
    for h in (4.322, 6.385, 7.348, 7.534):
        a.bloc(o, (3.9, h, 0), (1.881, 0.123, 1.65), FER_NOIR if h < 7 else PIERRE, BLOC, True)
    a.bloc(o, (3.9, 7.643, 0), (1.448, 0.051, 1.184), "271f23", BLOC)
    for i in (-1, 1):
        for j in (-1, 1):
            a.bloc(o, (3.9 + 0.674 * i, 7.938, 0.541 * j), (0.146, 0.72, 0.154), FER_NOIR, FER, True)
    a.bloc(o, (3.9, 8.243, 0), (2.003, 0.142, 1.841), PATINE, ÉMAIL, True)
    a.bloc(o, (3.9, 8.346, 0), (1.695, 0.086, 1.539), CUIVRE_ROUGE, CUIVRE, True)


def _feu(a):
    o = a.lot("Creuset")
    rng = Random(2042)
    u, v = a.u, a.v
    _assises(a, o, 3.912, 0, 0, (2.845, 0.853, 3.247), 4, 7, ("a05134", "8d4a36", "b16c47", "985134"))
    a.bloc(o, (3.69, 0.918, 0), (3.139, 0.147, 3.419), BASALTE, BLOC, True)
    a.bloc(o, (2.125, 0.953, 0), (0.129, 0.076, 3.485), FONTE, FER)
    a.bloc(o, (4.981, 1.688, 0), (0.76, 1.522, 3.254), "51342a", BLOC, True)
    for s in (-1, 1):
        _assises(a, o, 3.731, 0.986, s * 1.358, (2.031, 1.461, 0.549), 6, 1, ("a65434", "aa6b42", "954833", "ba7346"))
        a.bloc(o, (2.67, 1.868, s * 1.355), (0.426, 0.175, 0.611), PIERRE, GRÈS)
    # Naissance d'un arc surbaissé de briques réfractaires. La clef porte
    # la lèvre de la hotte, la bouche sombre reste en retrait de l'avant-feu.
    for i in range(15):
        t = (i + 0.5) * pi / 15
        d = v * cos(t) * 1.206 + Y * sin(t) * 0.406
        j = (Y * cos(t) * 0.406 - v * sin(t) * 1.206).normalized()
        o.bloc(
            a(2.781, 1.966, 0) + d,
            (0.496 if i != 7 else 0.58, 0.352, (1.21 * abs(sin(t)) + 0.412 * abs(cos(t))) * 0.196),
            PIERRE if i % 3 else TERRE_CUITE,
            GRÈS,
            (u, j.cross(u), j),
        )
    a.contact((2.797, 2.312, 0), (0.51, 0.292, 2.316))
    _hotte(a, o)
    # Lit partagé, lueurs irrégulières et coulée vers les moules.
    a.bloc(o, (3.617, 0.999, 0), (1.825, 0.029, 1.996), "ba3610", FEU)
    a.contact((3.521, 1.039, 0), (2.138, 0.122, 2.124))
    for j in range(7):
        for i in range(9):
            x = 2.802 + j * 0.251 + rng.uniform(-0.049, 0.049)
            z = (i - 4) * 0.225 + rng.uniform(-0.059, 0.059)
            dist = hypot(x - 3.526, z)
            chaud = dist < rng.uniform(0.44, 1.158)
            o.boule(
                a(x, 1.04 + max(0, 0.652 - dist) * 0.178, z),
                (0.159, 0.092, 0.155),
                rng.choice(("ff9d27", "e35511", "ffd44c") if chaud else ("422d29", "2f272a", "504039")),
                FEU if chaud else ROC,
                6,
                3,
                0.261,
            )
    for i in range(13):
        t = i * 2.39
        p = a(3.466 + 0.292 * cos(t), 1.133, 0.513 * sin(t))
        h = rng.uniform(0.16, 0.524)
        q = p + Y * h * 0.52 + v * (0.059 * sin(i)) + u * 0.047
        o.fut(p, q, 0.118, 0.062, "ffae32", FEU, 5)
        o.fut(q, p + Y * h + u * 0.088, 0.062, 0.004, "f76611", FEU, 5)
    a.foyer((2.562, 1.369, 0), "ff8b38", 5.162, 2.422, 1.31)
    # Captage latéral et soufflet à plis. L'axe de la poignée se lit depuis la rue.
    o.fut(a(3.742, 1.178, -1.593), a(3.742, 1.231, -2.253), 0.108, 0.139, FER_NOIR, FER, 9)
    a.appuis.fut(a(3.742, 1.178, -1.593), a(3.742, 1.231, -2.253), 0.108, 0.139, "ffffff", n=7)
    a.bloc(o, (3.742, 0.468, -2.817), (0.891, 0.894, 1.211), NOYER, BOIS, True)
    a.contact((3.742, 1.258, -2.917), (1.138, 0.829, 1.489))
    contour = (
        (-0.108, -2.131),
        (-0.385, -2.566),
        (-0.527, -3.102),
        (-0.432, -3.512),
        (0, -3.673),
        (0.432, -3.512),
        (0.527, -3.102),
        (0.385, -2.566),
        (0.108, -2.131),
    )
    precedent = []
    for i in range(11):
        t = i / 10
        pli = 1.0 if i % 2 else 1.079
        anneau = [
            a(3.742 + x * pli, 1.235 + (t - 0.5) * (0.137 + (-z - 2.13) * 0.492), -2.95 + (z + 2.95) * pli)
            for x, z in contour
        ]
        if i == 0:
            o.face(anneau, CHENE, BOIS)
        else:
            for j in range(len(anneau)):
                ton = PIN if i in (1, 10) else "663427" if i % 2 else "874b36"
                o.face([precedent[j - 1], anneau[j - 1], anneau[j], precedent[j]], ton, BOIS if i in (1, 10) else BLOC)
        precedent = anneau
    o.face(precedent[::-1], CHENE, BOIS)
    o.poutre(a(3.742, 1.677, -3.564), a(2.247, 1.433, -3.654), 0.087, PIN, BOIS)
    a.appuis.poutre(a(3.742, 1.677, -3.564), a(2.247, 1.433, -3.654), 0.087, "ffffff", PLEIN)


def _marteau(a, o, p, angle, taille=1):
    u = a.u * cos(angle) + a.v * sin(angle)
    v = u.cross(Y)
    # Centre de la tête, hauteur de la table ou du billot.
    t = p + Y * (0.059 * taille)
    o.bloc(t, (0.227 * taille, 0.118 * taille, 0.098 * taille), FONTE, FER, (u, Y, v))
    o.bloc(t - u * (0.121 * taille), (0.037 * taille, 0.107 * taille, 0.091 * taille), ACIER, FER, (u, Y, v))
    o.fut(
        t - v * (0.069 * taille),
        t + v * (0.412 * taille) - Y * (0.027 * taille),
        0.021 * taille,
        0.028 * taille,
        PIN,
        BOIS,
        8,
    )
    o.fut(
        t + v * (0.284 * taille) - Y * (0.019 * taille),
        t + v * (0.438 * taille) - Y * (0.028 * taille),
        0.029 * taille,
        0.031 * taille,
        NOYER,
        BOIS,
        8,
    )


def _enclume(a):
    o = a.lot("Enclume")
    p = a(-1.773, 0.023, 0.523)
    # Le nez se détache contre le pavage clair, à droite du feu vu de la rue.
    v = a.v * cos(0.327) + a.u * sin(0.327)
    u = Y.cross(v)
    a.appuis.fut(p - Y * 0.042, p + Y * 0.638, 0.409, 0.347, "ffffff", n=14)
    o.fut(p - Y * 0.021, p + Y * 0.593, 0.415, 0.361, "93593a", TRONC, 17, nuance=0.237)
    o.fut(p + Y * 0.588, p + Y * 0.611, 0.363, 0.361, PIN, BOIS, 17)
    for h in (0.073, 0.463):
        r = 0.421 - 0.089 * h
        o.fut(p + Y * h, p + Y * (h + 0.067), r, r - 0.005, FONTE, FER, 17)
        for i in range(11):
            n = v * cos(tau * i / 11) + u * sin(tau * i / 11)
            t = p + n * (r - 0.017) + Y * (h + 0.032)
            o.fut(t, t + n * 0.033, 0.019, 0.016, BRONZE, CUIVRE, 6)
    # Sections octogonales de la semelle, de la taille et de la table trempée.
    bas = []
    for y, dx, dz, b in (
        (0.602, 0.152, 0.245, 0.033),
        (0.668, 0.143, 0.236, 0.032),
        (0.728, 0.079, 0.139, 0.026),
        (0.791, 0.059, 0.115, 0.022),
        (0.859, 0.076, 0.177, 0.03),
        (0.887, 0.098, 0.251, 0.021),
        (0.963, 0.098, 0.254, 0.014),
        (0.976, 0.089, 0.248, 0.012),
    ):
        haut = [
            p + Y * y + x * u + z * v
            for x, z in (
                (-dx + b, -dz),
                (dx - b, -dz),
                (dx, -dz + b),
                (dx, dz - b),
                (dx - b, dz),
                (-dx + b, dz),
                (-dx, dz - b),
                (-dx, -dz + b),
            )
        ]
        if bas:
            for i in range(8):
                mat = ACIER if y > 0.97 else FONTE if i % 2 else "747883"
                o.face([bas[i - 1], haut[i - 1], haut[i], bas[i]], mat, FER)
        bas = haut
    o.face(bas[::-1], "c2c8c0", FER)
    # Corne relevée, talon rectiligne et trou carré à l'opposé.
    for z, b, h, t, r, s in ((0.228, 0.318, 0.895, 0.908, 0.076, 0.063), (0.318, 0.469, 0.908, 0.948, 0.063, 0.012)):
        o.fut(p + v * z + Y * h, p + v * b + Y * t, r, s, ACIER, FER, 10)
    o.bloc(p - v * 0.296 + Y * 0.936, (0.152, 0.078, 0.113), FONTE, FER, (u, Y, v))
    o.bloc(p - v * 0.295 + Y * 0.976, (0.043, 0.004, 0.043), FER_NOIR, FER, (u, Y, v))
    a.appuis.bloc(p + Y * 0.797 + v * 0.038, (0.258, 0.358, 0.782), "ffffff", PLEIN, (u, Y, v))
    for s in (-1, 1):
        for j in (-1, 1):
            t = p + v * (s * 0.171) + u * (j * 0.149)
            o.bloc(t + Y * 0.653, (0.066, 0.108, 0.052), FER_NOIR, FER, (u, Y, v))
            o.fut(t + Y * 0.697, t + Y * 0.727, 0.025, 0.021, OR, LAITON, 6)
    _marteau(a, o, p + Y * 0.976 - v * 0.149, -0.327, 0.832)


def _lingot(o, p, u, v, ton):
    bas = [p + u * (0.18 * i) + v * (0.068 * j) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    haut = [p + (q - p) * 0.827 + Y * 0.079 for q in bas]
    for j in range(4):
        o.face([bas[j - 1], haut[j - 1], haut[j], bas[j]], ton, FER)
    o.face(haut[::-1], melange(ton, 1.25), FER)


def _etabli(a):
    o = a.lot("Outils")
    u, v = a.u, a.v
    # Banc de tri et lingotières à droite. Les fers bruts restent distincts
    # des fragments veinés de cuivre apportés sur le côté opposé.
    a.contact((1.28, 0.483, 3.546), (4.757, 0.933, 1.009))
    for x in (-0.904, 1.28, 3.459):
        for z in (3.185, 3.903):
            a.bloc(o, (x, 0.443, z), (0.174, 0.865, 0.167), NOYER, BOIS)
        a.bloc(o, (x, 0.761, 3.544), (0.216, 0.168, 1.017), CHENE, BOIS)
    for j in range(5):
        a.bloc(o, (1.28, 0.887, 3.546 + (j - 2) * 0.203), (4.756, 0.122, 0.196), PIN if j % 3 else CHENE, BOIS)
    for j in range(3):
        a.bloc(o, (1.28, 0.324, 3.55 + j * 0.154), (4.441, 0.097, 0.145), CHENE, BOIS)
    for j in range(2):
        for i in range(3 - j):
            z = 3.518 + 0.112 * (i + j * 0.5)
            o.fut(
                a(-0.762, 0.423 + 0.092 * j, z),
                a(0.777 + 0.039 * i, 0.423 + 0.092 * j, z),
                0.054,
                0.054,
                FONTE if i else ACIER,
                FER,
                8,
            )
    a.contact((-0.514, 1.061, 3.523), (0.781, 0.225, 0.598))
    a.contact((0.841, 0.998, 3.519), (1.019, 0.109, 0.68))
    for j in range(3):
        for i in range(4 - j):
            for k in range(2):
                _lingot(
                    o,
                    a(-0.724 + 0.41 * k, 0.948 + j * 0.079, 3.282 + 0.156 * (i + 0.5 * j)),
                    u,
                    v,
                    ACIER if (i + k) % 2 else "877777",
                )
    for x in (0.572, 1.109):
        a.bloc(o, (x, 0.996, 3.517), (0.477, 0.096, 0.677), FONTE, FER)
        for z in (3.293, 3.516, 3.739):
            a.bloc(o, (x, 1.044, z), (0.363, 0.007, 0.142), FER_NOIR, FER)
            if x < 1 and z < 3.51:
                _lingot(o, a(x, 1.046, z), u, v, "ba4831")
    _marteau(a, o, a(2.093, 0.949, 3.323), -0.382)
    _marteau(a, o, a(2.786, 0.949, 3.482), -0.81, 0.83)
    for x in (-0.884, 3.411):
        a.bloc(o, (x, 1.711, 4.099), (0.153, 1.614, 0.154), NOYER, BOIS, True)
    for h in (1.222, 2.284):
        a.bloc(o, (1.262, h, 4.033), (4.493, 0.17, 0.155), CHENE, BOIS)
        a.contact((1.262, h, 4.033), (4.493, 0.17, 0.155))
    for j in range(8):
        x = -0.572 + j * 0.512
        p = a(x, 2.316, 3.914)
        o.fut(p + v * 0.112, p - v * 0.149, 0.026, 0.021, OR, LAITON, 7)
        if j in (2, 5, 7):
            for s in (-1, 1):
                q = p + u * (0.096 * s) - Y * 0.183
                o.fut(q + v * 0.143, q - v * 0.091, 0.022, 0.022, FER_NOIR, FER, 6)
            o.bloc(p - Y * 0.097, (0.343, 0.129, 0.119), FONTE, FER, a.axes)
            o.fut(p - Y * 0.124, p - Y * (0.78 + 0.03 * j), 0.031, 0.027, PIN, BOIS, 7)
        else:
            o.courbe(
                [p - u * 0.112, p - u * 0.061 + Y * 0.041, p + Y * 0.047, p + u * 0.061 + Y * 0.041, p + u * 0.112],
                0.022,
                FER_NOIR,
                FER,
                6,
            )
            q = p - Y * (0.443 + 0.054 * sin(j))
            for s in (-1, 1):
                d = s * u
                o.courbe(
                    [
                        p + d * 0.112,
                        p + d * 0.063 - Y * 0.239,
                        q - d * 0.018,
                        q - d * 0.099 - Y * 0.122,
                        q - d * 0.044 - Y * 0.26,
                    ],
                    0.022,
                    FER_NOIR,
                    FER,
                    6,
                )
            o.fut(q + v * 0.037, q - v * 0.061, 0.036, 0.029, OR, LAITON, 7)


def _reserves(a):
    o = a.lot("Reserves")
    u, v = a.u, a.v
    rng = Random(8923)
    # Trois bacs de tri distincts côté nord. La plus haute poignée est
    # à portée de main. Un éclat de cuivre repère les nodules du vallon.
    for j, x in enumerate((-4.34, -2.527, -0.712)):
        z = -3.332
        a.contact((x, 0.432, z), (1.593, 0.84, 1.087))
        for s in (-1, 1):
            for d in (-1, 1):
                a.bloc(o, (x + s * 0.722, 0.459, z + 0.465 * d), (0.139, 0.888, 0.131), NOYER, BOIS)
            for k in range(4):
                a.bloc(
                    o, (x, 0.133 + 0.193 * k, z + 0.478 * s), (1.536, 0.178, 0.076), CHENE if (k + j) % 2 else PIN, BOIS
                )
                a.bloc(o, (x + 0.747 * s, 0.133 + 0.193 * k, z), (0.08, 0.176, 0.978), PIN, BOIS)
            for h in (0.157, 0.721):
                a.bloc(o, (x + s * 0.689, h, z + 0.523), (0.147, 0.066, 0.025), FONTE, FER)
            a.bloc(o, (x + 0.77 * s, 0.43, z + 0.531), (0.056, 0.748, 0.039), FONTE, FER)
        a.bloc(o, (x, 0.367, z), (1.44, 0.66, 0.892), "49332d", BLOC)
        for k in range(6):
            for i in range(4):
                t = a(
                    x + (k - 2.5) * 0.222 + rng.uniform(-0.036, 0.036), rng.uniform(0.714, 0.828), z + (i - 1.5) * 0.203
                )
                r = rng.uniform(0.113, 0.176)
                ton = rng.choice(
                    (("764233", "885e43", "765c4b"), ("4a5355", "826043", "564c45"), ("302734", "2b2630", "3e3639"))[j]
                )
                o.boule(t, (r, 0.871 * r, 1.038 * r), ton, ROC, 6, 3, 0.346)
                if j != 2 and k % 2 == 0:
                    c = t + Y * (r * 0.572)
                    o.poutre(c - u * 0.067, c + u * 0.081 + v * 0.044, 0.047, CHAUD if j == 0 else PATINE, CUIVRE)
    # Auge en retrait de la passe centrale, eau sombre entre les douvelles.
    x, z = -3.533, 3.261
    a.contact((x, 0.338, z), (2.029, 0.649, 0.974))
    for s in (-1, 1):
        a.contact((x, 0.704, z + s * 0.452), (2.051, 0.167, 0.106))
        a.contact((x + 0.971 * s, 0.704, z), (0.111, 0.167, 0.851))
    a.bloc(o, (x, 0.332, z), (1.943, 0.592, 0.911), NOYER, BOIS)
    a.bloc(o, (x, 0.641, z), (1.847, 0.021, 0.815), "457275", ÉMAIL)
    for s in (-1, 1):
        a.bloc(o, (x, 0.411, z + s * 0.452), (2.051, 0.754, 0.106), CHENE, BOIS)
        a.bloc(o, (x + 0.971 * s, 0.411, z), (0.111, 0.754, 0.851), PIN, BOIS)
        for h in (0.176, 0.697):
            a.bloc(o, (x, h, z + s * 0.512), (2.056, 0.075, 0.039), FONTE, FER)
            a.bloc(o, (x + 1.031 * s, h, z), (0.037, 0.075, 1.053), FONTE, FER)
        for k in range(3):
            p = a(x - (k * 0.171) * s, 0.658, z + (0.107 + 0.085 * k) * s)
            o.poutre(p, p + u * (0.372 - 0.058 * k), 0.008, "a1cac4", ÉMAIL, 0.022)
    # Les deux branches de la pince reposent sur les deux lèvres de l'auge.
    p = a(x - 0.386, 0.812, z)
    for s in (-1, 1):
        o.courbe(
            [
                p + u * (s * 0.099) - v * 0.651,
                p - u * (s * 0.018) + v * 0.263,
                p - u * (s * 0.063) + v * 0.385,
                p - u * (s * 0.032) + v * 0.536,
            ],
            0.019,
            FER_NOIR,
            FER,
            6,
        )
    o.fut(p + v * 0.26 - Y * 0.038, p + v * 0.26 + Y * 0.041, 0.035, 0.031, OR, LAITON, 7)


def _lumignons(a):
    o = a.lot("Veilleuses")
    for x, z in ((-5.917, -2.889), (1.547, 3.091)):
        p = a(x, 2.411, z)
        o.fut(p + Y * 0.301, p + Y * 0.637, 0.023, 0.019, FER_NOIR, FER, 6)
        o.fut(p - Y * 0.232, p + Y * 0.189, 0.148, 0.181, "ffd183", LAMPE, 8)
        o.fut(p + Y * 0.178, p + Y * 0.363, 0.281, 0.079, PATINE, ÉMAIL, 8)
        o.fut(p - Y * 0.317, p - Y * 0.212, 0.086, 0.191, BRONZE, CUIVRE, 8)
        for i in range(8):
            n = a.u * cos(i * pi / 4) + a.v * sin(i * pi / 4)
            o.fut(p + n * 0.148 - Y * 0.225, p + n * 0.184 + Y * 0.184, 0.018, 0.018, BRONZE, CUIVRE, 5)
        a.appuis.fut(p - Y * 0.316, p + Y * 0.339, 0.156, 0.201, "ffffff", n=8)
        a.foyer((x, 2.41, z), "ffcf87", 4.018, 1.186)


def installer(g):
    """La sortie ouest de l'atelier reste au niveau du dernier point de bazar."""
    parcelle = _Parcelle(g)
    _sol(parcelle)
    _fermes(parcelle)
    _toit(parcelle)
    _feu(parcelle)
    _enclume(parcelle)
    _etabli(parcelle)
    _reserves(parcelle)
    _lumignons(parcelle)
