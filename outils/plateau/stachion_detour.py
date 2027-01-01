"""Les abris de la lisière. Boucle publique sur des tréteaux démontables.

Repère lisiere et proposition de lecteurs F016. Le sentier de quatre mètres
aboutit à la clairière. Un atelier de teinture, un observatoire dans un pin
puis une grande tente se succèdent sans jamais imposer une échelle ou un saut.
Les portées, les voiles, le métier à tisser et les couleurs sont inventés.
"""
from math import ceil, cos, hypot, sin, tau
import json
from pathlib import Path
from random import Random

from fabrique_blender import (
    premier_montant,
    Fabrique, point, X, Y, Z, equerre, disque, anneau, pale, cable, lanterne, melange,
    BOIS, TRONC, ÉTOFFE, ÉMAIL, LAITON, FER, TOILE, PLEIN, LIMBE,
)
from relief_jeu import Relief
from karluin_verger import brassee
from stachion_sylve import toupet

CENTRE = (3390., -1440.)
NOYER, CHENE, SAULE, CORD = "593633", "986245", "c4925f", "dbb478"
OR, CUIVRE, FERME, LIN = "ffd07d", "c36c39", "433547", "ffe5bb"
LAQUE, MENTHE, BLEU, ENCRE = "2e7777", "6cb29b", "366178", "243f50"
ROUILLE, GARANCE, CARMIN, CIRE = "c95135", "e47441", "983b4c", "ffbc61"
BAS, HAUT, EST = 13.42, 16.32, 13.70


def p(x, h, z):
    return point(CENTRE[0] + x, h, CENTRE[1] + z)


def sol(r, x, z, enfoncement=0.):
    return p(x, r.hauteur(CENTRE[0] + x, CENTRE[1] + z) - enfoncement, z)


def piquet(r, o, c, t, rayon, ton=CHENE, mat=BOIS):
    """Le pied suit la face exacte du terrain, sans interpolation de carte."""
    a = point(t.x, r.hauteur(t.x, t.z) - .31, t.z)
    if a.y >= t.y:
        raise ValueError(f"Piquet noyé en {a}")
    o.fut(a, t, rayon, rayon * .84, ton, mat, 9)
    c.fut(a, t, rayon, rayon * .84, ton, PLEIN, 8)
    return a


def ligature(o, t, r, ton=CORD):
    for i in (-1, 0, 1):
        disque(o, t + i * Y * .039, Y, r + (.011 if not i else .008), .037, ton, BOIS, 9)


def fanal(g, o, p0, u=X, e=1., chaud=True):
    lanterne(o, p0, u, e, LIN if chaud else "95dfea", FERME)
    g.eclairer(p0 - Y * (.137 * e), CIRE if chaud else "b6edf7", 5.41 * e, 1.821 * e, .024)


def pieu_fanal(g, o, c, r, pied, u, h=3.331, hauteur_sol=False):
    a = pied + Y * h
    if hauteur_sol:
        piquet(r, o, c, a, .129)
    else:
        o.fut(pied, a, .129, .097, CHENE, BOIS, 9)
        c.fut(pied, a, .129, .097, NOYER, PLEIN, 7)
    t = a - Y * .301
    o.poutre(t - u * .307, t + u * .894, .127, NOYER)
    o.poutre(t - Y * .679, t + u * .537, .083, SAULE)
    ligature(o, t, .121)
    ligature(o, t - Y * .736, .125, GARANCE)
    q = t + u * .744
    o.fut(q, q - Y * .349, .023, .023, FERME, FER, 6)
    fanal(g, o, q - Y * .631, Y.cross(u), 1.146)


def lisse(o, d, c, a, b, souple=False):
    v = b - a
    n = max(1, ceil(v.length / 2.31))
    for k in range(n + 1):
        t = a.lerp(b, k / n)
        if not premier_montant(o, t, "lisse_camp"):
            continue
        o.fut(t - Y * .148, t + Y * 1.211, .082, .07, CHENE, BOIS, 8)
        ligature(d, t + Y * .999, .079)
        disque(d, t + Y * 1.215, Y, .078, .041, CUIVRE, LAITON, 8)
    for k in range(n):
        t, q = a.lerp(b, k / n), a.lerp(b, (k + 1) / n)
        for h in (.442, 1.021):
            if souple or h < .5:
                cable(o, t + Y * h, q + Y * h, .083, .037, CORD, 7)
            else:
                o.poutre(t + Y * h, q + Y * h, .103, SAULE)
        d.poutre(t + Y * .19, q + Y * .906, .033, NOYER)
    # Poutres de contact verticales continues entre les deux jambages.
    c.poutre(a + Y * .56, b + Y * .56, 1.123, NOYER, PLEIN, .139)


