"""Mare des racines, plateau 002. Repère d'Urbus en mètres, X est, Z sud.

Le plan de sites.cjs donne les 121 sections du platelage, ses deux bois et les
bornes côté rive. Les retours à terre, les assemblages et le mobilier sont des
créations de l'atelier. Les données de tracé restent utilisables sans Blender.
"""

from math import cos, hypot, sin, tau

RACCORDS = ((3567.0, 7022.0, -0.6, 0.8), (3490.0, 7128.0, -0.28, 0.96))
Y_TABLIER = 1.30
DEMI = 1.8
NORD, SUD = 22, 25
_FANAUX = (0, 54, 117)
NOYER = "644437"
LAITON_DOUX = "c99b5b"
FONTE = "364247"
CORDE = "ba9061"
BLANC = "ffffff"


def _v1(j):
    a = -0.21 + j * 0.012
    tx, tz = -91 * sin(a), 63 * cos(a)
    k = hypot(tx, tz)
    return 3470 + 91 * cos(a), 7050 + 63 * sin(a), tx / k, tz / k


def _retour(a, b, u, la, lb):
    """Cubique réglée par les tangentes de la dernière lame et du seuil sec."""
    v = 1 - u

    def coord(i):
        p, r = a[i], b[i]
        q, w = p + a[i + 2] * la, r - b[i + 2] * lb
        return p * v**3 + 3 * q * u * v * v + 3 * w * u * u * v + r * u**3, (q - p) * v * v + 2 * (w - q) * u * v + (
            r - w
        ) * u * u

    x, tx = coord(0)
    z, tz = coord(1)
    k = hypot(tx, tz)
    return x, z, tx / k, tz / k


def _repere(j):
    if j < -0.5:
        return _retour(RACCORDS[0], _v1(-0.5), 1 + (j + 0.5) / NORD, 6.0, 5.4)
    if j > 120.5:
        return _retour(_v1(120.5), RACCORDS[1], (j - 120.5) / SUD, 6.6, 6.7)
    return _v1(j)


def axe():
    """Chemin XZ des deux seuils secs et des milieux des travées, du nord au sud."""
    return [RACCORDS[0][:2], *[_repere(j)[:2] for j in range(-NORD, 121 + SUD)], RACCORDS[1][:2]]


def fanaux():
    """Centres des trois verres XYZ, pour le rythme d'allumage du secteur."""
    verres = []
    for j in _FANAUX:
        x, z, tx, tz = _v1(j)
        verres.append((x + 1.7 * tz, Y_TABLIER + 1.201 + 0.037 * cos(j), z - 1.7 * tx))
    return verres


def _section(j):
    from maillage import V

    x, z, tx, tz = _repere(j)
    # Le bord de rive correspond au -1,70 du dessin, l'autre au +1,90.
    # Les dix centimètres d'asymétrie disparaissent au passage des seuils.
    d = 0.1 * min(1.0, (j + 0.5 + NORD) / NORD, (120.5 + SUD - j) / SUD)
    t, w = V((tx, 0, tz)), V((tz, 0, -tx))
    return V((x, Y_TABLIER, z)) - w * d, t, w


