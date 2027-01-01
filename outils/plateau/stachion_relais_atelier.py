"""Objets de relais à poser en jeu. X en façade, Z vers la rue.

La même matrice sert aux contacts, au volume et aux finitions. On peut
réemployer un modèle sans exporter le village ni la distribution du 006.
"""
from math import cos, sin, tau
from random import Random

from fabrique_blender import (
    X, Y, Z, point as p, radial, disque, anneau, lanterne, cable,
    feuille, melange, PLEIN, BOIS, LAITON, ÉTOFFE, GRÈS, ÉMAIL, FRUIT, TRONC, LIMBE,
)
from aride_blender import palmier, rosette
from karluin_rue import pot
from stachion_rues import socle

BASE = "relais_argile"
FIN = "relais_incrustations"
GRÈVE = "relais_selenite"
OLIVE, VERT, MER, NUIT, BLEU = "7e9141", "228476", "24969a", "203f57", "365689"
CUIR, BOIS_NOIR, BOIS_CLAIR, OR = "aa4b33", "653825", "b77841", "e2ad55"
LIN, BLANC, SAFRAN, GRENADE = "ecd6a7", "fff0cf", "f9ae30", "ae334a"
PLATRE, ARGILE = "d9a06a", "bb6842"


class Modele:
    def __init__(self, g, nom, banque=BASE):
        self.g, self.nom, self.banque = g, nom, banque
        self.o = g.lot(banque, nom, "Volumes du relais", modele=True)
        self.d = g.lot(FIN, "Proche"+nom, "Terres cuites et incrustations", modele=True)
        self.c = g.contact(banque, nom)

    def enregistrer(self):
        self.g.ajouter(self.banque, self.o, self.c)
        self.g.ajouter(FIN, self.d)
        return self

    def poser(self, q, angle=0., e=1., fin=77, loin=0):
        self.g.pose(self.banque, self.nom, q, angle, e, loin)
        if self.d.faces:
            self.g.pose(FIN, self.d.nom, q, angle, e, fin)


def visser(o, q, u, r, ton, n=8):
    """Rosace marquetée de deux étoiles. Posée sur un plan vertical."""
    v = u.cross(Y)
    disque(o, q, v, r, .038, ton, ÉMAIL, 2*n)
    a = q+v*.025
    disque(o, a, v, .334*r, .02, OR, LAITON, n)
    for j in range(n):
        d = j*tau/n
        f = (u*cos(d)+Y*sin(d))*r
        t = (Y*cos(d)-u*sin(d))*r*.16
        o.face([a+.34*f, a+.61*f-t, a+.94*f, a+.61*f+t], LIN, ÉMAIL)
    anneau(o, a, u, Y, .952*r, .016, OR, LAITON, 2*n)


def toile(o, d, q, u, largeur, profondeur, creux, ton, n=9, inclinaison=.0):
    """Banne déployée entre deux tringles. Festons bicolores, ourlet en corde."""
    v = u.cross(Y)
    def pli(i, t):
        b = creux*(4*t*(1-t))+.013*sin(2.78*i+.763*t)
        return q+u*(largeur*(i/n-.5))+v*profondeur*(t-.5)-Y*(b+t*inclinaison)
    for i in range(n):
        teinte = ton if i%2==0 else LIN
        for j in range(5):
            a, b = j*.2, (j+1)*.2
            o.face([pli(i, a), pli(i, b), pli(i+1, b), pli(i+1, a)], teinte, ÉTOFFE)
        a, b = pli(i, 1.), pli(i+1, 1.)
        c = (a+b)*.5-Y*.28
        o.face([a, b, b-Y*.132, c, a-Y*.132], teinte, ÉTOFFE)
        d.courbe([a-Y*.134, c, b-Y*.134], .017, OR, BOIS, 5)
        d.fut(c, c-Y*.119, .018, .046, GRENADE if i%2 else BLEU, ÉTOFFE, 6)
    for t in (0., 1.):
        o.poutre(pli(0, t)-u*.13, pli(n, t)+u*.13, .093, BOIS_NOIR)
    for i in (0, n):
        o.courbe([pli(i, j*.2) for j in range(6)], .031, BOIS_CLAIR, BOIS, 6)


