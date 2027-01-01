"""Résidence haute de Stachion, 006. Origine du dessin (2200, -2675).

Sections L019 et L036, fiche 006 et passage du manga relevé pp. 32–39.
Le dessin de détail et la galerie qui franchit la voie sont interprétés.
Le socle marque l'accès de la cour. Le deuxième sous-sol reste indépendant.
"""
from math import pi, sin, cos, tau
from random import Random

from fabrique_blender import (
    Fabrique, point as p, X, Y, Z, equerre, pale, radial, disque,
    anneau, cintre, feuille, corolle, melange, GRÈS, BOIS, CUIVRE,
    PLEIN, LAMPE, ÉMAIL, LAITON, FER, MOUSSE, PETALE, TRONC, TERRE,
)
from stachion_rues import modele, socle, cadre, damier, lumignon
from karluin_rue import gerbe, pot

ORIGINE = p(2200.,24.,-2675.)
PIERRES, FINITIONS = "stachion_residence", "stachion_ciselures"
ALB, MIEL, OCRE, GRIS = "e9e1c8", "d2ba92", "a6673e", "787782"
BASALTE, NOIR, LAURIER, VERT = "464458", "252735", "39605a", "267270"
BRONZE, OR, LUMIERE = "806142", "e1a95a", "ffe193"
EAU, VERRE, BOIS_FONCE = "389c9d", "437886", "693944"
ZERO = p(0.,0.,0.)


class Forme:
    """Un contact unique par prototype et la même matrice pour les détails."""
    def __init__(self,g,nom,groupe):
        self.g,self.nom = g,nom
        self.o = modele(g,PIERRES,nom,groupe)
        self.c = g.contact(PIERRES,nom)
        self.d = modele(g,FINITIONS,nom+"Fin",groupe+" · finitions")

    def __iter__(self):
        return iter((self.o,self.d,self.c))

    def finir(self):
        self.g.ajouter(PIERRES,self.o,self.c)
        self.g.ajouter(FINITIONS,self.d)
        return self

    def poser(self,q,a=0.,e=1.,detail=111):
        self.g.pose(PIERRES,self.nom,ORIGINE+q,a,e)
        self.g.pose(FINITIONS,self.nom+"Fin",ORIGINE+q,a,e,detail)


def fût(o,d,t,u,h):
    """Fût cannelé posé sur une base octogonale."""
    v = u.cross(Y)
    o.bloc(t+Y*.23,(1.13,.46,1.14),GRIS,GRÈS,equerre(u))
    o.fut(t+Y*.42,t+Y*(h-.52),.423,.371,ALB,GRÈS,12)
    for i in range(-2,3):
        q = u*sin(i*.524)+v*cos(i*.524)
        d.fut(t+q*.409+Y*.96,t+q*.362+Y*(h-1.11),.033,.026,MIEL,GRÈS,5)
    for y,r,tinte in ((.53,.541,ALB),(.71,.481,OR),(h-.83,.444,OR),(h-.68,.49,ALB)):
        disque(o,t+Y*y,Y,r,.175,tinte,GRÈS if tinte==ALB else LAITON,8)
    o.fut(t+Y*(h-.613),t+Y*(h-.244),.454,.698,MIEL,GRÈS,8)
    o.bloc(t+Y*(h-.123),(1.39,.246,1.353),ALB,GRÈS,equerre(u))
    for j in (-1,1):
        disque(d,t+Y*(h-.415)+v*.596+u*.396*j,v,.164,.125,OR,LAITON,8)


