"""Les ouvrages de captage disparus de Medai. Compositions propres aux ruines du 001."""

from math import cos, sin, tau, pi, atan2
from random import Random

from dais import attache
from ensembles_blender import anneau, limbe, radial
from hydraulique import larme, roue
from incrustations import Marqueterie
from maillage import BOIS, CUIVRE, GRAVURE, GRÈS, FER, LAITON, LIMBE, X, Y, Z, ÉMAIL, melange

BRONZE, OR, VERT, CHENE, AZUR = GAMME = ("634339", "d5a657", "286e69", "885132", "81d5db")


def roue_du_canal(g, o):
    """Le dernier des deux bâtis porte sa roue. L'auget manquant découvre l'axe du canal."""
    centre = g.point(-6, -21, 5.51)
    roue(o, centre, X, 2.947, GAMME, pales=18, lacunes=(4, 5, 12), phase=0.146)
    for s in (-1, 1):
        a = centre + X * (s * 1.336)
        # Chevalet en V renversé repris par un chevêtre de chêne.
        barre = a + Y * 3.823
        o.poutre(barre - Z * 3.88, barre + Z * 3.88, 0.373, CHENE, BOIS, 0.38)
        for k in (-1, 1):
            t = barre + Z * k * 2.83
            o.poutre(t, a, 0.221, BRONZE, FER, 0.262)
            o.poutre(t + X * s * 0.137, a + X * s * 0.137, 0.047, OR, CUIVRE, 0.068)
            o.taille_douce(t, (0.54, 0.62, 0.56), VERT, ÉMAIL, coupe=0.06)
            h = g.p.hauteur(t.x, t.z) + g.p.plafond(t.x, t.z)
            if h - t.y < 0.38:
                raise ValueError("Châssis de la roue au-dessus du plafond")
            o.poutre(t, t + Y * (h - t.y + 0.31), 0.234, BRONZE, FER, 0.31)
            o.bloc(t + Y * (h - t.y - 0.032), (0.651, 0.218, 0.686), "637165", GRÈS)
            g.poser("Rinceau" + str(int(k * s == 1)), t - Y * 0.16, k * pi * 0.5, 1.48)
        o.fut(a - X * s * 0.171, a + X * s * 0.219, 0.391, 0.331, BRONZE, FER, 12)
        o.fut(a + X * s * 0.343, a + X * s * 0.473, 0.225, 0.161, OR, LAITON, 10)
        o.boule(a + X * s * 0.478, (0.097, 0.157, 0.157), AZUR, GRAVURE, 10)
        bout = centre + Z * (3.46 * s) + Y * 3.823
        o.poutre(bout - X * 1.63, bout + X * 1.63, 0.244, CHENE, BOIS)
        for j in range(4):
            t = bout + X * (j - 1.5) * 0.818
            g.poser("Rinceau" + str(j % 2), t, s * 0.67, (1.072, 0.84 + (j % 3) * 0.286, 1.26))
    # Les deux foyers existants éclairent déjà les pales. Les grès aux pieds
    # des piles conservent leur dégagement pour une traversée transversale.


def pluie(g, o, x, z, n, r, offset):
    """Deux couronnes et des gouttes de verre construites sous une vraie clef de jour."""
    q = g.point(x, z)
    sommet = q.y + g.p.plafond(x, z)
    centre = q + Y * (5.68 + offset)
    for a, h, ep, m in ((r, 0.0, 0.064, VERT), (r - 0.123, -0.134, 0.034, OR), (0.58 * r, 0.74, 0.074, BRONZE)):
        anneau(o, centre + Y * h, X, Z, a, ep, m, CUIVRE, 4 * n)
    for i in range(n):
        angle = i * tau / n
        u = radial(angle)
        d = Y.cross(u)
        a = centre + u * r
        b = centre + u * r * 0.58 + Y * 0.74
        if not i % 2:
            attache(o, a, sommet + 0.067, OR, r=0.042)
            o.poutre(a, b, 0.076, OR, CUIVRE)
            o.courbe([a - Y * 0.048, a - u * 0.25 + Y * 0.26 + d * 0.24, b], 0.042, VERT, ÉMAIL, n=5)
        c = a - u * 0.123 - Y * 0.132
        o.poutre(a, c, 0.073, BRONZE, FER)
        h = 0.64 + 0.26 * sin(3 * angle + 0.81)
        pend = c - Y * (0.123 + 0.38 * (1 + sin(2 * angle)))
        attache(o, pend, c.y, OR, r=0.017)
        larme(o, pend - Y * h, h, VERT, AZUR if i % 3 else "ffcf89", OR)
        if i % 4 == 0:
            g.poser("Rinceau1", a, atan2(-u.x, u.z), 0.973)
    larme(o, centre - Y * 1.73, 2.16, "337780", "caefe5", OR, n=12)
    attache(o, centre + Y * 0.413, sommet + 0.172, OR, r=0.103)


