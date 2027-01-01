"""Petits éléments de bois, plâtre et céramique pour les villes à pans de bois."""
from math import cos, sin, tau

from fabrique_blender import (
    X, Y, equerre, disque, anneau, melange, PLEIN, BOIS,
    GRÈS, ÉMAIL, LAITON, TUILE, CHAUX, VITRE,
)

MURS = "lexio_charpentes"
FINS = "lexio_ferrures"
RUE = "lexio_venelles"
VERGER = "lexio_ombrages"
NOIX, BRUN, MIEL, JAUNE = "563329", "78452d", "b47947", "ebae39"
ACAJOU, ROUGE, POMME, VERT = "903d31", "c04e44", "9fb742", "378269"
MER, LAC, BLEU, NUIT = "2b8082", "7ab9bd", "416193", "2d4352"
OR, CHAUD, CRAIE, LAIT, LIN = "dda553", "ffca80", "e5dbc6", "fff0cf", "e6cb99"
GRIS, OMBRE, PIERRE, BRONZE = "afa79a", "767878", "c2b9a2", "7e5734"
EMAILS = (MER, ACAJOU, BLEU, VERT, ROUGE, NUIT, JAUNE, LAC)


class Motif:
    """Une pose porte son volume, ses contacts et ses détails à courte portée."""
    def __init__(self, g, nom, banque=RUE):
        self.g, self.nom, self.banque = g, nom, banque
        self.o = g.lot(banque, nom, "Silhouettes de Lexio", modele=True)
        self.d = g.lot(FINS, "Proche"+nom, "Ornements de Lexio", modele=True)
        self.c = g.contact(banque, nom)

    def enregistrer(self):
        self.g.ajouter(self.banque, self.o, self.c)
        self.g.ajouter(FINS, self.d)
        return self

    def poser(self, q, angle=0., e=1., fin=77, loin=0):
        self.g.pose(self.banque, self.nom, q, angle, e, loin)
        if self.d.faces:
            self.g.pose(FINS, self.d.nom, q, angle, e, fin)


def solide(o, c, q, taille, ton, mat=GRÈS, u=X):
    o.bloc(q, taille, ton, mat, equerre(u))
    if c is not None:
        c.bloc(q, taille, PIERRE, PLEIN, equerre(u))


def etoile(o, q, u, v, rayon, ton, n=8, coeur=.423, mat=ÉMAIL):
    """Marqueterie dans le plan (u, v)."""
    def dent(i):
        a = i*tau/(2*n)
        return q+(u*cos(a)+v*sin(a))*rayon*(1. if i%2==0 else coeur)
    for i in range(2*n):
        o.face([q, dent(i), dent(i+1)], ton if i%2==0 else melange(ton, .79), mat)


def rosace(o, q, u, rayon, ton, n=8):
    v = u.cross(Y)
    disque(o, q, v, rayon, .043, ton, ÉMAIL, n*2)
    etoile(o, q+v*.025, u, Y, rayon*.89, LIN, n)
    disque(o, q+v*.029, v, rayon*.183, .016, OR, LAITON, n)
    anneau(o, q+v*.034, u, Y, rayon*.948, .027, OR, LAITON, n*2)


def croisee(o, d, q, u, largeur, h, ton, volets=0):
    """Un rectangle continu pour le verre, puis les meneaux et le tableau."""
    v = u.cross(Y)
    axes = equerre(u)
    w = largeur*.5
    o.bloc(q, (largeur, h, .092), "91b5bd", VITRE, axes)
    for s in (-1, 1):
        a = q+u*(s*(w+.049))
        o.bloc(a+v*.047, (.107, h+.187, .188), BRUN, BOIS, axes)
        b = q+Y*s*(h*.5+.054)
        o.bloc(b+v*.054, (largeur+.391, .113, .273), LIN if s<0 else NOIX, GRÈS, axes)
        if volets:
            x = a+u*(s*.283)+v*.048
            o.bloc(x, (.435, h*.983, .118), ton, BOIS, axes)
            if volets==1:
                for i in (-1, 1):
                    d.bloc(x+v*.079+Y*i*h*.314, (.449, .077, .056), MIEL, BOIS, axes)
                d.poutre(x+v*.087+u*.195+Y*h*.282, x+v*.087-u*.195-Y*h*.282, .048, NOIX)
            elif volets==2:
                for i in range(5):
                    d.bloc(x+v*.062+Y*(i-2)*h*.17, (.321, .093, .045), BRUN, BOIS, axes)
    o.bloc(q+v*.077, (.084, h, .072), NOIX, BOIS, axes)
    d.bloc(q+v*.076+Y*h*.192, (largeur, .058, .047), BRUN, BOIS, axes)
    for s in (-1, 1):
        d.bloc(q+v*.067+u*s*w*.5, (.028, h, .047), MIEL, BOIS, axes)


def toit(o, d, c, q, u, largeur, prof, h, ton, croupe=.0):
    """Deux pans et deux croupes de longueur indépendante du débord.

    Les tuiles ont un égout réel. Les noues, les abouts de faîtière et les
    têtes des chevrons restent visibles depuis la venelle et depuis les toits.
    """
    v = u.cross(Y)
    r = largeur*.5
    e = prof*.5
    a = max(.141, r-croupe)
    fa = q+Y*h
    o.poutre(fa-u*(a+.268), fa+u*(a+.268), .229, NOIX)
    for s in (-1, 1):
        bas = q+v*(e*s)
        t = [bas-u*r, fa-u*a, fa+u*a, bas+u*r]
        if s>0:
            t.reverse()
        o.face(t, ton, TUILE)
        if c is not None:
            c.face(t, LIN)
        dessous = [b-Y*.192 for b in t]
        o.face(dessous[::-1], BRUN, BOIS)
        o.poutre(bas-u*r-Y*.103, bas+u*r-Y*.103, .233, NOIX)
        e0 = q+u*(s*r)
        bout = fa+u*(s*a)
        rebord = [e0-v*e, bout, e0+v*e]
        if s<0:
            rebord.reverse()
        if croupe>.05:
            o.face(rebord, ton, TUILE)
            o.face([b-Y*.187 for b in rebord[::-1]], BRUN, BOIS)
            if c is not None:
                c.face(rebord, LIN)
        else:
            o.face(rebord, LAIT, CHAUX)
            o.poutre(e0, bout, .144, BRUN)
        for t0 in (-1, 1):
            o.poutre(e0+v*e*t0, bout, .214, melange(ton, .731), TUILE)
        o.poutre(e0-v*e-Y*.102, e0+v*e-Y*.102, .226, NOIX)
        for i in range(1, max(round(largeur/1.316), 3)):
            x = r*(2*i/max(round(largeur/1.316), 3)-1.)
            b = bas+u*x-Y*.284
            d.poutre(b-v*s*.492, b+v*s*.186, .156, BRUN)
        d.fut(bout-Y*.083, bout+Y*.341, .139, .069, OR, LAITON, 7)
        d.boule(bout+Y*.378, (.091, .141, .091), OR, LAITON, 7, 4)
    if a>1.41:
        n = round(a*2/.797)
        for i in range(n):
            x = -a+2*a*i/n
            d.fut(fa+u*x, fa+u*(x+2*a/n), .183, .153, melange(ton, 1.137), TUILE, 7)