def baie(g,allumee):
    m = Forme(g,"BaieAmbre" if allumee else "BaieBleue","Croisées")
    o,d,c = m
    socle(o,c,p(0,0,.066),(2.914,3.719,.21),MIEL)
    o.bloc(p(0,0,.149),(2.625,3.427,.161),BASALTE,GRÈS)
    pale(o,p(0,0,.247),X,Y,2.273,3.146,LUMIERE if allumee else VERRE,LAMPE if allumee else ÉMAIL)
    o.bloc(p(0,-1.774,.237),(3.126,.223,.638),ALB,GRÈS)
    o.bloc(p(0,1.803,.189),(3.168,.181,.482),ALB,GRÈS)
    cadre(d,p(0,0,.236),X,2.348,3.207,BRONZE,LAITON,.127,.144)
    for i in (-1,0,1):
        o.bloc(p(.545*i,0,.28),(.097 if i==0 else .058,3.199,.091),NOIR,FER)
        o.bloc(p(0,.762*i,.297),(2.327,.071,.089),NOIR,FER)
        for j in (-1,1):
            d.bloc(p(.545*i,.762*j,.354),(.114,.112,.062),OR,LAITON)
    for i in (-1,1):
        q = X*(i*.985)
        d.bloc(q-Y*1.956+Z*.186,(.228,.294,.443),ALB,GRÈS)
        d.bloc(q+Y*1.91+Z*.208,(.436,.175,.458),OR,LAITON)
    d.bloc(Y*1.869+Z*.208,(.429,.349,.471),VERT,ÉMAIL)
    return m.finir()


def ailes(g):
    m = Forme(g,"AileDesGrilles","Habitation")
    o,d,c = m
    # Une embrasure profonde de 90 cm sur le palier haut.
    socle(o,c,p(0,1.21,-9.2),(28.,3.98,18.4),GRIS)
    socle(o,c,p(0,6.1,-9.65),(28.,5.8,17.5),MIEL)
    socle(o,c,p(0,13.2,-9.2),(28.,8.4,18.4),ALB)
    for s in (-1,1):
        socle(o,c,p(8.13*s,6.1,-.45),(11.74,5.8,.9),MIEL)
    for y,b,h,teinte in ((.43,.42,.86,BASALTE),(2.78,.53,.44,ALB),
                           (3.104,.51,.188,MIEL),(8.766,.65,.431,ALB),
                           (9.166,.35,.313,VERT),(13.48,.46,.184,MIEL),
                           (17.273,.578,.427,ALB),(17.653,.842,.373,VERT)):
        o.bloc(p(0,y,-9.2),(28+b,h,18.4+b),teinte,GRÈS)
    socle(o,c,p(0,17.824,-9.2),(29.156,.267,19.5),MIEL)
    socle(o,c,p(0,5.899,-.821),(4.52,5.41,.148),BOIS_FONCE,BOIS)
    for a in range(18):
        x = (a-8.5)*.242
        d.bloc(p(x,5.78,-.747),(.235,5.097,.082),melange(BOIS_FONCE,.86+.22*sin(a)),BOIS)
    for s in (-1,1):
        q = X*(1.105*s)-Z*.658+Y*5.855
        cadre(o,q,X,2.132,5.299,BRONZE,LAITON,.14,.181)
        for j in range(3):
            t = q+Y*(j-1)*1.587
            cadre(d,t+Z*.108,X,1.76,1.395,OCRE,BOIS,.106,.094)
            damier(d,t+Z*.128,X,.916,VERT,2*j+1)
        anneau(d,q-X*.701*s+Z*.254-Y*.986,X,Y,.169,.028,OR,LAITON,12)
        disque(d,q-X*.701*s+Z*.184-Y*.815,Z,.112,.193,OR,LAITON,8)
        fût(o,d,p(2.893*s,3.2,.359),X,5.485)
        c.bloc(p(2.893*s,5.968,.359),(.823,5.524,.813),GRIS,PLEIN)
        lumignon(d,p(s*3.913,5.517,.09),X,LUMIERE)
        fût(o,d,p(12.99*s,3.2,.087),X,13.956)
    for i in range(4):
        u = radial(i*pi/2)
        v = u.cross(Y)
        w,ep = (28,18.4) if not i%2 else (18.4,28)
        a = p(0,0,-9.2)+v*(ep/2)
        for j in range(1,round(w/.731)):
            t = a+u*(j/round(w/.731)-.5)*w+Y*16.98+v*.204
            d.bloc(t,(.28,.431,.418),MIEL,GRÈS,equerre(u))
            d.bloc(t+v*.236,(.151,.231,.094),OR,LAITON,equerre(u))
        # Soubassement appareillé, rainures dans la pierre grise.
        for j in range(13):
            pale(d,a+Y*(.12+j*.2)+v*.017,u,Y,w,.009,BASALTE,GRÈS)
        for j in range(round(w/.4)):
            pale(d,a+Y*1.354+v*.019+u*(j*.4-w/2),u,Y,.013,2.479,BASALTE,GRÈS)
        socle(o,c,a+Y*18.436-v*.104,(w,.981,.316),ALB,GRÈS,u)
        o.bloc(a+Y*18.961-v*.095,(w,.107,.38),BRONZE,LAITON,equerre(u))
    # Les petits lanternons à montée carrée restent sous le couronnement central.
    socle(o,c,p(0,18.978,-9.2),(14.215,2.04,8.71),BASALTE)
    for i in range(3):
        q = p(0,20.177+i*.362,-9.2)
        socle(o,c,q,(15.16-i*1.281,.42,9.71-i*1.112),LAURIER if i%2 else VERT,CUIVRE)
    for s in (-1,1):
        for j in range(9):
            pale(o,p((j-4)*1.513,19.001,-9.2+s*4.371),X*s,Y,1.168,1.38,"ffbb73",LAMPE)
    return m.finir()