def plateforme(r, o, d, c, pieux, x0, x1, z0, z1, h, ouvertures, *, jupe=False):
    """Platelage sur deux séries de longerons. Les accès restent dégagés."""
    l, e = x1 - x0, z1 - z0
    q = p((x0 + x1) / 2., h, (z0 + z1) / 2.)
    n = ceil(e / .286)
    c.bloc(q - Y * .147, (l, .294, e), NOYER)
    o.bloc(q - Y * .18, (l - .201, .168, e - .179), NOYER, BOIS)
    for i in range(n):
        a = q + Z * (e * ((i + .5) / n - .5))
        o.bloc(a - Y * .052, (l, .104, e / n - .009), melange(CHENE, 1.068 + .101 * sin(i * 3.59)), BOIS)
        for s in (-1, 1):
            disque(d, a + X * ((l * .5 - .201) * s), Y, .024, .012, FERME, FER, 6)
    axes = []
    for x in (x0 + .383, (x0 + x1) / 2, x1 - .383):
        for z in (z0 + .383, (z0 + z1) / 2, z1 - .383):
            t = p(x, h - .166, z)
            a = piquet(r, o, pieux, t, .177)
            for s in (-1, 1):
                o.poutre(t - Y * .806, t + Z * (.692 * s), .114, SAULE)
            ligature(o, t - Y * .819, .188)
            ligature(d, a + Y * .637, .181, NOYER)
        q0 = p(x, h - .227, z0)
        q1 = p(x, h - .227, z1)
        o.poutre(q0, q1, .224, NOYER)
        axes.append((q0, q1))
    for q0, q1 in zip(axes, axes[1:]):
        for a, b in zip(q0, q1):
            o.poutre(a, b, .214, CHENE)
    # Contreventement des tréteaux hauts. La travée centrale reste libre.
    if not jupe:
        for i in range(2):
            for t, w in zip(axes[i], axes[i + 1]):
                a = t + Z * (.383 if t.z < CENTRE[1] + z0 + .5 else -.383)
                b = w + Z * (.383 if w.z < CENTRE[1] + z0 + .5 else -.383)
                for q0, q1 in ((a, b), (b, a)):
                    b0 = point(q0.x, r.hauteur(q0.x, q0.z) + .43, q0.z)
                    a0 = q1 - Y * .176
                    o.poutre(b0, a0, .142, CHENE)
                    c.poutre(b0, a0, .142, CHENE)
                    if premier_montant(d, b0, 'ligature_pied'):
                        ligature(d, b0, .197, CORD)
    # Chaque côté mémorise une ou plusieurs ouvertures en mètres du plan.
    for i, (debut, fin) in enumerate(((x0, x1), (z0, z1), (x0, x1), (z0, z1))):
        def seuil(t):
            return (p(t, h, z0 + .093), p(x1 - .093, h, t),
                    p(t, h, z1 - .093), p(x0 + .093, h, t))[i]
        x = debut + .093
        for a, b in sorted(ouvertures.get(i, [])) + [(fin - .093, fin)]:
            if a - x > .12:
                lisse(o, d, c, seuil(x), seuil(a), i % 2 == 0)
            x = b
        if jupe:
            a, b = seuil(debut), seuil(fin)
            s = (b - a).normalized()
            n = ceil((fin - debut) / .528)
            for k in range(n):
                t = a.lerp(b, (k + .5) / n)
                h0 = t.y - r.hauteur(t.x, t.z) + .158
                o.bloc(t - Y * (.5 * h0 + .099), ((fin - debut) / n - .01, h0, .106),
                       melange(ENCRE, .98 + .216 * sin(2.31 * k)), BOIS, equerre(s))
            c.bloc((a + b) / 2 - Y * 1.3, (fin - debut, 2.6, .129), NOYER, PLEIN, equerre(s))


def passage(o, d, c, a, b, fleche=.0):
    """Planches, cordages et appui suivent le même profil, palier à palier."""
    v = (b - a).cross(Y).normalized()
    n = 8 if fleche else 1

    def noeud(k):
        t = k / n
        return a.lerp(b, t) - Y * (4 * fleche * t * (1. - t))

    for i in range(n):
        q, r = noeud(i), noeud(i + 1)
        u = (r - q).normalized()
        normale = v.cross(u)
        portee = (q - r).length
        c.face([q - v * 1.2, q + v * 1.2, r + v * 1.2, r - v * 1.2], NOYER)
        nb = ceil(portee / .276)
        for k in range(nb):
            t = q.lerp(r, (k + .5) / nb)
            o.bloc(t - normale * .059, (2.43, .118, portee / nb - .01),
                   melange(SAULE, .924 + .114 * cos(i * 1.147 + k * 2.735)), BOIS, (v, normale, -u))
            for s in (-1, 1):
                disque(d, t + v * (.907 * s), normale, .026, .012, FERME, FER, 7)
        for s in (-1, 1):
            j = v * (s * 1.115)
            x, z = q + j, r + j
            o.poutre(x - Y * .132, z - Y * .132, .154, NOYER)
            if not fleche:
                # Empêcher de se glisser sous une montée trop basse.
                bas_x = point(x.x, min(x.y, z.y) - .662, x.z)
                bas_z = point(z.x, min(x.y, z.y) - .662, z.z)
                c.face([bas_x, bas_z, z, x], NOYER)
                c.face([x, z, bas_z, bas_x], NOYER)
                o.face([bas_x, bas_z, z - Y * .141, x - Y * .141], LAQUE, TOILE)
                for j in range(1, 5):
                    q0 = bas_x.lerp(bas_z, j / 5)
                    q1 = x.lerp(z, j / 5)
                    o.poutre(q0, q1, .113, NOYER)
                    ligature(d, q1 - Y * .275, .097)
                    o.poutre(q1 - Y * .118, bas_x.lerp(bas_z, (j+1)/5), .093, CHENE)
            # Une cloison de contact suit les montants verticaux, y compris
            # sur la pente. La toile de corde résiste aussi au passage bas.
            c.face([x, x + Y * 1.132, z + Y * 1.132, z], NOYER)
            c.face([z, z + Y * 1.132, x + Y * 1.132, x], NOYER)
            for h in (.524, 1.066):
                cable(o, x + Y * h, z + Y * h, .051 if fleche else .086, .045, CORD, 6)
            m = 1 if fleche else 5
            for k in range(m + (i == n - 1)):
                t = x.lerp(z, k / m)
                if not premier_montant(o, t, "passage"):
                    continue
                o.fut(t - Y * .146, t + Y * 1.16, .063, .059, NOYER, BOIS, 8)
                for h in (.208, 1.036):
                    ligature(d, t + Y * h, .073, GARANCE if h < .3 else CORD)
            if fleche:
                d.poutre(x + Y * .191, z + Y * 1.034, .032, CHENE)
                d.poutre(z + Y * .191, x + Y * 1.034, .032, CHENE)


