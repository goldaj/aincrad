"""Galeries des heures du premier niveau de la tour. Positions en mètres dans le plan V2."""

from math import tau, pi

from dais import attache, feston, tulipe
from ensembles_blender import radial
from hydraulique import larme
from incrustations import Marqueterie
from maillage import X, Y, Z, V, CUIVRE, ÉMAIL, LAITON, GRAVURE, FER
from passages_tour import OR, CIEL, NUIT, EAU, CLAIR, BRONZE, facette


def heure(o, q, rayon, ton, indice):
    """Secteur du calendrier sur une dalle, hors des roses de l'ancien plan."""
    m = Marqueterie(o, q + Y * 0.011, OR, pas=0.0024)
    angle = indice * tau / 12
    m.bague(rayon, 0.039, 0, n=48)
    m.bague(rayon * 0.935, 0.014, 0, n=48, ton=NUIT, mat=ÉMAIL)
    m.bague(0.692 * rayon, 0.034, 1, n=36, ton=CIEL, mat=ÉMAIL)
    for i in range(12):
        a = i * tau / 12
        u = m.axe(a)
        v = m.axe(a + pi / 2)
        m.eclat(u * rayon * 0.812, a, 0.081 * rayon, 0.023 if i % 3 else 0.054, OR if i % 3 else ton, 2)
        if i % 3 == 0:
            m.bague(0.058 * rayon, 0.018, 2, n=10, centre=u * 0.543 * rayon, ton=CLAIR)
            m.ruban([u * 0.444 * rayon + v * k for k in (-0.122 * rayon, 0.122 * rayon)], 0.011, OR, 1, bord=0.0)
    # Les deux aiguilles sont des pierres enchâssées à pans inégaux.
    m.eclat(m.axe(angle) * 0.217 * rayon, angle, 0.415 * rayon, 0.073 * rayon, ton, 4)
    m.eclat(-m.axe(angle + 0.775) * 0.128 * rayon, angle + 0.775, 0.287 * rayon, 0.052 * rayon, OR, 5, LAITON)
    m.bague(0.092 * rayon, 0.092 * rayon, 6, n=12, ton=NUIT, mat=ÉMAIL)
    m.bague(0.034 * rayon, 0.034 * rayon, 7, n=8, ton=CLAIR)