def _tablier(o, c, j, a, b):
    from maillage import BOIS, FER, Y, melange

    p, t, w = a
    q, u, v = b
    chene = "af8059" if j % 4 else "c89d6a"
    if not 0 <= j <= 120:
        chene = "967059" if j % 3 else "bb9167"
    debut = j == -NORD
    fin = j == 120 + SUD
    o.fibres(p + t * (j * 0.359))
    eau, sec = p - w * DEMI, p + w * DEMI
    lac, bois = q - v * DEMI, q + v * DEMI
    # À Z 7 000, un arrondi float32 ramène une rive du bout de lame de
    # 0,1 mm en arrière du plan tangent. La feuillure mord de 3 mm sur la
    # berge, pour que toute la ligne du seuil repose sur le tablier.
    if debut:
        sec, eau = sec - t * 0.003 + w * 0.001, eau - t * 0.003 - w * 0.001
    if fin:
        bois, lac = bois + u * 0.003 + v * 0.001, lac + u * 0.003 - v * 0.001
    h = Y * 0.142
    sol = [sec, eau, lac, bois]
    c.face(sol)
    c.face([r - h for r in reversed(sol)])
    o.face([r - h for r in reversed(sol)], "664d41", BOIS)
    # Une seule peau physique. À l'œil les traits de scie ont deux lèvres et
    # un fond sombre, jamais de jour donnant sur le dessous des planches.
    profils = [(0.0, 0.0 if debut else 0.016), (0.029, 0.0)]
    for f in (1 / 3, 2 / 3):
        profils.extend(((f - 0.018, 0.0), (f, 0.012), (f + 0.018, 0.0)))
    profils.extend(((0.971, 0.0), (1.0, 0.0 if fin else 0.016)))
    ab, cd = sec - Y * profils[0][1], eau - Y * profils[0][1]
    for i, (f, y) in enumerate(profils[1:]):
        ef, gh = sec.lerp(bois, f) - Y * y, eau.lerp(lac, f) - Y * y
        k = 0.94 + 0.112 * cos(j * 5.21 + i * 3.71)
        if i % 3 == 1:
            # Le bord du lac a bu les éclaboussures sur plusieurs lames voisines.
            humide = 0.683 + 0.176 * sin(j * 0.316 + i * 0.083) + 0.061 * cos(j * 0.977)
            teinte = [melange(chene, k * r) for r in (1.0, humide, humide + 0.015, 0.98)]
        else:
            teinte = [melange(chene, 0.57 if i % 3 == 0 else 0.79)] * 4
        o.face([ab, cd, gh, ef], mat=BOIS, tons=teinte)
        # Abouts exposés au clapot plus sombres que du côté de la berge.
        for points, ton in (
            ([ef, ab, sec.lerp(bois, profils[i][0]) - h, sec.lerp(bois, f) - h], "765342"),
            ([cd, gh, eau.lerp(lac, f) - h, eau.lerp(lac, profils[i][0]) - h], "513d37"),
        ):
            o.face(points[::-1], ton, BOIS)
        ab, cd = ef, gh
    for A, B, ferme, contact in (
        (sec, bois, False, True),
        (lac, eau, False, True),
        (eau, sec, debut, debut),
        (bois, lac, fin, fin),
    ):
        pan = [A, B, B - h, A - h]
        if ferme:
            o.face(pan, NOYER, BOIS)
        if contact:
            c.face(pan)
    # Longrine et barre de rive claire du plan. La ligne ne dépasse que de 25 mm.
    o.poutre(p + w * 1.6, q + v * 1.6, 0.049, "d8ad76", BOIS, 0.122)
    if j % 2 == 0:
        for d, y in ((1.6, 0.022), (-1.46, -0.002)):
            clou = (p + q + (w + v) * d) * 0.5 + Y * y
            o.fut(clou, clou + Y * 0.009, 0.036, 0.027, FONTE, FER, n=5)


def _ossature(o, a, b):
    """Deux poutres latérales suivent le rayon de courbure sous le platelage."""
    from maillage import BOIS, Y

    p, _, w = a
    q, _, v = b
    for s in (-1, 1):
        m = p + w * 1.43 * s - Y * 0.24
        n = q + v * 1.43 * s - Y * 0.24
        o.poutre(m, n, 0.211, NOYER, BOIS, 0.19)


