"""Salle haute du 002, repère local de tour-20. V1, L022 et L027.

Le diamètre et les deux radiales viennent du plan. Les vingt travées, les
caissons de cuivre patiné et le dessin des incrustations sont propres au projet.
Le niveau ajoute ses galeries aux deux tangentes, sans étendre les dalles.
"""

from math import atan2, cos, pi, sin, tau

from maillage import BLOC, BOIS, CUIVRE, FER, FEU, GRÈS, LAITON, LAMPE, X, Y, Z, ÉMAIL, melange


R = 66.0
PORTE = -atan2(3.0, 4.0)
DEMI = 3.2
LARGE = atan2(DEMI, R)
NORD = 0.0
OR = "dfac62"
BLEU = "9ee6ef"
ONYX = "253344"
CUIR = "753e30"
APPUI = "ffffff"


def _rad(a):
    return X * sin(a) - Z * cos(a)


def _axe(a):
    return X * cos(a) + Z * sin(a)


def _travees():
    """Un pilier par limite de travée. Les accès restent au milieu de deux travées."""
    axes = [PORTE, PORTE / 2] + [j * (tau + PORTE) / 18 for j in range(18)]
    cercle = [axes[-1] - tau] + axes + [PORTE + tau]
    for j, a in enumerate(axes):
        lo, hi = (a + cercle[j]) / 2, (a + cercle[j + 2]) / 2
        if a in (PORTE, NORD):
            # Les deux lèvres tombent sur le plan tangent et non sur sa corde.
            yield j, a, lo, hi, [lo, (lo + a - LARGE) / 2, a - LARGE, a, a + LARGE, (hi + a + LARGE) / 2, hi]
        else:
            yield j, a, lo, hi, [lo, (2 * lo + a) / 3, (lo + 2 * a) / 3, a, (hi + 2 * a) / 3, (hi * 2 + a) / 3, hi]


def _pans(a, angle):
    u = _rad(angle)
    seuil = a in (PORTE, NORD) and abs(angle - a) < LARGE + 1e-8
    bord = _rad(a) * R + _axe(a) * (0 if angle == a else DEMI if angle > a else -DEMI) if seuil else u * R
    return u, bord, seuil