def escalier(g):
    m = Forme(g,"DoubleVolee","Accès")
    o,d,c = m
    socle(o,c,p(0,1.197,1.5),(15.4,4.006,3.0),MIEL)
    o.bloc(p(0,3.116,1.5),(15.487,.168,3.105),ALB,GRÈS)
    n, giron, marche = 20,.384,.16
    for i in range(n):
        hauteur = (i+1)*marche
        q = p(0,hauteur,3.+(n-i-.5)*giron)
        o.bloc(q-Y*(hauteur/2+.24),(13.54,hauteur+.48,giron),MIEL,GRÈS)
        o.bloc(q-Y*.041+Z*.022,(13.62,.082,giron+.052),ALB,GRÈS)
        d.bloc(q-Y*.119+Z*.196,(13.51,.018,.025),BRONZE,LAITON)
        for j in range(-5,6):
            pale(d,q+X*(j*1.143)+Y*.002,X,-Z,.009,giron,GRIS,GRÈS)
    # La rampe simple de collision évite les ressauts à la hauteur de l'œil.
    haut = p(0,3.2,3.)
    bas = p(0,0,3.+n*giron)
    c.face([bas-X*6.811,bas+X*6.811,haut+X*6.811,haut-X*6.811],GRIS,PLEIN)
    for s in (-1,1):
        for i in range(5):
            q = p(s*7.214,3.85-i*.8,3.12+i*1.861)
            socle(o,c,q-Y*((q.y+.413)/2),(.914,q.y+.413,1.947),MIEL)
            o.bloc(q,(1.046,.164,1.982),ALB,GRÈS)
            if i%2==0:
                o.bloc(q+Y*.356,(.634,.629,.65),VERT,ÉMAIL)
                lumignon(d,q+Y*.837-Z*.47,X,LUMIERE)
        a = haut+X*s*7.214+Y*1.108
        b = bas+X*s*7.214+Y*1.108
        o.poutre(a,b,.161,OR,LAITON,.198)
    return m.finir()


