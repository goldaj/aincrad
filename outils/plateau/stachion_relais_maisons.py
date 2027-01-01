"""Douze empreintes, six architectures de terre et d'émail.

Une ruelle sous chaque maison ressort de l'autre côté. Les portes de
logement en fond de baie restent closes. Les ateliers sont dans les loggias.
"""
from math import cos, sin, tau, pi
from random import Random

from fabrique_blender import (
    X, Y, Z, point as p, radial, equerre, disque, anneau, lanterne, cintre,
    melange, PLEIN, BOIS, LAITON, ÉTOFFE, GRÈS, ÉMAIL, VITRE,
    CHAUX, BLOC,
)
from karluin_rue import pot
from stachion_rues import socle, cadre
from stachion_relais_atelier import (
    Modele, visser, toile, MER, NUIT, BLEU, VERT, CUIR, BOIS_NOIR,
    BOIS_CLAIR, OR, LIN, BLANC, SAFRAN, GRENADE, PLATRE, ARGILE,
)


def coupole(o, d, q, r, h, ton, n=20):
    """Côtes émaillées en ogive, lanternon à deux globes et nervures de laiton."""
    sections = ((1., 0.), (1.021, .157), (.902, .44), (.716, .625),
                (.436, .781), (.165, .94), (.017, 1.))
    def ligne(j):
        a = tau*j/n
        return [q+radial(a)*r*x+Y*(y*h) for x, y in sections]
    for j in range(n):
        a, b = ligne(j), ligne(j+1)
        couleur = melange(ton, .923+.097*(j%3))
        for i in range(len(a)-1):
            o.face([a[i], a[i+1], b[i+1], b[i]], couleur, ÉMAIL)
        if j%2==0:
            d.courbe(a, .032, OR, LAITON, 6)
    for y, t, k in ((.0, NUIT, .091), (.112, OR, .081), (.21, BLANC, .109)):
        disque(o, q+Y*y, Y, r*1.044, k, t, ÉMAIL, n)
    q += Y*h
    o.fut(q-Y*.13, q+Y*1.013, .089, .014, OR, LAITON, 8)
    for dy, e in ((.115, .193), (.518, .107)):
        o.boule(q+Y*dy, (e, e*1.293, e), OR, LAITON, 9, 5)


def baie(o, d, q, u, ton, t, porte=False):
    """Linteau ouvert sur un demi-soleil, grille sous les volets teintés."""
    v = u.cross(Y)
    axes = equerre(u)
    largeur, h = (1.166, 2.111) if porte else (.892, 1.056)
    a = q+Y*(h*.5)
    o.bloc(a, (largeur, h, .09), BOIS_NOIR if porte else NUIT, BOIS if porte else VITRE, axes)
    cadre(o, a+v*.061, u, largeur+.207, h+.16, BLANC, GRÈS, .081, .129)
    b = q+Y*h+v*.022
    e = largeur*.5
    for i in range(8):
        def rayon(j):
            return u*(e*cos(j*pi/8))+Y*(e*.84*sin(j*pi/8))
        o.face([b, b+rayon(i), b+rayon(i+1)], NUIT, ÉMAIL)
        if i%2:
            d.poutre(b+v*.033, b+rayon(i)+v*.033, .031, OR, LAITON)
    cintre(o, b+v*.045, u, v, e, e*.84, .107, .144, ton, GRÈS, 10)
    if porte:
        for i in range(6):
            d.bloc(a+u*((i-2.5)*.177)+v*.066, (.166, 2.052, .063),
                   melange(BOIS_CLAIR, .7+.099*(i%3)), BOIS, axes)
        for i in (-1, 1):
            d.bloc(a+Y*(.752*i)+v*.104, (1.082, .117, .043), BOIS_NOIR, BOIS, axes)
            anneau(d, a+u*(.176*i)+v*.139, u, Y, .101, .025, OR, LAITON, 10)
        o.bloc(q+v*.174+Y*.018, (1.48, .096, .429), LIN, GRÈS, axes)
    elif t%2:
        for i in range(-2, 3):
            d.bloc(a+u*(.163*i)+v*.081, (.036, h, .079), BOIS_NOIR, BOIS, axes)
        for i in (-1, 1):
            d.bloc(a+Y*(.26*i)+v*.058, (largeur, .061, .041), BOIS_CLAIR, BOIS, axes)
    else:
        for i in (-1, 1):
            t0 = a+u*(.207*i)
            o.bloc(t0+v*.072, (.397, h, .091), ton, BOIS, axes)
            for k in (-1, 1):
                d.bloc(t0+Y*(.342*k)+v*.124, (.396, .094, .046), BOIS_NOIR, BOIS, axes)
            d.poutre(t0-u*.177+Y*.29+v*.124, t0+u*.177-Y*.29+v*.124, .055, BOIS_NOIR)