def _enveloppe(g, sol, salle, j, a, angles):
    """Les parements partagent leurs sommets de contour avec la dalle et l'intrados."""
    # Chaque lame de l'étoile est taillée dans le dallage, sans couche superposée.
    pale = "9aa7ad" if j % 2 else "adb5b1"
    for i, (debut, fin) in enumerate(zip(angles, angles[1:])):
        u, p, gauche = _pans(a, debut)
        v, q, droite = _pans(a, fin)
        entree = gauche and droite
        h = 5.0 if entree else 0.0
        accents = a in (PORTE, NORD) and i in (2, 3)
        c = min(i, 5 - i)
        rayons = (6.7, 8.35, 11.3, 18.3, 11.3, 8.35, 6.7)
        bande = (24.3, 27.2, 29.4, 28.2, 29.4, 27.2, 24.3)
        bas = [
            (2.6, "355160", ÉMAIL),
            (2.89, OR, LAITON),
            (4.38, "567680", GRÈS),
            (4.59, "baa073", LAITON),
            ((rayons[i], rayons[i + 1]), "639399" if i % 2 else "b3c2b9", GRÈS),
            ((rayons[i] + 0.40, rayons[i + 1] + 0.40), "e1bd78", LAITON),
            (19.9, "374656", GRÈS),
            (20.3, OR, LAITON),
            (22.8, "748b95", BLOC),
            (23.02, ONYX, FER),
            ((bande[i], bande[i + 1]), "5a717b", GRÈS),
            ((bande[i] + 0.27, bande[i + 1] + 0.27), "cbaf7d", LAITON),
            (41.6, "c0b9a7" if accents else pale, BLOC),
            (42.37, "506b79", GRÈS),
            (42.65, OR, LAITON),
            (48.5, "b2ae9b" if accents else "91a0a9", BLOC),
            (48.98, "526777", GRÈS),
            (54.96, "a2a094" if accents else "75858f", BLOC),
            (55.25, OR, LAITON),
            (56.7, "3d5365", GRÈS),
            (64.27, "b6afa0" if accents else "899ca3", BLOC),
            (None, "918d80" if accents else "526372", GRÈS),
        ]
        b0 = b1 = Y * 0
        for n, (rayon, ton, mat) in enumerate(bas, 1):
            t = rayon
            if isinstance(rayon, tuple):
                rayon, t = rayon
            d, e = (p, q) if rayon is None else (u * rayon, v * t)
            sol.face([b0, b1, e, d] if n > 1 else [b0, e, d], melange(ton, 1.0 + 0.067 * sin(77 * j + 4 * i + n)), mat)
            b0, b1 = d, e
        # Découpe de la physique en couronnes pour ne pas étirer un triangle sur 66 m.
        b0 = b1 = Y * 0
        for rayon in (17.0, 35.0, 52.0, None):
            d, e = (p, q) if rayon is None else (u * rayon, v * rayon)
            g.contact.face([b0, b1, e, d] if rayon != 17 else [b0, e, d])
            b0, b1 = d, e
        # Aucune saillie dans le gabarit tangent. Les deux tympans sont pleins dès 5 m.
        profils = [(h, 0, "677782", GRÈS)]
        if not entree:
            profils += [
                (0.41, 0.19, "3a4d5c", GRÈS),
                (0.61, 0.19, "536278", GRÈS),
                (0.69, 0, OR, LAITON),
                (4.59, 0, "647788" if c != 2 else "526977", BLOC),
                (4.89, 0.1, "334959", GRÈS),
                (5.0, 0, "b8935a", CUIVRE),
            ]
        profils += [
            (9.62, 0, "515c74" if i < 3 else "505c70", GRÈS),
            (9.94, 0.52, "263748", GRÈS),
            (10.06, 0.52, "c09459", CUIVRE),
            (10.48, 0.04, "314759", GRÈS),
            (10.72, 0, "466171", GRÈS),
        ]
        b0, b1 = p + Y * h, q + Y * h
        for y, saillie, ton, mat in profils[1:]:
            d = p - u * (0.0 if gauche and y < 5.0 else saillie) + Y * y
            e = q - v * (0.0 if droite and y < 5.0 else saillie) + Y * y
            salle.face([b0, b1, e, d], ton, mat)
            b0, b1 = d, e
        g.contact.face([p + Y * h, q + Y * h, q + Y * 10.72, p + Y * 10.72])
        # Faux jour opalin et voussure. Le contact suit aussi la retombée sur les chapiteaux.
        b0 = b1 = c0 = c1 = Y * 12.49
        for rayon, y, ton, mat, physique in (
            (4.0, 12.43, "b7e5df", LAMPE, True),
            (4.46, 12.24, OR, LAITON, False),
            (9.32, 12.1, "32828b" if c == 2 else ONYX, ÉMAIL, False),
            (10.2, 12.22, "c8edf6", LAMPE, True),
            (11.2, 12.37, "a97d4b", CUIVRE, False),
            (31.7, 11.83, "4e6679" if c == 2 else "334357", GRÈS, True),
            (32.11, 11.56, OR, LAITON, False),
            (32.94, 11.56, BLEU if c == 2 else "2c404e", LAMPE if c == 2 else FER, True),
            (33.4, 11.81, "967549", CUIVRE, False),
            (47.86, 11.21, "495569" if c == 2 else "35485a", GRÈS, True),
            (50.92, 9.97, "26364d", GRÈS, True),
            (51.57, 9.72, OR, LAITON, False),
            (54.03, 9.72, "354456", GRÈS, True),
            (54.68, 9.97, OR, LAITON, False),
            (56.72, 10.96, "263643", GRÈS, True),
            (None, 10.72, "465867", GRÈS, True),
        ):
            d, e = (p + Y * y, q + Y * y) if rayon is None else (u * rayon + Y * y, v * rayon + Y * y)
            salle.face([b0, d, e, b1] if rayon != 4 else [b0, d, e], ton, mat)
            if physique:
                g.contact.face([c0, d, e, c1] if rayon != 4 else [c0, d, e])
                c0, c1 = d, e
            b0, b1 = d, e


