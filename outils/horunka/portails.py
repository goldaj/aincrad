"""Menuiserie des entrées. Le seuil et le plan de blocage restent ceux du bâtiment."""

from math import cos, sin, pi, tau
import random

from maillage import X, Y, Z, BOIS, GRAVURE, GRÈS, BLOC, VITRE, PLEIN, LAITON, ÉMAIL, melange
from fontaine import volute
from sertis import sertir

NOIR = "251e27"
ACIER = "534b4b"
BRONZE = "b4814a"
LAITON_DORE = "efbe6f"
PAIN = "cc9160"
TILLEUL = "8a563b"
FORET = "144b50"
FONCE = "4d2d2b"
TONS = {
    "restaurant": ("91442d", "761f19", "faab4d", 8),
    "auberge-h": ("594035", "144940", "ffc564", 12),
    "objets-h": ("197272", "164143", "6de5d1", 6),
    "armes-h": ("463637", "1b3d58", "e7a149", 4),
    "maison-ouest": ("4f807b", "30484b", "6ad1b7", 6),
    "maison-sud": ("934936", "552232", "dd931a", 4),
    "maison-verger": ("807a4b", "3e562c", "ffa558", 8),
    "maison-est": ("874f39", "673a2c", "c7a667", 0),
    "logement": ("9b643e", "352739", "7eacc4", 6),
    "etable": ("685032", "564738", "c4aa78", 0),
}


def rosace(m, centre, t, r, segments, accent):
    """Oculus à double cadre et verres sertis. La rosace de cuivre est en avant du vitrage."""
    u = Y.cross(t).normalized()

    def rayon(a):
        return r * (u * cos(a) + Y * sin(a))

    def cadre(c, b, h, prof, mat, n):
        m.fut(centre + t * b, centre + t * h, c * r, c * r, prof, mat, n, angle=pi / n)

    n = 48 if segments > 6 else segments
    for c, b, h, ton, mat in [
        (1.142, -0.039, 0.016, FONCE, GRAVURE),
        (1.059, 0.014, 0.028, BRONZE, LAITON),
        (1.003, 0.024, 0.044, PAIN, GRAVURE),
        (0.924, 0.043, 0.051, ACIER, LAITON),
        (0.881, 0.049, 0.058, "6991ae", VITRE),
    ]:
        cadre(c, b, h, ton, mat, n)
    for i in range(segments):
        a, b = i * tau / segments, (i + 1) * tau / segments
        e = (a + b) * 0.5
        q = centre + t * 0.068
        m.fut(q + rayon(e) * 0.168, q + rayon(e) * 0.842, 0.009, 0.009, BRONZE, LAITON, 7)
        if segments >= 6:
            # Petits pétales rayonnants sur le verre.
            v = q + rayon(e) * 0.721
            points = [q + rayon(e) * 0.237, q + rayon(a + 0.136) * 0.437, v, q + rayon(b - 0.136) * 0.437]
            m.face(points, accent if not i % 2 else "6eafa4", ÉMAIL)
            sertir(m, points, 0.008, LAITON_DORE)
        m.boule(q + rayon(e) * 0.972, (0.014, 0.014, 0.012), LAITON_DORE, LAITON, 8, 5)
    cadre(0.234, 0.058, 0.084, BRONZE, LAITON, 16)
    m.boule(centre + t * 0.084, (r * 0.16, r * 0.16, 0.023), accent, ÉMAIL, 16, 9)


def penture(m, q, u, t, largeur, riche):
    """Penture à volutes forgées. Le gond reste au nu du jambage."""
    length = largeur * (0.758 if riche else 0.61)
    fin = q + u * length
    m.taille_douce(
        q + u * (length * 0.454), (length * 0.908, 0.084, 0.043), ACIER, LAITON, k=0, coupe=0.008
    )
    for i in range(3):
        centre = q + Y * (0.089 * (i - 1))
        m.fut(centre - Y * 0.043, centre + Y * 0.043, 0.043, 0.046, ACIER if i != 1 else BRONZE, LAITON, 12)
    for j in (-1, 1):
        m.boule(q + Y * 0.141 * j, (0.041, 0.033, 0.041), BRONZE, LAITON, 10, 5)
    m.taille_douce(
        fin - u * 0.046,
        (0.114, 0.114, 0.036),
        ACIER,
        LAITON,
        ((X + Y).normalized(), (Y - X).normalized(), Z),
        k=2,
        coupe=0.011,
    )
    for x in (0.141, 0.519, 0.927):
        a = q + u * length * x + 0.021 * t
        m.fut(a, a + t * 0.016, 0.021, 0.017, LAITON_DORE, LAITON, 8)
    if riche:
        for i in (-1, 1):
            points = [
                q + u * length * x + Y * (i * y)
                for x, y in [
                    (0.328, 0.018),
                    (0.438, 0.048),
                    (0.539, 0.113),
                    (0.684, 0.129),
                    (0.715, 0.093),
                    (0.652, 0.076),
                ]
            ]
            m.courbe(*volute(points, [0.023, 0.024, 0.017, 0.02, 0.016, 0.009]), ACIER, LAITON, 7)
            m.boule(points[-1], (0.019, 0.017, 0.016), BRONZE, LAITON, 9, 5)