def terrasse(o, d, c, q, largeur, e, ton, vitrage, k):
    """Murets ajourés et consoles dont le rythme change d'une maison à l'autre."""
    socle(o, c, q+Y*.134, (largeur+.184, .272, e+.184), LIN, GRÈS)
    for u, w, ep in ((X, largeur, e), (-X, largeur, e), (Z, e, largeur), (-Z, e, largeur)):
        v = u.cross(Y)
        t = q+v*(ep*.5-.129)
        ext = equerre(u)
        o.bloc(t+Y*.454, (w-.074, .437, .284), ton, CHAUX, ext)
        o.bloc(t+Y*.689, (w-.019, .089, .313), vitrage, ÉMAIL, ext)
        c.bloc(t+Y*.532, (w-.12, .634, .266), ton, PLEIN, ext)
        n = max(3, round(w/(1.033+k*.12)))
        for j in range(n):
            b = t+u*(w*((j+.5)/n-.5))
            o.bloc(b+Y*.911, (.386, .432, .256), ton, CHAUX, ext)
            d.bloc(b+Y*1.125, (.421, .078, .296), LIN, GRÈS, ext)
            o.poutre(b-v*.35-Y*.102, b+v*.52-Y*.102, .159, BOIS_NOIR)


def loggia(o, d, c, ton, k):
    """Tapis, jarres et consoles en retrait de l'axe praticable de 2,40 m."""
    r = Random(60661+k)
    socle(o, c, p(0., -.085, 0.), (4.356, .23, 8.729), PLATRE, GRÈS)
    o.bloc(p(0., .04, 0.), (1.66, .016, 6.563), ton, ÉTOFFE)
    for s in (-1, 1):
        d.bloc(p(s*.661, .052, 0.), (.107, .006, 6.542), LIN, ÉTOFFE)
        for i in range(9):
            b = p(s*.651, .057, (i-4)*.736)
            d.face([b+Z*.105, b+X*.102, b-Z*.105, b-X*.102], OR, ÉTOFFE)
        a = p(s*2.013, 0., 0.)
        u = Z*s
        baie(o, d, a+Y*.033, u, ton, k, True)
        for i in (-1, 1):
            x = p(s*1.706, 0., 2.254*i)
            socle(o, c, x+Y*.319, (.587, .639, 1.544), BOIS_CLAIR, BOIS)
            if (i+s+k)%3:
                for j in range(3):
                    pot(d, x+Z*(j-1)*.471+Y*.641, .181, r.uniform(.282, .532),
                        (GRENADE, VERT, BLANC, CUIR)[(j+k)%4], True, 8)
            else:
                for j in range(5):
                    a0 = x+Z*(j-2)*.288+Y*.657
                    b0 = a0+Y*r.uniform(.913, 1.663)+X*s*.145
                    o.fut(a0, b0, .138, .132, (MER, SAFRAN, LIN)[j%3], ÉTOFFE, 9)
                    disque(d, b0, Y, .086, .055, CUIR, BOIS, 8)
            d.bloc(x+X*.265*s+Y*1.991, (.085, .216, 1.201), ton, ÉMAIL)
    for i in (-2, -1, 0, 1, 2):
        o.bloc(p(0., 3.987, 1.741*i), (4.263, .236, .199), BOIS_NOIR, BOIS)
        if i%2:
            q = p(0., 3.347, 1.741*i)
            lanterne(o, q, X, 1.204)
            d.fut(q+Y*.367, q+Y*.543, .024, .024, OR, LAITON, 6)


