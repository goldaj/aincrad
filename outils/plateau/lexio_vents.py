"""Les quatre découvertes des vents, hors des villes et de la tour."""

from math import sin, cos, tau, pi, ceil
from random import Random

from fabrique_blender import (
    Fabrique,
    X,
    Y,
    Z,
    point as p,
    radial as d,
    equerre,
    disque,
    anneau,
    melange,
    feuille,
    corolle,
    BLOC,
    LAITON,
    ÉMAIL,
    ROC,
    GRÈS,
    BOIS,
    LAMPE,
    FER,
    TOILE,
    TUILE,
    CHAUX,
)
from ensembles_blender import SCENES
from relief_jeu import Relief
from passerelles_plan import Axe
from lexio_harin_sentiers import joint
from lexio_vents_plan import ouvrages, LIEUX, VASQUES, point
from lexio_ville_atelier import etoile
import lexio_vents_combles as village

JADE, VERRE, MER, NUIT = "318979", "a6f2e7", "288997", "203d4d"
OR, ROUGE, LAIT, SAFRAN = "bb873d", "ae3c34", "f2deac", "f4b436"
BRUN, BOIS_CLAIR, ROCHE, MARBRE = "623e2e", "a46c3a", "617080", "bcb299"
FLEURS = "vents_herbes"
NOMS = {32: "TroisSources", 34: "TableDesVents", 35: "MoulinDeLaCrete"}


def passerelle(o, c, debut, fin, largeur, *, court=False):
    """Radier continu, lattes et traverses sur la pente, entrées dégagées aux deux bouts."""
    ligne = Axe([tuple(debut), tuple(fin)])
    longueur = ligne.fin
    rayon = largeur * 0.5
    joint(o, c, ligne, 0.0, longueur, rayon, BRUN, BOIS, 0.026, 0.316)
    angle = ligne.angle(0.0)
    v = d(angle)
    u = Y.cross(v)
    n = ceil(longueur / 0.387)
    for i in range(n):
        q = p(*ligne.position((i + 0.5) * longueur / n))
        ton = melange(BOIS_CLAIR, 0.931 + 0.121 * sin(i * 1.169))
        o.bloc(q - Y * 0.041, (largeur + 0.08, 0.087, longueur / n - 0.012), ton, BOIS, equerre(u))
    for k in (-1, 1):

        def rive(s):
            return p(*ligne.rive(s, k * (rayon - 0.101)))

        a, b = (0.49, longueur - 0.417) if court else (1.36, longueur - 0.527)
        for h, e in ((0.548, 0.067), (1.038, 0.106), (-0.21, 0.198)):
            o.poutre(rive(a) + Y * h, rive(b) + Y * h, e, BRUN if h < 0.87 else BOIS_CLAIR, BOIS, 0.177)
        c.face([rive(a), rive(a) + Y * 1.04, rive(b) + Y * 1.04, rive(b)], BRUN, FER)
        nb = ceil((b - a) / 2.853)
        for i in range(nb + 1):
            t = a + (b - a) * i / nb
            q = rive(t)
            o.bloc(q + Y * 0.331, (0.169, 1.533, 0.189), BRUN, BOIS, equerre(u))
            disque(o, q + Y * 1.14, Y, 0.131, 0.116, OR, LAITON, 8)
            disque(o, q + Y * 0.781, Y, 0.132, 0.066, OR, LAITON, 8)
            if i % 2 == 0:
                o.fut(q - Y * 7.71, q - Y * 0.222, 0.216, 0.139, ROCHE, ROC, 7)
                o.poutre(q - Y * 1.631, p(*ligne.position(t)) - Y * 0.265, 0.189, BRUN)
            if i:
                r = rive(t - (b - a) / nb)
                o.poutre(q + Y * 0.16, r + Y * 0.963, 0.079, BOIS_CLAIR)
                o.poutre(r + Y * 0.16, q + Y * 0.963, 0.079, BOIS_CLAIR)


