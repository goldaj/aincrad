"""Portées de lierre, sculptures de façade et table à ombres au sud-ouest."""
from math import cos, sin, tau
from random import Random

from fabrique_blender import (
    X, Y, Z, radial, equerre, disque, anneau, lanterne, cable,
    feuille, corolle, BOIS, LAITON, ÉMAIL, GRÈS, TERRE, ÉTOFFE,
)
from stachion_place_bati import (
    CRAIE, MIEL, NOIX, CHENE, OR, LAIT, LAGON, JADE, FRAISE, BLE, taille, pot,
)


def vigne(o, d, p, u, r, longueur, nombre=4):
    """Le lierre sort du bac, passe le couronnement et revient sur les joints."""
    v = u.cross(Y)
    for j in range(nombre):
        q = p + u * ((j - .5 * (nombre - 1)) * .273)
        brin = [q - v * .533 - Y * .063, q + Y * .091]
        h = longueur * r.uniform(.48, 1.)
        n = max(6, round(h / .179))
        for i in range(1, n + 1):
            t = i / n
            brin.append(q + u * (.172 * sin(t * 6.871 + j * 2.85)) - Y * (h * t)
                        + v * (.115 + .097 * cos(t * 3.03 + j)))
        o.courbe(brin, .017, "64522e", BOIS, 4)
        for k, a in enumerate(brin[1:]):
            axe = v * .139 + u * (.224 * (-1 if k % 2 else 1)) - Y * r.uniform(.076, .279)
            couleur = r.choice(("537833", "638e47", "416641", "93aa3a"))
            feuille(o, a, axe, axe.cross(v).normalized() * .133, couleur, 14.)
            if (k + j) % 4 == 2:
                t = a + v * .221 + Y * .033
                d.fut(a, t, .009, .004, couleur, n=4)
                corolle(d, t, u, Y + v * .26, .081, "ef8c94" if j % 3 else "fce8ac", nb=5)


def balconniere(o, d, p, u, r, l):
    a = equerre(u)
    v = u.cross(Y)
    taille(o, p, (l, .306, .443), "b87750", TERRE, u, 0)
    taille(o, p + Y * .133, (l + .092, .081, .517), MIEL, GRÈS, u, 0)
    o.bloc(p + Y * .181, (l - .123, .019, .396), "55432e", TERRE, a)
    for s in (-1, 1):
        q = p + u * (l * .313 * s)
        d.poutre(q + v * .202, q - v * .354 - Y * .491, .047, NOIX)
    for i in range(11):
        q = p + Y * .191 + u * ((i - 5) * (l - .231) / 10.)
        t = q + v * r.uniform(.0, .158) + Y * r.uniform(.22, .45)
        for k in (-1, 1):
            e = u * k
            feuille(o, q, e * .172 + Y * .226 + v * .121, v * .081, "638a35", 14.)
        d.fut(q, t, .012, .009, "42632d", n=4)
        corolle(d, t, u, v - Y * .73, r.uniform(.058, .108),
                r.choice(("ffc652", "ffdf86", "e7664c", "ed6657")), nb=5)


def claustra(o, d, p, u, col, k):
    """Marqueterie des ateliers. Chaque grille a son propre sceau."""
    v = u.cross(Y)
    a = equerre(u)
    fond = p + Y * 1.21
    taille(o, fond, (1.328, 1.97, .159), NOIX, BOIS, u)
    taille(o, fond + v * .097, (1.171, 1.81, .083), col, ÉMAIL, u)
    for i in range(3):
        for j in range(5):
            q = fond + u * (.347 * (i - 1)) + Y * (.349 * (j - 2)) + v * .168
            d.bloc(q, (.296, .297, .069), CRAIE if (i * 3 + j + k) % 5 == 0 else MIEL, GRÈS, a)
            t = q + v * .07
            if (i + 2 * j + k) % 3:
                disque(d, t, v, .103, .086, col, ÉMAIL, 4 if k % 2 else 8)
            else:
                d.bloc(t, (.177, .059, .099), CHENE, BOIS, a)
                d.bloc(t + v * .012, (.058, .17, .093), OR, LAITON, a)


