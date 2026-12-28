"""Lisières des passages. Deux biotopes de falaise et les fûts des ruines."""

from math import cos, sin, tau, pi
from random import Random

from botanique import limbe
from ensembles_blender import radial
from maillage import Y, ROC, GRÈS, CUIVRE, ÉMAIL, MOUSSE, PETALE, TRONC, melange

PIERRE = "d4c397"
BRONZE = "b48953"
VERT = "487867"


def pampre(o, r, p, u, v, longueur, teintes, grappe=None):
    """Tiges retombantes. Grappe courte à l'aisselle des feuilles hautes."""
    n = max(7, round(longueur * 7.3))
    points = []
    phase = r.random() * tau
    for i in range(n + 1):
        t = i / n
        q = (
            p
            + u * (0.221 * sin(phase + 4.6 * t) * t)
            + v * (0.251 * sin(pi * 0.73 * t) + t * 0.046)
            - Y * (longueur * t)
        )
        points.append(q)
    o.courbe(points, [0.037 * (1.0 - 0.933 * j / n) for j in range(n + 1)], "594629", TRONC, 5)
    for i, t in enumerate(points[1:]):
        if i % 7 == 6:
            continue
        k = 1.0 - 0.59 * i / n
        for sign in (-1, 1):
            if r.random() > 0.871:
                continue
            d = (
                (u * sign * r.uniform(0.491, 1.08) + v * r.uniform(0.198, 0.722) - Y * r.uniform(0.41, 1.04))
                * r.uniform(0.225, 0.384)
                * k
            )
            limbe(
                o,
                t,
                d,
                v + Y * 0.347,
                d.length * 0.361,
                melange(r.choice(teintes), 0.744 + i / n * 0.446),
                "coeur",
                0,
            )
        if grappe and i in (0, 3) and i + 4 < n:
            u0 = t + v * 0.262 - Y * 0.19
            o.courbe([t, u0, u0 - Y * 0.531], (0.014, 0.011, 0.004), "6c8b49", TRONC, 4)
            for j in range(10):
                a = j * 2.39
                w = 0.072 - 0.004 * j
                q = u0 + (u * cos(a) + v * sin(a)) * w * 0.713 - Y * j * 0.053
                t = u0 - Y * j * 0.053
                o.fut(t, q, 0.012, 0.008, "7a833e", TRONC, n=4)
                for k in range(5):
                    b = a + k * tau / 5
                    aile = (u * cos(b) + v * sin(b)) * w
                    pli = (v * cos(b) - u * sin(b)) * w * 0.47
                    sommet = q + aile * 0.69 - Y * w * 0.173
                    bout = q + aile * 0.853 - Y * w * 1.358
                    ton = melange(grappe, 0.773 + 0.048 * j + 0.117 * cos(k * 1.6))
                    o.face([q, sommet - pli, bout, sommet + pli], ton, PETALE)
                    o.face([sommet - pli, bout, q - Y * w * 0.493], melange(ton, 0.773), PETALE)