def terrasse(o, c, t, rayon, ton):
    disque(o, t - Y * 0.303, Y, rayon, 0.638, ton, GRÈS, 32)
    disque(c, t - Y * 0.251, Y, rayon, 0.502, ton, ROC, 32)
    disque(o, t - Y * 0.531, Y, rayon + 0.069, 0.109, BRUN, BOIS, 32)
    for i in range(16):
        q = t + d(i * tau / 16.0) * (rayon - 0.44)
        o.fut(q - Y * 7.74, q - Y * 0.513, 0.416, 0.29, ROCHE, ROC, 7)
        disque(o, q - Y * 0.691, Y, 0.423, 0.157, OR, LAITON, 8)
    for r in (0.429 * rayon, 0.916 * rayon):
        anneau(o, t, X, Z, r, 0.039, OR, LAITON, 48)
    etoile(o, t + Y * 0.027, X, -Z, rayon * 0.39, MER, 8)
    etoile(o, t + Y * 0.031, X, -Z, rayon * 0.27, OR, 8)


def couvre(o, c, x, a, u, n, largeur):
    """Garde-corps courbe. Un seul intervalle entre les montants permet de voir le paysage."""
    pts = [x + d(a + i * (u - a) / n) * largeur for i in range(n + 1)]
    for q in pts:
        o.fut(q, q + Y * 1.171, 0.089, 0.073, BRUN, BOIS, 8)
        disque(o, q + Y * 1.169, Y, 0.117, 0.136, OR, LAITON, 8)
    for y, r in ((0.389, 0.041), (1.029, 0.073)):
        o.courbe([q + Y * y for q in pts], r, BOIS_CLAIR, BOIS, 8)
    for r, s in zip(pts, pts[1:]):
        c.face([r, r + Y * 1.071, s + Y * 1.071, s], BRUN, ROC)