def cloche(g, o, d, c, r, a, u, rayon, couleurs, *, haut=False):
    """Toile démontable à huit pans. Les coutures convergent au lanterneau.

    Les sommets, les perches et le bord de chaque lé partagent les mêmes
    points d'ancrage. La flèche est nulle sur ces coutures.
    """
    t1, t2, bord = couleurs
    def arc(k):
        ang = tau * (k - .5) / 8.
        return u * cos(ang) + u.cross(Y) * sin(ang)
    def base(v):
        q = a + v * rayon
        if not haut:
            q.y = r.hauteur(q.x, q.z) - .055
        return q
    def haut_mat(k):
        return a + Y * 2.814 + arc(k) * (rayon * .953)
    sommet = a + Y * (2.961 + .612 * rayon)
    for k in range(8):
        ouvert = k == 0 or (haut and k == 6)
        b0, b1 = base(arc(k)), base(arc(k + 1))
        t0, t3 = haut_mat(k), haut_mat(k + 1)
        o.fut(b0 - Y * .043, t0 + Y * .157, .067, .055, SAULE, BOIS, 8)
        c.fut(b0 - Y * .043, t0 + Y * .157, .067, .055, CHENE, PLEIN, 7)
        ligature(d, t0, .079)
        o.fut(t0, sommet, .064, .052, NOYER, BOIS, 7)
        o.fut(t0, t3, .054, .054, CHENE, BOIS, 7)
        # Hors des ouvertures, haubans et sardines tiennent la jupe.
        if not haut and k in (2, 3, 5, 6):
            b = base(arc(k) * 1.43)
            o.fut(b - Y * .13, b + Y * .316, .063, .057, NOYER, BOIS, 6)
            ligature(d, b + Y * .23, .066)
            cable(o, b + Y * .23, t0, .081, .023, CORD, 8)
        def voile(i, j):
            f, h = i / 6, j / 6
            rive = t0.lerp(t3, f)
            chute = sin(f * tau / 2.) * (.147 * (1. - h) + .841 * h * (1. - h))
            return rive.lerp(sommet, .934 * h) - Y * chute
        for i in range(6):
            for j in range(6):
                ton = bord if j in (0, 5) else (t1 if k % 2 else t2)
                if i in (0, 5) and j in (1, 4):
                    ton = OR
                o.face([voile(i, j), voile(i, j + 1), voile(i + 1, j + 1),
                        voile(i + 1, j)], melange(ton, .928 + .059 * cos(i * 2.831)), TOILE)
            q, w = voile(i, 0), voile(i + 1, 0)
            b = (q + w) * .5 - Y * (.229 if i in (2, 3) else .142)
            o.face([q, w, b], t1 if i % 2 else t2, ÉTOFFE)
            if i in (2, 3):
                disque(d, b - Y * .029, Y, .041, .064, OR, LAITON, 6)
        c.face([t0, t3, sommet], t1)
        # Deux pans enroulés libèrent le passage. Ailleurs la toile rejoint
        # la pente au pied de la tente, sans jour sous le dernier ourlet.
        for s in (-1, 1):
            def pan(i, j):
                h = j / 5
                pli = .101 + .09 * (2. * h - 1.) ** 2 if ouvert else .5
                f = .5 + s * (.5 - i / 5 * pli)
                v = arc(k).lerp(arc(k + 1), f)
                q = base(v).lerp(t0.lerp(t3, f), h)
                return q + v * (.085 * sin(2.545 * i + .62 * h) * sin(h * 3.142))
            for i in range(5):
                for j in range(5):
                    ton = bord if j == 0 else t1 if k % 2 else t2
                    if ouvert:
                        ton = OR if i == 4 else bord
                    o.face([pan(i, j), pan(i + 1, j), pan(i + 1, j + 1), pan(i, j + 1)],
                           melange(ton, .926 + .108 * sin(2.16 * i)), ÉTOFFE)
            if ouvert:
                anneau(d, pan(3, 2), (t3 - t0).normalized(), arc(k + .5),
                       .154, .026, CORD, BOIS, 10)
        if not ouvert:
            c.face([b0, b1, t3, t0], t1)
            c.face([t0, t3, b1, b0], t1)
    disque(o, sommet, Y, .445, .178, bord, BOIS, 10)
    o.fut(sommet, sommet + Y * .45, .527, .07, OR, LAITON, 8)
    o.fut(sommet, sommet + Y * 1.37, .054, .04, CHENE, BOIS, 7)
    t = sommet + Y * 1.307
    for i in range(5):
        a0, a1 = t + X * (.299 * i), t + X * (.299 * (i + 1))
        a0 += Z * (.119 * sin(i * 1.922))
        a1 += Z * (.119 * sin((i + 1) * 1.922))
        o.face([a0, a0 - Y * (.49 - i * .092), a1 - Y * (.398 - i * .092), a1],
               OR if i == 1 else bord, ÉTOFFE)
    q = a + Y * 3.013
    o.fut(sommet - Y * .02, q + Y * .251, .018, .018, CORD, BOIS, 6)
    fanal(g, o, q, X, 1.126)