def _borne(o, c, p, j, maitre, eau):
    from maillage import BOIS, FER, LAITON, Y, melange

    # Le fût mouillé s'éclaircit vers l'assemblage. Le trait d'humidité reste
    # visible au-dessus de l'eau à Y 0,50, même vu à hauteur de marche.
    n = 9 if maitre else 7
    r = 0.26 if maitre else 0.142 if eau else 0.164
    h = (0.996 if eau else 0.786 if maitre else -0.142) + (0.037 * cos(j) if eau or maitre else 0)
    bas = p - Y * 2.35
    r0 = 1.14 * r
    for y, rayon, ton in (
        (-0.79, 1.08, "363b34"),
        (-0.687, 1.065, "425143"),
        (-0.526, 1.025, "55433a"),
        (h, 1.0, "674934" if maitre else "76503b"),
    ):
        haut = p + Y * y
        o.fut(bas, haut, r0, r * rayon, melange(ton, 1.0 + 0.14 * sin(j * 4.97)), BOIS, n=n, cap=False)
        r0, bas = r * rayon, haut
    c.fut(p - Y * 2.35, p + Y * h, r * 1.12, r, BLANC, n=7, cap=False)
    if not (maitre or eau):
        return
    if maitre:
        # La silhouette de la borne V1 s'évase jusqu'au disque de 0,48 m.
        o.fut(haut - Y * 0.34, haut - Y * 0.22, 0.28, 0.284, FONTE, FER, n=9)
        o.fut(haut - Y * 0.22, haut, 0.274, 0.48, NOYER, BOIS, n=9, cap=False)
        o.fut(haut, haut + Y * 0.064, 0.48, 0.447, "8d663e", LAITON, n=9)
        o.fut(haut + Y * 0.064, haut + Y * 0.112, 0.333, 0.307, LAITON_DOUX, LAITON, n=9)
        o.fut(haut + Y * 0.112, haut + Y * 0.14, 0.16, 0.12, "426869", FER, n=9)
        c.fut(haut - Y * 0.226, haut + Y * 0.107, 0.267, 0.441, BLANC, n=8)
    else:
        o.fut(haut - Y * 0.061, haut + Y * 0.049, 0.16, 0.127, NOYER, BOIS, n=7)
        o.fut(haut - Y * 0.285, haut - Y * 0.197, 0.16, 0.161, FONTE, FER, n=7, cap=False)
        c.fut(haut - Y * 0.071, haut + Y * 0.048, 0.152, 0.127, BLANC, n=7)
        return haut - Y * 0.163


def _amarres(o, c, attaches):
    """Fibres torsadées aux ligatures et flèche variable entre les pieux."""
    from maillage import X, Y, Z

    for k, p in enumerate(attaches):
        if k % 3 == 0:
            noeud = []
            for j in range(19):
                a = tau * j / 9
                noeud.append(p + 0.159 * (cos(a) * X + sin(a) * Z) + Y * (0.0049 * j - 0.041))
            o.courbe(noeud, 0.024, "b89568", n=5)
        if k == 0:
            continue
        a = attaches[k - 1]
        fleche = min(0.34, 0.073 * (p - a).length) * (0.884 + 0.111 * sin(k * 7.7))

        def entre(t):
            return a.lerp(p, t) - Y * (4 * t * (1 - t) * fleche)

        o.courbe([entre(i / 7) for i in range(8)], 0.043, CORDE if k % 4 else "ac8056", n=6, cap=False, lisser=True)
        c.courbe([entre(i / 4) for i in range(5)], 0.046, BLANC, n=4, cap=False)


