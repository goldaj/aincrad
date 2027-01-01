"""La cour des graveurs, les cinq toits du dessin et leurs devantures.

La rue se lit entre les vrais ressauts, où viendront les intérieurs. Les
pignons plats gardent une retraite au dernier niveau. Les baies ont une
feuillure et des joues de pierre ; la teinte indique le matériau du quartier.
"""
from math import cos, sin, tau, pi

from fabrique_blender import (
    X, Y, Z, equerre, pale, disque, anneau, melange, lanterne, PLEIN, BOIS, LAITON, ÉMAIL, ÉTOFFE, GRÈS, FER, CUIVRE, VITRE,
)

CRAIE = "e9dfc8"
MIEL = "c6ab86"
GREGE = "b9ac9d"
OMBRE = "696174"
NOIX = "694436"
CHENE = "b4734a"
FER_BRUN = "383745"
OR = "dfa44d"
LAIT = "ffd889"
AMBRE = "efad53"
PALISSANDRE = "543139"
JADE = "278580"
LAGON = "295574"
BLE = "f1d88e"
FRAISE = "bd4550"
FEUILLE = "6a873e"

# Décalages est et sud, largeurs des deux axes après rotation des toits
# de l'atlas, vue principale, niveaux, enduit, store et vitrines.
BATI = (
    (-33.71, -33.71, 12.09, 14.75, Z, 3, "e3dbca", "295574", 10),
    ( 33.71, -33.71, 13.02, 13.50, -X, 4, "e0d4c3", "387d72", 12),
    (-33.71,  14.57, 14.88, 12.93, X, 2, "c4aea0", "b64c36", 9),
    (-14.57,  33.71, 12.23, 12.34, -Z, 3, "b48969", "34676b", 11),
    ( 33.71,  33.71, 13.57, 16.12, -X, 2, "d2bda6", "a73956", 8),
)


def taille(o, p, taille, ton, mat=GRÈS, u=X, k=1, coupe=.036):
    o.taille_douce(p, taille, ton, mat, equerre(u), k, coupe)


def montant(o, c, p, u, h, larg=.427, profond=.58, col=CRAIE):
    a = equerre(u)
    t = p + Y * (h * .5)
    taille(o, t, (larg, h, profond), col, GRÈS, u)
    c.bloc(t, (larg, h, profond), col, PLEIN, a)
    for z, e, m in ((.172, .344, .182), (.455, .099, .134), (h - .371, .106, .11), (h - .139, .271, .236)):
        taille(o, p + Y * z, (larg + m, e, profond + m), GREGE if z < .4 else col, GRÈS, u)


def auvent(o, d, p, u, largeur, sortie, col):
    """Les laizes suivent une courbe tendue. Lambrequin cousu à la traverse."""
    v = u.cross(Y)
    a = equerre(u)
    bord = p + v * sortie - Y * .441
    for s in (-1, 1):
        m = u * ((largeur * .5 - .13) * s)
        o.poutre(p + m - Y * .076, bord + m - Y * .074, .089, NOIX)
        d.poutre(p + m - Y * .91, bord + m - v * .16 - Y * .091, .061, CHENE)
        d.boule(bord + m - Y * .051, (.079, .079, .079), OR, LAITON, 7, 4)
    o.bloc(bord - Y * .066, (largeur + .137, .085, .087), NOIX, BOIS, a)
    n = 2 * max(2, round(largeur / 1.18)) + 1
    pas = largeur / n
    for i in range(n):
        t = p - u * (largeur * .5 - pas * i)
        ton = col if i % 2 == 0 else "ffebba"
        for k in range(4):
            q, r = (t + v * (sortie * f) - Y * (.441 * f + .107 * sin(f * pi)) for f in (k / 4, (k + 1) / 4))
            o.face([q, r, r + u * pas, q + u * pas], ton, ÉTOFFE)
        a0 = bord - u * (largeur * .5 - pas * i)
        b0 = a0 + u * pas
        d.face([a0, a0 - Y * .19, a0 + u * (.5 * pas) - Y * .267,
                b0 - Y * .19, b0], ton, ÉTOFFE, vent=[0., .09, .12, .09, 0.])
        pale(d, a0 + u * (.5 * pas) - Y * .114 + v * .009, u, Y, pas, .024, OR, ÉMAIL)