def banc(o, c, q, u, l, e, h, ton=SAULE, r=None):
    v = u.cross(Y)
    t = q + Y * h
    o.bloc(t - Y * .048, (l, .096, e), ton, BOIS, equerre(u))
    c.bloc(q + Y * (h * .5 - .043), (l, h + .086, e), ton, PLEIN, equerre(u))
    for s in (-1, 1):
        a = t + u * ((l * .5 - .116) * s)
        for k in (-1, 1):
            b = a + v * ((e * .5 - .116) * k) - Y * .047
            pied = b - Y * h
            if r:
                pied.y = r.hauteur(pied.x, pied.z) - .067
            o.fut(pied, b, .053, .061, NOYER, BOIS, 8)
        o.poutre(a - v * (e * .5) - Y * .133, a + v * (e * .5) - Y * .133, .092, NOYER)
    return t


def couchage(o, d, c, q, u, ton, r=None):
    v = u.cross(Y)
    t = banc(o, c, q, u, 2.163, .93, .376, CHENE, r)
    o.taille_douce(t + Y * .09, (2.079, .192, .89), LIN, ÉTOFFE, equerre(u), 0, .064)
    o.taille_douce(t - u * .198 + Y * .161, (1.714, .141, .915), ton, ÉTOFFE, equerre(u), 0, .053)
    c.bloc(t + Y * .115, (2.046, .231, .906), ton, PLEIN, equerre(u))
    disque(o, t + u * .837 + Y * .284, v, .155, .769, LIN, ÉTOFFE, 12)
    for s in (-1, 1):
        disque(d, t + u * .837 + Y * .284 + v * (.267 * s), v, .158, .034, GARANCE, ÉTOFFE, 12)
    for i in range(7):
        a = t + u * (.49 - .203 * i) + Y * .235
        for j in (-1, 0, 1):
            disque(d, a + v * (.19 * j), Y, .112 if j == 0 else .083, .009,
                   OR if (i + j) % 2 else CIRE, ÉTOFFE, 4)


def seau(o, d, q, ton=BLEU, e=1.):
    o.fut(q, q + Y * (.487 * e), .264 * e, .311 * e, CHENE, BOIS, 12)
    for h in (.064, .421):
        disque(o, q + Y * (e * h), Y, (.275 + .101 * h) * e, .049 * e, FERME, FER, 12)
    disque(d, q + Y * (.489 * e), Y, .282 * e, .008 * e, ton, ÉMAIL)
    for i in range(12):
        v = X * cos(i * tau / 12) + Z * sin(i * tau / 12)
        d.poutre(q + v * (.265 * e), q + v * (.312 * e) + Y * (.517 * e), .019, NOYER)


def bobine(d, p0, ton, h=.219, r=.082):
    for k in (.014, h - .014):
        disque(d, p0 + Y * k, Y, r + .02, .029, SAULE, BOIS, 10)
    disque(d, p0 + Y * (.5 * h), Y, r, h - .037, ton, ÉTOFFE, 10)
    for k in range(5):
        disque(d, p0 + Y * (h * (.222 + .131 * k)), Y, r + .004, .011,
               melange(ton, 1.26), ÉTOFFE, 10)


def voiles(g, o, d, c):
    """Toit du métier à tisser, ouvert au nord sur les tentes."""
    mats = []
    for x in (-18.457, -14.131, -9.539):
        a = []
        for z in (-3.421, 7.216):
            b = p(x, BAS, z)
            t = b + Y * (5.437 if x == -14.131 else 3.727)
            o.fut(b, t + Y * .482, .156, .105, NOYER, BOIS, 9)
            c.fut(b, t, .156, .105, CHENE, PLEIN, 8)
            ligature(o, b + Y * 1.276, .162)
            ligature(o, t, .156, OR)
            a.append(t)
        mats.append(a)
        cable(o, a[0], a[1], .45, .061, CORD, 11)
    for (a, b), (a1, b1) in zip(mats, mats[1:]):
        def pan(i, j):
            f, h = i / 9., j / 24.
            q = a.lerp(a1, f).lerp(b.lerp(b1, f), h)
            retour = sin(f * tau * .5)
            return q - Y * (1.8 * h * (1. - h) + .238 * retour) + Z * (.339 * retour * (1. - 2 * h))
        for i in range(9):
            for j in range(24):
                ton = GARANCE if j % 4 == 0 else LIN if j % 4 == 1 else LAQUE
                if i == 0:
                    ton = OR
                o.face([pan(i, j), pan(i, j + 1), pan(i + 1, j + 1), pan(i + 1, j)], ton, TOILE)
        for t, w in ((a, a1), (b, b1)):
            o.poutre(t, w, .102, SAULE)
            q = (t + w) * .5
            o.fut(q, q - Y * .752, .02, .02, FERME, FER, 6)
            fanal(g, o, q - Y * 1.013, X, 1.131)
    for x in (-18.457, -9.539):
        for j in range(24):
            q, w = p(x, BAS + 3.727, -3.421), p(x, BAS + 3.727, 7.216)
            def frange(k):
                h = k / 24.
                return q.lerp(w, h) - Y * (1.8 * h * (1. - h))
            u, v = frange(j), frange(j + 1)
            o.face([u, v, (u + v) * .5 - Y * .305], LIN if j % 2 else GARANCE, ÉTOFFE)
        a, b = p(x, BAS + 3.64, -3.421), p(x, BAS + 3.64, 7.216)
        c.face([a, b, b + Y * .22, a + Y * .22], CHENE)