def galerie(g):
    m = Forme(g,"GalerieSolaire","Voûte haute")
    o,d,c = m
    # La rue nord de 8 m reste traversante, même entre les piles de la voûte.
    socle(o,c,p(0,14.88,-9.2),(12.48,11.16,19.2),ALB)
    for s in (-1,1):
        u,v = X*s,Z*s
        a = p(0,5.48,-9.2)+v*9.587
        cintre(o,a,u,v,5.682,3.8,.765,1.187,MIEL,GRÈS,31,claveaux=True,cle=.231)
        cintre(c,a,u,v,5.682,3.8,.765,1.187,GRIS,PLEIN,16)
        cintre(o,a+v*.268,u,v,5.609,3.711,.093,.968,BRONZE,LAITON)
        for t in (-1,1):
            q = a+u*(6.042*t)-Y*5.48
            fût(o,d,q,u,5.59)
            c.bloc(q+Y*2.75,(.95,5.5,.86),GRIS,PLEIN)
        # Comblement des écoinçons derrière les claveaux.
        for j in range(25):
            x = -6.+(j+.5)*.48
            h = 5.48+3.8*max(0.,1.-(x/5.682)**2)**.5
            o.bloc(a+u*x+Y*((9.45+h)*.5-5.48)-v*.218,(.48,9.45-h,.414),ALB,GRÈS,equerre(u))
        # Rosace de cuivre à seize branches sur le portail.
        q = a+Y*9.32+v*.108
        disque(o,q,v,4.355,.35,VERT,ÉMAIL,32)
        disque(o,q+v*.195,v,3.879,.14,BASALTE,GRÈS,32)
        for r,teinte in ((4.31,OR),(3.926,ALB),(2.562,OR),(1.453,OR)):
            anneau(o,q+v*.369,u,Y,r,.111,teinte,LAITON,40)
        for j in range(16):
            b = tau*j/16
            rayon = u*cos(b)+Y*sin(b)
            cote = Y*cos(b)-u*sin(b)
            t = q+v*.318
            o.poutre(t+rayon*1.41,t+rayon*3.926,.131,OR,LAITON)
            for k in (-1,1):
                d.poutre(t+rayon*2.476,t+rayon*3.684+cote*(.456*k),.059,OR,LAITON)
            disque(d,t+rayon*3.321+v*.159,v,.135,.178,LUMIERE,LAMPE,8)
            d.boule(t+rayon*4.137,(.093,.093,.093),OR,LAITON,5,3)
        damier(o,q+v*.408,u,1.86,VERT,2)
        for j in range(17):
            t = a+Y*14.305+u*((j-8)*.721)+v*.175
            o.bloc(t,(.433,.472,.467),MIEL,GRÈS,equerre(u))
        for j in (-1,1):
            q = a+u*5.596*j+v*.103
            o.bloc(q+Y*9.401,(.53,9.937,.652),MIEL,GRÈS,equerre(u))
            d.bloc(q+Y*9.401+v*.32,(.171,9.922,.12),OR,LAITON,equerre(u))
    # Caissons et lanternes du passage.
    for j in range(5):
        z = -1.84-3.68*j
        for i in range(-1,2):
            q = p(3.683*i,9.189,z)
            o.bloc(q,(3.624,.264,3.517),VERT,ÉMAIL)
            for s in (-1,1):
                d.bloc(q+X*s*1.54-Y*.142,(.112,.144,3.21),OR,LAITON)
                d.bloc(q+Z*s*1.541-Y*.142,(3.07,.145,.116),OR,LAITON)
            if i==0:
                o.fut(q-Y*.157,q-Y*.909,.053,.063,OR,LAITON,8)
                o.bloc(q-Y*1.261,(.637,.723,.637),LUMIERE,LAMPE)
                for k in (-1,1):
                    o.bloc(q-Y*1.261+Y*k*.343,(.742,.098,.742),BRONZE,LAITON)
            else:
                disque(d,q-Y*.249,Y,.451,.119,OR,LAITON,8)
    for s in (-1,1):
        for j in range(5):
            q = p(s*5.926,0,-1.84-j*3.68)
            u = Z*s
            damier(d,q+Y*2.229,u,1.63,VERT,j)
            cadre(o,q+Y*2.256,u,2.52,3.11,ALB,GRÈS,.208,.31)
            lumignon(d,q+Y*4.372,u,LUMIERE)
        q = p(0,9.812,-9.2)+Z*s*9.767
        o.bloc(q,(12.79,.587,.831),MIEL,GRÈS)
    for y,l,e,h,t in ((20.45,13.418,20.23,.43,MIEL),(20.838,13.898,20.776,.37,VERT),
                     (21.16,14.25,21.13,.37,OR),(21.529,14.62,21.721,.386,LAURIER),
                     (22.584,10.3,14.165,1.796,GRIS)):
        socle(o,c,p(0,y,-9.2),(l,h,e),t,GRÈS)
    for i in range(4):
        u = radial(i*pi/2)
        v = u.cross(Y)
        m0 = 7 if i%2==0 else 9
        for j in range(m0):
            q = p(0,22.58,-9.2)+v*(7.10 if i%2==0 else 5.171)+u*((j-(m0-1)/2)*1.369)
            pale(o,q,u,Y,1.07,1.42,LUMIERE,LAMPE)
            cadre(d,q+v*.069,u,1.169,1.53,OR,LAITON)
    for j in range(7):
        socle(o,c,p(0,23.618+.419*j,-9.2),(11.3-j*1.533,.435,15.148-j*1.966),
              VERT if j%2 else LAURIER,CUIVRE)
    for j in (-1,1):
        t = p(0,26.,-9.2+1.708*j)
        o.fut(t,t+Y*2.88,.159,.044,OR,LAITON,8)
        o.boule(t+Y*2.396,(.249,.393,.249),OR,LAITON,8,4)
    return m.finir()


