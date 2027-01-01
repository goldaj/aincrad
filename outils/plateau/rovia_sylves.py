"""Petites plantes de l'anse et des grands bois.

Des ombelles argentées du bord du lac aux tapis d'oxalis sous les fûts,
les pieds, les fleurs et les nervures restent des volumes à hauteur d'œil.
"""
from fabrique_blender import *


def bractee(o,p,u,v,forme,ton,dessous=None,veine=False):
    """Lame plissée et bicolore. u et v donnent la longueur et la demi-largeur."""
    n=v.cross(u).normalized()
    if n.y<0.: n=-n
    precedente=None
    for a,l,d,fl in forme:
        q=p+u*a+Y*(d*u.length)
        b=q+v*l+n*fl*v.length
        c=q-v*l+n*fl*v.length
        if precedente:
            q0,b0,c0=precedente
            for signe,t0,t in ((1.,b0,b),(-1.,c0,c)):
                teinte=ton if signe>0. else melange(ton,.796)
                o.face([q0,t0,t,q],teinte,LIMBE,vent=15.)
            if veine: o.poutre(q0,q,.005,dessous or "d6d782",TRONC)
        precedente=q,b,c


def rayon(o,p,v,u,e,k):
    c=("365a97","467bae","829ece","604773","809aaf")[k%5]
    for j in range(9):
        a=j*tau/9.
        u0=(u*cos(a)+v*sin(a))
        d=(u*sin(a)-v*cos(a))
        q=p+u0*e*.136-Y*.026*e
        t=p+u0*e*(.881+.192*sin(23.*a+.9*k))+Y*e*(.111+.431*(j%2))
        ton=melange(c,1.19) if j%2==0 else c
        t0=q.lerp(t,.352)-Y*.011
        pli=t0+Y*.018
        gauche,droite=t0-d*e*.217,t0+d*e*.217
        for points in ([q,gauche,pli],[pli,gauche,t],[q,pli,droite],[pli,t,droite]):
            o.face(points,ton,PETALE,vent=15.)
    o.boule(p+Y*e*.298,(e*.42,e*.551,e*.42),c,PETALE,8,6)
    for j in range(18):
        t=p+Y*e*(.1+.043*j)+radial(2.4*j)*e*(.192+.23*sin(pi*j/17.))
        o.boule(t,(.009,.013,.009),"c4f7ea" if j%4 else "f5ddb8",PETALE,4,3)


def panicaut(o,p,r,k):
    port=r.uniform(.71,1.141)
    az=r.uniform(.0,tau)
    for j in range(11):
        u=radial(az+2.4*j)
        v=u.cross(Y)
        ton=r.choice(["618984","859d82","90b1a3","528585","8dad9c"])
        l=r.uniform(.183,.517)*port
        bractee(o,p,u*l,v*r.uniform(.038,.081)*port,
                [(.0,.09,.0,.0),(.37,.911,.359,.23),(.43,.384,.372,.162),
                 (.626,1.146,.398,.417),(.735,.54,.316,.291),(.889,.868,.269,.328),
                 (1.,.017,.142,.08)],ton,veine=j%3==0)
    for j in range(3):
        v=radial(az+tau*j/3.)
        z=v.cross(Y)
        b=p+v*port*r.uniform(.11,.331)+Y*port*(.714+.123*j)
        m=p.lerp(b,.611)-v*port*.057
        o.courbe([p,m,b],[.021,.013,.009],"679c8e",TRONC,6,lisser=True)
        for i in (-1,1):
            q=m+v*.046+z*i*.13*port+Y*port*.21
            o.poutre(m,q,.011,"749996",TRONC)
            rayon(o,q,v,z,port*.084,k+j%2)
        rayon(o,b,v,z,port*.114,k)


