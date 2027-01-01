"""Volumes des venelles. Le commerce reste indépendant du corps de maison."""
from math import cos, sin, tau
from random import Random

from fabrique_blender import (
    X, Y, Z, point as p, equerre, disque, anneau, lanterne, cintre,
    BOIS, GRÈS, ÉMAIL, LAITON, CHAUX, BLOC,
    FRUIT, TERRE, ÉTOFFE, FER,
)
from karluin_rue import pot, banne, jardiniere, vantail
from lexio_ville_atelier import (
    MURS, Motif, solide, croisee, toit, rosace, NOIX, BRUN, MIEL, ACAJOU, ROUGE, VERT, MER, BLEU, NUIT, OR, CRAIE, LAIT,
    LIN, GRIS, OMBRE, PIERRE, BRONZE, EMAILS,
)

# Étages sur rue, enduit, couverture, menuiserie, retrait de la croupe.
FACADES = (
    (2, "f3dcc0", "b45b43", MER, .0),
    (1, "ffebb6", "518284", ACAJOU, 3.346),
    (2, "f5cf9f", "764453", BLEU, .0),
    (3, "dce5d2", "54807a", VERT, 1.471),
    (1, "e6bea6", "c76947", NUIT, .0),
    (2, "fff4d9", "8e4933", VERT, 3.912),
    (1, "ece7d7", "4f5b78", MER, .0),
    (2, "f0b281", "9c4438", BLEU, 2.337),
    (2, "d9cdb5", "67778a", ACAJOU, .0),
    (3, "f3dfb2", "3f706d", BLEU, 3.439),
    (1, "f9e3cb", "c87540", NUIT, 4.342),
    (2, "ffefcc", "885835", MER, .0),
)
TRAVERSES = (0, 3, 5, 9)


def potelet(o, d, q, h, ton):
    o.taille_douce(q+Y*(.5*h), (.301, h, .301), NOIX, BOIS, coupe=.049)
    for y, t in ((.224, GRIS), (.485, LIN), (h-.219, ton)):
        o.bloc(q+Y*y, (.444, .424 if y<.3 else .129, .444), t, GRÈS)
    d.bloc(q+Y*(h-.467), (.331, .11, .33), OR, LAITON)


def porche(o, d, c, t):
    for s in (-1, 1):
        a = p(5.01*s, 1.798, 0.)
        solide(o, c, a, (5.819, 3.931, 9.79), PIERRE, BLOC)
        o.bloc(p(5.01*s, .197, 0.), (5.884, .633, 9.828), OMBRE, GRÈS)
        q = Z*s*4.932+Y*2.452
        u = X*s
        cintre(o, q, u, Z*s, 2.081, 1.037, .329, .477, CRAIE, GRÈS, 17,
               claveaux=True, cle=.077)
        for i in range(12):
            def bord(j):
                a0 = tau*j/24
                return q+u*(2.165*cos(a0))+Y*(1.171*sin(a0))-Z*s*.069
            b, v = bord(i), bord(i+1)
            o.face([b, b+Y*(3.747-b.y), v+Y*(3.747-v.y), v], PIERRE, BLOC)
        a = X*s*2.073
        o.bloc(a+Y*1.214, (1.581, 2.361, .038), BRUN, BOIS, equerre(Z*s))
        vantail(d, a+Y*.05, Z*s, 1.546, 2.335, BRUN, OR, 7, True, False)
        for j in (-1, 1):
            croisee(o, d, a+Z*j*2.84+Y*1.711, Z*s, 1.3, 1.43, t)
            potelet(o, d, X*s*2.278+Z*j*4.937, 2.441, t)
    solide(o, c, Y*.0, (4.248, .069, 9.951), GRIS, GRÈS)
    solide(o, c, Y*3.771, (15.82, .252, 9.787), NOIX, BOIS)
    for j in (-2, -1, 0, 1, 2):
        o.bloc(p(0., 3.604, 1.798*j), (4.314, .214, .146), BRUN, BOIS)
        for s in (-1, 1):
            a = p(s*2.031, 3.472, 1.798*j)
            d.poutre(a-X*s*.556, a-Y*.551, .101, MIEL)
    lanterne(o, Y*3.044, e=1.043)
    d.fut(Y*3.352, Y*3.571, .037, .049, OR, LAITON, 6)


