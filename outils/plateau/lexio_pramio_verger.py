"""Fanal en épi, jardins de couronne, oliviers et mas des moissons."""
# ruff: noqa: F403,F405
from lexio_pramio_atelier import *

VERTS=(("394f39","415a37","34634a","628048"),("578054","71933f","8e9c43","789652"),
       ("487e61","638f68","438564","7c9b57"))


def cypres(m,p,h,k):
    o,d,r=m.o,m.d,m.r
    t=radial(k*1.059)
    o.courbe([p-Y*.368,p+Y*h*.246,p+Y*h*.684+t*.156,p+Y*h*.984],
             (.248,.166,.081,.029),CHENE,TRONC,8)
    m.c.fut(p-Y*.251,p+Y*h*.814,.247,.189,CHENE,PLEIN,7)
    for i in range(10):
        u=radial(i*2.39+k)
        a=p+Y*h*(.217+i*.079)+u*min(.291,.047*(10-i))
        largeur=min(1.,.092*(10-i)+.181)
        b=a+Y*h*.17
        o.fut(a-Y*.317,b,.858*largeur,.124*largeur,r.choice(VERTS[k]),LIMBE,7)
        brassee(o,a+Y*.213,largeur,VERTS[k],r,.754,8)
        brassee(d,a+u*.36+Y*.301,.714*largeur,VERTS[k],r,.619,8)


def verger(g,k,nom):
    m=Motif(g,VERG,nom+str(k))
    p,o,d,r=ORIGINE,m.o,m.d,m.r
    ton=PEINTURES[k]
    if nom=="Clos":
        m.bloc(p+Y*.242,(5.675,.48,1.836),TUF,GRÈS)
        o.bloc(p+Y*.482,(5.822,.151,1.94),LAIT,GRÈS)
        o.bloc(p+Y*.563,(5.493,.082,1.643),TERRECUITE,TERRE)
        for i in (-1,0,1):
            t=p+X*(1.744*i)+Y*.519
            if (i+k)%3==0:
                cypres(m,t,6.451+k,k)
            else:
                brassee(o,t+Y*.291,.927,VERTS[k],r,.832,22)
                for j in range(4):
                    touffe(d,t+X*r.uniform(-.476,.483)+Z*r.uniform(-.48,.496),r,1.166,r.choice(JASMIN),11)
        if k==1:
            for s in (-1,1):
                m.bloc(p+X*2.091*s+Y*1.751,(.151,3.522,.176),DATTE,BOIS)
            banne(o,p+Y*3.476,X,5.741,1.326,.561,OLIVE,9)
            o.bloc(p+Y*3.296,(5.284,.152,.181),CHENE,BOIS)
        elif k==2:
            for s in (-1,1):
                pot(o,p+X*2.316*s+Z*1.314,.406,.713,ROUILLE,True,9)
                touffe(o,p+X*2.316*s+Z*1.314+Y*.674,r,.937,ROSE)
        else:
            assise(m,p+Z*1.431,X,ton,.891,3.257)
    elif nom=="Cyp":
        cypres(m,p,7.236+k*.822,k)
    elif nom=="Fanal":
        m.fut(p,2.733,.164,CREME)
        lanterne(o,p+Y*3.226,X,1.14,AMBRE,FERRE)
        for j in range(3):
            u=radial(tau*j/3)
            d.poutre(p+Y*2.392,p+u*.338+Y*2.866,.067,OR,LAITON)
        if k==1: touffe(o,p,r,.814,ROSE)
    elif nom=="Olivier":
        q=Y*2.24
        o.courbe([p-Y*.826,Y*.441,q-X*.398,q+Y*1.652],(.623,.51,.356,.277),DATTE,TRONC,9)
        m.c.fut(p-Y*.532,q+Y*.776,.55,.429,CHENE,PLEIN,8)
        for i in range(13):
            u=radial(2.4*i)
            a=q-X*.256+Y*(i*.197)
            b=a+u*(1.596+.376*(i%3))+Y*r.uniform(1.412,2.337)
            o.courbe([a,a.lerp(b,.55)-Y*.382,b],(.193,.124,.047),CHENE,TRONC,6)
            brassee(o,b,1.716,VERTS[k],r,.699,22)
            for s in (-1,1):
                t=b+u.cross(Y)*s*.82
                brassee(o,t,.967,VERTS[k],r,.668,13)
                brassee(d,t-Y*.224,.733,VERTS[k],r,.638,9)
            for s in range(4):
                t=b-Y*.663+radial(s*1.672)*.522
                d.boule(t,(.076,.128,.077),OLIVE,FRUIT,6,4)
        for i in range(7):
            u=radial(tau*i/7)
            o.fut(Y*.436,u*1.016-Y*.143,.241,.077,DATTE,TRONC,6)
    return m.finir()


def kiosque(g,k):
    m=Motif(g,BATI,"Rucher"+str(k))
    o,d=m.o,m.d
    for s in (-1,1):
        for t in (-1,1):
            m.fut(P(4.127*s,0.,4.061*t),4.217,.298)
        for i in range(2):
            u=X*s if i else Z*s
            a=u.cross(Y)*4.081
            m.fut(a,4.217,.298)
            for t in (-1,1):
                arche(o,d,a+u*2.015*t,u,4.041,4.214,LAIT)
    toit(o,d,m.c,Y*4.276,X,9.599,9.586,3.176,ARGILE if k else OLIVE,4.491)
    m.bloc(Y*.439,(3.226,.88,2.311),CHENE,BOIS)
    o.bloc(Y*.883,(3.611,.122,2.643),PEINTURES[k],ÉTOFFE)
    for i in range(-2,3):
        q=Y*.956+X*i*.684
        pot(o,q,.318,.437,PEINTURES[i+k],True,8)
        touffe(d,q+Y*.412,m.r,.827,ROSE)
    return m.finir()


def objets(g):
    return {(nom,i):verger(g,i,nom) for nom in ("Clos","Cyp","Fanal","Olivier") for i in range(3)}
