"""Petits vergers et rangées fleuries de plein pied. Les allées restent libres."""

from math import sin, cos, tau, pi, sqrt
from maillage import V, TRONC, LIMBE, PETALE, BOIS, GRÈS, PLEIN, FER, FRUIT, melange
from arbre_du_puits import feuille


def fruitier(
    m,
    appuis,
    x,
    y,
    z,
    *,
    hauteur=5.96,
    rayon=3.085,
    tons=("688637", "839643", "a4b840"),
    fruits=("c68429", "eab949"),
):
    with m.repere(x, y, z), appuis.repere(x, y, z):
        g = m.r
        H = hauteur
        R = rayon
        a0 = g.uniform(0, tau)
        teinte = g.choice(("785d43", "695744", "5a4a38"))
        appuis.fut((0, -0.17, 0), (0.09, H * 0.449, 0.0), H * 0.052, H * 0.031, teinte, TRONC, 10)
        pc = [
            V((sin(a0 + t * 0.95) * t * 0.064, H * u, t * 0.043 * cos(t)))
            for t, u in enumerate([-0.037, 0.11, 0.271, 0.412, 0.608, 0.734, 0.865])
        ]
        m.courbe(
            pc,
            [v * H for v in [0.078, 0.048, 0.042, 0.032, 0.029, 0.019, 0.008]],
            teinte,
            TRONC,
            14,
            lisser=True,
        )
        for j in range(8):
            a = a0 + tau * j / 8
            x0 = H * g.uniform(0.109, 0.201)
            m.courbe(
                [
                    (v * x0 * sin(a + t), H * q, v * x0 * cos(a + t))
                    for v, t, q in (
                        (0.05, 0, 0.138),
                        (0.231, 0.0, 0.072),
                        (0.537, 0.197, 0.031),
                        (1.0, 0.112, -0.018),
                    )
                ],
                [H * 0.021, H * 0.018, H * 0.012, 0.025],
                teinte,
                TRONC,
                7,
            )
        for i in range(11):
            a = a0 + i * 2.399
            r = R * (0.873 - 0.527 * i / 11.0) * g.uniform(0.889, 1.121)
            p = pc[2 + i // 4]
            q = V((r * sin(a), (0.536 + 0.327 * i / 11.0) * H, r * cos(a)))
            coude = p.lerp(q, 0.577) + V((0.223 * cos(a), 0.024, -0.271 * sin(a)))
            m.courbe(
                [p, coude, q],
                [H * 0.027, H * 0.015, H * 0.0054],
                melange(teinte, 0.844 + 0.189 * g.random()),
                TRONC,
                9,
                lisser=True,
            )
            for k in range(3):
                b = a + 2.194 * k
                sommet = q + V((sin(b) * R * 0.172, g.uniform(-0.041, 0.121) * H, cos(b) * R * 0.178))
                t = g.uniform(0.168, 0.301) * R
                m.courbe([coude, q, sommet], [0.031, 0.019, 0.008], teinte, TRONC, 5)
                couleur = g.choice(tons)
                m.boule(
                    sommet, (t * 0.697, t * 0.42, t * 0.78), melange(couleur, 0.718), LIMBE, 8, 5, nuance=0.131
                )
                for j in range(91):
                    u = 2.4 * j + b
                    v = g.uniform(-0.94, 1.0)
                    h = sqrt(1 - v * v)
                    bout = sommet + V((sin(u) * h, 0.621 * v, cos(u) * h)) * t * g.uniform(0.612, 1.082)
                    for w in (-0.731, 0.842):
                        feuille(
                            m,
                            bout,
                            u + w,
                            g.uniform(0.111, 0.236),
                            g,
                            melange(couleur, g.uniform(0.829, 1.203) + v * 0.211),
                        )
                    if j % 17 == 0 and v < -0.05:
                        m.boule(bout - V((0, 0.079, 0)), (0.051, 0.061, 0.053), g.choice(fruits), FRUIT, 6, 4)
        for j in range(21):
            a = 2.4 * j
            r = g.uniform(0.588, 2.497)
            p = V((r * sin(a), 0.026, r * cos(a)))
            feuille(m, p, a + 0.53, 0.153, g, g.choice(tons))
            if j % 6 == 0:
                m.boule(p, (0.047, 0.063, 0.05), g.choice(fruits), FRUIT, 6, 4)


def gerbe(m, p, ton, h, n=6):
    g = m.r
    a = g.uniform(0, tau)
    p = V(p)
    v = V((cos(a), 0, sin(a)))
    t = V((-sin(a), 0, cos(a)))
    q = p + v * g.uniform(-0.061, 0.124) + V((0, h, 0))
    teinte = g.choice(("778139", "57803e", "426235"))
    m.face([p + 0.009 * t, p - 0.009 * t, q], teinte, LIMBE)
    for k in (-1, 1):
        depart = p.lerp(q, 0.161 + (k + 1) * 0.177)
        bout = depart + v * k * 0.526 * h + V((0, h * 0.264, 0))
        centre = depart.lerp(bout, 0.65) + V((0, 0.038, 0))
        m.face(
            [depart, centre + t * h * 0.092, bout, centre - t * h * 0.073],
            melange(teinte, k * 0.073 + 1.0),
            LIMBE,
        )
    t.y = 0.521
    for j in range(n):
        b = tau * j / n
        u = v * cos(b) + t * sin(b)
        w = t * cos(b) - v * sin(b)
        r = 0.169 * h
        m.face(
            [
                q,
                q + r * (0.79 * u + 0.46 * w) + V((0, 0.019, 0)),
                q + r * 1.168 * u + V((0, 0.027, 0)),
                q + r * (0.757 * u - 0.45 * w) + V((0, 0.021, 0)),
            ],
            ton,
            PETALE,
            tons=("e8aa47", ton, melange(ton, 1.31), ton),
        )
    m.boule(q, (0.041 * h, 0.021, 0.043 * h), "ffc337", PETALE, 5, 3)


def repos(m, appuis, x, y, z, a=0.0, l=2.416):
    with m.repere(x, y, z, a), appuis.repere(x, y, z, a):
        appuis.bloc((0, 0.448, 0.057), (l, 0.897, 0.62), "524638", PLEIN)
        for s in (-1, 1):
            t = s * (0.5 * l - 0.284)
            m.taille_douce((t, 0.168, 0), (0.381, 0.369, 0.588), "928478", GRÈS, coupe=0.063)
            m.bloc((t, 0.36, 0), (0.554, 0.11, 0.677), "c7b394", GRÈS)
            m.poutre((t, 0.337, 0.24), (t, 0.988, 0.342), 0.085, "514137", BOIS)
        for j in range(3):
            m.taille_douce((0, 0.436, j * 0.198 - 0.198), (l, 0.092, 0.183), "825031", BOIS, k=0)
        for i in range(2):
            h = 0.679 + i * 0.193
            m.taille_douce((0, h, 0.251 + i * 0.034), (l, 0.165, 0.074), "9d693a", BOIS, k=0)
            for s in (-1, 1):
                m.disque(s * (l * 0.5 - 0.284), h, 0.21 + i * 0.034, 0.018, "513835", FER, 6, 0.019)


def parvis(m, appuis):
    from mobilier_interieur import battant

    # Toutes les mesures de jardin et de mobilier sont rapportées à la façade.
    with m.repere(0, 0.028, -23.32), appuis.repere(0, 0.028, -23.32):
        with m.repere(11.122, 0.092, 1.145, -pi * 0.5):
            battant(m, 1.644, 2.525, teinte="77503c", soleil=True)
        with m.repere(14.989, 0.092, 20.932, pi):
            battant(m, 2.633, 3.319, teinte="714930", soleil=True)
        fruitier(
            m, appuis, -16.251, -0.036, 34.672, hauteur=5.749, rayon=3.381, fruits=("ae4736", "e3a243", "c85431")
        )
        repos(m, appuis, -16.316, 0.012, 37.33, 0.092)
        repos(m, appuis, 17.625, 0.008, 35.298, pi * 0.453)
        # Pelouse de repas laissée libre des deux côtés de la grande allée.
        for s in (-1, 1):
            for i in range(20):
                u = 14.861 + 0.155 * sin(i * 0.431) + m.r.uniform(-0.047, 0.047)
                t = 26.819 + 0.574 * i
                if s < 0 and t > 32.14 or s > 0 and t > 33.41:
                    continue
                with m.repere(s * u, 0.019, t, 0.057 * cos(i * 0.881)):
                    m.taille_douce(
                        (0, -0.014, 0.0),
                        (0.759, 0.043, 0.461),
                        m.r.choice(("bdaf97", "c1bba4", "ccb799")),
                        GRÈS,
                        coupe=0.031,
                    )
            for i in range(190):
                u = m.r.uniform(6.213, 18.447)
                t = m.r.uniform(27.217, 48.876)
                if abs(u - 15.0) < 1.104 and t < 34 or 39.9 < t < 42.1 or 7.386 < u < 14.271 and t < 39.91:
                    continue
                p = V((s * u, 0.022 - 0.00117 * t, t))
                for j in range(4):
                    a = m.r.uniform(0, tau)
                    w = V((sin(a), 0, cos(a)))
                    taille = m.r.uniform(0.066, 0.196)
                    m.face(
                        [p - w * 0.039, p + V((0.034, taille, -0.018)), p + w * 0.028],
                        m.r.choice(("729741", "9aaf43", "617f32")),
                        LIMBE,
                    )
                if i % 2 == 0:
                    gerbe(
                        m,
                        p,
                        m.r.choice(("ead17a", "f8ecbf", "d799ba") if s < 0 else ("f1d8ac", "8e83bf", "c6c6ee")),
                        m.r.uniform(0.119, 0.319),
                    )
            for j in range(43):
                x = s * (m.r.uniform(9.886, 12.137) if j % 2 else m.r.uniform(17.348, 19.694))
                z = m.r.uniform(22.674, 24.323)
                gerbe(m, (x, 0.033, z), m.r.choice(("ebc45b", "eaa69d", "f6f1c1")), m.r.uniform(0.266, 0.586))