def sources(g, o, c, palier, a):
    terrasse(o, c, palier, 6.17, MARBRE)
    r = Random(7032)
    for k, b in enumerate(VASQUES):
        v = d(b)
        u = Y.cross(v)
        q = palier + v * 12.44
        passerelle(o, c, palier + v * 5.94, palier + v * 9.39, 2.69, court=True)
        terrasse(o, c, q, 3.271, (MARBRE, "899787", "929caf")[k])
        source = q + v * 7.461
        # Chaque bassin de tête se déverse dans deux coupes de schiste décalées.
        for j in range(3):
            rayon = (3.13, 2.54, 1.97)[j]
            t = source + v * j * 4.452 + Y * (0.421 + j * (1.167 + 0.526 * k))
            o.fut(t - Y * 9.86, t - Y * 0.117, rayon * 0.793, rayon, ROCHE, ROC, 12, True, 0.197)
            c.fut(t - Y * 9.86, t, rayon * 0.793, rayon, ROCHE, ROC, 12)
            disque(o, t - Y * 0.068, Y, rayon * 0.914, 0.167, (MER, JADE, "67bab4")[k], ÉMAIL, 16)
            for i in range(13):
                angle = b + pi + (i + 1) * tau / 14.0
                f = d(angle)
                h = t + f * (rayon - 0.131)
                o.bloc(
                    h,
                    (0.384, 0.538, 0.762 * rayon * 0.711),
                    melange(ROCHE, r.uniform(0.81, 1.21)),
                    ROC,
                    equerre(f),
                )
            for w in (0.487, 0.744):
                anneau(o, t + Y * 0.018, X, Z, rayon * w, 0.021, VERRE, ÉMAIL, 23)
            # Une lame continue avec un filet d'écume au pied.
            fin = t - v * (rayon + 0.748) - Y * (2.268 if j == 0 else 1.18 + 0.526 * k)
            for i in range(11):
                delta = (i - 5) * 0.068
                h = u * delta
                f = t - v * (rayon - 0.38) + h + Y * 0.036
                e = t - v * (rayon + 0.188) + h
                couleur = (VERRE, MER, "6fbfc7", "a5dee6")[i % 4]
                o.courbe(
                    [f, e, t - v * (rayon + 0.453) + h - Y * 0.438, fin + h],
                    [0.079, 0.077, 0.061, 0.118],
                    couleur,
                    ÉMAIL,
                    6,
                )
                o.boule(fin + h, (0.119, 0.061, 0.14), VERRE, GRÈS, 5, 3)
        for i in range(13):
            v1 = d(b - 1.11 + i * 0.191)
            pied = source + v1 * r.uniform(9.37, 14.0)
            h = r.uniform(5.78, 11.38) + k * 1.41
            o.courbe(
                [pied - Y * 5.0, pied + Y * h * 0.534, pied + Y * h + v1],
                [2.881, 2.071, 0.81],
                ROCHE,
                ROC,
                7,
            )
            for j in range(3):
                t = pied + Y * r.uniform(1.44, h * 0.8) - v1 * 1.963
                o.fut(
                    t,
                    t + Y * r.uniform(1.36, 3.16) + u * r.uniform(-0.42, 0.489),
                    0.391,
                    0.034,
                    VERRE,
                    ÉMAIL,
                    6,
                )
            # Ressauts humides et joubarbes des parois. La coupe centrale s'ouvre en arc.
            r2 = Random(70230 + k * 93 + i)
            for m in range(2 + (k != 1)):
                ht = 1.36 + m * 2.628 + r2.uniform(-0.731, 0.556)
                zb = pied - v1 * (2.125 - 0.061 * ht) + Y * ht
                o.boule(
                    zb, (1.573, 0.356, 1.533), ("4b7773", "417869", "587070")[(i + m) % 3], ROC, 8, 4, 0.119
                )
                for _ in range(3):
                    gg = zb - v1 * 0.677 + u * r2.uniform(-0.751, 0.857) + Y * 0.234
                    for ii in range(5):
                        vu = d(ii * 2.417 + i)
                        feuille(
                            o,
                            gg,
                            vu * 0.538 + Y * r2.uniform(0.24, 0.659),
                            vu.cross(Y) * 0.131,
                            ("8bb861", "57915a")[ii % 2],
                        )
                    if m % 2:
                        corolle(o, gg + Y * 0.417, X, Z, 0.241, (SAFRAN, LAIT, VERRE)[k], nb=8)
        if k == 1:
            fond = source + v * 9.137
            for i in range(19):
                angle = pi * (i + 0.5) / 19
                rad = u * cos(angle) + Y * sin(angle)
                t = fond + rad * 8.59 + Y * 6.14
                o.bloc(t, (1.056, 1.467, 1.73), (ROCHE, "8096a1")[i % 2], ROC, (rad, v.cross(rad), v))
            anneau(o, fond + Y * 10.342, u, Y, 1.785, 0.086, OR, LAITON, 34)
            o.poutre(fond + Y * 12.23, fond + Y * 14.812, 0.066, OR, LAITON)
            etoile(o, fond + Y * 10.342 - v * 0.059, u, Y, 1.879, VERRE, 7)
        if k == 0:
            # Deux portiques en laiton en contrebas des vasques.
            for j in range(2):
                base = source + v * (j * 3.47) + Y * (j * 1.479)
                for s in (-1, 1):
                    t = base + u * s * (2.37 - j * 0.211)
                    o.fut(t - Y * 0.53, t + Y * 3.711, 0.141, 0.105, BRUN, BOIS, 9)
                    o.fut(t + Y * 3.71, t + Y * 4.616, 0.159, 0.033, OR, LAITON, 9)
                    for m in range(j + 1):
                        z = t - u * s * (0.572 + m * 0.913) + Y * 3.61
                        o.poutre(z, z - Y * 0.919, 0.036, OR, LAITON)
                        o.boule(z - Y * 0.924, (0.19, 0.379, 0.191), SAFRAN, LAMPE, 8, 5)
                o.poutre(base + Y * 3.61 - u * 2.978, base + Y * 3.61 + u * 2.978, 0.22, BRUN, BOIS)
        if k == 2:
            for j in range(-2, 3):
                t = source + v * (10.21 - 0.88 * abs(j)) + u * 1.857 * j
                o.fut(
                    t + Y * 6.54,
                    t + Y * (18.311 - j * j * 1.72) + u * 0.631 * j,
                    1.372,
                    0.036,
                    JADE,
                    ÉMAIL,
                    7,
                )
                o.fut(
                    t + Y * 9.73 - v * 0.962,
                    t + Y * (17.473 - j * j * 1.626) + u * 0.619 * j - v * 0.779,
                    0.643,
                    0.039,
                    VERRE,
                    ÉMAIL,
                    6,
                )
        for s in (-1, 1):
            t = q + u * 2.821 * s
            o.fut(t, t + Y * 2.54, 0.241, 0.124, ROCHE, ROC, 7)
            for i in range(4):
                z = t + Y * (1.11 + i * 0.174)
                disque(o, z, Y, 0.196, 0.083, OR, LAITON, 8)
            o.boule(t + Y * 2.688, (0.263, 0.421, 0.263), VERRE, LAMPE, 8, 4)
            g.eclairer(t + Y * 2.683, VERRE, 7.144, 1.736)
        for i in range(19):
            v1 = d(b - 2.436 + i * 0.264)
            t = source + v1 * r.uniform(4.611, 8.243)
            t.y = 0.575
            g.pose(FLEURS, "Lotus", t, r.random() * tau, r.uniform(0.741, 1.321), 109)
    angles = sorted((a % tau, *VASQUES))
    for angle, suivant in zip(angles, angles[1:] + [angles[0] + tau]):
        couvre(o, c, palier, angle + 0.431, suivant - 0.431, 5, 5.938)