def _banc(o, c, j):
    """Assise tournée vers la mare, dossier incliné et deux consoles traversantes."""
    from maillage import BOIS, FER, LAITON, Y

    p, t, w = _section(j)
    p += w * 1.397
    axes = w, Y, t

    def q(x, y, z):
        return p + w * x + Y * y + t * z

    for k in (-1, 1):
        for x in (-0.193, 0.193):
            o.bloc(q(x, 0.189, 0.791 * k), (0.095, 0.378, 0.122), NOYER, BOIS, axes)
        o.bloc(q(0, 0.375, 0.791 * k), (0.618, 0.118, 0.142), "75543b", BOIS, axes)
        o.poutre(q(0.208, 0.213, 0.791 * k), q(0.315, 1.046, 0.791 * k), 0.105, "725034", BOIS)
        o.poutre(q(-0.201, 0.119, 0.791 * k), q(0.191, 0.361, 0.791 * k), 0.071, "594338", BOIS)
        o.fut(q(0.315, 1.041, 0.791 * k), q(0.315, 1.08, 0.791 * k), 0.092, 0.069, LAITON_DOUX, LAITON, n=8)
        c.bloc(q(0, 0.212, 0.791 * k), (0.503, 0.424, 0.147), BLANC, axes=axes, dessous=False)
    for k in (-1, 0, 1):
        x = 0.183 * k
        o.bloc(q(x, 0.459, 0), (0.171, 0.068, 2.087), "bf8b5a" if k else "a87749", BOIS, axes)
        for s in (-1, 1):
            o.fut(q(x, 0.492, 0.791 * s), q(x, 0.501, 0.791 * s), 0.024, 0.018, FONTE, FER, n=6)
    c.bloc(q(0, 0.459, 0), (0.54, 0.068, 2.087), BLANC, axes=axes)
    pente = (w - Y * 0.128).normalized()
    adosse = pente, t.cross(pente), t
    for y in (0.707, 0.898):
        o.bloc(
            q(0.197 + (y - 0.707) * 0.128, y, 0), (0.065, 0.17, 2.083), "876044" if j < 60 else "437172", BOIS, adosse
        )
    c.bloc(q(0.21, 0.801, 0), (0.077, 0.39, 2.08), BLANC, axes=adosse)
    for k in range(3):
        x = -0.13 + k * 0.016
        z = 0.247 - 0.045 * k
        for s in (-1, 1):
            o.poutre(q(0.171 + x * 0.127, 0.821 + x * 0.54, 0), q(0.17, 0.811 + x, s * z), 0.026, LAITON_DOUX, LAITON)


def _seau(o, c, j):
    """Seau cerclé, fond sombre et anse rabattue contre la rive de bois."""
    from maillage import BOIS, FER, X, Y, Z

    p, t, w = _section(j)
    p += w * 1.304
    o.fut(p, p + Y * 0.421, 0.184, 0.236, "8e6241", BOIS, n=12, cap=False)
    o.fut(p + Y * 0.422, p + Y * 0.041, 0.215, 0.165, "523e34", BOIS, n=12, cap=False)
    o.fut(p + Y * 0.022, p + Y * 0.041, 0.17, 0.17, NOYER, BOIS, n=12)
    c.fut(p, p + Y * 0.422, 0.184, 0.236, BLANC, n=9, cap=False)
    c.face([p + Y * 0.422 + 0.236 * (Z * cos(k * tau / 9) + X * sin(k * tau / 9)) for k in range(9)])
    for h in (0.064, 0.37):
        r = 0.198 + h * 0.124
        o.fut(p + Y * h, p + Y * (h + 0.034), r, r + 0.004, FONTE, FER, n=12, cap=False)
    bord = []
    for i in range(13):
        a = tau * i / 12
        z = t * cos(a) + w * sin(a)
        bord.append(p + Y * 0.42 + 0.226 * z)
        o.poutre(p + 0.184 * z, p + 0.235 * z + Y * 0.418, 0.01, NOYER, BOIS)
    o.courbe(bord, 0.012, "b78755", n=6, cap=False)
    o.courbe(
        [p + Y * 0.347 + t * 0.25 * cos(i * tau / 24) + (Y * 0.151 + w * 0.225) * sin(i * tau / 24) for i in range(13)],
        0.014,
        "594f43",
        FER,
        n=5,
    )