def pied(o, c, q, h, ton, e=.16):
    x = q-Y*.382
    y = q+Y*h
    o.fut(x, y, e, e*.81, BOIS_NOIR, BOIS, 9)
    c.fut(x, y, e, e*.82, BOIS_NOIR, PLEIN, 7)
    for z, k, t in ((.215, 1.57, LIN), (.42, 1.51, ton), (.63, 1.24, OR),
                    (h-.151, 1.36, OR), (h+.061, 1.28, ton)):
        disque(o, q+Y*z, Y, e*k, .186, t, ÉMAIL if t==ton else GRÈS, 9)
    o.fut(y+Y*.151, y+Y*(.18+1.733*e), e*1.04, .013, OR, LAITON, 9)


def echoppe(g, k):
    """Marchandises en volumes, depuis les plateaux jusqu'aux goulots."""
    m = Modele(g, "Marchand"+str(k))
    o, d, c = m.o, m.d, m.c
    teinte = (GRENADE, VERT, BLEU)[k]
    r = Random(860+k)
    socle(o, c, p(0., .417, .26), (3.76, 1.11, 1.014), BOIS_NOIR, BOIS)
    socle(o, c, p(0., 1.002, .26), (3.99, .117, 1.129), BOIS_CLAIR, BOIS)
    for i in range(-4, 5):
        d.bloc(p(i*.406, .54, .776), (.389, .778, .053),
               melange(teinte, 1.+.118*cos(i*2.7)), BOIS)
        visser(d, p(i*.406, .607, .819), X, .134, NUIT if i%2 else CUIR, 5+k)
    for s in (-1, 1):
        for z in (-1.257, 1.086):
            pied(o, c, p(s*2.024, 0., z), 3.36-.18*z, teinte, .109)
        o.poutre(p(s*2.024, 3.58, -1.26), p(s*2.024, 3.158, 1.09), .112, BOIS_CLAIR)
        pot(d, p(s*1.415, 0., -.986), .403, .851+.223*s, teinte, True, 10)
        d.poutre(p(s*1.965, 3.18, 1.08), p(s*1.671, 2.626, 1.08), .036, OR)
        lanterne(d, p(s*1.671, 2.395, 1.08), X, .814)
    toile(o, d, p(0., 3.64, -.079), X, 4.672, 2.77, .246, teinte, 11, .466)
    for i in range(5):
        q = p((i-2)*.752, 1.062, .294)
        if k==0:
            pot(o, q, .324, .243, (MER, GRENADE, SAFRAN)[i%3], True, 10)
            ton = ("a03337", "eeab26", "a6ad58", "92422c", "d86b27")[i]
            for j in range(25):
                a = j*2.399
                t = q+radial(a)*(.049*j**.5)+Y*(.445-j*.0074+r.uniform(-.031, .031))
                d.boule(t, (.068, .083, .068), melange(ton, r.uniform(.81, 1.2)), FRUIT, 6, 3)
                if j%5==1:
                    feuille(d, t+Y*.069, radial(a)*.126+Y*.036, radial(a+1.57)*.064, OLIVE)
        elif k==1:
            for j in range((2, 1, 2, 2, 1)[i]):
                a = q+Z*(.152-j*.317)+X*r.uniform(-.146, .146)
                e = r.uniform(.68, 1.18)
                t = a+Y*(.527*e)
                pot(o, a, .194, .379*e, (GRENADE, MER, BLANC, VERT, BLEU)[i], True, 10)
                d.fut(a+Y*.337*e, t, .088, .054, MER, ÉMAIL, 10)
                disque(d, t, Y, .089, .056, OR, LAITON, 9)
                d.fut(t, t+Y*.116, .044, .058, BOIS_CLAIR, BOIS, 7)
        else:
            for j in range(2+i%3):
                t = q+Y*(.082+j*.161)+Z*r.uniform(-.066, .066)
                couleur = (GRENADE, LIN, SAFRAN, MER, CUIR)[(i+j)%5]
                o.taille_douce(t, (.694, .158, .688), couleur, ÉTOFFE, k=0, coupe=.056)
                for s in (-1, 1):
                    d.bloc(t+X*s*.186, (.064, .165, .707), NUIT if i%2 else LIN, ÉTOFFE)
    return m.enregistrer()


