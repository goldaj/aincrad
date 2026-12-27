"""Vocabulaire de maquette. Les élévations sont des choix explicites du profil de quartier."""

import math
import random

from .glb import HAUT, teinte
from .ornements import jardiniere, abords

COUVERTURES = {
    "rouge": "#c05837",
    "pots": "#d28651",
    "pailles": "#d4ad5b",
    "pale": "#d9d4bb",
    "ardoise": "#587788",
}
PIERRE = "#af9d82"
CALCAIRE = "#eadbbc"
BOIS = "#674335"
PAN = "#976044"
VERRE = "#427386"
OMBRE = "#352e33"


def maison(m, objet, plan):
    B = m.bloc
    w, d = objet["largeur"], objet["profondeur"]
    a, b = w / 2, d / 2
    mur, flanc = a - 0.62, b - plan.get("retrait", 0.68)
    y, haut = plan["egout"], plan["faite"]
    f = plan["facade"]
    type_ = plan["type"]
    annexe = type_ == "etable"
    boutique = type_ in {"restaurant", "armes", "objets", "auberge"}
    if not (f in (-1, 1) and 2.9 <= y < haut and min(w, d) > 5):
        raise ValueError(f"Gabarit inadapté · {m.nom}")
    couleur = COUVERTURES[plan["toit"]]
    enduit = "#c59360" if annexe else "#fae5c1" if boutique else "#ecd3ac"
    B((0, 0.18, 0), (2 * mur + 0.38, 0.54, 2 * flanc + 0.38), PIERRE)
    B((0, y / 2, 0), (mur * 2, y, flanc * 2), enduit)
    for h in [0.66, y - 0.19] + ([y * 0.51] if y > 5.5 else []):
        B((0, h, 0), (mur * 2 + 0.17, 0.24, flanc * 2 + 0.17), BOIS)

    # La façade indique de quel côté s’ouvrent porte, accès et auvent.
    alea = random.Random(plan["id"])
    champs = 7 if w > 18 else 5
    pas = mur * 2 / champs
    for s in (-1, 1):
        for j in range(champs + 1):
            u = -mur + j * pas
            B((u, y / 2, s * flanc), (0.18, y, 0.19), BOIS)
        for j in range(champs):
            u = -mur + (j + 0.5) * pas
            for k, yy in enumerate(([1.75, y * 0.51 + 1.32] if y > 5.5 else [1.85])):
                if k == 0 and abs(u) < 0.01 and s == f:
                    continue
                if annexe and j % 2 == 0:
                    continue
                volet = "#4e7e73" if not annexe else PAN
                B((u, yy, s * (flanc + 0.053)), (1.33, 1.56, 0.16), BOIS)
                B((u, yy, s * (flanc + 0.146)), (1.06, 1.32, 0.08), VERRE)
                B((u, yy, s * (flanc + 0.197)), (0.084, 1.34, 0.06), CALCAIRE)
                B((u, yy + 0.15, s * (flanc + 0.196)), (1.07, 0.08, 0.07), CALCAIRE)
                B((u, yy - 0.77, s * (flanc + 0.15)), (1.5, 0.12, 0.33), PAN)
                if s == f and not annexe and (k == 1 or (not k and j % 2 == 1)):
                    jardiniere(m, u, yy - 0.69, s * (flanc + 0.31), alea)
                if s == f and not k:
                    for side in (-1, 1):
                        B((u + side * 0.845, yy, s * (flanc + 0.13)), (0.3, 1.52, 0.1), volet)
        for j in range(1, 4):
            z = -flanc + j * flanc / 2
            B((s * mur, y / 2, z), (0.2, y, 0.2), BOIS)
        for j in range(4):
            z = -flanc + (j + 0.5) * flanc / 2
            B((s * (mur + 0.05), 1.85, z), (0.14, 1.55, 1.18), BOIS)
            B((s * (mur + 0.15), 1.85, z), (0.08, 1.26, 0.94), VERRE)
            if y > 5.5:
                m.poutre(
                    (s * (mur + 0.07), y * 0.51, -flanc + j * flanc / 2),
                    (s * (mur + 0.07), y - 0.13, -flanc + (j + 1) * flanc / 2),
                    0.15,
                    BOIS,
                )
    porte = 2.3 if annexe or boutique else 1.65
    B((0, 1.54, f * (flanc + 0.08)), (porte + 0.35, 2.77, 0.25), BOIS)
    B((0, 1.54, f * (flanc + 0.233)), (porte, 2.49, 0.08), "#874832" if boutique else "#426b61")
    B((0, 1.51, f * (flanc + 0.29)), (0.085, 2.4, 0.05), BOIS)
    B((0, 1.5, f * (flanc + 0.337)), (0.38, 0.09, 0.08), "#e6be65")
    for j in range(3):
        h = 0.45 - 0.15 * j
        B(
            (0, h / 2 - 0.02, f * (flanc + 0.39 + j * 0.37)),
            (porte + 0.85, h + 0.04, 0.41),
            teinte(PIERRE, 1.16 + j * 0.05),
        )

    if boutique:
        abords(m, plan, mur, flanc, f)
        store = {"restaurant": "#b3462b", "armes": "#3f596b", "objets": "#357b75", "auberge": "#55867a"}[
            type_
        ]
        for j in range(7):
            u = (j - 3) * 0.65
            m.poutre(
                (u, 3.43, f * flanc),
                (u, 2.92, f * (flanc + 1.65)),
                0.66,
                store if j % 2 == 0 else CALCAIRE,
                0.11,
            )
        for s in (-1, 1):
            B((s * 2.1, 1.43, f * (flanc + 1.56)), (0.14, 2.98, 0.14), PAN)
        B((2.72, 2.85, f * (flanc + 0.72)), (0.1, 0.12, 1.5), BOIS)
        B((2.72, 2.35, f * (flanc + 1.08)), (0.13, 0.74, 0.72), store)

    # Les dimensions relevées sont celles des rives du toit, en mètres.
    B((0, y - 0.06, 0), (w, 0.26, d), BOIS)
    retrait = min(w * 0.29, d * 0.39) if plan["croupe"] else 0
    fa = a - retrait
    for s in (-1, 1):
        # Douze rangs sur chaque versant, même faîtage que le tracé en plan.
        def pente(z):
            return a - retrait * z, y + (haut - y) * z, s * b * (1 - z)

        for j in range(12):
            u, h, z = pente(j / 12)
            v, h2, z2 = pente((j + 1) / 12)
            points = [(-u, h, z), (u, h, z), (v, h2, z2), (-v, h2, z2)]
            m.facette(points, teinte(couleur, [0.96, 1.01, 1.03, 1][j % 4]), HAUT)
        pignon = [(s * a, y, -b), (s * fa, haut, 0), (s * a, y, b)]
        m.facette(pignon, teinte(couleur, 0.91) if retrait else enduit, (s, 0, 0))
        for t in (-1, 1):
            m.poutre((s * a, y, t * b), (s * fa, haut, 0), 0.21, teinte(couleur, 1.19))
        if not retrait:
            B((s * a, (haut + y) / 2, 0), (0.21, haut - y, 0.2), BOIS)
            B((s * a, (haut + y) / 2 - 0.6, 0), (0.19, 0.83, 1.05), BOIS)
            B((s * (a + 0.08), (haut + y) / 2 - 0.6, 0), (0.11, 0.61, 0.8), VERRE)
    B((0, haut, 0), (2 * fa + 0.18, 0.29, 0.34), teinte(couleur, 1.12))
    if w > 16 and not annexe:
        for i in (-1, 1):
            x = i * w * 0.16
            B((x, y + (haut - y) * 0.51, b * 0.48), (2.18, 1.47, 1.42), CALCAIRE)
            B((x, y + (haut - y) * 0.52, b * 0.48 + 0.73), (1.44, 0.95, 0.09), BOIS)
            B((x, y + (haut - y) * 0.52, b * 0.48 + 0.81), (1.19, 0.76, 0.08), VERRE)
            B((x, y + (haut - y) * 0.52, b * 0.48 + 0.864), (0.07, 0.77, 0.07), CALCAIRE)
            B((x, y + (haut - y) * 0.51 + 0.77, b * 0.48), (2.55, 0.18, 1.93), teinte(couleur, 0.86))
    if not annexe:
        x = plan["cheminee"] * w * 0.24
        B((x, (y + haut) / 2 + 0.59, -b * 0.48), (0.89, haut - y + 1, 1), PIERRE)
        B((x, haut + 1.08, -b * 0.48), (1.11, 0.22, 1.23), BOIS)
        B((x, haut + 1.2, -b * 0.48), (0.66, 0.035, 0.78), OMBRE)