def battants(o, d, p, u, w, h, teinte):
    v = u.cross(Y)
    a = equerre(u)
    pale(o, p + Y * (.5 * h), u, Y, w, h, FER_BRUN)
    for s in (-1, 1):
        b = p + u * (s * w * .251)
        o.bloc(b + v * .037 + Y * (h * .49), (w * .483, h * .97, .056), NOIX, BOIS, a)
        for k in range(3):
            q = b + u * ((k - 1) * w * .121)
            d.bloc(q + v * .073 + Y * (h * .49), (w * .113, h * .826, .032),
                   melange(CHENE, .806 + .132 * k), BOIS, a)
        for e in (.114, .742, .893):
            d.bloc(b + Y * (e * h) + v * .093, (w * .47, .075, .052), FER_BRUN, FER, a)
            for x in (-1, 1):
                disque(d, b + Y * (e * h) + v * .128 + u * (x * w * .163), v, .022, .018, OR, LAITON, 6)
        t = p + u * (s * .163) + Y * 1.14 + v * .129
        taille(d, t, (.18, .326, .045), teinte, ÉMAIL, u, 2)
        d.boule(t + v * .049 + Y * .061, (.049, .072, .051), OR, LAITON, 8, 4)
        anneau(d, t + v * .077 - Y * .037, u, Y, .09, .016, OR, LAITON, 16, rayon_v=.113)


def baie(o, d, c, p, u, largeur, hauteur, bas, porte, usage, col, store, k):
    v = u.cross(Y)
    a = equerre(u)
    t = p + Y * bas
    q = t + Y * (.5 * hauteur)
    # Les joues relient le nu d'appareil au fond de la menuiserie.
    for s in (-1, 1):
        r = q + u * (s * largeur * .5)
        pale(o, r - v * .088, v * s, Y, .177, hauteur, GREGE, GRÈS)
        d.bloc(r + u * (s * .064) + v * .029, (.128, hauteur + .044, .128), CRAIE, GRÈS, a)
    fronton = t + Y * hauteur
    taille(o, fronton + Y * .071, (largeur + .314, .155, .485), CRAIE, GRÈS, u, 0)
    if porte:
        battants(o, d, t - v * .136, u, largeur, hauteur, col)
        taille(o, p + Y * .026 + v * .164, (largeur + .412, .187, .722), GREGE, GRÈS, u)
        c.bloc(p + Y * .041 + v * .164, (largeur + .412, .158, .722), GREGE, PLEIN, a)
        pale(d, fronton + Y * .264 + v * .073, u, Y, .918, .238, col, ÉMAIL)
        for j in range(3):
            disque(d, fronton + Y * .266 + v * .082 + u * (.219 * (j - 1)), v,
                   .081 if j == 1 else .043, .031, OR, LAITON, 8)
    else:
        o.bloc(t + v * .072 - Y * .059, (largeur + .274, .134, .504), CRAIE, GRÈS, a)
        pale(o, q - v * .127, u, Y, largeur, hauteur, "b2b9bc", VITRE)
        # L'atelier situe ses baies en altitude absolue. Emploi forcé du
        # fond correspondant au métier plutôt que celui des étages.
        o.uv2[-4:] = [(VITRE, 1. - (usage + (k % 8) * .0625))] * 4
        o.bloc(q - v * .093, (.079, hauteur, .079), NOIX, BOIS, a)
        o.bloc(q - v * .097 + Y * (hauteur * .163), (largeur, .087, .069), NOIX, BOIS, a)
        for s in (-1, 1):
            t0 = q - v * .049 + u * (s * largeur * .267)
            d.bloc(t0, (.023, hauteur, .042), OR, LAITON, a)
            d.bloc(t0 + Y * (hauteur * .317), (largeur * .461, .026, .042), OR, LAITON, a)
        if store:
            auvent(o, d, fronton + v * .147 + Y * .187, u, largeur + .487, 1.49, col)
        elif k % 5 == 0:
            for s in (-1, 1):
                r = q + u * ((largeur * .5 + .307) * s) + v * .102
                o.bloc(r, (.322, hauteur * .992, .105), col, BOIS, a)
                for b in (-.287, .287):
                    d.bloc(r + v * .073 + Y * (b * hauteur), (.369, .087, .036), OR, FER, a)