def soupape(g, o, x, z, axe, largeur, angle):
    """Un vantail de vanne suspendu au-dessus de l'ancienne levée."""
    q = g.point(x, z)
    u = axe.cross(Y)
    h = q.y + g.p.plafond(x, z)
    a = q + Y * 6.23
    o.poutre(a - u * largeur * 0.53, a + u * largeur * 0.53, 0.243, BRONZE, FER, 0.338)
    for s in (-1, 1):
        t = a + u * (largeur * 0.412 * s)
        attache(o, t, h + 0.07, OR, r=0.083)
        o.fut(t - axe * 0.243, t + axe * 0.243, 0.279, 0.279, VERT, ÉMAIL, 12)
        for k in (-1, 1):
            o.fut(t + axe * 0.219 * k, t + axe * 0.263 * k, 0.204, 0.167, OR, LAITON, 10)
        g.poser("Rinceau1", t - Z * 0.072, s * 0.31, 1.167)
    for i in range(-5, 6):
        d = u * (largeur * 0.076 * i)
        c = a + d
        longue = 1.654 + 0.462 * cos(i * angle) + 0.251 * sin(1.43 * i)
        if abs(i) == 4:
            longue *= 0.39
        p = c - Y * longue
        o.bloc((p + c) * 0.5, (0.184, longue, largeur * 0.074), CHENE if i % 3 else "584337", BOIS, (axe, Y, u))
        # Orienter la largeur sur la traverse, quelle que soit la galerie.
        for sens in (-1, 1):
            b = c + axe * (sens * 0.112)
            v = p + axe * (sens * 0.117)
            o.poutre(b, v, 0.047, OR if i % 2 else VERT, CUIVRE)
            o.face(
                (b - Y * 0.09, b + u * 0.16 - Y * 0.31, v + Y * 0.124, b - u * 0.16 - Y * 0.31),
                VERT if i % 2 else OR,
                ÉMAIL,
            )
        o.fut(p + Y * 0.016, p - Y * 0.163, 0.112, 0.053, OR, LAITON, 7)
    # Même de profil, la manivelle et ses deux joues indiquent le
    # mouvement vertical du vantail. Le câble remonte jusqu'au treuil.
    for s in (-1, 1):
        a0 = a + u * (s * largeur * 0.486)
        centre = a0 + u * (s * 0.198)
        o.fut(a0 - u * (0.133 * s), centre + u * (0.157 * s), 0.142, 0.131, BRONZE, FER, 12)
        debut_axe = a + u * s * (largeur * 0.412 + 0.312)
        o.fut(debut_axe, debut_axe + u * s * 0.129, 0.241, 0.243, VERT, ÉMAIL, 12)
        anneau(o, centre, axe, Y, 0.664, 0.041, OR, CUIVRE, 28)
        anneau(o, centre, axe, Y, 0.556, 0.029, VERT, ÉMAIL, 28)
        for j in range(8):
            d = axe * cos(j * pi / 4 + angle) + Y * sin(j * pi / 4 + angle)
            o.poutre(centre, centre + d * 0.674, 0.052, OR if j % 2 else CHENE, CUIVRE if j % 2 else BOIS)
            o.fut(centre + d * 0.671 - u * 0.051, centre + d * 0.671 + u * 0.051, 0.054, 0.054, BRONZE, FER, 7)
        o.fut(centre + u * 0.123 * s, centre + u * 0.176 * s, 0.197, 0.179, VERT, ÉMAIL, 12)
        o.fut(centre + u * 0.17 * s, centre + u * 0.201 * s, 0.12, 0.081, OR, LAITON, 10)
        debut = a + u * (largeur * 0.412 * s)
        axe_haut = debut + Y * (h - debut.y - 0.782)
        o.fut(axe_haut - axe * 0.458, axe_haut + axe * 0.451, 0.259, 0.263, CHENE, BOIS, 12)
        for k in (-1, 1):
            t = axe_haut + axe * k * 0.337
            o.fut(t - axe * 0.047, t + axe * 0.047, 0.354, 0.354, OR, LAITON, 12)
            g.poser("Rinceau0", t, s * pi * 0.33, 1.163)
            o.poutre(t, t + Y * 1.037, 0.137, BRONZE, FER)
            for f in (0.129, 0.196):
                u0 = u * s * (0.219 + f)
                fil = debut + axe * k * f + u0
                t1 = axe_haut + axe * k * f + u0 * 0.527
                o.fut(fil, t1, 0.028, 0.026, OR, CUIVRE, 6)
            # Une chaîne de lest dépareillée, prise dans l'axe du palan.
            if s * k == 1:
                l = debut + axe * k * 0.292 + u * s * 0.164
                o.fut(debut, l, 0.058, 0.055, BRONZE, FER, 7)
                attache(o, l - Y * 1.572, l.y, OR, r=0.027)
                c = l - Y * 1.558
                o.fut(c, c - Y * 0.194, 0.074, 0.132, VERT, ÉMAIL, 9)
                o.fut(c - Y * 0.158, c - Y * 0.311, 0.159, 0.129, BRONZE, FER, 9)
                anneau(o, c - Y * 0.236, X, Z, 0.148, 0.017, OR, LAITON, 10)
    o.poutre(a - Y * 0.436 - u * largeur * 0.41, a - Y * 0.436 + u * largeur * 0.41, 0.154, VERT, ÉMAIL, 0.392)


