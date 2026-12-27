"""Petits motifs de présentation. Aucun placement ne sert de fait documentaire."""

import math
import random

from .glb import HAUT, teinte


def jardiniere(m, x, y, z, alea):
    """Petit bac sous une fenêtre. Rester sous le débord de toiture."""
    m.bloc((x, y, z), (1.54, 0.22, 0.38), "#9b5b39")
    m.bloc((x, y + 0.16, z), (1.38, 0.19, 0.33), "#588a47")
    for j in range(5):
        h = alea.uniform(0.26, 0.41)
        couleur = alea.choice(("#ffe5a0", "#fffcdb", "#da5346", "#f59487"))
        m.tour(
            (x + (j - 2) * 0.265, y + h - 0.12, z),
            0.136,
            0.16,
            couleur,
            sommet=0.063,
            pans=5,
            couvercle=False,
        )


def abords(m, plan, mur, flanc, f):
    alea = random.Random(plan["id"])
    bois = "#79523b"
    for s in (-1, 1):
        m.bloc((s * 1.63, 2.4, f * (flanc + 0.21)), (0.24, 0.52, 0.33), "#6a4934")
        m.bloc((s * 1.63, 2.4, f * (flanc + 0.27)), (0.275, 0.35, 0.34), "#ffd074")
        m.tour((s * (mur - 0.76), -0.035, f * (flanc + 0.32)), 0.23, 0.57, "#be6543", sommet=0.31, pans=8)
        m.ramure((s * (mur - 0.76), 0.89, f * (flanc + 0.32)), (0.36, 0.58, 0.35), "#609043", alea, 5)
    if plan["type"] == "auberge":
        for s in (-1, 1):
            m.poutre((s * 2.15, 3.54, f * flanc), (s * 1.38, 4.35, f * flanc), 0.16, bois)
            m.bloc((s * 3.1, 3.52, f * (flanc + 0.29)), (2.94, 0.17, 0.74), bois)
            m.bloc((s * 3.1, 4.37, f * (flanc + 0.58)), (2.94, 0.11, 0.14), bois)
            for i in range(-4, 5):
                m.bloc((s * 3.1 + i * 0.346, 3.94, f * (flanc + 0.58)), (0.09, 0.88, 0.09), bois)


def margelle(m, r):
    for j in range(20):
        t = (j + 0.5) * math.tau / 20
        x, z = math.cos(t), math.sin(t)
        m.bloc(
            ((r - 0.14) * x, 0.664, (r - 0.14) * z),
            (0.39, 0.17, (r - 0.145) * 0.304),
            teinte("#ddcbaa", 1 - (j * 5 % 7) * 0.016),
            t,
        )
    m.tour((0, 1.52, 0), 0.35, 0.35, "#d4c6ad", sommet=1.03, pans=12)
    m.tour((0, 1.865, 0), 0.94, 0.023, "#66c7c1", pans=12)
    for j in range(8):
        t = math.tau * j / 8
        m.bloc((1.42 * math.cos(t), 0.69, 1.42 * math.sin(t)), (0.065, 0.015, 0.42), "#b9edda", t)


def pavage(m, alt, profil):
    """Dalles en anneaux près du bassin et petits seuils jusqu’à l’entrée des maisons."""
    x, z, r = profil["eau"]
    rng = random.Random(31011)
    for k in range(5):
        diam = r + 0.32 + k * 0.68
        n = round(math.tau * diam / 1.1)
        for j in range(n):
            angle = (j + (k % 2) / 2) * math.tau / n
            a, b = x + math.cos(angle) * diam, z + math.sin(angle) * diam
            m.bloc(
                (a, alt(a, b) + 0.033, b),
                (0.657, 0.105, math.tau * diam / n - 0.065),
                teinte("#c1ab84", rng.uniform(0.91, 1.12)),
                angle,
            )
    for b in profil["batis"]:
        u, v, w, d, a = b["plan"]
        f = b["facade"]
        for j in range(2, 7):
            x = u - f * math.sin(a) * (d / 2 + j * 0.64)
            z = v + f * math.cos(a) * (d / 2 + j * 0.64)
            m.bloc(
                (x, alt(x, z) + 0.02, z),
                (rng.uniform(1.46, 1.97), 0.065, 0.55),
                teinte("#c6ae89", rng.uniform(0.92, 1.11)),
                a,
            )


def herbes(m, alt, profil):
    """Éclats de prairie. Un semis fixe par enclos pour stabiliser les nouvelles éditions."""
    for i, ligne in enumerate(profil["barrieres"]):
        rng = random.Random(5287 + i)
        (x1, z1), (x2, z2), (x3, z3), (x4, z4) = ligne
        for _ in range(62):
            u, v = rng.uniform(0.09, 0.88), rng.uniform(0.1, 0.94)
            x = (x1 * u + x2 * (1 - u)) * v + (x4 * u + x3 * (1 - u)) * (1 - v)
            z = (z1 * u + z2 * (1 - u)) * v + (z4 * u + z3 * (1 - u)) * (1 - v)
            for j in range(5):
                a, b = x + rng.uniform(-1, 1), z + rng.uniform(-1, 1)
                h = alt(a, b)
                c = rng.uniform(0.19, 0.42)
                m.facette(
                    [(a - c, h, b), (a, h + 0.18 + c, b + 0.08), (a + c, h, b + 0.01)], "#7ba34c", HAUT
                )
                if j % 2 == 0:
                    m.tour(
                        (a, h + 0.16 + c, b + 0.08),
                        0.135,
                        0.139,
                        rng.choice(("#f9e089", "#fff9ce", "#fff8e9")),
                        sommet=0.046,
                        pans=5,
                        couvercle=False,
                    )