def metier(o, d, c):
    q = p(-17.017, BAS, 1.138)
    c.bloc(q + Y * 1.183, (1.502, 2.366, 3.51), NOYER)
    for s in (-1, 1):
        a = q + Z * (s * 1.612)
        o.poutre(a - X * .672 + Y * .092, a + X * .696 + Y * .092, .166, NOYER)
        o.poutre(a + X * .592, a - X * .427 + Y * 2.502, .163, CHENE)
        o.poutre(a - X * .533, a + Y * 1.654, .136, SAULE)
        ligature(d, a + X * .089 + Y * 1.232, .142)
    a, b = q + X * .412 + Y * .523, q - X * .362 + Y * 2.28
    for t in (a, b):
        disque(o, t, Z, .157, 3.706, SAULE, BOIS, 12)
        for s in (-1, 1):
            disque(d, t + Z * (1.86 * s), Z, .214, .106, CUIVRE, LAITON, 10)
            disque(d, t + Z * (1.94 * s), Z, .071, .096, OR, LAITON, 8)
    u = X * .914 + Y * .402
    a, b = a + u * .153, b + u * .153
    for j in range(44):
        t = Z * ((j - 21.5) * .064)
        d.fut(a + t, b + t, .009, .009, LIN, ÉTOFFE, 5)
    for i in range(11):
        for j in range(6):
            w = a.lerp(b, (j + .5) * .115) + Z * ((i - 5) * .253) + u * .018
            ton = (LAQUE, MENTHE, GARANCE, LIN)[(j + abs(i - 5)) % 4]
            pale(o, w, (b - a).normalized(), Z, .222, .251, ton, ÉTOFFE)
            if (i + j) % 3 == 1:
                disque(d, w + u * .011, u, .107, .019, OR, ÉTOFFE, 4)
    t = a.lerp(b, .711) + u * .043
    o.poutre(t - Z * 1.612, t + Z * 1.612, .061, NOYER)
    t = banc(o, c, p(-15.398, BAS, 1.309), Z, 2.316, .647, .475)
    for k in (-1, 0, 1):
        bobine(d, t + Z * (.228 * k), (LIN, CARMIN, LAQUE)[k + 1])
    # Bain de teinture et écheveaux qui sèchent sur le portique.
    q = p(-14.55, BAS, 6.266)
    t = banc(o, c, q, X, 3.83, .898, .428)
    for i, ton in enumerate((CARMIN, OR, LAQUE)):
        seau(o, d, t + X * (1.235 * (i - 1)), ton, 1.497)
    t = q + Y * 2.677 - Z * .358
    for s in (-1, 1):
        a = t + X * (1.819 * s)
        o.poutre(a, a - Y * 2.379, .112, NOYER)
    o.poutre(t - X * 1.91, t + X * 1.91, .104, SAULE)
    for i in range(12):
        v = t + X * ((i - 5.5) * .278)
        anneau(d, v - Y * .504, Y, Z, .589, .076, (GARANCE, LIN, LAQUE)[i // 4],
               ÉTOFFE, 14, rayon_v=.119)
        disque(d, v - Y * .584, Y, .143, .102, CORD, ÉTOFFE, 8)


def ilot(r, g):
    cle = "detour_metier"
    o, d = g.lot(cle, "AtelierTisserands"), g.lot(cle, "ProcheTisserands")
    c, pieds = g.contact(cle, "Tisserands"), g.contact(cle, "PieuxAtelier")
    plateforme(r, o, d, c, pieds, -19., -9., -4., 8., BAS,
               {1: [(-1.245, 1.245)], 2: [(-13.245, -10.755)]}, jupe=True)
    voiles(g, o, d, c)
    metier(o, d, c)
    g.ajouter(cle, o, d, c, pieds)


def veille(r, g):
    cle = "detour_guet"
    o, d = g.lot(cle, "VeilleDesPins"), g.lot(cle, "ProcheVeilleDesPins")
    c, pieds = g.contact(cle, "VeilleDesPins"), g.contact(cle, "PieuxGuet")
    plateforme(r, o, d, c, pieds, -16., -5., 19., 27., HAUT,
               {0: [(-13.245, -10.755)], 1: [(21.255, 23.745)]})
    for x, z, u in ((-15.572, 19.423, Z), (-5.436, 26.65, -X), (-7.916, 19.383, X)):
        pieu_fanal(g, o, c, r, p(x, HAUT, z), u)
    # Point d'écoute du carillon, incrusté à fleur du plancher.
    q = p(-10.877, HAUT + .01, 23.79)
    for i in range(16):
        u = X * cos(i * tau / 16) + Z * sin(i * tau / 16)
        v = u.cross(Y)
        t = q + u * (.354 if i % 2 == 0 else .791)
        a = q + u * (1.785 if i % 2 == 0 else 1.413)
        o.face([t - v * .147, t + v * .147, a], LIN if i % 2 == 0 else LAQUE, ÉTOFFE)
        disque(d, q + u * 1.855, Y, .09, .013, OR, LAITON, 4)
    for e in (.358, 1.962):
        anneau(d, q, X, Z, e, .019, CUIVRE, LAITON, 36)
    # Cercle d'orientation en bois sur douze rayons de cuivre.
    t = banc(o, c, p(-9.842, HAUT, 25.534), X, 1.951, 1.475, .942)
    disque(o, t + Y * .069, Y, .695, .136, ENCRE, ÉMAIL, 24)
    anneau(o, t + Y * .149, X, Z, .65, .025, OR, LAITON, 32)
    for j in range(12):
        u = X * cos(tau * j / 12) + Z * sin(tau * j / 12)
        v = u.cross(Y)
        q = t + Y * .146
        d.face([q - v * .111, q + v * .111, q + u * (.585 if j % 3 == 0 else .426)],
               OR if j % 3 == 0 else MENTHE, LAITON)
        disque(d, q + u * .621, Y, .044, .014, GARANCE, ÉMAIL, 6)
    disque(o, t + Y * .235, Y, .064, .213, CUIVRE, LAITON)
    v = (X - Z * .471).normalized()
    d.face([t + Y * .221, t + Y * .291, t + Y * .226 + v * .56], CIRE, LAITON)
    banc(o, c, p(-14.67, HAUT, 23.859), Z, 2.61, .836, .485)
    g.ajouter(cle, o, d, c, pieds)


def bivouac(r, g):
    cle = "detour_bivouac"
    o, d = g.lot(cle, "BivouacLisiere"), g.lot(cle, "ProcheBivouac")
    c, pieds = g.contact(cle, "Bivouac"), g.contact(cle, "PieuxBivouac")
    plateforme(r, o, d, c, pieds, 4., 14., 19., 27., EST,
               {0: [(6.755, 9.245)], 3: [(21.255, 23.745)]})
    cloche(g, o, d, c, r, p(8., EST, 22.5), -Z, 3.526, (LIN, GARANCE, CARMIN), haut=True)
    couchage(o, d, c, p(8.113, EST, 24.524), X, LAQUE)
    couchage(o, d, c, p(10.071, EST, 22.376), Z, CARMIN)
    # Tablette de chevet, trois crayons de couleur et lanterne à pied.
    t = banc(o, c, p(9.719, EST, 24.093), X, .717, .716, .669)
    disque(o, t + Y * .047, Y, .146, .085, NOYER, BOIS)
    fanal(g, o, t + Y * .329, X, .686)
    for i in range(3):
        q = t + Z * (.228 + i * .023) + Y * .015
        d.fut(q - X * .118, q + X * .08, .01, .01, (CARMIN, OR, LAQUE)[i], BOIS, 6)
    # Des bandes de laine retenues par la perche arrière.
    t = p(8., EST + 2.631, 25.567)
    o.poutre(t - X * 1.261, t + X * 1.261, .073, CHENE)
    for i in range(-5, 6):
        w = t + X * (.204 * i)
        b = w - Y * (1.43 - .1 * abs(i))
        col = (CARMIN, CIRE, LIN, MENTHE, LAQUE, ENCRE)[abs(i)]
        o.face([w - X * .098, w + X * .098, b + X * .098, b - X * .098], col, ÉTOFFE)
        for k in range(3):
            q = b + Y * (.147 + k * .243) - Z * .015
            disque(d, q, Z, .113 if k == 1 else .061, .031, OR, LAITON, 4)
        for j in (-1, 0, 1):
            q = b + X * (j * .061)
            d.fut(q, q - Y * .197 + X * .023, .017, .011, LIN, ÉTOFFE, 5)
    for x in (11.98, 13.01):
        seau(o, d, p(x, EST, 25.619), MENTHE)
    banc(o, c, p(12.683, EST, 22.321), Z, 2.706, .94, .477)
    pieu_fanal(g, o, c, r, p(13.45, EST, 19.653), -X)
    g.ajouter(cle, o, d, c, pieds)


def ponts(r, g):
    cle = "detour_passerelles"
    o, d = g.lot(cle, "PontsToiliers"), g.lot(cle, "ProchePontsToiliers")
    c = g.contact(cle, "PontsToiliers")
    passage(o, d, c, sol(r, -2., 0., -.008), p(-9., BAS, 0.))
    passage(o, d, c, p(-12., BAS, 8.), p(-12., HAUT, 19.), .152)
    passage(o, d, c, p(-5., HAUT, 22.5), p(4., EST, 22.5), .104)
    passage(o, d, c, sol(r, 8., 11., -.008), p(8., EST, 19.))
    for x, z, h in ((-11., 0., BAS), (-12., 22.5, HAUT), (8., 20., EST)):
        g.eclairer(p(x, h + 2.334, z), LIN, 6.4, .534)
    g.ajouter(cle, o, d, c)


def tentes(r, g):
    cle = "detour_toiles"
    o, d = g.lot(cle, "ToilesNomades"), g.lot(cle, "ProcheToilesNomades")
    c = g.contact(cle, "ToilesNomades")
    for x, z, s, t in ((12., -2., -1, LAQUE), (-18., -15., 1, CARMIN)):
        q = sol(r, x, z)
        cloche(g, o, d, c, r, q, X * s, 3.731, (t, LIN, ENCRE))
        couchage(o, d, c, sol(r, x - .72 * s, z - 1.717), X, t, r)
        a = banc(o, c, sol(r, x - .339 * s, z + 1.725), X, 2.341, .801, .784, r=r)
        for k in range(5):
            bobine(d, a + X * ((k - 2) * .241), (GARANCE, MENTHE, LIN)[k % 3])
        q = a + X * (.881 * s)
        disque(o, q + Y * .044, Y, .137, .083, NOYER, BOIS)
        fanal(g, o, q + Y * .341, X, .698)
        g.eclairer(q + Y * .294 - Z * .282, LIN, 4.772, 1.287)
        # Nattes de teinture. Chaque coin reprend la pente du terrain.
        for i in range(12):
            for j in range(5):
                def n(i, j):
                    return sol(r, x + (i - 6) * .361, z + (j - 2.5) * .338, -.016)
                ton = t if i in (0, 11) or j in (0, 4) else (GARANCE if (i+j)%2 else LIN)
                o.face([n(i, j), n(i, j+1), n(i+1, j+1), n(i+1, j)], ton, ÉTOFFE)
        haut = banc(o, c, sol(r, x - 2.558 * s, z), Z, 1.816, .782, .377, CHENE, r)
        for k in (-1, 0, 1):
            t0 = haut + Z * (.514 * k) + Y * .215
            disque(o, t0, X, .214, .648, (GARANCE, LIN, t)[k], ÉTOFFE, 12)
            for h in (-.19, .19):
                disque(d, t0 + X * h, X, .223, .042, CORD, BOIS, 12)
        pieu_fanal(g, o, c, r, sol(r, x + s * 4.472, z - 2.328), Z, hauteur_sol=True)
    # Pavois d'arrivée entre deux mâts hors du sentier de quatre mètres.
    a, b = sol(r, -10.834, -10.362), sol(r, 2.332, -10.362)
    for t in (a, b):
        piquet(r, o, c, t + Y * 5.511, .118, NOYER)
        for h in (.766, 2.324, 5.104):
            ligature(o, t + Y * h, .137)
        disque(o, t + Y * 5.578, Y, .118, .224, OR, LAITON, 8)
    a, b = a + Y * 5.106, b + Y * 5.106
    cable(o, a, b, .932, .043, CORD, 24)
    def cable_haut(f):
        return a.lerp(b, f) - Y * (3.728 * f * (1. - f))
    for j in range(18):
        t = cable_haut((j + .55) / 18)
        q, w = cable_haut((j + .18) / 18), cable_haut((j + .922) / 18)
        m = t - Y * (.853 if j % 3 == 0 else .646) + Z * (.166 * cos(j * 3.71))
        o.face([q, w, m], (GARANCE, LIN, LAQUE)[j % 3], ÉTOFFE)
        disque(d, m - Y * .026, Y, .035, .069, OR, LAITON, 6)
    for x, z, u in ((-3.817, -2.043, Z), (10.133, 12.736, -X), (-7.405, 7.64, X)):
        pieu_fanal(g, o, c, r, sol(r, x, z), u, hauteur_sol=True)
    # Une cuve sur trépied et son fagot au cœur de la clairière.
    t = sol(r, 2.61, 5.871)
    a = t + Y * 2.656
    for i in range(3):
        q = t + (X * cos(i*tau/3) + Z * sin(i*tau/3)) * 1.344
        q.y = r.hauteur(q.x, q.z) - .235
        o.fut(q, a.lerp(q, -.153), .092, .057, CHENE, BOIS, 8)
        c.fut(q, a, .092, .057, CHENE, PLEIN, 6)
    ligature(o, a, .144, CORD)
    o.fut(a, a - Y * 1.057, .028, .028, FERME, FER, 7)
    for s in (-1, 1):
        o.poutre(a - Y * 1.027, t + Y * 1.021 + X * (.554 * s), .048, FERME, FER)
    o.fut(t + Y * .532, t + Y * 1.124, .381, .572, CUIVRE, LAITON, 16)
    disque(o, t + Y * 1.127, Y, .514, .017, CARMIN, ÉMAIL)
    anneau(o, t + Y * 1.112, X, Z, .559, .041, NOYER, FER, 16)
    c.fut(t - Y * .118, t + Y * 1.14, .911, .59, CHENE, PLEIN, 9)
    for i in range(14):
        v = X * cos(tau * i / 14) + Z * sin(tau * i / 14)
        q = t + v * .76
        q.y = r.hauteur(q.x, q.z) + .032
        o.boule(q, (.199, .17 + .026 * cos(i), .212), "837870", PLEIN, 7, 5)
    for k in range(5):
        a = t + Y * (.062 + .045 * k)
        u = cos(k * 2.39) * X + sin(k * 2.39) * Z
        o.fut(a - u * .497, a + u * .416, .094, .087, NOYER, TRONC, 7)
    g.ajouter(cle, o, d, c)


def pin(r, g):
    cle = "detour_grand_pin"
    o, d = g.lot(cle, "PinDesVents"), g.lot(cle, "ProchePinDesVents")
    c = g.contact(cle, "PinDesVents")
    a = sol(r, -9.617, 28.994, .293)
    t = p(-9.498, 18.569, 28.432)
    m = p(-8.279, 22.498, 27.846)
    z = p(-10.2, 29.43, 26.89)
    o.courbe([a, a + Y * 1.012, t, m, z], [1.328, .806, .689, .521, .191], NOYER, TRONC, 13)
    for b0, b1, r0, r1 in ((a, t, .979, .674), (t, m, .674, .51), (m, z, .51, .164)):
        c.fut(b0, b1, r0, r1, NOYER, PLEIN, 8)
    for i in range(11):
        u = cos(i * 2.401) * X + sin(i * 2.401) * Z
        b = a + u * (1.79 + .726 * cos(i * 3.712))
        b.y = r.hauteur(b.x, b.z) - .179
        o.fut(a + Y * 1.112, b, .467, .142, NOYER, TRONC, 7)
    coloris = ("357057", "487e56", "4e835e", "598653", "326056")
    rng = Random(60619)
    for i in range(19):
        u = X * cos(2.4 * i) + Z * sin(2.4 * i)
        b = m.lerp(z, i / 19.) - Y * 1.529
        w = b + u * (5.837 - .197 * i) + Y * (1.17 + .517 * cos(2.411 * i))
        o.courbe([b, b.lerp(w, .437) - Y * .412, w], [.272, .177, .072], NOYER, TRONC, 7)
        for j in range(5):
            q = w + u.cross(Y) * (.846 * (j - 2)) - u * (.47 * abs(j - 2))
            o.fut(w - u * .486, q + Y * .355, .097, .034, NOYER, TRONC, 6)
            e = rng.uniform(1.196, 1.842) - .081 * abs(j - 2)
            v = (u + u.cross(Y) * (.53 * (j - 2))).normalized()
            brassee(o, q, e, coloris, rng, .513, 15)
            brassee(d, q - Y * .38, .729 * e, coloris, rng, .475, 6)
            # Une masse réduite au centre garde la silhouette à distance.
            o.boule(q + Y * .234, (e * .954, e * .448, e * .856),
                    "295745", LIMBE, 6, 4)
            toupet(d, q + v * (e * .693) - Y * .157, v, rng, coloris, True)
    brassee(o, z, 2.111, coloris, rng, .783, 39)
    # Trois couronnes suspendues au-dessus du poste d'observation.
    b = p(-10.877, 20.513, 23.79)
    o.courbe([t, t.lerp(b, .44) + Y * 1.017, b], [.362, .239, .129], CHENE, TRONC, 8)
    for j, rayon in enumerate((2.021, 1.427, .824)):
        h = b - Y * (.515 + j * .379)
        anneau(o, h, X, Z, rayon, .053, OR, LAITON, 24)
        for i in range(8):
            v = X * cos(i * tau / 8) + Z * sin(i * tau / 8)
            q = h + v * rayon
            if i % 2 == 0:
                o.fut(b, q, .019, .019, CORD, BOIS, 5)
            t = q - Y * (.387 + .146 * sin(i * 5.711))
            o.fut(q, t, .015, .015, CORD, BOIS, 5)
            d.fut(t, t - Y * .257, .056, .126, (OR, GARANCE, MENTHE)[j], LAITON, 8)
            disque(d, t - Y * .278, Y, .046, .069, OR, LAITON, 8)
    g.ajouter(cle, o, d, c)


def futaie(r, g):
    # Même bibliothèque et mêmes distances que le semis du secteur.
    # Les poses manuelles de ce disque restent dans le registre du détour.
    data = json.loads(Path(__file__).with_name("stachion_sylve.json").read_text(encoding="utf-8"))
    portees = {"Pin": (0, 0, 251, 117, 69), "Charme": (0, 0, 265, 122, 76),
               "Aubepine": (157, 83, 61), "Schiste": (345,),
               "Herbes": (52,), "Fougere": (70,), "Asters": (68,)}
    rng = Random(6009)

    def placer(famille, x, z, e, fond):
        n = 3 if famille in ("Herbes", "Pin", "Charme", "Schiste") else 2
        modele = data["sujets"][famille + str(rng.randrange(n))]
        t, angle = sol(r, x, z, fond * e), tau * rng.random()
        for nom, fin in zip(modele["modeles"], portees[famille], strict=True):
            g.pose(data["banque"], nom, t, angle, e, fin)

    for i in range(41):
        a = i * 2.4
        rho = rng.uniform(33.83, 43.45)
        x, z = rho * cos(a), rho * sin(a)
        if z < 0 and abs(x - z * .47) < 6.:
            continue
        placer("Pin" if i % 3 else "Charme", x, z, rng.uniform(.86, 1.261), .21)
    for x, z in ((-23., -4.), (-24., 11.), (19., -14.), (23., 6.), (19., 19.),
                 (-4., -24.), (-23., 23.), (4., -16.), (3., 33.)):
        placer("Pin", x, z, 1.136, .21)
    for i in range(513):
        x, z = rng.uniform(-44., 44.), rng.uniform(-44., 44.)
        rho = hypot(x, z)
        if rho > 44.51 or (z < 1 and abs(x - z * .47) < 4.312):
            continue
        if rho < 29.2 and x < 17. and x > -21. and z > -20.:
            continue
        type_ = rng.choice(("Herbes", "Aubepine", "Fougere", "Asters", "Schiste"))
        placer(type_, x, z, rng.uniform(.658, 1.182),
               .39 if type_ == "Schiste" else .1 if type_ == "Aubepine" else .037)
    for i in range(96):
        x, z = rng.choice(((-7.3, -6.1), (12., 11.), (-5.8, 8.), (14., 13.),
                           (-13., -7.), (6., -6.9), (3.9, 14.)))
        x += rng.uniform(-1.741, 1.741)
        z += rng.uniform(-1.471, 1.471)
        placer(rng.choice(("Asters", "Herbes", "Fougere")), x, z, rng.uniform(.57, 1.253), .037)


def construire(racine, nom="DetourStachion"):
    g = Fabrique(nom, "stachion", racine)
    r = Relief(racine, "stachion")
    ilot(r, g)
    veille(r, g)
    bivouac(r, g)
    ponts(r, g)
    tentes(r, g)
    pin(r, g)
    futaie(r, g)
    g.finir(p(0., 14.1, 0.), 72.)