def _facette(o, p, largeur, hauteur, saillie, ton, mat):
    """Losange bombé. Les quatre pans accrochent différemment la lumière rasante."""
    if largeur.cross(hauteur).dot(saillie) < 0:
        largeur = -largeur
    coins = [p - largeur, p - hauteur, p + largeur, p + hauteur]
    for j in range(4):
        o.face([coins[j - 1], coins[j], p + saillie], melange(ton, 1 + 0.13 * sin(3.1 * j + 1.3)), mat)


def _profil(g, o, p, a, profil, n=8):
    """Soubassement et chapiteau sans disques intérieurs sous les bagues."""
    h0, r0, _, _, _ = profil[0]
    h, r = h0, r0
    for y, rayon, ton, mat, appui in profil[1:]:
        o.fut(p + Y * h, p + Y * y, r, rayon, ton, mat, n=n, cap=False, angle=a)
        if appui:
            g.contact.fut(p + Y * h0, p + Y * y, r0, rayon, APPUI, n=n, cap=False, angle=a)
            h0, r0 = y, rayon
        h, r = y, rayon


def _pilier(g, o, a, j):
    p = _rad(a) * 52.8
    pierre = "748394" if j % 2 else "819198"
    _profil(
        g,
        o,
        p,
        pi / 8 - a,
        [
            (0, 1.87, None, None, False),
            (0.24, 1.87, ONYX, GRÈS, True),
            (0.43, 1.72, "ad955f", CUIVRE, False),
            (0.88, 1.72, "516170", GRÈS, True),
            (1.21, 1.4, pierre, GRÈS, True),
            (1.32, 1.4, OR, LAITON, False),
            (1.51, 1.16, "3d5567", GRÈS, True),
            (3.75, 0.975, pierre, GRÈS, False),
            (6.6, 0.93, pierre, GRÈS, True),
            (6.72, 1.13, "37586a", ÉMAIL, False),
            (6.88, 1.13, OR, LAITON, True),
            (7.22, 1.25, ONYX, GRÈS, False),
            (8.35, 1.86, "577780", GRÈS, True),
            (8.64, 1.9, "a68b60", CUIVRE, False),
            (9.07, 2.13, "314150", GRÈS, True),
            (9.22, 2.15, OR, LAITON, False),
            (9.73, 2.3, "425362", GRÈS, True),
            (10.47, 2.42, "516571", GRÈS, True),
        ],
    )
    for k in range(8):
        t = a + k * pi / 4
        u, w = _axe(t), _rad(t)
        _facette(
            o,
            p + w * 1.41 + Y * 7.77,
            u * 0.45,
            Y * 0.75 + w * 0.365,
            w * 0.27,
            OR if k % 2 else "392f36",
            LAITON if k % 2 else FER,
        )
        if k % 2 == 0:
            _facette(o, p + w * 1.02 + Y * 2.15, u * 0.268, Y * 0.61 - w * 0.052, w * 0.094, "446b76", ÉMAIL)
            _facette(o, p + w * 1.11 + Y * 2.15, u * 0.114, Y * 0.27 - w * 0.025, w * 0.061, OR, LAITON)
        if k in (0, 4):
            _facette(o, p + w * 0.862 + Y * 5.42, u * 0.168, Y * 0.88, w * 0.138, BLEU, LAMPE)
    if j % 2 == 0:
        g.eclairer(p * 0.945 + Y * 5.24, BLEU, 14.4, 1.9)