def heurtoir(m, q, t, teinte, riche):
    """Platine, fente, anneau et butoir en trois plans séparés."""
    u = Y.cross(t).normalized()
    r = 0.099 if riche else 0.075
    m.taille_douce(q, (r * 1.738, 0.363, 0.04), ACIER, LAITON, k=2, coupe=0.046)
    m.taille_douce(q + t * 0.019, (r * 1.416, 0.31, 0.019), BRONZE, LAITON, k=2, coupe=0.052)
    for h in (0.151, -0.153):
        m.fut(q + t * 0.028 + h * Y, q + t * 0.053 + h * Y, 0.021, 0.013, LAITON_DORE, LAITON, 8)
    pivot = q + t * 0.041 + Y * 0.074
    m.fut(pivot - 0.012 * t, pivot + 0.053 * t, 0.074, 0.054, BRONZE, LAITON, 20)
    m.boule(pivot + 0.052 * t, (0.033, 0.033, 0.025), teinte, ÉMAIL, 14, 9)
    m.fut(q + t * 0.028 - 0.044 * Y, q + t * 0.031 - 0.044 * Y, 0.017, 0.018, NOIR, PLEIN, 13)
    m.face(
        [
            q + t * 0.032 - 0.047 * Y,
            q + t * 0.032 - 0.093 * Y - 0.017 * u,
            q + t * 0.032 - 0.093 * Y + 0.017 * u,
        ],
        NOIR,
    )
    p = pivot + 0.038 * t - 0.117 * Y
    m.courbe(
        [
            p + u * (r * cos(a * 0.19634954)) + (0.117 * Y - 0.028 * t) * sin(a * 0.19634954)
            for a in range(33)
        ],
        [0.0145 + 0.008 * cos(a * pi / 8) ** 6 for a in range(33)],
        LAITON_DORE,
        LAITON,
        9,
        False,
    )
    m.fut(q - 0.148 * Y + 0.017 * t, q - 0.148 * Y + 0.084 * t, 0.024, 0.041, BRONZE, LAITON, 14)


def panneau(m, p, t, w, couleur, accent):
    """Un panneau à plate-bande rapporté sur le bas du battant."""
    for r, h, z, ep, c in [
        (1.0, 0.693, 0, 0.052, FONCE),
        (0.934, 0.645, 0.027, 0.02, PAIN),
        (0.883, 0.579, 0.045, 0.02, couleur),
        (0.762, 0.466, 0.062, 0.032, accent),
    ]:
        m.taille_douce(p + t * z, (w * r, h, ep), c, GRAVURE, k=2, coupe=0.058)
    m.taille_douce(p + t * 0.08, (w * 0.608, 0.318, 0.019), couleur, BOIS, k=2, coupe=0.079)
    for i in (-1, 1):
        for j in (-1, 1):
            q = p + X * (w * 0.363 * i) + Y * (0.226 * j) + 0.054 * t
            m.fut(q, q + t * 0.017, 0.013, 0.012, BRONZE, LAITON, 7)


def seuil(m, p, t, largeur, rng):
    for j in range(3):
        h = 0.45 - 0.15 * j
        centre = p + (h * 0.5 - 0.013) * Y + (0.39 + j * 0.37) * t
        m.bloc(centre - Y * 0.049, (largeur + 0.85, h - 0.072, 0.396), "c5b495", BLOC, dessous=False)
        n = 5 if largeur > 1.82 else 4
        pas = (largeur + 0.911) / n
        for i in range(n):
            pos = centre + X * (i - (n - 1) / 2) * pas + Y * (h / 2 - 0.0175)
            pos += t * rng.uniform(-0.011, 0.008)
            c = rng.choice(["e3ccaa", "cfb797", "e6d7bf", "ccbca3", "d4c09c"])
            m.taille_douce(pos, (pas - 0.009, 0.061, 0.445), c, GRÈS, k=1, coupe=0.029)
            m.taille_douce(
                pos - 0.074 * Y, (pas - 0.017, 0.088, 0.43), melange(c, 0.816), GRÈS, k=0, coupe=0.017
            )
        m.obstacle(centre, (largeur + 0.88, h + 0.026, 0.39), etiquette=m.nom + "-marche")
    m.obstacle(p + Y * 1.52 + 0.215 * t, (largeur + 0.43, 3.04, 0.326), etiquette=m.nom + "-porte")