def balcon(o, d, c, q, u, largeur, ton):
    v = u.cross(Y)
    t = q+v*.634
    solide(o, c, t, (largeur, .243, 1.347), NOIX, BOIS, u)
    c.bloc(q+v*1.23+Y*.583, (largeur, 1.148, .141), LIN, axes=equerre(u))
    for s in (-1, 1):
        x = q+u*(s*(largeur*.5-.176))
        o.poutre(x-Y*.889, x+v*1.227-Y*.08, .177, BRUN)
        o.poutre(x+Y*1.147, x+v*1.231+Y*1.147, .125, ton)
    o.bloc(q+v*1.233+Y*1.148, (largeur, .171, .148), ton, BOIS, equerre(u))
    for j in range(17):
        b = q+v*1.233+u*(largeur*.96*(j/16-.5))
        o.bloc(b+Y*.612, (.117 if j%4 else .159, 1.026, .111), BRUN, BOIS, equerre(u))
        if j%4==0:
            d.bloc(b+Y*.827, (.18, .122, .16), OR, LAITON, equerre(u))


def fenil(o, d, c, t, couleur):
    """Lanternon vitré à la place du pignon."""
    solide(o, c, t, (3.573, 5.313, 3.411), LAIT, CHAUX)
    for a in (X, Z, -X, -Z):
        v = a.cross(Y)
        q = t+v*(1.704 if a.x else 1.782)
        croisee(o, d, q+Y*1.006, a, 1.32, 1.791, couleur, 1)
        o.bloc(q+Y*2.153, (3.534, .187, .319), NOIX, BOIS, equerre(a))
    toit(o, d, c, t+Y*2.584, X, 4.532, 4.364, 2.718, couleur, 2.062)
    o.fut(t+Y*5.173, t+Y*6.477, .089, .044, OR, LAITON, 8)
    d.face([t+Y*6.417, t+Y*6.234+X*1.227, t+Y*5.973], ROUGE, ÉTOFFE)


def loge(g, k):
    """Oriel sur consoles. Le cadran à deux aiguilles coiffe les maisons du levant."""
    m = Motif(g, "LogeDuMidi"+str(k), MURS)
    o, d, c = m.o, m.d, m.c
    ton = (MER, ACAJOU, BLEU)[k]
    solide(o, c, p(0., .12, .912), (3.647, .241, 2.134), NOIX, BOIS)
    solide(o, c, p(0., 1.49, .824), (3.313, 2.582, 1.893), LAIT, CHAUX)
    for s in (-1, 1):
        a = X*1.387*s
        o.poutre(a-Y*.816, a+Z*1.578, .191, BRUN)
        o.poutre(a+Z*.638-Y*.463, a+Z*.638, .109, MIEL)
        o.bloc(p(s*1.581, 1.416, 1.757), (.191, 2.437, .227), NOIX, BOIS)
        croisee(o, d, p(1.663*s, 1.411, .869), -Z*s, .994, 1.468, ton)
    if k==2:
        t = p(0., 1.494, 1.81)
        disque(o, t, Z, 1.219, .163, NOIX, BOIS, 32)
        disque(o, t+Z*.093, Z, 1.071, .052, LIN, ÉMAIL, 32)
        anneau(o, t+Z*.119, X, Y, 1.13, .044, OR, LAITON, 32)
        for j in range(12):
            z = X*sin(j*tau/12)+Y*cos(j*tau/12)
            d.poutre(t+Z*.145+z*.796, t+Z*.145+z*.967, .064, BRONZE)
        o.poutre(t+Z*.167, t+Z*.167-X*.412+Y*.341, .074, NOIX)
        o.poutre(t+Z*.176, t+Z*.176+X*.691+Y*.368, .072, MER)
        disque(d, t+Z*.22, Z, .111, .078, OR, LAITON)
    else:
        croisee(o, d, p(0., 1.562, 1.775), X, 1.701, 1.407, ton, k+1)
        jardiniere(o, p(0., .667, 1.833), X, Random(764+k))
        for i in range(-3, 4):
            q = p(i*.401, .271, 1.897)
            d.bloc(q, (.071, .367, .061), MIEL, BOIS)
    toit(o, d, c, p(0., 2.636, .897), Z, 2.432, 4.029, 1.318, ton)
    if k==2:
        d.fut(p(.0, 3.966, 2.044), p(.0, 4.853, 2.044), .041, .023, OR, LAITON, 8)
        d.face([p(.0, 4.836, 2.044), p(.972, 4.624, 2.056),
                p(.0, 4.414, 2.044)], ROUGE, ÉTOFFE)
    return m.enregistrer()