def halte(g, k):
    """Un abri de bord de piste sur quatre pieds. La terre reste le sol."""
    m = Modele(g, "AbriDuSel"+str(k))
    o, d, c = m.o, m.d, m.c
    couleur = (MER, CUIR, GRENADE)[k]
    for s in (-1, 1):
        for z in (-1.8, 1.8):
            t = p(s*2.561, 0., z)
            pied(o, c, t, 3.475-.108*z, couleur)
            o.poutre(t+Y*2.58, t+Y*(3.448-.108*z)-X*s*.806, .131, BOIS_CLAIR)
        q = p(1.967*s, .33, -.252)
        socle(o, c, q, (.719, .66, 2.916), PLATRE)
        o.taille_douce(q+Y*.361, (.781, .116, 2.99), couleur, ÉTOFFE, k=2, coupe=.047)
        for k0 in (-1, 0, 1):
            t = q+Y*.458+Z*.911*k0
            d.bloc(t, (.776, .05, .159), SAFRAN, ÉTOFFE)
        t = p(2.43*s, 2.541, 1.861)
        d.poutre(t+Y*.2, t+Y*.58, .049, BOIS_NOIR)
        lanterne(o, t, X, .97)
    toile(o, d, p(0., 3.71, 0.), X, 5.771, 4.017, .314, couleur, 13, .442)
    if k==1:
        cable(o, p(-2.569, 3.248, -1.811), p(2.569, 3.248, -1.811), .214)
        for j in range(-4, 5):
            a = p(.479*j, 3.034+.00742*j*j, -1.8)
            d.face([a-X*.201, a+X*.201, a-Y*.292+Z*.1], (GRENADE, BLANC, SAFRAN)[j%3], ÉTOFFE)
    return m.enregistrer()


def cycas(o, d, c, k):
    r = Random(681+k)
    h = .831+.374*k
    o.fut(-Y*.24, Y*h, .257, .187, "604d39", TRONC, 9)
    c.fut(-Y*.24, Y*h, .247, .169, OLIVE, PLEIN, 7)
    for j in range(12):
        u = radial(j*2.398)
        v = u.cross(Y)
        t = Y*h-u*.017
        ton = r.choice(("426444", "6e963d", "53855e", "7e962c"))
        longueur = 1.546-.044*j
        def centre(a):
            return t+longueur*(u*a+Y*((.658+j*.071)*a-.963*a*a))
        o.courbe([centre(i*.25) for i in range(5)], (.045, .032, .027, .021, .009), ton, LIMBE, 5)
        for i in range(1, 9):
            b = centre(i*.112)
            for s in (-1, 1):
                feuille(d if i%3==0 else o, b, (u*.141+v*s*.193+Y*.058)*(1.-.031*i), u*.073, ton)
    disque(o, Y*h, Y, .164, .261, SAFRAN, FRUIT, 9)


def plantes(g):
    result = {}
    for nom, recette in (("Dattier", palmier), ("Cycas", cycas)):
        for k in range(2):
            m = Modele(g, nom+"DuRelais"+str(k))
            recette(m.o, m.d, m.c, k)
            result[nom+str(k)] = m.enregistrer()
    for i in range(3):
        m = Modele(g, "HerbesDuSel"+str(i))
        r = Random(621+i)
        if i==0:
            rosette(m.o, r, .643, "768448", 15)
        else:
            for j in range(17):
                u = radial(j*2.4)
                t = u*r.uniform(.02, .285)-Y*.046
                axe = u*r.uniform(.103, .396)+Y*r.uniform(.217, .388+i*.136)
                feuille(m.o, t, axe, u.cross(Y)*.05, r.choice((OLIVE, "9e934a", "c08c4b")))
                if j%4==0:
                    m.d.fut(t+axe*.7, t+axe*1.24, .021, .037, LIN if i==1 else SAFRAN, FRUIT, 6)
        result["Herbe"+str(i)] = m.enregistrer()
    return result