def _frise(o, a, lo, hi):
    """Deux larges crosses noires, avec filet sur la tranche, sur le mur derrière les fûts."""
    # Chaque crosse suit la courbure du mur, depuis le bord jusqu'à l'enroulement.
    for s, bord in ((-1, lo), (1, hi)):
        largeur = abs(bord - a)
        courbe = [(0.995, -1.23), (0.82, -0.6), (0.702, 0.37)]
        for k in range(19):
            t = 0.27 + k * 0.369
            courbe.append((0.432 + (0.268 - 0.0108 * k) * cos(t), (1.78 - 0.078 * k) * sin(t)))
        precedent = None
        for k, (x, y) in enumerate(courbe):
            xl, yl = courbe[max(0, k - 1)]
            xr, yr = courbe[min(len(courbe) - 1, k + 1)]
            t = a + s * x * largeur
            w = _rad(t)
            v = (_axe(t) * (s * largeur * 65 * (xr - xl)) + Y * (yr - yl)).normalized()
            n = w.cross(v)
            b = w * 65.70 + Y * (y + 7.245)
            ep = 0.31 - 0.0103 * k

            # Projeter le pied de chaque bord sur le pan de maçonnerie, côté intérieur.
            def ancre(z):
                angle = atan2(z.x, -z.z)
                local = (angle - a + pi) % tau - pi
                pas = largeur / 3
                pan = min(2, int(abs(local) / pas))
                axe = _rad(a + (1 if local >= 0 else -1) * (pan + 0.5) * pas)
                return z + w * ((R * cos(0.5 * pas) - z.dot(axe)) / w.dot(axe))

            points = [ancre(b - n * ep), b - n * ep, b + n * ep, ancre(b + n * ep)]
            if precedent:
                for m, ton, mat in ((0, "775536", CUIVRE), (1, "232636", FER), (2, "c29962", LAITON)):
                    q = [precedent[m], points[m], points[m + 1], precedent[m + 1]]
                    o.face(q[::-1], ton, mat)
            precedent = points
        _facette(
            o,
            _rad(a + s * 0.432 * largeur) * 65.992 + Y * 7.245,
            _axe(a + s * 0.432 * largeur) * 0.35,
            Y * 0.49,
            -_rad(a) * 0.27,
            OR,
            LAITON,
        )
    u, w = _axe(a), _rad(a)
    for k in (-1, 0, 1):
        p = w * (65.998 - 0.02 * abs(k)) + u * k * 0.89 + Y * (3.28 - 0.37 * abs(k))
        h = 2.21 - 0.56 * abs(k)
        _facette(o, p, -u * 0.35, Y * h, -w * 0.35, ONYX, FER)
        _facette(o, p - w * 0.288, -u * 0.181, Y * (h * 0.795), -w * 0.204, BLEU, LAMPE)


def _brasier(g, o, q, s, u, w):
    _profil(
        g,
        o,
        q,
        0,
        [
            (0, 0.81, None, None, False),
            (0.18, 0.81, ONYX, FER, True),
            (0.28, 0.65, OR, LAITON, False),
            (0.4, 0.63, "6a5360", GRÈS, False),
            (0.62, 0.42, "986240", CUIVRE, True),
            (1.05, 0.34, ONYX, FER, True),
            (1.11, 0.42, OR, LAITON, False),
            (1.56, 0.86, "935736", CUIVRE, True),
            (1.64, 0.868, OR, LAITON, True),
            (1.75, 0.78, ONYX, FER, True),
        ],
        n=12,
    )
    centre = q + Y * 1.748
    g.contact.face([centre + _rad(-k * tau / 12) * 0.78 for k in range(12)])
    o.fut(centre - Y * 0.093, centre, 0.761, 0.761, "f69332", LAMPE, n=12)
    for i in range(8):
        a = tau * i / 8
        b = _rad(a)
        o.courbe(
            [
                q + b * t + Y * y
                for t, y in ((0.356, 0.555), (0.402, 1.119), (0.797, 1.408), (0.95, 1.782), (0.88, 1.89))
            ],
            [0.083, 0.064, 0.06, 0.044, 0.014],
            OR,
            LAITON,
            n=5,
        )
    for i in range(11):
        t = i * 2.4
        b = centre + _rad(t) * (0.52 if i > 3 else 0.22 if i else 0)
        h = 1.48 if i == 0 else 0.7 + 0.39 * cos(3 * s + t)
        biais = u * (0.15 * sin(t) + 0.09 * s) + w * 0.15 * cos(t * 2)
        r = 0.253 if i < 4 else 0.159
        for k in range(5):
            f, suiv = _rad(k * tau / 5), _rad((k + 1) * tau / 5)
            b0 = b - Y * 0.012
            b1 = b + Y * h * 0.41 - biais * 0.62
            b2 = b + Y * h + biais
            o.face(
                [b0 + f * r, b1 + f * r * 0.77, b1 + suiv * r * 0.77, b0 + suiv * r],
                mat=FEU,
                tons=["fff5b4", "ffae32", "ffb337", "fff5b4"],
                vent=[1, 0.72, 0.72, 1],
            )
            o.face(
                [b1 + f * r * 0.77, b2, b1 + suiv * r * 0.77],
                mat=FEU,
                tons=["ff9d26", "d74d1d", "ffb337"],
                vent=[0.72, 0, 0.72],
            )
    g.eclairer(centre + Y * 0.68, "ffa344", 11.6, 5.84, 2.1)