def grille(g):
    m = Forme(g,"GrilleDesCours","Grille")
    o,d,c = m
    socle(o,c,Y*.011,(10.,.924,.573),GRIS)
    o.bloc(Y*.487,(10.13,.144,.645),MIEL,GRÈS)
    c.bloc(Y*1.947,(10.04,2.823,.112),GRIS,PLEIN)
    for j in range(25):
        t = X*((j-12)*.4)
        h = 3.563+.267*cos(pi*j/6)
        o.bloc(t+Y*((h+.55)/2),(.073,h-.55,.073),NOIR,FER)
        d.fut(t+Y*h,t+Y*(h+.263),.108,.008,OR,LAITON,4)
        d.bloc(t+Y*(h-.083),(.143,.086,.146),OR,LAITON)
        if j%3==0:
            anneau(d,t+Y*2.488,X,Y,.48,.034,BRONZE,LAITON,12)
    for y in (.774,1.067,2.969,3.185):
        o.bloc(Y*y,(10.,.086,.148),NOIR,FER)
    return m.finir()


def pilier(g):
    m = Forme(g,"PileDesCours","Grille")
    o,d,c = m
    socle(o,c,Y*1.978,(1.382,5.196,1.382),MIEL)
    for y,l,h,t in ((.172,1.754,.949,GRIS),(.695,1.54,.168,ALB),
                    (3.823,1.607,.192,OR),(4.31,1.647,.242,MIEL),(4.596,1.863,.216,ALB)):
        o.bloc(Y*y,(l,h,l),t,GRÈS)
    for s in (-1,1):
        damier(d,Y*2.643+Z*s*.713,X*s,.931,VERT,4)
        cadre(d,Y*2.333+Z*s*.73,X*s,1.226,2.824,ALB,GRÈS,.124,.091)
    o.bloc(Y*5.269,(.97,1.221,.971),LUMIERE,LAMPE)
    for a in (-1,1):
        for b in (-1,1):
            d.bloc(p(a*.487,5.29,b*.487),(.112,1.278,.111),BRONZE,LAITON)
        o.bloc(Y*(5.294+a*.596),(1.241,.116,1.24),LAURIER,CUIVRE)
    o.fut(Y*5.894,Y*6.367,.837,.173,VERT,CUIVRE,4,angle=pi/4)
    o.boule(Y*6.41,(.146,.146,.146),OR,LAITON)
    return m.finir()