def table(g, o, c, palier, a, sol):
    v = d(a)
    u = Y.cross(v)
    # Trois linteaux massifs au-dessus de la voie 6.
    for j in range(3):
        q = p(*point(LIEUX[2], 0.0, a, 2.127 + 9.92 * j))
        q.y = sol.hauteur(q.x, q.z)
        h = 6.14 + 1.092 * j
        for s in (-1, 1):
            t = q + u * 4.423 * s
            f = t + u * 0.44 * s + Y * h
            o.courbe([t - Y * 2.73, t + Y * 1.119, f], [1.461, 1.322, 1.046], ROCHE, ROC, 8)
            c.fut(t - Y * 2.81, f, 1.64, 1.137, ROCHE, ROC, 7)
            for i in range(4):
                z = t + Y * (1.19 + i * 0.427) + u * (0.128 * s)
                disque(o, z, Y, 1.322 - i * 0.017, 0.066, OR, LAITON, 9)
            # Bords d'herbe haute contre le talus. La chaînette de timbres est lisible à hauteur d'œil.
            for j2 in range(-1, 2):
                roc = t + u * 1.079 * s + v * j2 * 1.28
                roc.y = sol.hauteur(roc.x, roc.z)
                g.pose(FLEURS, f"Rocailles{(j + j2) % 4}", roc, j + j2, 0.997, 153)
            patte = t - u * 1.335 * s + Y * 2.424
            o.poutre(patte - v * 0.731, patte + v * 0.731, 0.093, OR, LAITON)
            for i in (-1, 1):
                pied = patte + v * i * 0.573
                o.poutre(pied, pied + u * 0.591 * s, 0.111, BRUN, BOIS)
            for i in range(-2, 3):
                x = t - u * 1.335 * s + v * i * 0.256
                o.poutre(x + Y * 1.38, x + Y * 2.408, 0.025, OR, LAITON)
                o.fut(
                    x + Y * (1.297 + 0.096 * i),
                    x + Y * (1.61 + 0.096 * i),
                    0.084,
                    0.111,
                    ("397369", OR, ROUGE)[j],
                    ÉMAIL,
                    7,
                )
                disque(o, x + Y * (1.29 + 0.096 * i), Y, 0.076, 0.057, SAFRAN, LAMPE, 8)
            # Écailles d'ardoise à hauteur du regard.
            for i in range(3):
                z = t - u * (1.15 * s) + Y * (2.521 + i * 0.67)
                o.bloc(z, (0.376, 0.374, 0.076), JADE, ÉMAIL, equerre(v))
                disque(o, z - u * 0.083 * s, u, 0.119, 0.084, OR, LAITON, 8)
        o.courbe(
            [q + Y * h - u * 6.86, q + Y * (h + 0.194), q + Y * h + u * 6.71],
            [1.01, 1.316, 1.173],
            MARBRE,
            ROC,
            8,
        )
        c.fut(q + Y * h - u * 6.86, q + Y * h + u * 6.71, 1.07, 1.171, ROCHE, ROC, 6)
        for k in range(-4, 5):
            org = q + u * k * 0.76 + Y * (h - 0.496)
            bas = org - Y * (1.73 + 0.569 * sin(j * 2.114 + k * 0.679))
            o.poutre(org, bas, 0.029, OR, LAITON)
            o.fut(bas - Y * 0.36, bas + Y * 0.517, 0.093, 0.132, (OR, JADE, SAFRAN)[j], LAITON, 8)
            disque(o, bas - Y * 0.399, Y, 0.063, 0.17, VERRE, LAMPE, 6)
    terrasse(o, c, palier, 5.842, MARBRE)
    couvre(o, c, palier, a + 0.491, a + tau - 0.491, 19, 5.43)
    # Rose des vents suspendue. La vue vers le sud passe de part et d'autre du disque.
    z = palier + Y * 3.411
    for i in range(3):
        w = d(a + i * tau / 3.0 + 0.84)
        t = palier + w * 3.773
        o.courbe([t, t + Y * 2.51, z + Y * 0.472 + w * 1.736], [0.172, 0.138, 0.049], BRUN, BOIS, 8)
        c.fut(t, t + Y * 2.51, 0.166, 0.133, BRUN, BOIS, 7)
    for s in (-1, 1):
        anneau(o, z, X, Z * 0.849 + Y * 0.367 * s, 2.14, 0.074, OR, LAITON, 30)
    for i in range(8):
        v = d(i * pi / 4.0)
        o.poutre(z, z + v * 2.166, 0.152, JADE if i % 2 else ROUGE, ÉMAIL, 0.239)
    o.boule(z, (0.34, 0.546, 0.349), VERRE, LAMPE, 10, 5)
    g.eclairer(z - Y * 0.667, VERRE, 8.32, 1.647)


