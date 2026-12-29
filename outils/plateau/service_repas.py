"""Centres et empreintes des couverts, partagés avec le tissage des nappes.

Toutes les positions sont données en mètres dans l'aile orientale.
L'écartement, la distribution et l'orientation sont ceux d'une salle en service.
"""

from math import hypot, pi, cos, sin
from random import Random

from eglise_plan import TABLES

# Les dimensions sont celles des objets finis. Le contrôle horizontal est
# volontairement plus sévère pour les clochettes et les paniers ovales.
RAYON = {
    "assiette": 0.17,
    "salade": 0.102,
    "soupe": 0.102,
    "soupiere": 0.135,
    "coupe": 0.056,
    "clochette": 0.092,
    "panier": 0.192,
    "pain": 0.092,
    "duo": 0.17,
}
# Une assiette fonctionne avec sa cuillère, une corbeille avec ses miches.
# Les rangées du fond et les éléments du premier plan sont disposés à la main.
FOND = [
    ("duo", 10.62, 1.982),
    ("coupe", 10.946, 2.196),
    ("soupe", 11.243, 2.019),
    ("assiette", 11.287, 2.392),
    ("coupe", 11.493, 2.165),
    ("salade", 11.739, 1.995),
    ("pain", 12.029, 1.824),
    ("coupe", 12.232, 2.141),
    ("assiette", 12.543, 1.896),
    ("coupe", 12.906, 2.224),
    ("salade", 13.008, 1.935),
    ("assiette", 13.329, 2.066),
    ("soupe", 13.791, 1.974),
    ("coupe", 14.048, 2.087),
    ("pain", 14.203, 1.927),
    ("assiette", 14.524, 2.045),
    ("salade", 14.862, 1.891),
    ("coupe", 14.884, 2.201),
    ("soupiere", 10.729, 2.417),
    ("pain", 11.89, 2.38),
    ("clochette", 12.531, 2.543),
    ("salade", 12.805, 2.469),
    ("clochette", 13.51, 2.546),
    ("panier", 13.912, 2.543),
    ("pain", 14.24, 2.458),
    ("salade", 14.677, 2.502),
    ("assiette", 10.596, 3.036),
    ("coupe", 10.957, 2.801),
    ("soupe", 11.246, 3.037),
    ("salade", 11.706, 2.768),
    ("assiette", 11.636, 3.093),
    ("pain", 12.074, 2.986),
    ("coupe", 12.223, 2.812),
    ("assiette", 12.539, 3.022),
    ("coupe", 12.941, 3.013),
    ("salade", 13.091, 2.739),
    ("assiette", 13.287, 3.024),
    ("coupe", 13.628, 3.072),
    ("duo", 14.079, 3.064),
    ("soupe", 14.378, 2.947),
    ("coupe", 14.601, 2.781),
    ("assiette", 14.798, 3.094),
]
AVANT = [
    ("duo", 10.926, 5.283),
    ("soupe", 11.254, 5.329),
    ("coupe", 11.528, 5.299),
    ("salade", 11.956, 5.272),
    ("assiette", 12.249, 5.244),
    ("coupe", 12.825, 5.273),
    ("assiette", 13.112, 5.234),
    ("salade", 13.486, 5.318),
    ("coupe", 13.747, 5.22),
    ("soupe", 14.107, 5.261),
    ("assiette", 14.469, 5.344),
    ("coupe", 14.804, 5.289),
    ("clochette", 13.694, 5.57),
]


def service(k):
    x, z, w, d = TABLES[k]
    g = Random(4648 + 817 * k)
    n = round(w / 0.8)
    entrees = list(FOND if k == 0 else AVANT if k == 1 else [("clochette", x, z)])
    for s in [-1, 1] if k == 2 else [1] if k == 1 else []:
        for j in range(n):
            milieu = x + w * ((j + 0.5) / n - 0.5)
            y = z + s * (0.295 + g.uniform(-0.021, 0.021))
            entrees.extend(
                [
                    ("duo" if (k + j + s) % 4 == 0 else "assiette", milieu + g.uniform(-0.024, 0.018), y),
                    ("coupe", milieu + s * g.uniform(0.259, 0.298), z + s * g.uniform(0.136, 0.218)),
                    (
                        "soupe" if (j + s) % 3 == 0 else "salade",
                        milieu - 0.319 * s,
                        z + s * g.uniform(0.243, 0.35),
                    ),
                ]
            )
    for i, (type_, a, b) in enumerate(entrees):
        angle = (0.0 if b >= z else pi) + g.uniform(-0.178, 0.172)
        yield type_, a - x, b - z, angle, i


def place_cuillere(k, places, i):
    """Privilégier la droite du convive. Rentrer la cuillère si le bol est très proche."""
    _, _, largeur, prof = TABLES[k]
    _, x, z, a, _ = places[i]
    for s in (1, -1):
        for d in (0.199, 0.21):
            libre = True
            for y in (-0.097, -0.054, -0.011, 0.032, 0.075):
                u = x + cos(a) * d * s - sin(a) * y
                v = z + sin(a) * d * s + cos(a) * y
                if (
                    abs(u) + 0.03 > largeur * 0.5
                    or abs(v) + 0.03 > prof * 0.5
                    or any(hypot(p - u, q - v) < RAYON[b] + 0.029 for b, p, q, _, _ in places)
                ):
                    libre = False
                    break
            if libre:
                return s * d
    return None


def verifie():
    for k, (_, _, l, d) in enumerate(TABLES):
        places = list(service(k))
        marge = []
        for i, (a, x, z, t, j) in enumerate(places):
            r = RAYON[a]
            if abs(x) + r > l * 0.5 or abs(z) + r > d * 0.5:
                raise ValueError((k, "rive", a, j))
            for b, u, v, _, h in places[i + 1 :]:
                libre = hypot(u - x, v - z) - r - RAYON[b]
                if libre < 0.0:
                    raise ValueError((k, j, a, h, b, libre))
                marge.append(libre)
        print(f"Table {k + 1} · {len(places)} groupes · écart entre enveloppes {min(marge) * 1000:.1f} mm")


if __name__ == "__main__":
    verifie()