def bassin(g):
    m = Forme(g,"EauDesFeuilles","Jardins")
    o,d,c = m
    r = Random(52398)
    socle(o,c,Y*.027,(7.846,.707,19.718),GRIS)
    o.bloc(Y*.396,(7.201,.075,19.03),EAU,ÉMAIL)
    for s in (-1,1):
        for v,w,u in ((X,7.78,-Z),(Z,19.72,X)):
            l = 19.776 if v==X else 7.177
            q = v*(s*(w*.5-.136))
            o.bloc(q+Y*.424,(l,.232,.428),ALB,GRÈS,equerre(u))
            d.bloc(q+Y*.307+v*s*.219,(l,.049,.043),OR,LAITON,equerre(u))
        # Deux vasques opposées et leurs filets d'eau.
        t = Z*(s*6.112)+Y*.409
        for y,b,h in ((.1,1.186,.264),(.447,.641,.479),(.739,.863,.232),(1.034,.422,.487)):
            disque(o,t+Y*y,Y,b,h,ALB,GRÈS,8)
        o.fut(t+Y*1.186,t+Y*1.529,.412,1.24,VERT,ÉMAIL,12)
        disque(o,t+Y*1.53,Y,1.27,.098,OR,LAITON,12)
        disque(o,t+Y*1.583,Y,1.173,.024,EAU,ÉMAIL,12)
        c.bloc(t+Y*.832,(1.632,1.714,1.632),GRIS,PLEIN)
        for k in range(8):
            v = radial(k*pi/4)
            points = [t+v*(1.105+j*.098)+Y*(1.586+.033*j-.0191*j*j) for j in range(11)]
            d.courbe(points,.025,"99dbd2",ÉMAIL,5)
            anneau(d,t+v*2.091+Y*.039,X,Z,.228,.017,"dce2b2",ÉMAIL,9)
    for j in range(25):
        t = p(r.uniform(-2.828,2.828),.459,r.uniform(-3.39,3.39))
        u = radial(r.random()*tau)
        disque(d,t,Y,r.uniform(.153,.31),.033,r.choice(("598254","679070","84a553")),MOUSSE,9)
        if j%3==0:
            corolle(d,t+Y*.028,u,u.cross(Y),.194,r.choice(("eda1a1","fff1cd")),nb=8)
    return m.finir()


def charme(g,k):
    m = Forme(g,"Cime"+str(k),"Jardins")
    o,d,c = m
    r = Random(8833+183*k)
    # Couleur des bourgeons et port changent de part et d'autre du bassin.
    socle(o,c,Y*.071,(3.36,.656,3.36),MIEL)
    o.bloc(Y*.418,(3.047,.082,3.047),BOIS_FONCE,TERRE)
    o.fut(Y*.436,Y*4.594,.311,.151,"674a38",TRONC,9)
    c.bloc(Y*2.497,(.524,4.466,.524),GRIS,PLEIN)
    for j in range(8):
        u = radial(j*2.384)
        q = u*r.uniform(1.184,2.026)+Y*(3.52+.361*j)
        t = Y*(1.513+.27*j)
        o.courbe([t,t.lerp(q,.418)+u*.345,q],[.143,.127,.056],"7a5035",TRONC,6)
        o.boule(q,(1.536,1.306,1.483),r.choice(("487150","5a7948","648857")),MOUSSE,7,5)
        for i in range(28):
            v = radial(i*2.393)
            h = r.uniform(-.922,1.036)
            a = q+v*(1.396-.382*h*h)+Y*h
            b = v*.564+Y*r.uniform(-.27,.492)
            feuille(d,a,b,v.cross(Y)*.226,r.choice(("739150","799854","84a44e","487d56")))
            if r.random()<.42:
                d.boule(a+b*.752,(.182,.155,.187),r.choice(
                    ("fedebc","efad7e") if k else ("ffdac3","eda1af")),PETALE,5,3)
    for j in range(6):
        gerbe(d,radial(j*1.047)*1.117+Y*.459,r,.98,n=7)
    return m.finir()


def parterre(g):
    m = Forme(g,"RiveFleurie","Jardins")
    o,d,c = m
    socle(o,c,Y*.048,(5.821,.632,1.724),GRIS)
    o.bloc(Y*.386,(5.927,.138,1.824),MIEL,GRÈS)
    r = Random(873)
    for j in range(7):
        q = X*(j-3)*.775+Y*.598
        o.boule(q,(.682,.444,.723),r.choice(("387256","556c3d","768a50")),MOUSSE,7,4)
        for i in range(4):
            t = q+radial(i*2.19)*.45+Y*.324
            u = radial(i+.3)
            corolle(d,t+Y*.074,u,u.cross(Y),r.uniform(.115,.224),
                    r.choice(("ffe4c1","f59691","bd8be1")),nb=7)
    return m.finir()


