"""Le jardin des godets, sur la place de Suribus.

La roue de l'ancienne citerne, la coupe de l'aqueduc et la loggia sont des
compositions originales. L'ensemble s'appuie sur le sol de la rive orientale.
"""
from math import sin, cos, tau, pi
from random import Random

from fabrique_blender import (
    point, X,Y,Z, anneau, disque, radial, equerre, lanterne,
    cintre, pale, melange, ÉMAIL, CUIVRE, GRÈS, BOIS, FER, LAITON, FRUIT,
    PLEIN, TRONC, ÉTOFFE,
)
from gradins_blender import gradins
from karluin_rue import gerbe,pot
from karluin_verger import brassee
from stachion_abords import bloc, support
from stachion_jardins_plan import PAVILLON, SOL, TERRASSE, ROUE
from stachion_jardins import (BRUN, CHENE, OR, PIERRE, CRAIE, PLAQUE, FERME, MER,
                             LAGOON, ARGILE, VERTS, fleurs)

BLEU,ECUME,EAU,ROUGE,FLAMME,VERRE="1a5174","def7e5","76c8bd","ad2d43","ffb756","367c86"


def P(x,h,z):
    return point(x,SOL+h,z)


def noria_sur_axe(o,d,c,p,u,rayon,nb):
    """Le pivot horizontal fixe godets, chevilles, deux jantes et chevalets."""
    v=u.cross(Y)
    p=p+Y*(rayon+.923)
    for s in (-1,1):
        a=p+v*s*.398
        for r,e,col,mat in ((.42,.116,CHENE,BOIS),(.49,.071,OR,LAITON),
                            (.914,.104,BRUN,BOIS),(.947,.078,OR,LAITON),(1.,.112,CHENE,BOIS)):
            anneau(o,a,u,Y,r*rayon,e,col,mat,nb*3)
        for i in range(nb//2):
            t=tau*i/(nb//2)
            f=u*cos(t)+Y*sin(t)
            q=a+f*rayon
            o.poutre(a,q,.177,CHENE,BOIS)
            disque(d,q+v*(s*.081),v,.088,.091,OR,LAITON,7)
            w=a+f*.42*rayon
            for sign in (-1,1):
                k=t+sign*tau/nb
                m=a+(u*cos(k)+Y*sin(k))*rayon*.912
                o.poutre(w,m,.089,BRUN,BOIS)
            disque(o,w+v*(s*.076),v,.176,.097,BLEU,ÉMAIL,9)
            disque(d,w+v*(s*.132),v,.103,.071,OR,LAITON,6)
    for i in range(nb):
        a=tau*(i+.48)/nb
        f=u*cos(a)+Y*sin(a)
        t=(Y*cos(a)-u*sin(a))*.951+f*.309
        q=p+f*rayon
        o.poutre(q-v*.467,q+v*.467,.096,FERME,FER)
        j=q+t*.116
        o.fut(j-t*.353,j+t*.029,.168,.322,(MER,ARGILE,VERRE)[i%3],ÉMAIL,10)
        o.fut(j+t*.029,j+t*.217,.322,.281,ARGILE,CUIVRE,10)
        disque(o,j+t*.211,t,.301,.076,OR,LAITON,10)
        disque(d,j+t*.251,t,.236,.014,FERME,ÉMAIL,10)
        for y in (-1,1):
            o.poutre(q+v*.394*y,q+v*.267*y+t*.223,.051,OR,LAITON)
        if i%2==0:
            disque(d,j+t*.261,t,.198,.013,EAU,ÉMAIL,10)
    disque(o,p,v,.213,2.77,BRUN,BOIS,12)
    disque(o,p,v,.547,1.153,CHENE,BOIS,12)
    for s in (-1,1):
        q=p+v*s*1.082
        for i in (-1,1):
            t=q+u*i*1.063-Y*(rayon+.423)
            o.poutre(t,q,.276,MER,BOIS)
            o.bloc(t+Y*.213,(.447,.466,.437),PIERRE,GRÈS,equerre(u))
        o.bloc(q-Y*.116,(.982,.438,.455),BRUN,BOIS,equerre(u))
        disque(o,q+v*s*.246,v,.393,.169,OR,LAITON,12)
        disque(d,q+v*s*.371,v,.25,.159,BLEU,ÉMAIL,8)
        disque(d,q+v*s*.477,v,.122,.089,OR,LAITON,6)
    # La tablette enserre les montants. L'eau ne requiert aucun pas vertical.
    p=p-Y*(rayon+.923)
    for h,l,w,e,t,m in ((.071,8.284,2.917,.171,PIERRE,GRÈS),
                         (.337,8.071,2.701,.437,LAGOON,ÉMAIL),
                         (.551,8.15,2.756,.106,CRAIE,GRÈS),
                         (.621,7.838,2.433,.047,EAU,ÉMAIL)):
        o.bloc(p+Y*h,(l,e,w),t,m,equerre(u))
    c.bloc(p+Y*.311,(8.213,.651,2.837),PIERRE,PLEIN,equerre(u))
    c.bloc(p+Y*(rayon+.912),(2.*rayon+.619,2.*rayon+.514,1.197),BRUN,PLEIN,equerre(u))
    for s in (-1,1):
        o.poutre(p+v*1.377*s+Y*.528-u*4.06,p+v*1.377*s+Y*.528+u*4.06,.081,OR,LAITON)
        for j in range(19):
            q=p+Y*.317+u*((j-9)*.403)+v*s*1.361
            disque(o,q,v,.128,.057,CRAIE,ÉMAIL,4)
            disque(d,q+v*s*.037,v,.076,.056,OR,ÉMAIL,4)
        q=p+u*s*3.296+Y*.653
        for j in range(4):
            t=q+u*(j*.219-.349)
            anneau(d,t,u,v,.261,.014,ECUME,ÉMAIL,10,.39,3.7,rayon_v=.114)


def garde(o,d,c,a,b):
    u=(b-a).normalized()
    v=u.cross(Y)
    t=(a+b)*.5
    L=(b-a).length
    c.bloc(t+Y*.533,(L,1.118,.117),BRUN,PLEIN,equerre(u))
    for h,e,col,mat in ((.086,.16,PIERRE,GRÈS),(.315,.041,OR,LAITON),(.936,.061,MER,FER),(1.091,.119,BRUN,BOIS)):
        o.poutre(a+Y*h,b+Y*h,e,col,mat)
    n=max(1,round(L/.583))
    for i in range(n+1):
        q=a+u*(L*i/n)
        o.poutre(q+Y*.121,q+Y*1.079,.066,FERME,FER)
        if i<n:
            f=q+u*(.5*L/n)+Y*.64
            anneau(o,f,u,Y,.223,.022,LAGOON,FER,10,rayon_v=.282)
            disque(d,f,v,.081,.078,OR,LAITON,6)


def portique(o,d,c,r,g):
    h=TERRASSE
    xs=(744.73,749.94,755.17)
    # Deux travées sous le belvédère et un escalier plein à l'est.
    for i,x in enumerate(xs):
        for z in (-2748.136,-2743.975):
            p=P(x,0.,z)
            support(o,d,c,p,h-.277,ARGILE,.351)
            for y,e,col in ((.456,.117,MER),(1.677,.106,OR),(3.616,.156,PIERRE)):
                disque(o,p+Y*y,Y,.352,e,col,ÉMAIL,8)
            if i<2:
                q=p+X*2.613
                cintre(o,q+Y*2.591,X,Z,2.376,1.238,.289,.413,PIERRE,n=15,claveaux=True,cle=.122)
        cintre(o,P(x,2.623,-2746.05),Z,X,1.892,1.223,.281,.466,CRAIE,n=13,claveaux=True,cle=.101)
    bloc(o,c,P(749.966,h-.168,-2746.061),(11.157,.336,4.822),PLAQUE)
    for i in range(22):
        for j in range(10):
            q=P(744.643+i*.507,h+.009,-2748.233+j*.482)
            ton=(PIERRE,MER,LAGOON)[int(j in (0,9))+int(i in (0,21))]
            pale(d,q,X,-Z,.494,.469,melange(ton,r.uniform(.812,1.151)),GRÈS)
    for x in (744.489,755.444):
        garde(o,d,c,P(x,h,-2748.355),P(x,h,-2743.758))
    garde(o,d,c,P(744.48,h,-2748.359),P(755.49,h,-2748.359))
    garde(o,d,c,P(744.48,h,-2743.763),P(752.711,h,-2743.763))
    a=P(754.,.008,-2728.42)
    b=P(754.,h,-2743.65)
    gradins(o,c,[a,b],2.842,teinte=PIERRE,socle=ARGILE,nez=CRAIE,bas=SOL-.069,bord=.158)
    for s in (-1,1):
        p=a+X*(s*1.347)
        q=b+X*(s*1.347)
        o.poutre(p+Y*1.051,q+Y*1.051,.109,BRUN,BOIS)
        for j in range(26):
            t=p.lerp(q,j/25.)
            o.poutre(t-Y*.081,t+Y*1.041,.057,FERME,FER)
            if j%5==0:
                disque(o,t+Y*1.114,Y,.119,.191,OR,LAITON,8)
        c.face([p,q,q+Y*1.103,p+Y*1.103],FERME)
        for j in range(6):
            t=p.lerp(q,(j+.44)/6.)
            f=t+X*s*.147+Y*.477
            d.bloc(f,(.257,.278,.964),MER,ÉMAIL)
            for k in (-1,0,1):
                gerbe(d,f+Y*.133+Z*k*.312,r,.692,True,VERTS[j%3],7)
    # Sur la joue occidentale, cinq tableaux de faïence sous les marches.
    for j in range(5):
        z=-2731.86-j*2.409
        h=.991+j*.674
        t=P(752.516,0.,z)
        bloc(o,c,t+Y*h*.307,(1.981,h*.583,.142),MER,ÉMAIL,Z)
        pale(o,t-X*.074+Y*h*.301,Z,Y,1.766,h*.473,VERRE,ÉMAIL)
        cintre(o,t+Y*h*.57,Z,-X,.878,.419,.101,.21,CRAIE,n=11,claveaux=True)
        for s in (-1,1):
            o.bloc(t+Z*(s*.936)+Y*h*.292,(.178,h*.571,.128),CRAIE,GRÈS)
        q=t-X*.102+Y*h*.308
        f=min(.395,h*.206)
        disque(o,q,X,f,.123,OR,LAITON,9)
        disque(d,q-X*.07,X,f*.747,.089,BLEU,ÉMAIL,9)
        for i in range(8):
            v=Y*cos(tau*i/8)+Z*sin(tau*i/8)
            disque(d,q-X*.136+v*f*.422,X,f*.119,.031,CRAIE,ÉMAIL,5)
    for x in (747.346,752.525):
        for z in (-2745.812,):
            q=P(x,3.04,z)
            o.poutre(q+Y*.214,q+Y*1.113,.058,FERME,FER)
            lanterne(o,q,X,1.063,FLAMME,FERME)
            g.eclairer(q-Y*.342,FLAMME,6.171,1.451,.031)
    # Voiles jaune et garance, tirées à mi-bois sur les quatre coins.
    for x in (744.873,751.691):
        for z in (-2748.013,-2744.142):
            support(o,d,c,P(x,h,z),3.593,BRUN,.208)
        o.bloc(P(x,h+3.475,-2746.061),(.156,.207,4.593),CHENE,BOIS)
    for z in (-2748.013,-2744.142):
        o.bloc(P(748.297,h+3.493,z),(7.363,.195,.162),CHENE,BOIS)
    for i in range(13):
        def t(j,m):
            return P(744.671+j*.552,h+3.588-.528*sin(pi*m/10)+.151*sin(j*.45),-2748.241+m*.432)
        col=(ROUGE,CRAIE,ARGILE,OR)[i%4]
        for j in range(10):
            a,b,e,f=t(i,j),t(i,j+1),t(i+1,j+1),t(i+1,j)
            o.face([a,b,e,f],col,ÉTOFFE)
            o.face([f-Y*.037,e-Y*.037,b-Y*.037,a-Y*.037],col,ÉTOFFE)
        for j in (0,10):
            a,b=t(i,j),t(i+1,j)
            o.face([a,b,b-Y*.302,(a+b)*.5-Y*.43,a-Y*.302],col,ÉTOFFE)
    for x in (744.862,751.691):
        for z in (-2748.013,-2744.142):
            q=P(x,h+3.387,z)
            for k in range(4):
                t=q+Y*r.uniform(-.231,.278)+radial(k*1.571)*.37
                brassee(o,t,.862,VERTS[0],r,.641,13)
                d.poutre(t,q,.069,CHENE,TRONC)
                f=t-Y*r.uniform(.477,1.042)
                d.poutre(t,f,.022,BRUN)
                d.boule(f,(.105,.141,.116),OR,FRUIT,7,5)


def canal(o,d,c,g,r):
    # La gueule du canal est côté nord du tambour et se prolonge sur la loggia.
    q=P(748.333,7.143,-2742.193)
    for s in (-1,1):
        o.bloc(q+X*s*.294,(.144,.469,6.259),BLEU,ÉMAIL)
        o.bloc(q+X*s*.297+Y*.211,(.161,.067,6.328),OR,LAITON)
        for j in range(10):
            t=q+X*s*.369+Z*(j*.556-2.497)
            disque(d,t,X,.132,.068,CRAIE,ÉMAIL,4)
    o.bloc(q-Y*.173,(.614,.121,6.237),BRUN,BOIS)
    o.bloc(q+Y*.064,(.477,.051,6.137),EAU,ÉMAIL)
    for z in (-2741.834,-2739.467):
        a=P(748.333,0.,z)
        support(o,d,c,a,6.996,MER,.291)
        for s in (-1,1):
            o.poutre(a+Y*5.516,a+Y*6.92+Z*s*.944,.138,CHENE,BOIS)
        for i in range(6):
            t=a+radial(i*2.39)*.33+Y*(1.71+i*.528)
            brassee(o,t,.441,VERTS[i%3],r,.617,10)
            o.poutre(t,t-(t-a-Y*(t.y-a.y)),.076,BRUN,TRONC)
    h=TERRASSE
    for p,w,e in ((P(748.333,h,-2745.195),.981,.721),(P(748.333,0.,-2741.789),1.385,.894)):
        for y,ray,col in ((.123,w*.899,PIERRE),(.318,w*.922,MER),(.497,w,CRAIE)):
            o.fut(p+Y*(y-.123),p+Y*(y+.123),ray,ray+.024,col,GRÈS,10)
        disque(o,p+Y*.631,Y,w*.836,.046,EAU,ÉMAIL,10)
        disque(c,p+Y*.311,Y,w,.629,PIERRE,PLEIN,10)
        anneau(d,p+Y*.668,X,-Z,w*.431,.018,ECUME,ÉMAIL,20)
        for j in range(10):
            u=radial(j*tau/10)
            disque(d,p+Y*.358+u*w*.923,u,.119,.047,OR,LAITON,6)
            if j%2==0:
                gerbe(d,p+u*w*.839+Y*.594,r,e,True,VERTS[j%3],8)
    q=P(748.333,7.199,-2745.241)
    for j in range(-2,3):
        t=q+X*(j*.086)
        o.courbe([t+Z*.261,t,t-Z*.253-Y*.243,t-Z*.328-Y*2.133],
                 (.057,.054,.041,.019),ECUME if j%2 else EAU,ÉMAIL,6,lisser=True)
        for i in range(6):
            d.boule(t-Z*.328-Y*2.096+radial(i)*.143,(.049,.058,.052),ECUME,ÉMAIL,5,3)
    for s in (-1,1):
        t=P(748.333+s*1.632,h,-2744.346)
        pot(o,t,.433,.799,ARGILE,True)
        disque(c,t+Y*.361,Y,.376,.78,ARGILE,PLEIN,9)
        fleurs(d,t+Y*.777,r,ROUGE,1.173,11)
        gerbe(o,t+Y*.744,r,1.518,True,VERTS[0],14)
    for t in (P(744.801,4.939,-2735.883),P(751.941,4.901,-2731.228)):
        g.eclairer(t,"ffc266",6.184,1.161)


def coquillages(o,d):
    # Le motif court à plat entre les deux marchés. Les pavés restent lisibles.
    for x,z,e,a in ((735.,-2720.,1.,-.678),(748.13,-2726.46,.597,.236),
                     (760.,-2747.11,.541,-1.43),(743.1,-2705.61,.451,.119)):
        p=P(x,.013,z)
        for s in (-1,1):
            for j in range(20):
                def n(i,r):
                    t=i/20.
                    v=radial(a+s*(.177+1.12*t))
                    return p+v*((3.87+r+.521*cos(6.283*t))*e)
                for k,ton in enumerate((MER,PIERRE,ARGILE)):
                    w=.36*k
                    o.face([n(j,w),n(j+1,w),n(j+1,w+.311),n(j,w+.311)][::s],ton,ÉMAIL)
                if j%2==0:
                    t=n(j+.5,.535)+Y*.01
                    disque(d,t,Y,.133*e,.014,OR,LAITON,5)
        for j in range(24):
            v=radial(a+tau*j/24)
            t=p+v*1.945*e
            u=v.cross(Y)
            r=.704*e if j%4 else 1.341*e
            o.face([t-v*r*.67,t-u*.197*e,t+v*r,t+u*.197*e],ARGILE if j%2 else MER,ÉMAIL)
        disque(o,p,Y,.712*e,.012,CRAIE,GRÈS,24)
        disque(d,p+Y*.007,Y,.514*e,.011,OR,LAITON,9)


def noria(g):
    o=g.lot(PAVILLON,"NoriaSuribus")
    d=g.lot(PAVILLON,"ProcheNoriaSuribus")
    c=g.contact(PAVILLON,"NoriaSuribus")
    r=Random(96726)
    u=point(.827,0.,.562).normalized()
    noria_sur_axe(o,d,c,P(ROUE[0],0.,ROUE[1]),u,3.271,24)
    portique(o,d,c,r,g)
    canal(o,d,c,g,r)
    coquillages(o,d)
    g.ajouter(PAVILLON,o,d,c)