def arches_du_temps(g, o):
    """Aux changements de direction, le laiton du sol se prolonge sur les retombées."""
    tons = ("397e8e", "833946", "d29145", "406792")
    for j, (a, b, largeur) in enumerate(g.p.trajets[: len(g.p.axe) - 1]):
        p, q = V((a[0], 0, a[1])), V((b[0], 0, b[1]))
        t = (p + q) * 0.5
        u = (q - p).normalized()
        n = Y.cross(u)
        ton = tons[(j // 4) % 4]
        if j in (0, 3, 6, 9, 13, 16, 19):
            # Axe dégagé devant la lierne. Les suspentes ne se substituent
            # jamais aux arcades porteuses déjà alignées sur les contacts.
            e = t - u * 1.93 + Y * 3.807
            for s in (-1, 1):
                a = e + n * s * 1.871
                b = e + n * s * 0.308
                attache(o, a, 4.267, OR, r=0.047)
                attache(o, b, 4.276, BRONZE, r=0.024)
                feston(o, a, b, 0.217, ton, OR, frange=0.233, ondes=2, motifs=4)
                c = a - Y * 0.441
                attache(o, c, a.y, OR, r=0.027)
                tulipe(o, c - Y * 0.411, CLAIR if j % 2 else EAU, OR, k=1.023, n=7)
            o.poutre(e - n * 0.33, e + n * 0.33, 0.064, OR, CUIVRE)
            facette(o, e - Y * 0.147, n * 0.173, Y * 0.314, ton, ÉMAIL, u * 0.064)
            facette(o, e - Y * 0.147, -n * 0.173, Y * 0.314, ton, ÉMAIL, -u * 0.064)
            heure(o, t - u * 1.939, 1.173, ton, (j + 2) % 12)
        elif j % 2 == 0:
            # Fragments de filets en gradins, à l'écart de la traverse centrale.
            m = Marqueterie(o, t + Y * 0.017, OR, n, u, Y)
            for s in (-1, 1):
                p = n * s * 1.094
                for l in (-1, 1):
                    m.ruban(
                        [p + u * l * 0.18, p + u * l * 1.88, p - n * s * 0.42 + u * l * 2.35],
                        0.044,
                        ton,
                        1,
                        bord=0.018,
                    )
                    m.eclat(p - n * s * 0.441 + u * l * 2.51, pi * 0.5, 0.151, 0.093, OR, 2, LAITON)


def echappee(g, o):
    """Le dernier passage latéral rejoint le bas des marches en contournant la rampe."""
    x, z = g.p.axe[-1]
    t = g.point(x, z, 0.021)
    m = Marqueterie(o, t, OR)
    for signe in (-1, 1):
        a = 3.59 + signe * 0.291
        b = 6.4 + signe * 0.291
        # Des filets droits raccordés par des quarts de cercle, rayons décalés.
        debut = 4.51
        rayon = debut - a
        m.ruban([X * 10.47 + Z * (signe * 0.291), X * debut + Z * (signe * 0.291)], 0.059, CIEL, 0, bord=0.016)
        m.bague(rayon + 0.059, 0.118, 0, centre=X * debut + Z * 0.92, arc=(pi, pi * 1.5), n=18)
        m.ruban([X * a + Z * 0.92, X * a + Z * 5.48], 0.059, CIEL, 0, bord=0.016)
        m.bague(a - 2.67 + 0.059, 0.118, 0, centre=X * 2.67 + Z * 5.48, arc=(0, pi * 0.5), n=18)
        m.ruban([X * 2.67 + Z * b, X * 0.65 + Z * b], 0.059, CIEL, 0, bord=0.016)
    for j in range(5):
        c = X * 3.59 + Z * (1.73 + 0.83 * j)
        m.eclat(c, pi * 0.5, 0.16, 0.093, CLAIR, 2, LAITON)
    heure(o, g.point(x, z + 6.4), 0.668, CIEL, 9)


def meridien(o, q):
    """Quatre pendants de constellations autour de l'armillaire du vestibule."""
    for i in range(4):
        direction = radial(pi * 0.25 + i * pi * 0.5)
        u = Y.cross(direction)
        palette = ("7ccbc9", "edaf67", "889feb", "f9d373")
        ton = palette[i]
        nuancier = (("d59242", "4b95ab"), ("4168ac", "7bb9c6"), ("ad5e51", "e4aa71"), ("406988", "aed1bb"))[i]
        centre = q + direction * 4.24 + Y * 3.196
        a = centre - u * 1.382 + Y * 0.414
        b = centre + u * 1.382 + Y * 0.414
        feston(o, a, b, 0.194, nuancier[0], OR, frange=0.258, ondes=4, motifs=6)
        for t in (a, b):
            attache(o, t, 4.27, OR, r=0.054)
            o.fut(t - Y * 0.231, t, 0.143, 0.121, NUIT, ÉMAIL, 9)
            tulipe(o, t - Y * 0.83, ton, OR, k=1.48)
        # Règle de lecture en métal, suspendue devant chaque drapé.
        points = []
        constellations = (
            ((-1, 0.04), (-0.58, -0.32), (-0.173, -0.13), (0.36, -0.35), (0.839, 0.019)),
            ((-0.861, -0.29), (-0.57, 0.081), (0.104, -0.331), (0.564, 0.073), (0.982, -0.17)),
            ((-0.89, -0.21), (-0.39, -0.06), (-0.239, -0.398), (0.52, -0.216), (0.976, -0.18)),
            ((-0.957, -0.038), (-0.457, -0.125), (0.194, 0.041), (0.589, -0.392), (1.019, -0.084)),
        )
        for j, (x, y) in enumerate(constellations[i]):
            c = centre + u * x + Y * y - direction * 0.196
            points.append(c)
            o.boule(c, (0.063, 0.063, 0.063), nuancier[1] if j % 2 else ton, GRAVURE, 7, 4)
        for a, b in zip(points, points[1:]):
            o.fut(a, b, 0.016, 0.016, CLAIR, LAITON, 6)
        for c in (points[0], points[-1]):
            o.poutre(c, c + direction * 0.198 + Y * (3.52 - c.y), 0.036, BRONZE, FER)
        # L'alignement peut aussi se lire au sol depuis le côté opposé.
        m = Marqueterie(o, q + Y * 0.015, OR)
        a = pi * 0.25 + i * pi * 0.5
        m.bague(4.024, 0.103, 1, arc=(a - 0.611, a + 0.611), n=21, ton=nuancier[0], mat=ÉMAIL)
        m.bague(4.069, 0.029, 1, arc=(a - 0.622, a + 0.622), n=21)
        for j in range(9):
            b = a + (j - 4) * 0.127
            m.eclat(radial(b) * 3.842, b, 0.188 if j % 2 else 0.122, 0.076, ton if j % 2 else OR, 2)


def repos(g, o):
    q = g.point(0, 44)
    for s in (-1, 1):
        p = q + Z * (3.708 * s) + Y * 3.764
        b = p + X * 3.141
        a = p - X * 3.141
        for t in (a, b):
            attache(o, t, 4.275, OR, r=0.047)
            o.fut(t - Y * 0.061, t + Y * 0.152, 0.183, 0.142, OR, LAITON, 9)
        feston(o, a, b, 0.385, "983340" if s > 0 else "325590", OR, frange=0.391, ondes=6, motifs=8)
        m = q + X * (3.703 * s)
        for k in (-1, 1):
            t = m + Z * (k * 2.661) + Y * 3.58
            attache(o, t, 4.289, OR, r=0.049)
            larme(o, t - Y * 0.684, 0.684, CIEL, CLAIR, BRONZE)
    # Rappeler les passepoils des banquettes sur le pourtour du panneau.
    m = Marqueterie(o, q + Y * 0.012, OR)
    for j in range(8):
        a = j * pi / 4
        m.bague(
            3.616,
            0.203,
            1,
            arc=(a + 0.011, a + pi / 4 - 0.011),
            n=10,
            ton="6c373d" if j % 2 else NUIT,
            mat=ÉMAIL,
        )
        m.eclat(radial(a + pi / 8) * 3.521, a + pi * 0.625, 0.268, 0.067, OR, 2, LAITON)


def flancs_de_la_volee(g, o):
    """Le ciel de la rotonde se déroule sur les deux joues de l'escalier."""
    x, debut, fin, _, h, _, largeur = g.p.volees[-1]
    longueur = debut - fin
    for s in (-1, 1):
        n = X * s
        origine = g.point(x, debut) + n * (0.5 * largeur + 0.006)
        a = Marqueterie(o, origine, OR, -Z, Y, n, pas=0.003)

        def local(t, h):
            return -Z * t + Y * h

        # Le rampant disparaît sous le garde-corps. La plinthe revient
        # également sous le palier, jusque dans le fond de la rotonde.
        a.ruban([local(0.21, 0.101), local(longueur + 2.812, 0.101)], 0.071, NUIT, 1, bord=0.02)
        a.ruban(
            [local(1.131, 0.246), local(longueur, h - 0.294), local(longueur + 2.812, h - 0.294)],
            0.051,
            CIEL,
            2,
            bord=0.023,
        )
        for i in range(10):
            t = 1.891 + i * 1.066
            hauteur = min(h, h * t / longueur)
            centre = 0.5 * (hauteur - 0.199)
            ex = 0.452
            ey = centre - 0.347
            if ey <= 0.0:
                a.eclat(local(t, centre), 0, 0.31, 0.081, OR, 4, LAITON)
                continue
            d = local(t, centre)
            sillage = [(-ex, -ey), (ex, -ey), (ex, ey), (0, ey + 0.171), (-ex, ey)]
            pts = [d + local(k, l) for k, l in sillage]
            a.facette(pts, ("183750", "224869", "202b52")[i % 3], 1)
            for p, q in zip(pts, pts[1:] + pts[:1]):
                a.ruban([p, q], 0.014, OR, 3, mat=LAITON, bord=0)
            for k in (-1, 1):
                a.ruban(
                    [d + local(k * 0.36, -ey + 0.04), d + local(k * 0.36, ey - 0.036)], 0.007, CLAIR, 4, bord=0
                )
            if ey < 0.44:
                a.eclat(d, pi / 2, ey * 0.891, 0.214, CIEL, 4)
                continue
            r = 0.288
            a.bague(r, 0.023, 4, n=24, centre=d)
            a.bague(0.188, 0.188, 4, n=21, centre=d, ton="eab564" if s > 0 else "93baca", mat=GRAVURE)
            # De la nouvelle lune à la pleine lune, sens inverse au retour.
            if i < 9:
                a.bague(0.189, 0.189, 5, n=21, centre=d - Z * (s * (i - 2) * 0.051), ton=NUIT, mat=ÉMAIL)
            for k in (-1, 1):
                longueur_du_rayon = (ey - 0.302) * 0.442
                c = d + Y * k * (0.321 + longueur_du_rayon)
                a.eclat(c, pi / 2, longueur_du_rayon, 0.064, OR, 6, LAITON)
                a.eclat(c, pi / 2, longueur_du_rayon * 0.58, 0.032, EAU, 7, ÉMAIL)
        # Extrémité du limon en relief avec un dernier soleil.
        t = longueur + 2.398
        a.ruban([local(t, 0.179), local(t, h - 0.364)], 0.103, "28405a", 2, bord=0.033)
        for k in range(8):
            c = local(t, 0.372 + k * 0.52)
            a.eclat(c, pi * 0.5, 0.197, 0.092, CLAIR if not k % 2 else OR, 5)


def voute_des_heures(g, o):
    """Une étoile à la croisée des directions sans coupole ni caissons."""
    embranchements = {}
    for (x, z), (tx, tz), _ in g.p.trajets:
        for a, b in (((x, z), (tx, tz)), ((tx, tz), (x, z))):
            d = (X * (b[0] - a[0]) + Z * (b[1] - a[1])).normalized()
            embranchements.setdefault(a, []).append(d)
    salles = {(x, z) for x, z, *_ in g.p.pieces}
    for i, ((x, z), directions) in enumerate(embranchements.items()):
        if (x, z) in salles or len(directions) < 2:
            continue
        passage = (x, z) in g.p.axe
        if not passage and len(directions) == 2 and i % 3 == 0:
            continue
        q = g.point(x, z)
        rayon = 1.515 if passage else 1.142
        teinte = ("42768a", "864441", "325377", "696384")[int((x - z) // 44) % 4]
        m = Marqueterie(o, q + Y * 4.209, OR, X, Z, -Y)
        m.bague(rayon, 0.047, 0, n=28)
        m.bague(rayon - 0.142, rayon - 0.142, 0, n=28, ton=NUIT, mat=ÉMAIL)
        m.bague(rayon - 0.219, 0.046, 1, n=28, ton=CIEL, mat=ÉMAIL)
        for j in range(16):
            a = tau * j / 16
            u = m.axe(a)
            m.eclat(u * rayon * 0.486, a, rayon * (0.307 if j % 2 else 0.359), 0.076, teinte if j % 2 else OR, 2)
        for d in directions:
            # La pointe du faisceau prolonge chaque vraie ouverture.
            e = Y.cross(d)
            for s in (-1, 1):
                m.ruban([d * 0.731, d * 1.136 + e * s * 0.247, d * 1.854], 0.021, OR, 3, mat=LAITON, bord=0.009)
        a = q + Y * 4.212
        o.fut(a + Y * 0.043, a - Y * 0.118, 0.451, 0.36, BRONZE, LAITON, 10)
        o.fut(a - Y * 0.106, a - Y * 0.263, 0.284, 0.116, EAU if i % 2 else CLAIR, GRAVURE, 10)
        t = q + Y * (3.174 if passage else 3.416)
        attache(o, t, a.y, OR, r=0.028)
        tulipe(o, t - Y * 0.398, EAU if i % 2 else CLAIR, OR, k=0.974)
        if passage:
            g.eclairer(t - Y * 0.197, "adceef" if i % 2 else "ffd597", 5.36, 1.08)
            heure(o, q, 0.921, teinte, i % 12)


def cadrans_de_paroi(g, o):
    """Flancs libres des galeries. Les profils s'arrêtent aux murs découpés."""
    lieux = g.info["motifs"]
    occupes = [
        (t[0], t[2], 1.51 if cle in ("Lanterne", "Flamme") else 2.371)
        for cle, poses in lieux.items()
        if cle.startswith(("Niche", "Fanion", "Lancette", "Cadran", "Lanterne", "Flamme", "Colonne"))
        for t in poses
    ]
    for i, (a, b, largeur) in enumerate(g.p.trajets):
        principal = i < len(g.p.axe) - 1
        if not principal and i % 4 != 3:
            continue
        u = (X * (b[0] - a[0]) + Z * (b[1] - a[1])).normalized()
        milieu = X * (b[0] + a[0]) * 0.5 + Z * (b[1] + a[1]) * 0.5
        for s in (-1, 1):
            n = Y.cross(u) * s
            for k in (-1, 1):
                q = milieu - n * largeur + u * k * 4.927
                largeur_du_pan = 1.03
                # Le plan est une union de rectangles. Une ouverture ou un
                # retour de salle interdit le panneau sur toute sa largeur.
                test = q - n * 0.12
                if any(
                    x0 - abs(u.x) * largeur_du_pan < test.x < x1 + abs(u.x) * largeur_du_pan
                    and z0 - abs(u.z) * largeur_du_pan < test.z < z1 + abs(u.z) * largeur_du_pan
                    for x0, z0, x1, z1 in g.p.rectangles
                ):
                    continue
                if any((q.x - x) ** 2 + (q.z - z) ** 2 < r * r for x, z, r in occupes):
                    continue
                occupe = (q.x, q.z, 2.38)
                occupes.append(occupe)
                couleur = ("883e41", "287572", "504473", "31537a")[int((q.x + q.z) // 31) % 4]
                haut = q + Y * 1.861
                o.taille_douce(
                    haut + n * 0.044, (1.937, 1.475, 0.143), NUIT, ÉMAIL, (Y.cross(n), Y, n), k=2, coupe=0.113
                )
                m = Marqueterie(o, haut + n * 0.12, OR, u, Y, n, pas=0.0025)
                for hauteur in (-0.616, 0.616):
                    m.ruban([u * f + Y * hauteur for f in (-0.812, 0.812)], 0.016, OR, 1, mat=LAITON, bord=0)
                for t in (-1, 1):
                    m.eclat(u * t * 0.747, pi * 0.5, 0.527, 0.087, couleur, 1)
                    m.eclat(u * t * 0.747, pi * 0.5, 0.341, 0.033, OR, 2, LAITON)
                # Horloge solaire, succession de plans d'émail mat et de verre.
                m.bague(0.523, 0.026, 1, n=32, ton=OR)
                for j in range(12):
                    angle = tau * j / 12 + i * 0.2618
                    v = m.axe(angle)
                    m.eclat(v * 0.437, angle, 0.079, 0.054, OR if j % 3 == 0 else CIEL, 2)
                m.bague(0.334, 0.334, 2, n=20, ton=couleur, mat=ÉMAIL)
                m.bague(0.264, 0.015, 3, n=20, ton=CLAIR, ovale=0.51)
                m.bague(0.256, 0.013, 3, n=20, ton=CLAIR)
                m.eclat(u * 0.0, tau * (i % 12) / 12, 0.254, 0.071, EAU if i % 2 else CLAIR, 4, GRAVURE)
                m.bague(0.071, 0.071, 5, n=10, ton=OR)


def heures(g):
    o = g.art
    arches_du_temps(g, o)
    meridien(o, g.point(0, 132))
    repos(g, o)
    echappee(g, o)
    flancs_de_la_volee(g, o)
    voute_des_heures(g, o)
    cadrans_de_paroi(g, o)