def baie(o, q, d, n, haut, ton, k):
    """Verre soufflé et semis de losanges dans les trois retraits, derrière les croisillons."""
    for i in (-1, 0, 1):
        a = q + d * i * 0.625 + n * 0.209
        h = 1.723 if not i else 1.376
        largeur = 0.23
        sombre = melange(ton, 0.102)
        moyen = melange(ton, 0.67 if not i else 0.396)
        v = a + haut * 0.369
        t = v + haut * h
        e = d * largeur
        o.face(
            (v - e, v + e, t + e, t - e),
            mat=GRAVURE,
            tons=(sombre, sombre, moyen, moyen),
            vent=(0.08, 0.08, 0.56, 0.56),
        )
        for j in range(8):
            b, c = [
                t + (d * cos(alpha) + haut * sin(alpha)) * largeur for alpha in (j * pi / 8, (j + 1) * pi / 8)
            ]
            o.face((t, b, c), mat=GRAVURE, tons=(moyen, ton, ton), vent=(0.56, 0.91, 0.91))
        m = Marqueterie(o, v + n * 0.004, OR, d, haut, n)
        for j in range(3):
            m.eclat(
                haut * (0.472 + h * j * 0.234),
                pi * 0.5,
                0.146,
                0.069,
                ton if j == k else OR,
                1,
                GRAVURE if j == k else LAITON,
            )
        if not i:
            m.bague(0.216, 0.017, 1, centre=haut * h, arc=(0, pi), n=11)


def verrieres(g, o):
    for i, t in enumerate(g.info["motifs"]["Niche0"]):
        x, y, z, a, l, h, p = t
        if i % 4 == 1:
            continue
        n = Z * cos(a) - X * sin(a)
        u = X * cos(a) + Z * sin(a)
        ton = ("61e0da", "ffba68", "64b3c6", "9fca74")[int((x - z) / 21) % 4]
        baie(o, X * x + Y * y + Z * z, l * u, p * n, Y * h, ton, i % 3)


def bordures(g):
    """Faire varier les touffes selon leur milieu et les contenir dans les joints latéraux."""
    poses = g.info["motifs"]
    rayon = {
        "Fronde0": 0.892,
        "Fronde1": 0.772,
        "Fleurs0": 0.886,
        "Fleurs1": 0.666,
        "Mousse0": 0.562,
        "Mousse1": 0.713,
    }
    for nom, r in rayon.items():
        for j, t in enumerate(poses[nom]):
            x, _, z, a, l, h, p = t
            # Distance réelle aux embranchements, quel que soit leur sens.
            ecart = 100.0
            for (u, v), (s, b), _ in g.p.trajets:
                cx = min(max(x, min(u, s)), max(u, s))
                cz = min(max(z, min(v, b)), max(v, b))
                ecart = min(ecart, ((cx - x) ** 2 + (cz - z) ** 2) ** 0.5)
            if ecart < 0.63:
                raise ValueError(f"{nom} sur le chemin à {x} {z}")
            f = min(0.948 + 0.198 * sin(0.39 * x + 0.29 * z + 3.19 * j), (ecart - 0.49) / (r * max(l, p)))
            t[4:] = [round(v * f, 4) for v in (l, h, p)]