def lisiere(o, p, u, v, h, haut, ancrer):
    """Les attaches suivent la peau du relief. Le débouché du sentier reste libre."""
    r = Random(4718 if haut else 4749)
    teintes = ("788343", "93a362", "617c4a", "909446") if haut else ("376544", "50743a", "739440", "53934c")
    for j in range(27):
        b = pi * (j + r.uniform(0.1, 0.91)) / 27
        x = cos(b) * r.uniform(4.93, 6.51)
        y = r.uniform(1.47, 3.114) + sin(b) * (h - 0.531)
        q = p + u * x + v * 0.478 + Y * y
        a = ancrer(q, v, 4.87, 0.056)
        if a is None:
            continue
        longueur = r.uniform(0.473, 1.712) if haut else r.uniform(0.857, 2.658)
        if abs(x) < 3.0:
            longueur = min(longueur, y - 3.348)
        # Diaclases sombres entourées d'ourlets de mousse. Ni tapis vertical,
        # ni branches suspendues à la verticale d'un interstice dans le relief.
        w = r.uniform(0.253, 0.684)
        teinte = r.choice(teintes)
        o.boule(a, (w * 0.817, 0.103 + 0.053 * r.random(), w * 0.55), teinte, MOUSSE, n=7, etages=3)
        for k in range(11):
            a0 = k * 2.39
            q0 = (
                a + u * (cos(a0) * w * 0.67) + v * (0.126 + w * 0.21 * sin(a0)) + Y * (0.089 * sin(3.17 * a0))
            )
            rayon = w * (0.217 + 0.091 * cos(k * 2.71))
            o.boule(
                q0,
                (rayon, rayon * 0.666, rayon * 0.91),
                melange(teinte, 0.95 + 0.17 * sin(a0)),
                MOUSSE,
                n=6,
                etages=3,
            )
        for k in range(7):
            t = a + radial(k * 2.4) * r.uniform(0.05, 0.126) + Y * 0.046
            d = (u * cos(k * 2.4) + v * (0.7 + sin(k * 2.4)) + Y * r.uniform(0.312, 1.112)) * r.uniform(
                0.194, 0.41
            )
            limbe(o, t, d, u + Y * 0.4, d.length * 0.16, r.choice(teintes), "ovale", 0)
        if j % 3 or abs(x) > 3.92:
            pampre(
                o,
                r,
                a + v * w * 0.429,
                u,
                v,
                longueur,
                teintes,
                None if j % 4 else ("d2a571" if haut else "9185c3"),
            )
        if j % 3 != 2:
            pampre(o, r, a - u * w * 0.393 + v * w * 0.434, u, v, longueur * 0.543, teintes)
        if j % 2 == 1 or abs(x) < 3.15:
            continue
        pts = [a]
        for k in range(1, 11):
            a0 = ancrer(q + u * (sin(k * 0.56) * 0.287) - Y * (k * 0.302), v, 4.73, 0.019)
            if a0 is None or (pts[-1] - a0).length > 0.791:
                break
            pts.append(a0 + v * 0.063)
        if len(pts) > 2:
            segments = [pts[0]]
            for q1, q2 in zip(pts, pts[1:]):
                segments.extend((q1.lerp(q2, 0.27), q1.lerp(q2, 0.73)))
            segments.append(pts[-1] - v * 0.126)
            o.courbe(
                segments,
                [0.068 * (1 - i / len(segments)) for i in range(len(segments))],
                "936944",
                TRONC,
                7,
                lisser=True,
            )
            for i in range(2, len(segments) - 2, 3):
                t = segments[i]
                pour = segments[i + 2] + u * (0.24 * cos(i * 2.6)) + v * 0.062
                o.courbe(
                    [t, t.lerp(pour, 0.47) + v * 0.085, pour], [0.032, 0.023, 0.006], "997241", TRONC, n=5
                )
                for k in range(4):
                    d = (u * cos(k * 2.4) + v * (0.52 + sin(k * 2.4)) - Y * 0.852) * 0.159
                    limbe(o, pour, d, Y + v * 0.49, d.length * 0.282, teintes[(i + k) % 4], "coeur", 0)
    for s in (-1, 1):
        for j in range(8):
            w = r.uniform(0.117, 0.44)
            a = p + u * s * r.uniform(3.43, 5.132) + v * r.uniform(0.318, 3.029)
            o.boule(a, (w, w * 0.812, w * 1.044), r.choice(("80786d", "65625f", "544f49")), ROC, n=8)
            if j % 2:
                continue
            for k in range(6):
                d = (u * cos(k * 2.4) + v * sin(k * 2.4) + Y * r.uniform(0.6, 2.17)) * r.uniform(0.12, 0.238)
                limbe(o, a + Y * w * 0.634, d, u + Y * 0.55, d.length * 0.218, r.choice(teintes), "ovale", 0)