def socle_cache(g):
    """Sculpture originale en deux ailes de cuivre. Le socle reste au repos."""
    m = Forme(g,"SocleCourArriere","Cour")
    o,d,c = m
    socle(o,c,Y*.051,(4.26,.669,4.249),GRIS)
    for s in (-1,1):
        o.bloc(X*s*1.623+Y*.096+Z*2.917,(.096,.142,4.231),BRONZE,LAITON)
        for j in range(5):
            d.bloc(X*s*1.625+Y*.184+Z*(3.114+j*.41),(.233,.059,.129),OR,LAITON)
    for j,(l,y,h,t) in enumerate(((3.82,.52,.368,ALB),(3.36,.828,.249,VERT),
                                  (2.813,1.617,1.563,MIEL),(3.102,2.471,.236,ALB),
                                  (3.502,2.666,.159,BRONZE))):
        socle(o,c,Y*y,(l,h,l),t)
    for i in range(4):
        u = radial(i*pi/2)
        v = u.cross(Y)
        damier(d,Y*1.613+v*1.417,u,1.036,VERT,i)
    t = Y*2.744
    anneau(o,t+Y*2.02,X,Y,1.909,.167,VERT,CUIVRE,36)
    centred = t+Y*1.996
    o.boule(centred,(.491,.491,.491),OR,LAITON,12,6)
    tige = (Y+X*.382).normalized()*1.884
    o.fut(centred-tige,centred+tige,.071,.071,BRONZE,LAITON,8)
    anneau(d,centred,X,Z,.717,.038,OR,LAITON,24)
    for s in (-1,1):
        for i in range(8):
            b = X*(s*(1.474+.232*i))+Y*(1.328+.488*i)
            a = t+X*(s*.095*i)+Y*.135
            o.courbe([a,a+X*(s*1.348)+Y*.551,t+b+Z*(s*.35)],
                     [.279,.201,.029],VERT if i%2 else BRONZE,CUIVRE,7)
            d.boule(t+b+Z*(s*.35),(.095,.12,.099),OR,LAITON)
    return m.finir()


def berceau(g):
    m = Forme(g,"BerceauDeCuivre","Jardins")
    o,d,c = m
    r = Random(6391)
    for s in (-1,1):
        t = X*s*2.389
        o.bloc(t+Y*3.556,(.327,.404,11.702),BOIS_FONCE,BOIS)
        for j in (-1,0,1):
            q = t+Z*j*4.991
            socle(o,c,q+Y*1.441,(.364,4.133,.353),BRONZE,BOIS)
            socle(o,c,q+Y*.206,(.697,.78,.716),GRIS)
            o.bloc(q+Y*3.243,(.633,.391,.685),MIEL,GRÈS)
            if j:
                lumignon(d,q+Y*2.27,-Z*s,LUMIERE)
        q = Z*s*2.89-X*1.118
        pot(d,q,.439,.769,VERT,True)
        gerbe(d,q+Y*.726,r,1.953,n=10)
    socle(o,c,-X*1.511+Y*.497,(.769,.161,3.471),MIEL)
    for s in (-1,1):
        socle(o,c,p(-1.5,.137,s*1.296),(.537,.573,.425),GRIS)
    for j in range(13):
        t = Y*3.886+Z*(j-6)*.868
        o.bloc(t,(5.968,.255,.229),LAURIER,BOIS)
        for i in range(5):
            a = t+X*(i-2)*1.177
            if r.random()<.56:
                o.boule(a+Y*.117,(.965,.398,.872),r.choice(("556f39","476e48")),MOUSSE,6,3)
                for k in range(7):
                    q = a+radial(2.396*k)*.566
                    grappe = q-Y*r.uniform(.167,.615)
                    d.fut(a+Y*.119,grappe,.033,.016,LAURIER,TRONC,4)
                    d.boule(grappe,(.133,r.uniform(.20,.463),.144),
                            r.choice(("dbb7ea","ae8ac4","9274bc")),PETALE,6,3)
    return m.finir()