def palmes(o, pied, dos, taille, graine):
    """Les grandes frondes poussent depuis la cassure, feuilles pliées autour du rachis."""
    r = Random(graine)
    for i in range(5):
        d = (Y.cross(dos) * cos(1.48 * i + 0.38) + dos * r.uniform(0.22, 1.0)).normalized()
        v = Y.cross(d)
        l = taille * r.uniform(0.684, 1.128)

        def ligne(t):
            return pied + d * (l * t * 0.68) + Y * (l * (1.39 * t - 1.11 * t * t))

        teinte = r.choice(("558d40", "819f39", "608d61", "8fa84b"))
        tige = [ligne(k / 8) for k in range(9)]
        o.courbe(tige, [0.017 * (1 - k / 11) * taille for k in range(9)], "637047", LIMBE, n=5)
        for j in range(1, 9):
            c = tige[j]
            k = j / 9
            largeur = l * (0.021 + 0.197 * sin(pi * k) ** 0.67)
            for s in (-1, 1):
                m = c + v * (largeur * s) + d * (0.092 * l)
                m.y -= 0.036 * l
                e = d * largeur * 0.21
                limbe(
                    o,
                    [c, c.lerp(m, 0.411) - e, m, c.lerp(m, 0.56) + e],
                    teinte,
                    coeur=c.lerp(m, 0.48) + Y * 0.026 * l,
                    tons=("285642", teinte, "b9d876", teinte),
                )


def jardin(g, o):
    """Jardin du palier et source de l'atrium aveugle au bout du bras nord."""
    for k, (x, z) in enumerate(((-77, -45), (-81, 3))):
        q = g.point(x, z)
        # Chemins libres entre les deux vasques déjà en ruine.
        for i in range(4):
            sx, sz = (1 if i < 2 else -1), (1 if i in (0, 3) else -1)
            p = g.point(x + sx * (4.24 if not k else 5.47), z + sz * (3.92 if not k else 4.24))
            if not g.libre(p.x, p.z, 2.01):
                continue
            u = (q - p).normalized()
            a = p + Y * 0.192
            o.fut(p - Y * 0.141, a, 0.95, 0.914, "6c857b", GRÈS, n=10)
            o.fut(a, a + Y * 0.367, 0.612, 0.885, VERT, ÉMAIL, n=10)
            o.fut(a + Y * 0.342, a + Y * 0.451, 0.928, 0.948, OR, CUIVRE, n=10)
            o.fut(a + Y * 0.429, a + Y * 0.47, 0.863, 0.836, "453d39", GRÈS, n=10)
            palmes(o, a + Y * 0.442 + u * 0.801, u, 2.34 if i % 2 else 1.87, i + k * 17)
            g.poser("Rinceau1", a + Y * 0.74 + u * 0.896, atan2(-u.x, u.z), 0.472)
            g.poser("Fleurs2", a + u * 0.794 + Y * 0.442, i * 1.83, 0.922)
        # L'arbre s'enracine dans la maçonnerie, au-dessus des circulations.
        racine = q + Y * 6.66
        for s in (-1, 1):
            t = racine + Z * 2.35 * s
            for j in (0, 1):
                p = [
                    t
                    + X * ((v - 5) * (1.02 + 0.26 * k))
                    + Y * (0.127 * (v - 5) ** 2 + 0.347 * sin(1.74 * v + j))
                    + Z * (j * 0.51 + 0.338 * cos(v * 2.81))
                    for v in range(11)
                ]
                g.art.courbe(
                    p,
                    [0.397, 0.33, 0.238, 0.253, 0.164, 0.106, 0.147, 0.175, 0.269, 0.291, 0.441],
                    "6b483b",
                    BOIS,
                    n=7,
                    lisser=True,
                )
                for i in (2, 4, 5, 7, 9):
                    a = p[i]
                    if (i + j * s) % 3:
                        g.poser("Rinceau" + str((j + i) % 2), a, s * 0.674 + j * 1.62, 1.18 + 0.31 * cos(i))
                    else:
                        palmes(o, a, Z * (-s), 1.62, i + 13 * j + k * 8)
                for i in (0, 10):
                    a = p[i]
                    b = a + X * (0.219 if not i else -0.219)
                    b.y = g.p.hauteur(a.x, a.z) + g.p.plafond(a.x, a.z) + 0.49
                    o.fut(a, b, 0.392, 0.68, "604f3a", BOIS, n=8)