def maison(g, k):
    m = Motif(g, "MaisonDesRayons"+str(k), MURS)
    o, d, c = m.o, m.d, m.c
    etages, ton, tuiles, email, croupe = FACADES[k]
    traverse = k in TRAVERSES
    if traverse:
        porche(o, d, c, email)
    else:
        solide(o, c, Y*1.738, (15.839, 4.006, 9.79), PIERRE, BLOC)
        o.bloc(Y*.173, (15.926, .598, 9.896), OMBRE, GRÈS)
    for s in (-1, 1):
        q = Z*s*4.907
        u = X*s
        if not traverse:
            # Garder le dormant en silhouette et les clous de forge à proximité.
            o.bloc(q+Y*1.244, (1.631, 2.458, .039), email, BOIS, equerre(u))
            vantail(d, q+Y*.037, u, 1.585, 2.418, email, OR, 7, k%2==0, False)
            for x in (-1, 1):
                o.bloc(q+u*(x*.919)+Y*1.289, (.173, 2.713, .214), BRUN, BOIS)
            o.bloc(q+Y*2.677, (2.193, .243, .287), NOIX, BOIS)
            rosace(d, q+Y*3.162+Z*s*.042, u, .252, email)
        for i in (-1, 1):
            a = q+u*(i*5.067)
            croisee(o, d, a+Y*1.808, u, 3.52, 1.973, email, int(s<0 and i>0))
            if s<0:
                banne(d, a+Y*3.37, u, 3.851, .889, .48, email, 5)
            t = q+u*(i*7.611)
            potelet(o, d, t, 3.73, email)
        a = X*s*7.937
        for z in (-2.412, 2.412):
            croisee(o, d, a+Z*z+Y*1.717, -Z*s, 1.689, 1.677, email, 1)
    haut = 3.712+3.174*etages
    solide(o, c, Y*(haut*.5+1.856), (16., haut-3.712, 9.987), ton, CHAUX)
    for j in range(etages):
        y = 3.713+3.174*j
        o.bloc(Y*y, (16.323, .292, 10.317), NOIX, BOIS)
        for u, largeur, ep, n in ((X, 16., 5., 4), (-X, 16., 5., 4),
                                  (Z, 10., 8., 2), (-Z, 10., 8., 2)):
            v = u.cross(Y)
            q = v*(ep+.026)+Y*y
            a = largeur/n
            for i in range(n):
                b = q+u*((i+.5-n*.5)*a)
                w = 1.408 if (k+i+j)%3 else 1.724
                croisee(o, d, b+Y*1.534, u, w, 1.521, email, (k+j+i)%3)
                for s in (-1, 1):
                    t = b+u*s*(a*.5-.123)+v*.049
                    if i==0 and s<0 or s>0:
                        o.bloc(t+Y*1.53, (.185, 3.071, .174), BRUN, BOIS, equerre(u))
                    if (k+j)%2==0 or i in (0, n-1):
                        o.poutre(t+Y*2.114, t-u*(s*.805)+Y*3.071, .136, BRUN)
                if i%2==0 and j==0 and v.z!=1.:
                    o.poutre(b-Y*.757-v*.061, b+v*.372-Y*.143, .121, NOIX)
            if (k+j)%3:
                o.bloc(q+Y*2.611, (largeur, .129, .117), BRUN, BOIS, equerre(u))
        if (k+j)%4==2:
            balcon(o, d, c, p(2.139 if k%2 else -1.68, y, 4.992), X, 5.977, email)
    # Quatre familles de volumes indépendantes du métier en rez-de-chaussée.
    t = Y*(haut+.056)
    if k in (0, 4, 8):
        for s in (-1, 1):
            toit(o, d, c, t+s*X*4.172, Z, 10.953, 8.331,
                 2.958+s*.472, tuiles, 0.)
            o.poutre(t+X*s*4.172+Z*5.511, t+X*s*4.172+Z*5.511+Y*(2.893+s*.472), .112, BRUN)
            rosace(d, t+X*s*4.172+Z*5.533+Y*1.314, X, .579, email)
    else:
        toit(o, d, c, t, X, 16.932, 11.168, 3.085+.123*(k%5), tuiles, croupe)
        if k in (2, 9, 11):
            fenil(o, d, c, t+p(3.846 if k==2 else -3.878, 2.394, .437), email)
        if k in (1, 5, 6, 10):
            for i in (-1, 1):
                b = t+p(i*3.831, 1.149, 3.339)
                o.bloc(b, (2.326, 2.569, 2.344), ton, CHAUX)
                croisee(o, d, b+Z*1.184+Y*.397, X, 1.212, 1.116, email)
                toit(o, d, None, b+Y*1.24, Z, 2.912, 2.761, 1.039, tuiles)
    a = t+p(-5.81 if k%3==1 else 5.636, 2.119, -2.296)
    o.bloc(a, (1.173, 4.822, 1.141), PIERRE, BLOC)
    o.bloc(a+Y*2.416, (1.446, .219, 1.411), BRUN, GRÈS)
    for s in (-1, 1):
        disque(d, a+Y*2.672+X*s*.315, Y, .221, .432, ACAJOU, TERRE, 8)
    return m.enregistrer()