def tambour(o, p, h, a):
    """Incrustations usées au-dessus du parvis. Le fût descend sur son socle."""
    r = Random(883 + round(26 * h) + round(a * 7))
    n = 14
    for y, rayon, dy, c, mat in [
        (0.639, 1.964, 0.073, PIERRE, GRÈS),
        (0.838, 1.86, 0.066, VERT, ÉMAIL),
        (1.142, 1.683, 0.045, BRONZE, CUIVRE),
        (1.304, 1.431, 0.166, "80866f", GRÈS),
        (1.413, 1.447, 0.066, BRONZE, CUIVRE),
        (1.675, 1.462, 0.407, VERT, ÉMAIL),
        (1.889, 1.455, 0.066, BRONZE, CUIVRE),
        (1.988, 1.421, 0.131, PIERRE, GRÈS),
    ]:
        o.fut(p + Y * (y - dy * 0.5), p + Y * (y + dy * 0.5), rayon, rayon - 0.014, c, mat, n, angle=a)
    for k in range(n):
        angle = tau * (k + 0.5) / n + a
        u = radial(angle)
        v = u.cross(Y)
        t = p + u * 1.423 + Y * 1.668
        c = melange(PIERRE, r.uniform(0.79, 1.17))
        if k % 6:
            o.face([t - v * 0.26, t + Y * 0.173, t + v * 0.26, t - Y * 0.173], c, GRÈS)
            t += u * 0.012
            o.face([t - v * 0.153, t + Y * 0.112, t + v * 0.153, t - Y * 0.112], BRONZE, CUIVRE)
            o.boule(t, (0.043, 0.056, 0.043), VERT, ÉMAIL, n=6, etages=3)
        if k % 2 == 0:
            t = p + u * (1.343 - h * 0.041) + Y * (h - 0.096)
            teintes = ("688445", "98a957", "638847", "557441")
            pampre(
                o,
                r,
                t,
                v,
                u,
                min(h - 1.383, r.uniform(1.432, 4.724)),
                teintes,
                "b28ec4" if k % 3 == 0 else None,
            )
            for j in range(6):
                q = t + v * r.uniform(-0.135, 0.135)
                d = (
                    v * cos(j * 2.43) + u * (0.498 + sin(j * 2.43)) + Y * r.uniform(0.462, 1.018)
                ) * r.uniform(0.147, 0.334)
                limbe(o, q, d, Y + v * 0.45, d.length * 0.281, r.choice(teintes), "coeur", 0)
    for k in range(4):
        u = radial(k * pi / 2 + a)
        v = u.cross(Y)
        for j in range(6):
            q = p + u * 1.959 + v * ((j - 2.5) * 0.622) + Y * 0.287
            o.face(
                [
                    q - Y * 0.182 - v * 0.276,
                    q + Y * 0.182 - v * 0.276,
                    q + Y * 0.182 + v * 0.276,
                    q - Y * 0.182 + v * 0.276,
                ],
                "968667",
                GRÈS,
            )
            t = q + u * 0.026
            o.face(
                [
                    t - Y * 0.145 - v * 0.249,
                    t + Y * 0.145 - v * 0.249,
                    t + Y * 0.145 + v * 0.249,
                    t - Y * 0.145 + v * 0.249,
                ],
                "c4b391",
                GRÈS,
            )
            if j % 2 == 1:
                t += u * 0.012
                o.face([t + Y * 0.104, t + v * 0.188, t - Y * 0.104, t - v * 0.188], VERT, ÉMAIL)
        t = p + u * 1.672 + Y * 0.727 + v * r.choice((-1, 1)) * 1.384
        o.boule(t, (0.373, 0.117, 0.361), "70813f", MOUSSE, 9, 4)
        for j in range(6):
            u0 = radial(2.4 * j)
            limbe(
                o, t, (u0 + Y * 0.692) * r.uniform(0.215, 0.416), Y + v * 0.147, 0.087, "638144", "coeur", 0
            )