def moulin(g, o, c, palier, a):
    v = d(a)
    u = Y.cross(v)
    terrasse(o, c, palier, 7.23, MARBRE)
    # Maçonnerie évidée au rez-de-chaussée avec deux portes opposées.
    r = Random(3535)
    for i in range(24):
        b = a + i * tau / 24.0
        w = d(b)
        z = d(b + tau / 24.0)
        ouvert = i % 12 in (0, 1, 10, 11)
        h = 4.18 if ouvert else 0.0
        for r0, r1, bas, haut, mat, ton in (
            (5.28, 5.24, h, 4.61, BLOC, MARBRE),
            (5.24, 4.68, 4.61, 11.31, CHAUX, "e4dbbd"),
            (4.68, 4.146, 11.31, 16.91, CHAUX, "e2d4b8"),
            (4.146, 4.583, 16.91, 17.74, BOIS, BRUN),
        ):
            t0 = palier + Y * bas
            t1 = palier + Y * haut
            face = [t0 + w * r0, t1 + w * r1, t1 + z * r1, t0 + z * r0]
            o.face(face, melange(ton, 1.0 + 0.04 * sin(i * 1.734)), mat)
            c.face(face, ton, ROC)
        if not ouvert:
            face = [
                palier + z * 4.812,
                palier + z * 4.812 + Y * 4.37,
                palier + w * 4.812 + Y * 4.37,
                palier + w * 4.812,
            ]
            o.face(face, LAIT, CHAUX)
            for j in range(4):
                t = palier + Y * (0.37 + j * 0.579)
                o.poutre(t + w * 5.263, t + z * 5.263, 0.043, ROCHE, ROC)
        else:
            t = palier + Y * 4.181
            o.face([t + z * 4.79, t + z * 5.27, t + w * 5.27, t + w * 4.79], BRUN, BOIS)
        q = palier + Y * 17.594
        haut = q + Y * 5.628
        o.face([q + w * 4.913, haut, q + z * 4.913], ROUGE, TUILE)
        o.poutre(q + w * 4.932, haut, 0.13, BRUN, BOIS)
        if i % 4 == 2:
            t = palier + Y * 8.116 + w * 5.06
            axe = Y.cross(w)
            o.bloc(t, (1.41, 2.149, 0.272), BRUN, BOIS, equerre(axe))
            o.bloc(t + w * 0.14, (1.14, 1.928, 0.139), SAFRAN, LAMPE, equerre(axe))
            for s in (-1, 1):
                o.poutre(
                    t + w * 0.238 + axe * 0.267 * s - Y * 0.983,
                    t + w * 0.238 + axe * 0.267 * s + Y * 0.983,
                    0.053,
                    BRUN,
                )
            o.bloc(t - Y * 1.142, (1.78, 0.184, 0.727), ROCHE, GRÈS, equerre(axe))
    disque(o, palier + Y * 4.392, Y, 4.967, 0.329, BRUN, BOIS, 24)
    disque(c, palier + Y * 4.392, Y, 4.967, 0.329, BRUN, BOIS, 24)
    for s in (-1, 1):
        for k in (-1, 1):
            t = palier + v * 4.332 * s + u * 2.479 * k
            o.bloc(t + Y * 2.053, (0.322, 4.11, 0.593), BRUN, BOIS, equerre(u))
            c.bloc(t + Y * 2.053, (0.322, 4.11, 0.593), BRUN, BOIS, equerre(u))
        o.bloc(palier + v * 4.542 * s + Y * 3.93, (5.681, 0.527, 1.489), BRUN, BOIS, equerre(u))
        g.eclairer(palier + v * 3.312 * s + Y * 2.817, SAFRAN, 7.161, 1.736)
    for h, rayon in ((4.713, 5.241), (11.31, 4.665), (16.76, 4.243), (17.65, 4.773)):
        anneau(o, palier + Y * h, X, Z, rayon, 0.132, BRUN, BOIS, 36)
    # Une grande voile par rayon, ligatures et laizes cousues sur le biais.
    axe = palier + Y * 15.987 + v * 6.92
    o.fut(axe - v * 4.01, axe + v * 0.93, 0.679, 0.397, BRUN, BOIS, 12)
    disque(o, axe, v, 1.074, 0.744, OR, LAITON, 14)
    disque(o, axe + v * 0.861, v, 0.82, 0.21, NUIT, ÉMAIL, 16)
    etoile(o, axe + v * 0.981, u, Y, 0.716, SAFRAN, n=8)
    for j in range(8):
        theta = tau * j / 8.0 + 0.189
        t = u * cos(theta) + Y * sin(theta)
        z = -u * sin(theta) + Y * cos(theta)
        o.fut(axe + t * 0.479, axe + t * 13.47, 0.226, 0.103, BOIS_CLAIR, BOIS, 8)
        couleurs = (LAIT, "eecf9e", "f4e3bf", "efdead")
        debut = axe + t * 2.237 + v * 0.161
        fin = axe + t * 12.684 + v * 0.161
        bord = fin - z * 4.34 - v * 1.068
        for k in range(7):
            f = fin.lerp(bord, k / 7.0)
            e = fin.lerp(bord, (k + 1) / 7.0)
            h = debut.lerp(f, 0.717) + v * 0.249
            pente = debut.lerp(e, 0.717) + v * 0.249
            ton = couleurs[(j + k) % 4] if k < 6 else (ROUGE if j % 2 else JADE)
            o.face([debut, pente, h], ton, TOILE)
            o.face([h, pente, e, f], ton, TOILE)
            o.poutre(h, pente, 0.029, BRUN, BOIS)
        o.poutre(fin, bord, 0.116, BOIS_CLAIR, BOIS)
        o.poutre(bord, debut, 0.038, BRUN, BOIS)
        o.poutre(
            bord, axe + (u * cos(theta - pi / 4) + Y * sin(theta - pi / 4)) * 10.381, 0.031, BRUN, BOIS
        )
        for k in range(5):
            disque(o, axe + t * (11.31 + 0.193 * k), t, 0.139, 0.067, OR, LAITON, 8)
    # Deux meules et la roue d'entraînement sous les solives.
    meule = palier + u * 2.612
    for h, rayon, ton in ((0.42, 1.121, ROCHE), (0.998, 1.078, MARBRE), (1.392, 0.975, ROCHE)):
        disque(o, meule + Y * h, Y, rayon, 0.416, ton, GRÈS, 24)
    disque(c, meule + Y * 0.831, Y, 1.111, 1.622, ROCHE, ROC, 16)
    o.fut(meule, meule + Y * 4.32, 0.128, 0.213, BRUN, BOIS, 10)
    c.fut(meule, meule + Y * 4.32, 0.147, 0.219, BRUN, BOIS, 9)
    disque(o, meule + Y * 3.13, Y, 1.388, 0.263, BOIS_CLAIR, BOIS, 28)
    for i in range(24):
        w = d(i * tau / 24.0)
        t = meule + w * 1.392 + Y * 3.13
        o.bloc(t, (0.48, 0.154, 0.144), BRUN, BOIS, equerre(w))
    # Socle des meules, sortie de farine et conduite à grain.
    disque(o, meule + Y * 0.165, Y, 1.076, 0.318, "86472b", BOIS, 24)
    disque(o, meule + Y * 0.687, Y, 0.854, 0.214, "86472b", BOIS, 24)
    for h in (0.389, 0.81, 1.526):
        anneau(o, meule + Y * h, X, Z, 1.12 - 0.13 * h, 0.049, OR, LAITON, 27)
    for j in range(12):
        t = d(j * tau / 12.0) * 0.81
        o.poutre(meule + t * 0.177 + Y * 1.611, meule + t + Y * 1.611, 0.031, BRUN, BOIS)
        disque(o, meule + t + Y * 2.99, Y, 0.071, 0.083, OR, LAITON, 8)
    t0 = meule - u * 0.147 - v * 1.473
    o.bloc(t0 + Y * 0.264, (0.972, 0.521, 0.788), "86472b", BOIS, equerre(u))
    c.bloc(t0 + Y * 0.247, (0.971, 0.487, 0.787), "86472b", BOIS, equerre(u))
    o.boule(t0 + Y * 0.528, (0.392, 0.139, 0.341), LAIT, GRÈS, 12, 4, 0.037)
    for j in (-1, 1):
        q = t0 + u * j * 0.217
        o.poutre(q + v * 0.911 + Y * 1.088, q + Y * 0.721, 0.109, "86472b", BOIS, 0.174)
    for q in (-0.287, 0, 0.287):
        o.poutre(t0 + u * q + v * 0.921 + Y * 0.939, t0 + u * q + Y * 0.663, 0.109, BOIS_CLAIR, BOIS, 0.147)
    # Frette à dents dans l'ombre du couvercle.
    anneau(o, meule + Y * 2.986, X, Z, 1.301, 0.071, "86472b", BOIS, 32)
    for i in range(6):
        w = d(i * tau / 6.0)
        o.poutre(meule + Y * 2.877 + w * 0.119, meule + Y * 2.987 + w * 1.331, 0.117, "86472b", BOIS)
    # Sacs de farine liés au col.
    for i in range(4):
        t = palier - u * (2.634 + r.uniform(0.1, 0.474)) + v * (i - 1.5) * 0.873
        o.boule(t + Y * 0.487, (0.409, 0.69, 0.381), LAIT, TOILE, 11, 7)
        o.fut(t + Y * 0.92, t + Y * 1.176, 0.168, 0.261, LAIT, TOILE, 10)
        for k in (0, 1):
            disque(o, t + Y * (0.921 + 0.051 * k), Y, 0.353 - 0.017 * k, 0.048, BRUN, BOIS, 11)
        disque(o, t + Y * 1.177, Y, 0.191, 0.012, "b48f63", BOIS, 10)
        o.boule(t + u * 0.384 + Y * 0.582, (0.058, 0.118, 0.123), ROUGE, ÉMAIL, 8, 4)
        c.fut(t, t + Y * 1.081, 0.379, 0.313, ROCHE, ROC, 8)
    g.eclairer(palier + Y * 2.713, LAIT, 6.52, 2.348)
    # Muret interrompu devant la traverse et le balcon arrière.
    couvre(o, c, palier, a + 0.363, a + tau - 0.363, 24, 7.011)