def haut(o, d, p, w, e, face, store, k):
    """Habiter la silhouette, surtout en contrechamp et en vol."""
    r = Random(606466 + k)
    u = Y.cross(face)
    l, b = (w, e) if abs(face.z) > .5 else (e, w)
    # Les côtés en aveugle des lanterneaux portent les plaques des ateliers.
    t = p - face * 1.56 + u * (1.81 if k % 2 else -1.924)
    if k in (1, 2, 4):
        claustra(o, d, t - face * 1.484, -u, store, k)
    if k in (1, 4):
        # Corde de teinture au-dessus de la terrasse et cadres en bois.
        q = p + face * 1.482
        for s in (-1, 1):
            taille(o, q + u * (3.623 * s) + Y * 1.23, (.182, 2.481, .182), NOIX, BOIS, u)
            disque(o, q + u * (3.623 * s) + Y * 2.514, Y, .171, .119, OR, LAITON, 8)
        cable(o, q + Y * 2.371 - u * 3.623, q + Y * 2.371 + u * 3.623, .489, .028, n=18)
        for i in range(8):
            x = (i - 3.5) * .857
            h = 2.371 - .489 * (1. - (x / 3.623) ** 2)
            centre = q + Y * h + u * x
            couleur = (CRAIE, JADE, BLE, FRAISE)[(i + k) % 4]
            for j in range(4):
                m, n = [centre + face * (.148 * sin(7.7 * f + i) * f) - Y * ((1.327 - .184 * (i % 3)) * f)
                        for f in (j / 4, (j + 1) / 4)]
                o.face([m - u * .31, n - u * .31, n + u * .31, m + u * .31],
                       couleur, ÉTOFFE, vent=[j * .066, (j + 1) * .066, (j + 1) * .066, j * .066])
    elif k == 3:
        # Un cadran ajouré posé sur deux fourches.
        b0 = t + Y * 1.642
        x = b0 + Y * 1.593
        for j in (-1, 1):
            o.poutre(b0 + u * (j * 1.433), x + u * (j * .728), .131, NOIX)
            o.poutre(b0 + face * (.83 * j), x, .081, OR, LAITON)
        anneau(o, x, u, Y, 1.425, .103, OR, LAITON, 36)
        anneau(o, x, u, Y, .886, .046, store, ÉMAIL, 24)
        for j in range(9):
            b1 = u * cos(tau * j / 9) + Y * sin(tau * j / 9)
            o.poutre(x, x + b1 * 1.376, .079, OR, LAITON)
            disque(o, x + b1 * 1.138, face, .145, .114, JADE, ÉMAIL, 4)
        disque(o, x, face, .367, .322, OR, LAITON, 9)
        disque(d, x + face * .169, face, .238, .138, LAGON, ÉMAIL, 9)
    else:
        for i in range(6):
            q = p + face * 1.926 + u * ((i - 2.5) * .976)
            pot(o, q, .89, LAGON if i % 2 else JADE)
    for direction, longueur, distance in ((-u, b, l), (u, b, l), (-face, l, b)):
        y = .659 + .203 * ((k + [X, Z, -X, -Z].index(direction)) % 3)
        f = Y.cross(direction)
        q = p + direction * (.5 * distance + .196) + f * (longueur * (.261 if k % 2 else -.238))
        taille(o, q + Y * (y - .126) - direction * .725, (1.55, .407, .596), MIEL, GRÈS, f)
        vigne(o, d, q + Y * (y + .104), f, r, r.uniform(1.64, 3.57))
    # Les devantures du bas sont déjà ouvertes sous leurs auvents.
    for direction, l0, b0 in ((face, l, b), (u, b, l), (-u, b, l)):
        f = Y.cross(direction)
        n = max(3, round(l0 / 3.3))
        x = ((k % n) + .5 - .5 * n) * l0 / n
        q = p + direction * (.5 * b0 + .28) + f * x - Y * 2.719
        balconniere(o, d, q, f, r, 1.638)


def ombres(g, o, d, c, p):
    """Petit détournement de la ruelle, une table en laiton et trois mirettes."""
    q = p - X * 36.87 + Z * 28.77
    c.fut(q, q + Y * 1.074, 1.518, 1.518, MIEL, n=16)
    for h, ep, w, teinte in ((.108, .226, 1.506, MIEL), (.399, .376, 1.327, CRAIE),
                             (.647, .126, 1.435, NOIX), (.812, .245, 1.385, LAGON),
                             (.955, .147, 1.523, OR), (1.051, .059, 1.407, CRAIE)):
        disque(o, q + Y * h, Y, w, ep, teinte, GRÈS if h < .546 else ÉMAIL, 24)
    haut = q + Y * 1.083
    for i in range(3):
        anneau(d, haut, X, Z, .372 * (i + 1), .013, OR, LAITON, 48)
    for j in range(27):
        u = radial(j * tau / 27)
        d.bloc(haut + u * 1.19, (.341 if j % 3 == 0 else .149, .021, .021), NOIX, BOIS, equerre(u))
        if j % 3 == 0:
            t = q + Y * .81 + u * 1.384
            disque(o, t, u, .107, .037, LAIT, LAITON, 6)
    for j in range(3):
        u = radial(tau * j / 3)
        f = haut + u * .722
        d.fut(f, f + Y * .237, .113, .067, NOIX, BOIS, 8)
        d.boule(f + Y * .298, (.098, .098, .098), JADE, ÉMAIL, 9, 5)
    o.fut(haut, haut + Y * 1.327, .14, .041, OR, LAITON, 8)
    c.fut(haut - Y * .024, haut + Y * 1.327, .141, .041, NOIX, n=8)
    anneau(o, haut + Y * .851, X, Y, .384, .034, LAGON, ÉMAIL, 24)
    anneau(o, haut + Y * .851, Z, Y, .297, .029, OR, LAITON, 24)
    o.boule(haut + Y * .851, (.158, .158, .158), JADE, ÉMAIL, 9, 5)
    for x, z in ((-39., 26.38), (-42., 33.25), (-32.49, 39.807), (21.742, 38.172)):
        r = p + X * x + Z * z
        taille(o, r + Y * .213, (.591, .436, .591), CRAIE)
        taille(o, r + Y * .647, (.374, .436, .374), MIEL)
        c.bloc(r + Y * 1.358, (.457, 2.757, .457), MIEL)
        o.fut(r + Y * .861, r + Y * 2.611, .118, .061, NOIX, BOIS, 8)
        for y in (.924, 2.014, 2.336):
            disque(d, r + Y * y, Y, .137, .076, OR, LAITON, 8)
        f = r + Y * 2.81
        lanterne(o, f, X, 1.713, LAIT)
        g.eclairer(f, LAIT, 6.219, 1.147)