def _lampe(o, c, j):
    """Petit fanal de cuivre à double toit sur une borne maîtresse."""
    from maillage import CUIVRE, FER, LAMPE, Y

    p, t, w = _section(j)
    p += 1.8 * w + Y * (0.786 + 0.037 * cos(j) + 0.14)
    o.fut(p, p + Y * 0.114, 0.11, 0.187, FONTE, FER, n=6)
    o.fut(p + Y * 0.107, p + Y * 0.442, 0.147, 0.165, "ffc676", LAMPE, n=6)
    for k in range(6):
        a = k * tau / 6
        u = t * cos(a) + w * sin(a)
        o.poutre(p + u * 0.166 + Y * 0.091, p + u * 0.187 + Y * 0.446, 0.023, "714932", CUIVRE)
    o.fut(p + Y * 0.426, p + Y * 0.468, 0.245, 0.238, "33706b", CUIVRE, n=6)
    o.fut(p + Y * 0.468, p + Y * 0.69, 0.217, 0.045, "965f39", CUIVRE, n=6)
    o.fut(p + Y * 0.683, p + Y * 0.737, 0.066, 0.027, LAITON_DOUX, CUIVRE, n=6)
    c.fut(p, p + Y * 0.48, 0.176, 0.206, BLANC, n=6)
    c.fut(p + Y * 0.48, p + Y * 0.711, 0.206, 0.038, BLANC, n=6)


def _glene(o, c, j):
    from maillage import FER, Y

    p, t, w = _section(j)
    p += w * 1.35
    noeud = []
    for i in range(41):
        a = tau * i / 10
        r = 0.103 + i * 0.00435
        noeud.append(
            p
            + (0.98 * w * cos(a) + 1.2 * t * sin(a)) * r
            + Y * (0.025 + max(0.0, min(0.025, (r * cos(a) - 0.11) * 0.4)))
        )
    noeud.extend(
        (
            p + w * 0.246 - t * 0.25 + Y * 0.059,
            p + w * 0.325 - t * 0.58 + Y * 0.183,
            p + w * 0.413 - t * 0.706 + Y * 0.147,
            p + w * 0.375 - t * 0.85 + Y * 0.081,
            p + w * 0.235 - t * 0.982 + Y * 0.061,
        )
    )
    o.courbe(noeud, 0.024, CORDE, n=5)
    b = p + w * 0.32 - t * 0.675
    o.bloc(b + Y * 0.066, (0.113, 0.134, 0.133), FONTE, FER, (w, Y, t))
    o.bloc(b + Y * 0.139, (0.092, 0.07, 0.421), "98653e", FER, (w, Y, t))
    c.bloc(b + Y * 0.086, (0.1, 0.172, 0.31), BLANC, axes=(w, Y, t), dessous=False)


def installer(g):
    """Deux objets visuels pour la mare. Les appuis sont intégrés au secteur appelant."""
    from maillage import BOIS, Y

    o = g.lot("PontonTablier", "Mare")
    cordes = g.lot("PontonAmarres", "Mare")
    c = g.contact if hasattr(g, "contact") else g.appuis
    dernier = _section(-NORD - 0.5)
    for j in range(-NORD, 121 + SUD):
        suivant = _section(j + 0.5)
        _tablier(o, c, j, dernier, suivant)
        dernier = suivant
    entretoises = [-21.0, *[4.5 * i for i in range(-4, 32)], 143.0]
    appuis = [_section(j) for j in entretoises]
    for a, b in zip(appuis, appuis[1:]):
        _ossature(o, a, b)
    attaches = []
    for j, (p, t, w) in zip(entretoises, appuis):
        maitre = 0 <= j <= 120 and j % 9 == 0
        o.bloc(p - Y * 0.411, (3.81, 0.176, 0.236), NOYER, BOIS, (w, Y, t))
        _borne(o, c, p + w * (1.8 if maitre else 1.59), j, maitre, False)
        attaches.append(_borne(o, c, p - w * 1.739, j, False, True))
    _amarres(cordes, c, attaches)
    for j in _FANAUX:
        _lampe(cordes, c, j)
    for j in (22, 85):
        _banc(cordes, c, j)
    _seau(cordes, c, 57)
    _glene(cordes, c, 60)