def plantes(g):
    r = g.r
    o = g.lot(FLEURS, "Lotus", "Rives de l'alpage", modele=True)
    for k in range(4):
        q = d(k * 2.418) * r.uniform(0.113, 0.834) + Y * k * 0.009
        for i in range(7):
            v = d(i * 4.116)
            feuille(o, q, v * 0.438 + Y * 0.041, v.cross(Y) * 0.131, ("51884e", "8ca747")[i % 2])
        corolle(o, q + Y * 0.129, X, Z, 0.241, LAIT if k % 2 else VERRE, nb=8)
    g.ajouter(FLEURS, o)
    for i in range(4):
        o = g.lot(FLEURS, f"Rocailles{i}", "Rives de l'alpage", modele=True)
        for j in range(7):
            q = d(j * 2.396) * r.uniform(0.112, 1.011) - Y * 0.081
            o.boule(
                q,
                (0.376, r.uniform(0.171, 0.427), 0.291),
                r.choice((ROCHE, MARBRE, "887767")),
                ROC,
                6,
                3,
                0.087,
            )
            for k in range(6):
                v = d(k * 2.399 + j)
                feuille(
                    o,
                    q,
                    v * 0.32 + Y * r.uniform(0.386, 0.696),
                    v.cross(Y) * 0.079,
                    r.choice(("97af5e", "749248", "588359")),
                )
            if j % 2:
                t = q + Y * r.uniform(0.589, 0.88)
                o.poutre(q, t, 0.023, "51844a", BOIS)
                corolle(o, t, X, Z, 0.171, (SAFRAN, ROUGE, VERRE, LAIT)[i], nb=7)
        g.ajouter(FLEURS, o)