def marchand(g, k):
    """Un module normalisé va sous la croisée de droite ou de gauche."""
    m = Motif(g, "MetierDesRayons"+str(k))
    o, d, c = m.o, m.d, m.c
    ton = EMAILS[k]
    banne(o, p(0., 3.241, .019), X, 4.544, 1.289, .381, ton, 7)
    if k%2:
        solide(o, c, p(0., .429, .533), (3.134, .907, .677), BRUN, BOIS)
        o.bloc(p(0., .92, .533), (3.262, .106, .762), MIEL, BOIS)
        for j in range(6):
            t = p((j-2.5)*.484, .976, .591)
            if k==1:
                d.boule(t+Y*.153, (.207, .168, .254), "c9863d", FRUIT, 8, 4)
                for i in (-1, 0, 1):
                    d.bloc(t+Y*.304+Z*i*.093, (.229, .016, .027), LIN, FRUIT)
            elif k==3:
                pot(d, t, .189, .407+.117*cos(j*2.013), EMAILS[j], True, 8)
            elif k==5:
                for i in range(1+j%4):
                    d.bloc(t+Y*(.061+i*.121), (.418, .114, .494), EMAILS[(i+j)%8], BOIS)
                    d.bloc(t+Y*(.061+i*.121)+Z*.249, (.314, .074, .015), LIN, GRÈS)
            else:
                d.fut(t, t+Y*.639, .187, .183, EMAILS[j], ÉTOFFE, 9)
                disque(d, t+Y*.637, Y, .201, .057, MIEL, BOIS, 9)
    else:
        jardiniere(d, p(.0, .731, .077), X, Random(739+k))
    # Les enseignes se lisent de profil depuis les deux bouts de la rue.
    b = p(-2.086, 2.294, .683)
    o.poutre(b+Y*.641-Z*.714, b+Y*.641+Z*.471, .096, NOIX)
    o.poutre(b+Y*.63, b+Y*.397, .061, BRONZE, FER)
    disque(o, b, X, .428, .109, BRUN, BOIS, 10)
    for s in (-1, 1):
        rosace(d, b+X*s*.056, -Z*s, .348, ton, 5+k%5)
    lanterne(d, p(2.143, 2.311, .328), e=.819)
    o.poutre(p(2.143, 2.56, 0.), p(2.143, 2.56, .411), .081, BRUN)
    return m.enregistrer()