def chemin(g):
    m = Forme(g,"CheminDeFeuille","Dallage")
    o,d,c = m
    socle(o,c,Y*.003,(5.8,.064,3.99),"a7957d")
    # Les joints visibles ne modifient pas le contact continu sous les pieds.
    for j in range(10):
        for i in range(5):
            t = p((j-4.5)*.58,.037,(i-2)*.798)
            pale(d,t,X,-Z,.564,.78,melange(MIEL,.92+.103*sin(2.61*j+i)),GRÈS)
            if j in (0,9):
                pale(d,t+Y*.002,X,-Z,.161,.163,VERT,ÉMAIL)
    return m.finir()


def construire(racine,nom):
    g = Fabrique(nom,"stachion",racine)
    galerie(g).poser(ZERO,detail=212)
    ailes0,volee = ailes(g),escalier(g)
    baies = [baie(g,i) for i in (0,1)]
    fer,pile = grille(g),pilier(g)
    miroir,berceau0,sol = bassin(g),berceau(g),chemin(g)
    arbres = [charme(g,k) for k in (0,1)]
    massif = parterre(g)
    # Le second accès reste identifiable dans l'angle nord-ouest de la cour.
    socle_cache(g).poser(p(-31.,0,-28.24))
    r = Random(93456)
    for s in (-1,1):
        a = X*(20*s)
        ailes0.poser(a,detail=161)
        volee.poser(a)
        for et,h in enumerate((5.959,11.44,15.46)):
            for face in (-1,1):
                for j in range(6):
                    if et==0 and face==1 and j in (2,3):
                        continue
                    q = a+p((j-2.5)*4.067,h,0. if face==1 else -18.4)
                    baies[int(r.random()<.258)].poser(q,0. if face==1 else pi)
            for j in range(4):
                q = p(34*s,h,-2.62-4.383*j)
                baies[int(r.random()<.238)].poser(q,-s*pi/2)
        for j in range(9):
            sol.poser(a+Z*(18.56+4*j),detail=60)
        for x,t in ((6.395,1.18),(15.77,1.),(24.23,1.),(40.325,1.084)):
            pile.poser(p(s*x,0,17.832),e=t)
            g.eclairer(ORIGINE+p(s*x,5.182*t,17.832),LUMIERE,6.826,.961)
        for x,b in ((6.395,15.77),(24.23,40.325)):
            fer.poser(p(s*(x+b)/2,0,17.832),e=((b-x)/10,1,1))
        miroir.poser(p(s*11.792,0,36.025))
        berceau0.poser(p(s*32.161,0,36.027),pi if s==1 else 0.)
        for k,(x,z) in enumerate(((11.737,21.592),(11.774,50.124),(28.73,23.874),
                                 (38.175,27.084),(38.109,45.432),(27.356,49.83),
                                 (39.421,-20.4),(40.41,3.535),(13.527,-27.76))):
            taille = r.uniform(.846,1.333)
            arbres[(k+(s==1))%2].poser(p(s*x,0,z),r.random()*tau,taille)
        for x,z,direction in ((29.658,27.123,0.),(31.154,45.015,0.),
                             (24.58,32.06,pi/2),(24.58,39.979,pi/2),
                             (10.531,-21.277,0.),(20.653,-29.673,0.),
                             (38.42,-7.2,pi/2),(38.42,-14.365,pi/2)):
            massif.poser(p(s*x,0,z),direction)
        for t in (12.817,27.21):
            g.eclairer(ORIGINE+p(t*s,2.1,10.551),LUMIERE,5.267,.769)
        g.eclairer(ORIGINE+p(20*s,6.213,1.068),LUMIERE,6.673,1.213)
        g.eclairer(ORIGINE+p(32.16*s,2.74,36.04),LUMIERE,7.344,.946)
    for z in (-1.84,-9.2,-16.56):
        g.eclairer(ORIGINE+p(0,7.498,z),LUMIERE,8.52,1.574)
    # Les contacts cachés restent sur la même case que le modèle à l'atelier.
    for ligne,objets in enumerate(g.lots.values()):
        index = 0
        for objet in objets:
            if not objet.name.startswith("Appuis"):
                index += 1
            objet.location = (35*(index%5), -35*(index//5+ligne*4), 0)
    g.finir(p(70.,0.,94.),123.,appuis=[PIERRES])
