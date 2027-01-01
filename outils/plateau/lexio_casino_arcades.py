"""Liaison ajourée à travers les deux îlots du casino."""
# ruff: noqa: F403,F405
from lexio_casino_ouvrage import *
from lexio_casino_palais import couronne


def arcades(g):
    lot=Lot(g,"portiques","Portiques")
    o=lot.o
    for x,col,s in ((791.452,CIEL,-1),(809.347,PRUNE,1)):
        z=3545.48
        p=P(x,12.019,z)
        pale(o,p,X,-Z,8.225,36.64,TUF,GRÈS)
        pale(o,p+Y*.006,X,-Z,6.037,36.627,CREME,GRÈS)
        for t in (-1,1):
            a=p+X*3.747*t
            pale(o,p+X*2.675*t+Y*.014,X,-Z,.209,36.614,PETROLE,ÉMAIL)
            for i in range(-3,4):
                q=a+Z*5.823*i
                pilier(lot,q-Y*.098,5.291,.349)
                if i<3:
                    q+=Z*2.911
                    cintre(o,q+Y*3.562,Z,-X,2.638,1.261,.263,.479,SEL,GRÈS,10)
                    if t==s:
                        if i in (-3,-1,2):
                            assise(lot,q,-Z*t,GRENAT if s<0 else BLEU,1.199,3.54)
                        else:
                            palme(lot,q,1.801,INDIGO)
            o.bloc(a+Y*5.102,(.714,.697,35.853),SEL,GRÈS)
            o.bloc(a+Y*5.397,(.845,.207,36.113),OR,LAITON)
            for k in (-1,1):
                q=p+Z*17.472*k
                if t==1:
                    o.bloc(q+Y*5.154,(8.339,.583,.626),NACRE,GRÈS)
                    coquille(o,q+Y*5.477+Z*.391*k,X*k,2.311,PETROLE)
                a=q+X*4.181*t+Y*5.483
                o.poutre(a,q+Y*7.887,.192,SEL,GRÈS)
            a=p+X*4.224*t+Y*5.442
            b=p+Y*7.882
            decal=Z*17.861
            o.face([a-decal,a+decal,b+decal,b-decal],col,TUILE)
            for i in range(-8,9):
                o.poutre(a+Z*i*2.221,b+Z*i*2.221,.082,BRONZE,LAITON)
        o.poutre(b-decal,b+decal,.204,OR,LAITON)
        for i in range(-2,3):
            q=p+Z*i*5.823+Y*5.103
            o.bloc(q,(7.712,.171,.245),MIEL,BOIS)
            o.poutre(q,q-Y*.901,.045,FERRE,FER)
            disque(o,q-Y*1.193,Y,.248,.592,AMB,LAMPE,8)
            disque(o,q-Y*1.543,Y,.357,.113,BRONZE,LAITON,8)
        couronne(lot,p+Y*7.033,1.877,1.961,col,14)
    # Jardinières en vis-à-vis, sans traverser l'axe du passage voisin.
    for x in (820.673,834.317):
        for z in (3531.51,3540.82,3550.136,3559.468):
            p=P(x,12.004,z)
            lot.fut(p-Y*.097,p+Y*.597,2.287,2.317,TUF,GRÈS,12)
            disque(o,p+Y*.61,Y,2.392,.137,NACRE,GRÈS,12)
            disque(o,p+Y*.671,Y,2.196,.069,MENTHE,TERRE,12)
            palme(lot,p+Y*.689,1.923,PRUNE)
            for i in range(7):
                touffe(o,p+Y*.691+radial(i*tau/7)*1.626,lot.r,1.119,lot.r.choice(JASMIN),6)
    lot.ajouter()