def oxalis(o,p,r,k):
    """Oxalis des sous-bois. Trois lobes jointifs, pli central et hampe fine."""
    ton=r.choice(["537d38","78ae42","749937","436726","679338"])
    u=radial(k*2.381)
    e=r.uniform(.697,1.447)
    q=p+u*e*.094+Y*e*r.uniform(.072,.139)
    o.poutre(p,q,.005,ton,TRONC)
    for j in range(3):
        u=radial(k*2.381+j*tau/3.)
        v=u.cross(Y)
        b=q+u*.036*e+Y*.006
        for s in (-1,1):
            forme=[q,b,q+u*.053*e+Y*.003,q+u*.068*e+v*s*.012*e,
                   q+u*.066*e+v*s*.029*e-Y*.008,q+u*.041*e+v*s*.043*e-Y*.011,
                   q+u*.021*e+v*s*.028*e]
            o.face(forme,melange(ton,1.+s*.076),LIMBE,vent=15.)
    if k%4==0:
        t=q+Y*e*.122
        o.poutre(q,t,.004,ton,TRONC)
        for i in range(5):
            v=radial(tau*i/5.)
            u=v.cross(Y)
            o.face([t,t+v*.021+u*.012+Y*.016,t+v*.033+Y*.024,t+v*.021-u*.012+Y*.016],
                   "fcedf2" if i%2 else "f4e3fa",PETALE,vent=15.)
        o.boule(t+Y*.008,(.009,.008,.009),"f0bd4b",PETALE,5,4)


def console(o,p,u,v,w,k):
    """Éventail de polypores, liseré de croissance et lamelles sous le bord."""
    prec=None
    tons=[("4d2d25","ae552b","cb8f47","f6cf79"),
          ("643927","aa7037","e9b574","fef3cb"),
          ("6f4134","963c2b","e36928","e8af65")][k%3]
    for j in range(15):
        a=(j/14.-.5)*2.831
        d=u*cos(a)+v*sin(a)*1.246
        r=w*(.94+.08*cos(4.671*j)+.038*sin(j*.92))
        q=[p+d*r*t+Y*r*h for t,h in [
            (.119,.106),(.424,.151),(.814,.147),(.961,.093),(1.,.052),(.979,.0),
            (.61,-.138),(.11,-.198)]]
        if prec:
            for i in range(7):
                ton=tons[min(i,3)] if i<4 else "f1d8ae"
                o.face([prec[i],prec[i+1],q[i+1],q[i]],melange(ton,.94+.061*cos(a)),SILEX)
            o.poutre(q[6],q[5],.017,tons[2],TRONC)
        prec=q


def retombee(g,p,v,h,e=1.,fleur=False,portee=214):
    """Lianes des falaises. Réserver les tresses uniques aux premiers plans.

    La hauteur réelle est mesurée depuis le haut de la lèvre. Les profils
    courts et longs gardent des feuilles de taille voisine.
    """
    k=int(abs(8.167*p.x+5.33*p.z+19.312*p.y))%3+(3 if h>4. else 0)
    hauteur=5.1 if k>=3 else 2.8
    nom=("ChuteEnFleurs" if fleur else "LierreDesVires")+str(k)
    g.pose("lierre",nom,p,atan2(v.z,v.x),(e,h/hauteur,e),portee)


def sylves(sortie):
    g=Fabrique("Sylves004","rovia",sortie)
    r=g.r
    cle="prairies"
    for k in range(4):
        o=g.lot(cle,"Panicaut%d"%k,modele=True)
        panicaut(o,-Y*.051,r,k)
        g.ajouter(cle,o)
        o=g.lot(cle,"Oxalis%d"%k,modele=True)
        for j in range(21):
            p=radial(j*2.4)*r.uniform(.0,.411)-Y*.033
            oxalis(o,p,r,k+j)
        g.ajouter(cle,o)
        o=g.lot(cle,"Polypore%d"%k,modele=True)
        for j in range(k+2):
            p=X*r.uniform(-.327,.412)+Y*j*.297
            console(o,p,Z,X,r.uniform(.314,.649),k)
        g.ajouter(cle,o)
    from rovia_goulets import tresse
    for motif in ("ChuteEnFleurs","LierreDesVires"):
        for k in range(6):
            o=g.lot("lierre",motif+str(k),modele=True)
            tresse(o,Y*.0,X,r,5.1 if k>=3 else 2.8,1.,motif=="ChuteEnFleurs")
            g.ajouter("lierre",o)
    g.finir((.0,.41,.0),2.6)