def _vantail(g, o, p, u, w, s):
    """Deux faces lisibles en entrant et au retour. Paumelles côté trumeau."""
    t = (w * 0.898 + u * (s * 0.44)).normalized()
    n = t.cross(Y)
    axes = t, Y, n
    largeur = 3.60

    def q(x, h, d=0):
        return p + x * t + Y * h + n * d

    def bloc(x, h, d, dx, dy, dz, ton, mat=FER):
        o.bloc(q(x, h, d), (dx, dy, dz), ton, mat, axes)

    g.contact.bloc(q(1.8, 2.565), (largeur, 5.13, 0.395), APPUI, axes=axes, dessous=False)
    bloc(1.8, 2.581, 0, largeur, 5.09, 0.29, "633728", BOIS)
    for x in (0.145, largeur - 0.145):
        bloc(x, 2.59, 0, 0.24, 5.08, 0.365, "344052")
    for h in (0.29, 1.15, 2.55, 3.98, 4.87):
        o.fut(q(0, h - 0.235), q(0, h + 0.235), 0.217, 0.217, OR, LAITON, n=10)
        bloc(1.8, h, 0, largeur + 0.04, 0.296, 0.414, ONYX)
        bloc(1.8, h + 0.126, 0, largeur + 0.066, 0.056, 0.432, OR, LAITON)
        for k in (-1, 1):
            for x in (0.26, 0.68, 2.92, 3.34):
                _facette(o, q(x, h - 0.018, k * 0.205), t * 0.104, Y * 0.097, n * k * 0.068, OR, LAITON)
    for k in (-1, 1):
        for h, dy in ((0.73, 0.516), (1.85, 1.052), (3.262, 1.074), (4.42, 0.545)):
            bloc(1.8, h, k * 0.146, 2.96, dy, 0.055, CUIR, BOIS)
            for x in (0.41, 3.19):
                bloc(x, h, k * 0.174, 0.055, dy, 0.052, OR, LAITON)
            _facette(o, q(1.8, h, 0.173 * k), t * 1.21, Y * dy * 0.47, n * 0.095 * k, "ba773e", CUIVRE)
            _facette(o, q(1.8, h, 0.217 * k), t * 0.53, Y * dy * 0.42, n * 0.11 * k, "365469", ÉMAIL)
        # Anneau de tirage réel et patte coudée, sans interaction.
        p0 = q(2.84, 1.79, k * 0.307)
        bloc(2.84, 2.016, k * 0.24, 0.176, 0.21, 0.23, OR, LAITON)
        o.courbe(
            [p0 + t * 0.22 * sin(i * pi / 8) + Y * 0.234 * cos(i * pi / 8) for i in range(17)],
            0.034,
            OR,
            LAITON,
            n=6,
            cap=False,
        )