def construire(racine, nom="VentsLexio", *, sol=None):
    SCENES[nom] = "lexio"
    g = Fabrique(nom, "lexio", racine)
    relief = sol or Relief(racine, "lexio")
    plantes(g)
    village.construire(g, relief)
    for n, a, debut, fin, centre in ouvrages(relief):
        cle = f"lexio_vent{n}"
        o = g.lot(cle, NOMS[n])
        c = g.contact(cle, NOMS[n])
        passerelle(o, c, debut, fin, 3.54)
        t = p(*centre)
        if n == 32:
            sources(g, o, c, t, a)
        else:
            if n == 34:
                table(g, o, c, t, a, relief)
            else:
                moulin(g, o, c, t, a)
            for k in range(68):
                angle = g.r.random() * tau
                r = g.r.uniform(10.47, 23.91) if n == 34 else g.r.uniform(8.26, 16.31)
                q = t + d(angle) * r
                if abs((q - t).dot(Y.cross(d(a)))) < 5.771 and (q - t).dot(d(a)) > 0.0:
                    continue
                q.y = relief.hauteur(q.x, q.z)
                g.pose(FLEURS, f"Rocailles{k % 4}", q, angle, g.r.uniform(0.774, 1.329), 122)
        g.ajouter(cle, o, c)
    cases = {}
    for cle in sorted(g.banques):
        for objet in g.lots[cle]:
            base = objet.name.removeprefix("Appuis")
            i = cases.setdefault(base, len(cases))
            objet.location = (2792.0 + 12.0 * (i % 8), 2234.0 + 12.0 * (i // 8), 0.0)
    g.finir(p(2950.0, 23.0, -2110.0), 127.0, appuis=village.APPUIS)