def arbre(m, rayon, verger, graine):
    # La couronne mesurée ne donne ni l’essence ni le diamètre du tronc.
    rng = random.Random(graine)
    hauteur = rayon * (1.12 if verger else rng.uniform(1.18, 1.72))
    couleur = rng.choice(
        ("#86ad4e", "#729f4b", "#9abb55")
        if verger
        else ("#517f52", "#619556", "#4d8156", "#518357", "#79a84f", "#8bb94f")
    )
    m.tour((0, -0.08, 0), max(0.17, rayon * 0.083), hauteur, BOIS, sommet=rayon * 0.048, pans=7)
    m.ramure((0, hauteur, 0), (rayon * 0.9, rayon * 0.89, rayon * 0.93), couleur, rng)
    for j in range(3):
        angle = j * math.tau / 3 + rng.uniform(-0.45, 0.45)
        u, v = math.cos(angle) * rayon * 0.51, math.sin(angle) * rayon * 0.51
        h = hauteur + rayon * rng.uniform(-0.23, 0.29)
        m.ramure(
            (u, h, v),
            (rayon * 0.51, rayon * 0.54, rayon * 0.5),
            teinte(couleur, rng.uniform(0.9, 1.15)),
            rng,
            5,
        )
        if verger:
            m.tour((u * 1.94, h, v * 1.94), 0.14, 0.3, "#d44929", sommet=0.1, pans=5)