def fougeres_murales(g, o):
    """Lier les racines hautes aux joints et aux éclats du sol.

    Le nombre de feuilles dépend du jour et de l'eau passée. La même
    racine de la bibliothèque garde son appui, son angle et sa longueur.
    """
    for i, t in enumerate(g.info["motifs"]["Racine"]):
        x, y, z, a, l, h, ep = t
        p = X * x + Y * y + Z * z
        u = X * cos(a) + Z * sin(a)
        n = Z * cos(a) - X * sin(a)
        r = Random(3191 + i)
        jour = z > 14 or abs(z + 21) < 11
        if jour:
            gamme = ("254c36", "547f46", "aecc58")
        elif x < -52:
            gamme = ("2b4635", "39765a", "85c49b")
        else:
            gamme = ("40382c", "9c682e", "e5ac4b")
        # Le tronc plonge de l'assise de pierre dans la racine du motif.
        j = i % 2 * 2 - 1
        haut = p + Y * (4.063 * h) + u * j * 0.154
        o.courbe(
            [haut + Y * 0.347 - n * 0.38, haut + n * 0.149, p + Y * (3.03 * h) + n * 0.247],
            (0.193, 0.276, 0.081),
            "564232",
            BOIS,
            n=7,
            lisser=True,
        )
        for s in (-1, 1):
            # Corde de lierre nouée au relief, serrée contre le mur au pied.
            liane = []
            for k in range(10):
                f = k / 9
                deviation = s * (0.1 + f**1.41 * (0.729 + 0.256 * sin(i * 1.371)))
                y = 4.053 - f * (3.372 + 0.437 * sin(i * 1.418 + s))
                d = deviation + 0.209 * sin(1.458 * k + i)
                zc = -0.164 if k in (0, 9) else 0.248 + 0.144 * sin(i + 0.726 * k)
                liane.append(p + Y * y * h + u * (l * d) + n * ep * zc)
            o.courbe(liane, [0.094 - 0.007 * k for k in range(10)], "46402f", BOIS, n=6, lisser=True)
            for k in range(1, 9):
                if k % 4 == 0 and not jour:
                    continue
                q = liane[k]
                for sens in (-1, 1):
                    distance = r.uniform(0.134, 0.307) + (0.092 if jour else 0.0)
                    d = (u * sens * r.uniform(0.349, 0.839) + n * 0.841 - Y * r.uniform(0.389, 1.128)) * distance
                    flanc = (n * sens * 0.417 - u * 0.871) * distance
                    c = q + d * 0.456 + Y * distance * 0.236
                    tige = q + d * 0.542 + Y * distance * 0.287
                    limbe(
                        o,
                        [q, c + flanc * 0.566, q + d, c - flanc * 0.568],
                        gamme[1],
                        coeur=tige,
                        tons=(gamme[0], gamme[1], gamme[2], gamme[1]),
                        souffle=2.0,
                    )
            k = r.choice((3, 4, 7))
            if (i + s) % 3:
                g.poser("Rinceau" + str(i % 2), liane[k] + n * 0.036, a + s * 0.411, r.uniform(0.524, 0.928))
            else:
                palmes(o, liane[k], n, 1.068 if jour else 0.806, 1130 + i * 9 + s)
        if i % 3 == 1:
            palmes(o, p + n * 0.363, n, 1.276, 1277 + i)
        # Feuilles basses entre le gravier et les ramifications dégagées.
        g.poser("Mousse" + str(i % 3), p + u * (0.629 * j) + n * 0.545, a, r.uniform(0.96, 1.39))


def eau_perdue(g):
    o = g.art
    pluie(g, o, 85, 39, 16, 2.613, 0.0)
    pluie(g, o, 117, -5, 10, 1.941, 0.74)
    soupape(g, o, 35, -21, X, 6.65, 1.186)
    soupape(g, o, 35, -67, Z, 5.64, 0.681)
    roue_du_canal(g, o)
    jardin(g, o)
    fougeres_murales(g, o)
    verrieres(g, o)
    bordures(g)