def _portail(g, o, a, lo, hi):
    entree = a == PORTE
    u, w = _axe(a), -_rad(a)

    def p(x, y, d):
        return u * x + Y * y + w * (d - R)

    def fond(x):
        # Continuité des jambages sur le premier pan droit de l'enceinte.
        t = ((a - lo if x < 0 else hi - a) + LARGE) * 0.5
        return max(0.0, abs(x) - DEMI) * (R - R * cos(t)) / (R * sin(t) - DEMI)

    # Le même profil descend jusqu'à la dalle. Réserve de 5 m sous l'arc.
    metal = OR if entree else "aac4cc"
    lueur = "ffd58a" if entree else BLEU
    avance = 1.0 if entree else 0.75
    hauteur = 3.21 if entree else 2.26
    profil = [
        (0.0, 0.0, ONYX, GRÈS),
        (0.0, 1.23, "4f6070", GRÈS),
        (0.09, 1.36, metal, LAITON),
        (0.26, 1.36, "8f764e" if entree else "688698", GRÈS),
        (0.36, 1.19, ONYX, FER),
        (0.457, 1.19, lueur, LAMPE),
        (0.59, 1.46, metal, CUIVRE),
        (0.796, 1.53, "627c84", GRÈS),
        (1.51, 1.29, "57667a", BLOC),
        (1.65, 1.456, metal, LAITON),
        (1.83, 1.456, "344655", GRÈS),
        (1.98, 1.13, "526579", GRÈS),
        (1.98, 0.0, "394c5d", GRÈS),
    ]
    for s in (-1, 1):
        bas = []
        for i, (r, d, ton, mat) in enumerate(profil):
            x = s * (DEMI + r)
            b = p(x, 0.0, avance * d if d else fond(x))
            if i:
                pan = [bas[-1], b, b + Y * 5.0, bas[-1] + Y * 5.0]
                o.face(pan[::s], ton, mat)
                g.contact.face(pan[::s])
            bas.append(b)
        for y in (0.31, 1.05, 3.945, 4.715):
            o.bloc(p(s * 4.35, y, 1.48 * avance), (1.63, 0.18, 0.28 * avance), metal, LAITON, axes=(u, Y, w))
        _facette(o, p(4.31 * s, 2.515, 1.415 * avance), u * 0.264, Y * 1.357, w * 0.223, metal, LAITON)
        if entree:
            _vantail(g, o, p(s * 3.658, 0, 1.698), u, w, s)
            _brasier(g, o, p(s * 5.687, 0.0, 6.734), s, u, w)
        else:
            g.eclairer(p(4.23 * s, 3.07, 2.68), lueur, 10.6, 2.62)
    precedent = []
    for i in range(29):
        t = pi * (i / 28 - 0.5)
        rang = []
        for k, (r, d, ton, mat) in enumerate(profil):
            x = (DEMI + r) * sin(t)
            q = p(x, 5 + (hauteur + r) * cos(t), d * avance if d else fond(x))
            rang.append(q)
            if not (i and k):
                continue
            pan = [precedent[k - 1], rang[k - 1], q, precedent[k]]
            o.face(pan, melange(ton, 1.0 + 0.135 * cos(i * 2.7)) if mat == BLOC else ton, mat)
            if k in (1, 2, 7, 10, 12):
                j = {1: 0, 2: 1, 7: 2, 10: 7, 12: 10}[k]
                g.contact.face([precedent[j], rang[j], q, precedent[k]])
        if i % 2 == 0 and 0 < i < 28:
            _facette(
                o,
                p((DEMI + 1.155) * sin(t), 5 + (hauteur + 1.155) * cos(t), 1.405 * avance),
                (u * cos(t) - Y * sin(t)) * 0.242,
                (u * sin(t) + Y * cos(t)) * 0.403,
                w * 0.21,
                metal,
                LAITON,
            )
        precedent = rang
    # Motif ouvert à deux pointes, gravé sous la clé. Sa lecture guide le retour.
    _facette(o, p(0, 5 + 0.596 * hauteur, 0.028), u * 1.84, Y * (hauteur * 0.346), w * 0.48, ONYX, FER)
    _facette(o, p(0, 5 + 0.596 * hauteur, 0.46), u * 0.553, Y * (hauteur * 0.253), w * 0.329, lueur, LAMPE)
    for s in (-1, 1):
        o.courbe(
            [
                p(x * s, 5 + hauteur * y, d)
                for x, y, d in (
                    (0.32, 0.41, 0.42),
                    (0.862, 0.318, 0.398),
                    (1.54, 0.375, 0.327),
                    (2.02, 0.531, 0.281),
                    (2.21, 0.684, 0.195),
                )
            ],
            [0.23, 0.257, 0.197, 0.107, 0.013],
            metal,
            LAITON,
            n=7,
        )


def installer(g):
    """Seule la grande salle de tour-20. Les couloirs s'arrêtent aux deux plans tangents."""
    assert g.p.n == 20
    sol = g.lot("AreneDallage")
    salle = g.lot("AreneRotonde")
    piliers = g.lot("AreneColonnade")
    battants = g.lot("ArenePortails")
    for j, a, lo, hi, angles in _travees():
        _enveloppe(g, sol, salle, j, a, angles)
        _pilier(g, piliers, lo, j)
        if a in (PORTE, NORD):
            _portail(g, battants, a, lo, hi)
        else:
            _frise(salle, a, lo, hi)
        if j % 2 == 0:
            g.eclairer(_rad(a) * 32.5 + Y * 9.61, "c0e0ec", 20.8, 2.24)
    g.eclairer(Y * 10.61, "ffebc1", 27.6, 3.48)
