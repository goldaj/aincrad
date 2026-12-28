"""Décor en relief de l'horlogerie et des lanternes de la Cité, à l'échelle de la rue."""

from math import cos, sin, tau

from maillage import BOIS, FER, LAITON, ÉMAIL
from bati_formes import BRONZE, CHENE, FER_NOIR, OR
from bati_relief import cabochon, palmette


def moulure(m, centre, n, depart, profil):
    """Révolution dans le plan XY. Chaque bande a son métal et sa pente propres.

    Le chemin va du dos au bord puis revient vers l'axe. Les normales
    tournent avec le profil, en conservant ses ruptures entre deux filets.
    """
    x, y, z = centre
    axes = [(cos(tau * i / n), sin(tau * i / n)) for i in range(n)]
    r0, h0 = depart
    avant = [(x + u * r0, y + v * r0, z + h0) for u, v in axes]
    for r, h, ton, mat in profil:
        apres = [(x + u * r, y + v * r, z + h) for u, v in axes]
        d = ((h - h0) ** 2 + (r - r0) ** 2) ** 0.5
        a, b = (h - h0) / d, (r0 - r) / d
        normales = [(u * a, v * a, b) for u, v in axes]
        for j in range(n):
            i = j - 1
            m.face(
                [avant[i], avant[j], apres[j], apres[i]],
                ton,
                mat,
                normales=[normales[k] for k in (i, j, j, i)],
            )
        r0, h0, avant = r, h, apres