def travee(o, d, c, m, p, u, l, h, teinte, col, usage, n, k, cote, etage):
    """Le dormant reste en retrait de 13 cm sur une façade ajourée."""
    v = u.cross(Y)
    a = equerre(u)
    w = l / n
    for j in range(n):
        porte = not etage and cote == 0 and j == n // 2
        store = not etage and cote == 0 and not porte
        b = p + u * ((j + .5 - n * .5) * w)
        ouverture = 1.668 if porte else min(2.19, w * (.613 if store else .44))
        bas = .12 if porte else (.733 if store else .966)
        taille_baie = 2.45 if porte else (1.837 if store else 1.549)
        haut = bas + taille_baie
        # Quatre parements, tous réglés sur le même pas de pose de 20 cm.
        for s in (-1, 1):
            pale(m, b + u * ((w + ouverture) * .25 * s) + Y * (h * .5),
                 u, Y, (w - ouverture) * .5, h, teinte, GRÈS)
        pale(m, b + Y * (bas * .5), u, Y, ouverture, bas, teinte, GRÈS)
        pale(m, b + Y * ((h + haut) * .5), u, Y, ouverture, h - haut, teinte, GRÈS)
        baie(o, d, c, b, u, ouverture, taille_baie, bas, porte, usage if not etage else 7,
             col, store, 2 * etage + j + cote + k)
    taille(o, p + Y * (h - .09), (l + .129, .182, .295), CRAIE, GRÈS, u, 0)
    if not etage:
        if cote % 2 == 0:
            for s in (-1, 1):
                montant(o, c, p + u * (l * .5 - .181) * s, u, h, .349, .391, teinte)
        # Entrée et enseigne éclairées, sans lampe dans le gabarit du passant.
        if cote == 0:
            t = p + u * (w * (n // 2 + .5 - n * .5) + 1.201)
            o.bloc(t + Y * 2.612 + v * .362, (.087, .112, .915), FER_BRUN, FER, a)
            f = t + Y * 2.217 + v * .716
            o.poutre(f, f + Y * .391, .022, OR, LAITON)
            lanterne(d, f, u, 1.162, LAIT)
            return f
    else:
        for s in (-1, 1):
            t = p + u * ((l * .5 - .237) * s)
            o.bloc(t + Y * (h * .5), (.268, h - .146, .165), MIEL, GRÈS, a)
    return None


def balustrade(o, d, c, p, u, l, col):
    v = u.cross(Y)
    a = equerre(u)
    c.bloc(p + Y * .54, (l, 1.08, .168), CRAIE, PLEIN, a)
    for h in (.151, .957):
        taille(o, p + Y * h, (l, .123, .196), col, GRÈS, u, 0)
    taille(o, p + Y * 1.056, (l + .094, .087, .233), MIEL, GRÈS, u, 0)
    n = max(1, round(l / .772))
    for j in range(n + 1):
        a0 = p + u * ((j / n - .5) * l)
        o.bloc(a0 + Y * .494, (.128, .95, .116), col, GRÈS, a)
        if j != n:
            q = a0 + u * (.5 * l / n) + Y * .55
            for s in (-1, 1):
                d.poutre(q + u * (s * .254), q + Y * .356, .042, OR, LAITON)
                d.poutre(q + u * (s * .254), q - Y * .356, .042, OR, LAITON)
            disque(d, q, v, .082, .049, col, ÉMAIL, 8)


def maison(g, centre, k):
    dx, dz, w, e, face, etages, ton, store, usage = BATI[k]
    cle = ("tailleurs", "mesures", "vernis", "cadres", "drapiers")[k]
    o = g.lot(cle, "MaisonStachion%d" % k)
    d = g.lot(cle, "ProcheMetier%d" % k)
    m = g.lot(cle, "DamierStachionMurs%d" % k)
    c = g.contact(cle, "Ilot%d" % k)
    h = 3.40
    p = centre + X * dx + Z * dz
    u0 = Y.cross(face)
    for i in range(etages):
        a = p + Y * (h * i)
        # Chaque étage haut laisse une terrasse ou un balcon. La surface
        # utile en toiture est le sommet du dernier corps porteur.
        if i == etages - 1:
            recul = (2.34, 3.12, 1.48, 1.87, 2.71)[k]
            p -= face * (.5 * recul)
            if abs(face.x) > .5:
                w -= recul
            else:
                e -= recul
            a = p + Y * (h * i)
            l, b = (w, e) if abs(face.z) > .5 else (e, w)
            bord = a + face * (.5 * b + recul - .111)
            balustrade(o, d, c, bord, u0, l - .23, store)
            for s in (-1, 1):
                balustrade(o, d, c, bord + u0 * ((.5 * l - .115) * s) - face * (.5 * recul), face, recul, CRAIE)
            auvent(o, d, a + face * (.5 * b) + Y * 2.91, u0, .523 * l, min(recul, 2.334), store)
        o.bloc(a + Y * (h * .5), (w - .336, h, e - .336), OMBRE, PLEIN)
        c.bloc(a + Y * (h * .5), (w, h, e), CRAIE, PLEIN)
        o.bloc(a + Y * (h - .06), (w + .29, .145, e + .29), CRAIE, GRÈS)
        o.bloc(a + Y * .134, (w + .158, .298, e + .158), MIEL if i else GREGE, GRÈS)
        for cote, v in enumerate((face, u0, -face, -u0)):
            u = Y.cross(v)
            l, b = (w, e) if abs(v.z) > .5 else (e, w)
            n = 3 if cote == 0 and not i else max(3, round(l / (3.3 if i else 3.9)))
            baie_centre = a + v * (.5 * b)
            f = travee(o, d, c, m, baie_centre, u, l, h, ton, store, usage, n, k, cote, i)
            if f is not None:
                g.eclairer(f, LAIT, 5.374, .992)
        if not i:
            devant = a + face * (.5 * (e if abs(face.z) > .5 else w))
            etal(o, d, c, devant - u0 * ((w if abs(face.z) > .5 else e) / 3), u0, k, store)
    q = p + Y * (h * etages + .013)
    # Trois acrotères crénelés par leurs joints, un garde-corps et des
    # lanterneaux en retrait donnent une silhouette différente à chaque îlot.
    for j, v in enumerate((X, Z, -X, -Z)):
        u = Y.cross(v)
        l, b = (w, e) if v.x == 0 else (e, w)
        bord = q + v * (.5 * b - .139)
        hauteur = .659 + .203 * ((k + j) % 3)
        if v == face:
            balustrade(o, d, c, bord, u, l - .62, MIEL)
        else:
            c.bloc(bord + Y * (.5 * hauteur), (l, hauteur, .33), ton, PLEIN, equerre(u))
            mnt = max(2, round(l / .932))
            for z in range(mnt):
                t = bord + u * ((z + .5 - .5 * mnt) * l / mnt)
                taille(o, t + Y * (.5 * hauteur), (l / mnt - .008, hauteur, .342),
                       melange(ton, .923 + .091 * sin(z * 13.16)), GRÈS, u, 1, .018)
            o.bloc(bord + Y * hauteur, (l, .136, .411), CRAIE, GRÈS, equerre(u))
    t = q - face * 1.56 + u0 * (1.81 if k % 2 else -1.924)
    a = equerre(u0)
    s = 1.5 + .81 * (k % 3)
    taille(o, t + Y * (.5 * s), (3.83, s, 2.913), ton, GRÈS, u0)
    c.bloc(t + Y * (.5 * s), (3.83, s, 2.913), ton, PLEIN, a)
    for j in range(-2, 3):
        pale(o, t + face * 1.473 + Y * (s - .534) + u0 * (.58 * j), u0, Y, .381, .663, store, ÉMAIL)
    taille(o, t + Y * (s + .062), (4.11, .129, 3.27), MIEL, GRÈS, u0)
    for j in range(3 if k != 3 else 0):
        v = t + u0 * ((j - 1) * .888) + Y * (s + .125)
        z = .663 + .207 * ((j + k) % 3)
        o.fut(v, v + Y * z, .283, .198, CHENE, CUIVRE, 8)
        disque(o, v + Y * z, Y, .248, .128, GREGE, GRÈS, 8)
        disque(o, v + Y * (z + .065), Y, .151, .013, FER_BRUN, FER, 8)
    from stachion_place_ornements import haut
    haut(o, d, q, w, e, face, store, k)
    g.ajouter(cle, o, d, m, c)


def pot(o, p, e, col):
    o.fut(p, p + Y * (e * .51), .22 * e, .385 * e, col, ÉMAIL, 10)
    o.fut(p + Y * (e * .51), p + Y * (e * .88), .385 * e, .188 * e, col, ÉMAIL, 10)
    disque(o, p + Y * (.88 * e), Y, .209 * e, .086 * e, OR, LAITON, 10)
    disque(o, p + Y * (.924 * e), Y, .149 * e, .014 * e, FER_BRUN, FER, 10)


def etal(o, d, c, p, u, k, col):
    """Objets à portée de main. Une activité distincte par bâtiment."""
    v = u.cross(Y)
    a = equerre(u)
    q = p + v * .725
    c.bloc(q + Y * .589, (2.42, 1.178, .817), GREGE, PLEIN, a)
    for s in (-1, 1):
        taille(o, q + u * (.95 * s) + Y * .406, (.259, .812, .709), NOIX, BOIS, u)
        d.bloc(q + u * (.95 * s) + Y * .172, (.315, .12, .754), OR, LAITON, a)
    taille(o, q + Y * .805, (2.449, .149, .841), CHENE, BOIS, u, 0)
    taille(o, q + Y * .53, (2.216, .468, .497), col, BOIS, u)
    for i in range(9):
        r = q + v * .252 + u * ((i - 4) * .198) + Y * .531
        d.face([r + u * .063, r + Y * .119, r - u * .063, r - Y * .119], LAIT, ÉMAIL)
    b = q + Y * .881
    if k == 0:
        for j in range(5):
            r = b + u * ((j - 2) * .441)
            taille(d, r + Y * .047, (.397, .094, .437), PALISSANDRE, BOIS, u)
            d.fut(r + Y * .094, r + Y * .319, .109, .167,
                  (JADE, CRAIE, MIEL, LAGON, FRAISE)[j], ÉMAIL, 8)
            disque(d, r + Y * .323, Y, .165, .023, OR, LAITON, 8)
    elif k == 1:
        for j in (-1, 0, 1):
            t = b + u * (j * .755)
            disque(d, t + Y * .044, Y, .296, .088, FER_BRUN, FER, 12)
            anneau(d, t + Y * .318, u, Y, .242, .029, OR, LAITON, 24)
            for i in range(9):
                axe = u * sin(tau * i / 9) + Y * cos(tau * i / 9)
                d.poutre(t + Y * .318 + axe * .157, t + Y * .318 + axe * .241, .019, OR, LAITON)
            disque(d, t + Y * .318, v, .059, .076, JADE, ÉMAIL, 8)
            d.poutre(t + Y * .318, t + Y * (.318 + .207 * cos(1.71 * j + .33))
                     + u * (.207 * sin(1.71 * j + .33)), .034, FRAISE, ÉMAIL)
    elif k == 2:
        for j in range(7):
            pot(d, b + u * ((j - 3) * .311) + v * (.152 if j % 2 else -.171),
                .39 + .107 * (j % 3), (LAGON, BLE, JADE)[j % 3])
    elif k == 3:
        for j in range(5):
            t = b + u * ((j - 2) * .427)
            disque(d, t + Y * .038, Y, .151, .079, CHENE, BOIS, 8)
            d.boule(t + Y * .197, (.128, .154, .113), (FRAISE, JADE, BLE, MIEL, CRAIE)[j], ÉMAIL, 8, 4)
            disque(d, t + Y * .344, Y, .077, .035, OR, LAITON, 8)
    else:
        for j in range(3):
            for i in range(3):
                t = b + u * ((j - 1) * .696 + i * .041) + Y * (.071 + i * .14)
                taille(d, t, (.609, .146, .634 - i * .055), (BLE, JADE, FRAISE, MIEL)[(j * 3 + i) % 4], ÉTOFFE, u, 0)
                d.bloc(t + v * (.319 - .027 * i), (.216, .107, .019), LAIT, BOIS, a)