def entree(m, typ, f, flanc, largeur, volet, boutique, battants=None):
    t = f * Z
    p = flanc * t
    nom = m.nom.removeprefix("Maison_")
    rng = random.Random("travail du bois " + nom)
    couleur, accent, teinte, segments = TONS[nom]
    if not boutique:
        accent = volet
    double = largeur > 2.0 or nom in ("maison-sud", "logement")
    if not battants:
        m.bloc(p + 1.55 * Y + 0.089 * t, (largeur + 0.37, 2.834, 0.246), FONCE, BOIS)
        m.bloc(p + 1.63 * Y + 0.221 * t, (largeur + 0.08, 2.49, 0.04), NOIR)
    n = 12 if largeur > 2 else 8
    for j in range(n):
        q = p + X * ((j + 0.5) / n - 0.5) * largeur + 1.615 * Y + (0.263 + rng.uniform(-0.002, 0.003)) * t
        vantail = battants[-1 if j < n // 2 else 1] if battants else m
        vantail.taille_douce(
            q,
            (largeur / n - 0.003, 2.404, 0.06),
            melange(couleur, rng.uniform(0.736, 1.175)),
            BOIS,
            k=1,
            coupe=0.008,
        )
    for s in (-1, 1):
        c = p + X * s * (largeur * 0.5 + 0.102) + 0.196 * t
        m.taille_douce(c + Y * 1.546, (0.205, 2.886, 0.192), TILLEUL, GRAVURE)
        m.taille_douce(c + Y * 1.659 + t * 0.102, (0.116, 2.138, 0.061), PAIN, BOIS)
        for h in (0.482, 2.798):
            for i, (w, ep, d, ton) in enumerate(
                [(0.281, 0.211, 0.242, TILLEUL), (0.313, 0.036, 0.276, PAIN), (0.24, 0.062, 0.201, accent)]
            ):
                pos = c + Y * (h + (1 if h < 1.0 else -1.0) * [0.0, 0.124, 0.174][i]) + 0.014 * t
                m.taille_douce(pos, (w, ep, d), ton, GRAVURE, coupe=0.031)
        # Les logements d'une seule travée ont un unique battant large.
        cadre = m
        m = battants[s] if battants else m
        if double or s == -1:
            for h in (0.596, 2.645):
                penture(
                    m,
                    p + X * s * (largeur / 2 - 0.011) + Y * h + t * 0.328,
                    -s * X,
                    t,
                    min(1.195, largeur / (2 if double else 1)),
                    boutique or typ == "etable",
                )
        if double or s == 1:
            q = p + (X * s * largeur * 0.246 if double else X * 0.0)
            if typ == "etable":
                m.poutre(
                    q - X * 0.459 + Y * 0.608 + t * 0.336, q + X * 0.459 + Y * 2.507 + t * 0.336, 0.12, PAIN
                )
                m.poutre(
                    q + X * 0.459 + Y * 0.608 + t * 0.342,
                    q - X * 0.459 + Y * 2.507 + t * 0.342,
                    0.126,
                    TILLEUL,
                )
                m.taille_douce(q + Y * 1.822 + t * 0.417, (1.092, 0.131, 0.073), FONCE, BOIS, k=0)
            else:
                if segments:
                    rosace(
                        m,
                        q + Y * 2.078 + t * 0.321,
                        t,
                        min(0.341, largeur * 0.164) if double else 0.372,
                        segments,
                        teinte,
                    )
                if double:
                    panneau(m, q + t * 0.314 + Y * 1.082, t, largeur * 0.324, couleur, accent)
                else:
                    for side in (-1, 1):
                        panneau(m, q + t * 0.314 + Y * 1.096 + X * 0.303 * side, t, 0.508, couleur, accent)
            ancrage = 0.148 if double else largeur * 0.386
            heurtoir(
                m,
                p + X * s * ancrage + Y * 1.504 + t * (0.328 if typ == "etable" else 0.307),
                t,
                teinte,
                boutique,
            )
        m = cadre
    if double:
        for i in (-1, 1):
            vantail = battants[i] if battants else m
            vantail.taille_douce(
                p + i * X * 0.033 + Y * 1.634 + t * 0.304,
                (0.042, 2.392, 0.053),
                FONCE,
                GRAVURE,
                k=1,
                coupe=0.011,
            )
    m.taille_douce(p + 2.921 * Y + 0.168 * t, (largeur + 0.696, 0.201, 0.399), TILLEUL, GRAVURE, k=0)
    m.taille_douce(p + 3.031 * Y + 0.167 * t, (largeur + 0.76, 0.062, 0.435), PAIN, BOIS, k=0)
    m.taille_douce(
        p + 2.917 * Y + 0.367 * t, (largeur + 0.35, 0.112, 0.037), accent, GRAVURE, k=0, coupe=0.011
    )
    for i in range(-4, 5):
        q = p + X * (largeur * 0.114 * i) + Y * 2.921 + t * 0.402
        m.taille_douce(
            q,
            (0.056, 0.056, 0.031),
            BRONZE,
            LAITON,
            ((X + Y).normalized(), (Y - X).normalized(), Z),
            k=2,
            coupe=0.006,
        )
    seuil(m, p, t, largeur, rng)