def _heures(m, r, h):
    # Petite fonte romaine du cadran. Le bas des lettres regarde le pivot.
    traits = {
        "I": ((0, -1, 0, 1),),
        "V": ((-0.61, 1, 0, -1), (0, -1, 0.61, 1)),
        "X": ((-0.61, 1, 0.61, -1), (-0.61, -1, 0.61, 1)),
    }
    for i, texte in enumerate(("XII", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI")):
        a = i * tau / 12
        c, s = cos(a), sin(a)

        def point(u, v):
            return (r * (c * u + s * v), r * (c * v - s * u), h)

        # Transferts d'émail mat sur le même support que la piste des minutes.
        u0 = -0.5 * sum(0.053 if t == "I" else 0.119 for t in texte)
        for t in texte:
            w = 0.053 if t == "I" else 0.119
            for u, v, p, q in traits[t]:
                a, b = u0 + 0.5 * w + 0.062 * u, u0 + 0.5 * w + 0.062 * p
                bas, k = 0.617 + 0.078 * v, 0.617 + 0.078 * q
                if bas > k:
                    a, b, bas, k = b, a, k, bas
                m.face(
                    [point(a - 0.012, bas), point(a + 0.012, bas), point(b + 0.012, k), point(b - 0.012, k)],
                    "f8eaca",
                    ÉMAIL,
                )
            u0 += w
        for j in range(-2, 3):
            a = (5 * i + j) * tau / 60
            c, s = cos(a), sin(a)
            u, bas = (0.007, 0.766) if j else (0.016, 0.732)
            m.face([point(-u, bas), point(u, bas), point(u, 0.817), point(-u, 0.817)], "f1cd7a", LAITON)


def _aiguille(m, a, longueur, largeur, r, h):
    c, s = cos(a), sin(a)

    def pt(x, y, z=0):
        return ((x * c - y * s) * r, (x * s + y * c) * r, (h + z) * r)

    # La lame forme deux biseaux autour de la nervure et se resserre au col.
    gauche = [
        pt(-0.218, 0),
        pt(-0.157, -0.043),
        pt(-0.095, -0.016),
        pt(0.084, -largeur * 0.68),
        pt(longueur * 0.61, -largeur * 0.57),
        pt(longueur * 0.74, -largeur),
        pt(longueur, 0),
    ]
    droite = [
        pt(-0.218, 0),
        pt(-0.157, 0.043),
        pt(-0.095, 0.016),
        pt(0.084, largeur * 0.68),
        pt(longueur * 0.61, largeur * 0.57),
        pt(longueur * 0.74, largeur),
        pt(longueur, 0),
    ]
    milieu = [
        gauche[0],
        pt(-0.157, 0, 0.016),
        pt(-0.095, 0, 0.009),
        pt(0.084, 0, 0.016),
        pt(longueur * 0.61, 0, 0.018),
        pt(longueur * 0.74, 0, 0.024),
        gauche[-1],
    ]
    for i in range(6):
        j = i + 1
        g = [gauche[i], gauche[j], milieu[j], milieu[i]]
        d = [milieu[i], milieu[j], droite[j], droite[i]]
        m.face(list(dict.fromkeys(g)), "fce7ac", LAITON)
        m.face(list(dict.fromkeys(d)), "d59338", LAITON)


def cadran(m, x, y, z, r, ton):
    """Trois échelles de montre fixe, de l'enseigne au cadran d'étage."""
    grand = r > 0.9
    proche = m.pres and grand
    n = 64 if proche else (24 if m.pres else 18)
    if r < 0.3:
        ton = "753b33"
    elif 0.35 < r < 0.4:
        ton = "295447"
    with m.repere(x, y, z):
        # Fond fermé, en contact avec le bois. Un jonc d'or poli borde le verre.
        m.disque(0, 0, -0.021 * r, 0.985 * r, BRONZE, LAITON, n, 0.231 * r)
        m.disque(0, 0, 0.132 * r, 0.876 * r, ton, ÉMAIL, n, 0.131 * r)
        formes = [(1.0, 0.112, "895632"), (0.969, 0.167, "e3ac52")]
        if proche:
            formes += [
                (0.959, 0.193, "ffda8b"),
                (0.928, 0.204, "b58444"),
                (0.914, 0.196, "69462b"),
                (0.902, 0.197, "79522d"),
            ]
        formes += [(0.883, 0.219, "fdd990"), (0.852, 0.222, "e6b968"), (0.849, 0.182, "8a592e")]
        if not m.pres:
            formes = [formes[0], formes[2], formes[-1]]
        moulure(m, (0, 0, 0), n, (0.974 * r, -0.074 * r), [(u * r, v * r, t, LAITON) for u, v, t in formes])
        if proche:
            _heures(m, r, 0.201 * r)
            moulure(
                m,
                (0, 0, 0),
                48,
                (0.502 * r, 0.196 * r),
                [(0.498 * r, 0.203 * r, OR, LAITON), (0.485 * r, 0.198 * r, "e1ba7a", LAITON)],
            )
            for j in range(16):
                a = tau * j / 16
                palmette(
                    m,
                    (-0.081 * r * sin(a), 0.081 * r * cos(a), 0.197 * r),
                    (0.359 if j % 2 == 0 else 0.229) * r,
                    0.084 * r,
                    0.009 * r,
                    a,
                    "3f9691" if j % 2 == 0 else "24706e",
                    ÉMAIL,
                )
        else:
            for j in range(12):
                a = tau * j / 12
                u, v = (0.232, 0.103) if j % 3 == 0 else (0.133, 0.06)
                palmette(
                    m,
                    (-(0.805 - u) * r * sin(a), (0.805 - u) * r * cos(a), 0.197 * r),
                    u * r,
                    v * r,
                    0.024 * r,
                    a,
                    "fff0c8",
                    ÉMAIL,
                )
        _aiguille(m, 2.621, 0.509, 0.063, r, 0.215)
        _aiguille(m, 0.712, 0.778, 0.039, r, 0.255)
        m.disque(0, 0, 0.237 * r, 0.079 * r, OR, LAITON, 20 if proche else 12, 0.105 * r)
        cabochon(m, (0, 0, 0.289 * r), 0.052 * r, "663721", LAITON, 12, 0.491)
        if proche:
            for s in (-1, 1):
                for t in (-1, 1):
                    u, v = s * 0.941, t * 0.942
                    palmette(
                        m,
                        (u, v, -0.093),
                        0.204,
                        0.119,
                        0.062,
                        (-s * t) * 0.315 + (tau / 2 if t < 0 else 0),
                        BRONZE,
                    )
                    cabochon(m, (u, v, -0.093), 0.047, OR, LAITON, 10)
                m.bloc((0, 1.175 * s, -0.062), (2.106, 0.084, 0.093), CHENE, BOIS)


def pommette(m, haut, vert):
    """Fleuron tourné de 42,6 cm, avec un globe d'émail dans une coupe en laiton.

    Pas de cône à travers le verre. Les deux lèvres rejoignent les cercles
    extrêmes du globe. Le méridien respecte l'ellipse du dessin d'origine.
    """
    if not m.lisible:
        m.fut((0, haut - 0.085, 0), (0, haut + 0.439, 0), 0.213, 0.018, BRONZE, LAITON, 5)
        return
    n, bandes = (32, 10) if m.pres else (12, 4)
    rayons = [(sin(tau * i / n), cos(tau * i / n)) for i in range(n)]
    r0, h0 = 0.114, -0.208
    precedent = [(r0 * x, haut + h0, r0 * z) for x, z in rayons]

    def normales(a, b):
        d = (a * a + b * b) ** 0.5
        return [(x * a / d, b / d, z * a / d) for x, z in rayons]

    def tour(r, h, ton, mat=LAITON, n0=None, n1=None):
        nonlocal precedent, r0, h0
        points = [(r * x, haut + h, r * z) for x, z in rayons]
        if n0 is None:
            n0 = n1 = normales(h - h0, r0 - r)
        for i in range(n):
            j = i - 1
            m.face(
                [precedent[j], precedent[i], points[i], points[j]],
                ton,
                mat,
                normales=[n0[j], n0[i], n1[i], n1[j]],
            )
        precedent, r0, h0 = points, r, h

    # L'ancienne virole à dix pans coupait le bas de la coupe en festons.
    # Le dessous entre dans le fût et rejoint la coupe sans raccord rapporté.
    tour(0.201, -0.208, BRONZE)
    tour(0.201, -0.124, BRONZE)
    if m.pres:
        tour(0.195, -0.117, "885535")
    tour(0.213, -0.087, OR)
    if m.pres:
        tour(0.207, -0.064, "e0ac60")
        tour(0.189, -0.054, "93633a")
    tour(0.151, 0.015, BRONZE)
    if m.pres:
        tour(0.173, 0.025, OR)
        tour(0.172, 0.041, BRONZE)
    bas, haut_verre = -0.716, 0.982
    tour(0.213 * cos(bas), 0.167 + 0.181 * sin(bas), OR)
    ns = normales(cos(bas) / 0.213, sin(bas) / 0.181)
    for i in range(1, bandes + 1):
        a = bas + (haut_verre - bas) * i / bandes
        nt = normales(cos(a) / 0.213, sin(a) / 0.181)
        tour(0.213 * cos(a), 0.167 + 0.181 * sin(a), vert, ÉMAIL, ns, nt)
        ns = nt
    tour(0.128, 0.328, "dc9b51")
    if m.pres:
        tour(0.128, 0.339, BRONZE)
        tour(0.114, 0.351, OR)
        tour(0.076, 0.362, BRONZE)
    tour(0.033, 0.428, "d4a557")
    tour(0.018, 0.439, OR)
    m.face(precedent, OR, LAITON)


def attaches(m, s, haut):
    """La rivure du tirant traverse les deux joues de la potence."""
    for x, h in ((0.443, -0.187), (0.443, -0.783), (1.168, -0.073), (1.413, -0.036)):
        with m.repere(s * x, haut + h):
            m.disque(0, 0, 0, 0.088, "52443a", LAITON, 16, 0.153)
            for k in (-1, 1):
                with m.repere(a=tau * 0.5 if k < 0 else 0):
                    cabochon(m, (0, 0, 0.076), 0.067, OR if x == 1.413 else BRONZE, LAITON, 8, 0.326)
                    cabochon(m, (0, 0, 0.097), 0.031, FER_NOIR, FER, 8, 0.231)

    # Deux frettes au départ de la volée suivent la pente du bras.
    def extremite(u):
        return s * u, haut - 0.256 + u * 0.245 / 1.567, 0

    for x in (0.238, 0.307):
        m.poutre(extremite(x - 0.017), extremite(x + 0.017), 0.153, BRONZE, LAITON)
    for y in (-0.127, -0.287):
        m.couronne(s * 1.413, haut + y, 0, 0.072, 0.036, OR, LAITON, 10)