def maison(g, k):
    teinte = (LIN, "d48b5d", "f7c28c", ARGILE, "e3ae83", "e5b07a")[k]
    email = (MER, GRENADE, BLEU, SAFRAN, NUIT, VERT)[k]
    m = Modele(g, "LoggiaDuRelais"+str(k))
    o, d, c = m.o, m.d, m.c
    loggia(o, d, c, email, k)
    for s in (-1, 1):
        q = p(s*4.183, 1.884, 0.)
        socle(o, c, q, (4.32, 4.355, 8.604), teinte, CHAUX)
        o.bloc(p(s*4.183, .157, 0.), (4.362, .591, 8.679), PLATRE, BLOC)
        o.bloc(p(s*4.183, .527, 0.), (4.344, .157, 8.644), email, ÉMAIL)
        for a in range(3):
            baie(o, d, p(s*6.341, 1.32, (a-1)*2.68), -Z*s, email, k+a)
    socle(o, c, p(0., 4.155, 0.), (12.701, .298, 8.625), teinte, CHAUX)
    for s in (-1, 1):
        q = Z*(4.298*s)
        u = X*s
        v = Z*s
        for t in (-1, 1):
            a = q+u*t*2.237+v*.109
            o.taille_douce(a+Y*1.221, (.441, 2.725, .346), teinte, GRÈS, coupe=.096)
            for y, h, couleur in ((.535, .172, email), (2.261, .244, LIN), (2.439, .11, email)):
                o.bloc(a+Y*y, (.535, h, .412), couleur, ÉMAIL)
            baie(o, d, q+u*t*4.283+Y*1.344, u, email, k+t)
            visser(d, q+u*t*3.125+Y*3.431+v*.047, u, .292, email)
        a = q+Y*2.447
        cintre(o, a+v*.142, u, v, 1.987, 1.327, .288, .402, LIN, GRÈS, 17,
               claveaux=True, cle=.094)
        cintre(o, a+v*.196, u, v, 1.927, 1.265, .065, .202, email, ÉMAIL, 18)
        for j in range(16):
            def sommet(i):
                t = i*pi/16
                return a+u*(2.047*cos(t))+Y*(1.405*sin(t))
            b, e = sommet(j), sommet(j+1)
            o.face([b, b+Y*(4.111-b.y), e+Y*(4.111-e.y), e], teinte, CHAUX)
        if (k+s)%3:
            toile(o, d, q+u*4.31+v*.555+Y*3.57, u, 2.917, 1.055, .129, email, 7, .372)
            for j in (-1, 1):
                a = q+u*(4.31+j*1.432)
                o.poutre(a+Y*2.598, a+Y*3.187+v*1.057, .093, BOIS_NOIR)
    terrasse(o, d, c, Y*4.263, 12.773, 8.702, teinte, email, k)
    # Les différentes silhouettes restent visibles depuis les deux arrivées.
    haut = (4.321, 3.051, 0., 3.628, 0., 3.657)[k]
    a = p((0., 2.278, -2.677, -3.427, 0., 1.486)[k], 4.503, -.113)
    largeur = (7.14, 6.22, 0., 4.31, 0., 7.944)[k]
    if haut:
        socle(o, c, a+Y*(haut*.5), (largeur, haut, 5.37), teinte, CHAUX)
        for u in (X, -X, Z, -Z):
            v = u.cross(Y)
            w, e = (largeur, 5.37) if u.x else (5.37, largeur)
            q = a+v*e*.5
            n = round(w/2.496)
            for i in range(n):
                b = q+u*((i-(n-1)*.5)*2.03)+Y*(haut*.43-.476)
                baie(o, d, b, u, email, i+k)
            o.bloc(q+Y*(haut-.234), (w+.039, .124, .081), email, ÉMAIL, equerre(u))
        terrasse(o, d, c, a+Y*haut, largeur, 5.37, teinte, email, 2)
    if k in (0, 2, 4):
        r = (2.421, 0., 2.347, 0., 1.802)[k]
        coupole(o, d, a+Y*(haut+.225), r, r*1.251, email)
        if k!=2:
            for s in (-1, 1):
                coupole(o, d, p(s*4.39, 4.561, -.044), 1.447, 1.671, email, 14)
    else:
        q = p(-4.029 if k!=3 else 3.587, 4.515, 1.)
        toile(o, d, q+Y*2.641, X, 3.001, 3.868, .361, email, 7)
        for s in (-1, 1):
            for t in (-1, 1):
                b = q+X*s*1.43+Z*t*1.88
                o.poutre(b, b+Y*2.716, .121, BOIS_NOIR)
    return m.enregistrer()
