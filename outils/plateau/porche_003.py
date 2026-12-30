"""La tour sombre, depuis la croupe jusqu’aux deux faces du porche."""
from pathlib import Path
from math import sin,cos,tau,pi
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from bois_003 import (plan,preparer,livrer,point,Decor,anneau,X,Y,Z,BOIS,LAMPE,
    LAITON,BLOC,FER,GRÈS,melange,buisson,lanterne,GRAVURE,appui,disque,OR,liane)

from sombre_plan import FACADE,CENTRE
from maillage import ARDOISE

NUIT="283146"
CUIVRE_ROSE="b47544"
FONTE="252932"
JADE="44968b"


def feuillage(o,p,v,u,r,teinte):
    for j in range(7):
        a=j*tau/7
        b=p+v*.083
        d=u*cos(a)+Y*sin(a)
        w=u*sin(a)-Y*cos(a)
        o.face([b,b+d*r*.61+w*r*.167,b+d*r+v*.171,b+d*r*.54-w*r*.143],teinte,LAITON)
        o.poutre(b,b+d*r*.76+v*.125,.034,"ffe6a1",LAMPE)
    disque(o,p+v*.246,v,r*.193,.083,"88efd9",GRAVURE,9)


def huis(o,p,v):
    """Motif de graine commun aux deux côtés de la porte du 003."""
    u=Y.cross(v)
    axe=(u,Y,v)
    for i in (-1,1):
        a=p+u*.779*i
        o.bloc(a+Y*1.713,(1.548,3.407,.274),"442414",BOIS,axe)
        for k in range(6):
            o.bloc(a+Y*1.746+u*(k-2.5)*.242+v*.123,(.225,3.413,.131),
                   melange("754129",.81+.19*cos(k*8.)),BOIS,axe)
        for z in (.274,1.43,3.121):
            q=a+Y*z+v*.214
            o.bloc(q,(1.512,.147,.117),FONTE,FER,axe)
            for k in (-.681,-.531,.521,.654): disque(o,q+v*.074+u*k,v,.045,.086,OR,LAITON,7)
        a=p+u*i*1.812
        o.fut(a-Y*.129,a+Y*3.721,.283,.222,NUIT,GRÈS,9)
        for h in (.18,.64,2.77,3.71): disque(o,a+Y*h,Y,.347,.147,CUIVRE_ROSE,LAITON,10)
        anneau(o,p+Y*1.354+u*.253*i+v*.363,u,Y,.12,.028,OR,LAITON,14)
    o.bloc(p+Y*3.711,(4.428,.643,.58),NUIT,BLOC,axe)
    for y in (3.446,3.996):
        o.bloc(p+Y*y+v*.347,(4.576,.076,.085),OR,LAITON,axe)
    q=p+Y*2.347+v*.244
    for i in range(3): anneau(o,q,u,Y,.611+i*.088,.033,CUIVRE_ROSE,LAITON,24)
    feuillage(o,q,v,u,.643,JADE)
    for i in (-1,0,1):
        o.poutre(p+v*.37+u*.196*i+Y*3.548,p+v*.37+u*.196*i+Y*3.878,.075,"7afabd",LAMPE)


def tour(g):
    r=g.r
    p=point(CENTRE[0],14.,CENTRE[1])
    o=g.lot("Basalte")
    # Le fût disparaît dans la sous-face de la dalle. Les nervures
    # marquent les joints de la galerie haute et les eaux du grand disque.
    n=72
    o.fut(p-Y*2.,p+Y*91.7,106.27,105.49,"2a3043",ARDOISE,n*2,nuance=.227)
    g.contact.fut(p-Y*3.,p+Y*87.,106.27,105.49,"777777",BLOC,n*2)
    for h,e,t,col,mat in [(0.,1.42,107.216,"4f5064",BLOC),(2.21,.31,106.842,NUIT,FER),
                           (7.92,.413,106.479,"6b6171",GRÈS),(8.64,.173,106.572,CUIVRE_ROSE,LAITON),
                           (53.,1.184,106.698,NUIT,GRÈS),(53.72,.153,106.82,CUIVRE_ROSE,LAITON),
                           (56.2,.504,106.35,NUIT,FER),(76.3,1.452,106.551,"3e3a51",BLOC),
                           (78.42,1.679,107.36,"534755",GRÈS),(80.28,1.685,108.,NUIT,BLOC)]:
        disque(o,p+Y*h,Y,t,e,col,mat,n*2)
    for i in range(n):
        if i%6==0: o=g.lot("Entrelacs%02d"%i)
        a=tau*(i+.467)/n
        v=X*sin(a)+Z*cos(a)
        u=Y.cross(v)
        q=p+v*106.094
        proche=abs(q.x-FACADE[0])<13.7 and q.z>p.z
        h=15. if proche else 0.
        o.bloc(q+Y*(39.+h*.5),(1.593,78.-h,1.711),"3c4152",BLOC,(u,Y,v))
        if not proche:
            appui(g,q+Y*20.,(1.62,40.,1.754),v)
            for s in (-1,1):
                a=q+u*1.376*s
                o.fut(a+Y*.42,a+Y*9.161,.856,.369,"414955",GRÈS,7)
                for k in (1.,7.189,8.331): disque(o,a+Y*k,Y,.541,.286,CUIVRE_ROSE,LAITON,8)
                for j in range(4):
                    buisson(o,a+v*.776+u*(j*.51*s),r.uniform(1.,1.86),r,"4e6639",7,j==0)
            for j in range(2):
                b=q+v*1.064+Y*(12.387+j*19.258)
                o.bloc(b,(.465,11.337,.18),FONTE,FER,(u,Y,v))
                for k in range(4):
                    o.bloc(b+v*.127+Y*(k-1.5)*2.831,(.133,2.58,.094),"55b8ac",GRAVURE,(u,Y,v))
        for s in (-1,1):
            b=q+Y*57.94+u*.581*s
            o.courbe([b,b+Y*7.68,b+u*1.971*s+Y*12.438,b+Y*15.25+u*4.053*s],
                     [.651,.581,.536,.364],"655766",GRÈS,7)
            o.poutre(q+Y*47.16,q+Y*51.41+u*s*4.61,.327,CUIVRE_ROSE,LAITON)
        for h in (47.,56.,73.3):
            disque(o,q+Y*h,Y,1.263,.791,"544a54",GRÈS,8)
        if i%3==0:
            t=q+Y*49.91+v*1.022
            anneau(o,t,u,Y,2.124,.126,CUIVRE_ROSE,LAITON,17)
            feuillage(o,t,v,u,1.779,JADE)
        for k in range(3 if i%2 else 1):
            t=q+v*.719+u*r.uniform(-3.519,3.432)+Y*r.choice([8.024,53.174,76.654])
            buisson(o,t,r.uniform(1.468,2.447),r,"647336",8)
            liane(o,t,v,r.randint(10,27),r)


def porche(g):
    o=g.lot("SeptFeuilles")
    p=point(FACADE[0],14.,FACADE[1])
    o.bloc(p+Y*5.464-Z*.92,(12.716,11.411,1.913),"3d3947",BLOC)
    appui(g,p+Y*5.464-Z*.84,(12.739,11.52,2.171))
    huis(o,p+Z*.102,Z)
    for i in range(4):
        r=2.175+i*.996
        t=p+Y*3.4+Z*(.429+i*.148)
        a=[t+(X*cos(j*pi/30.)+Y*sin(j*pi/30.))*r for j in range(31)]
        o.courbe(a,[.312]*31,"465469" if i%2 else "685767",GRÈS,9)
        o.courbe([q+Z*.316 for q in a],[.067]*31,CUIVRE_ROSE,LAITON,6)
        for k in (-1,1):
            q=p+X*r*k+Z*(.429+i*.148)
            o.fut(q,q+Y*3.4,.344,.294,"4f5260",GRÈS,10)
            appui(g,q+Y*1.7,(.663,3.461,.629))
            for h in (.326,2.878,3.427):
                disque(o,q+Y*h,Y,.406,.163,CUIVRE_ROSE,LAITON,10)
    for s in (-1,1):
        q=p+X*3.306*s+Z*1.139
        o.bloc(q+Y*.623,(1.04,1.247,1.417),NUIT,BLOC)
        appui(g,q+Y*.623,(1.04,1.247,1.417))
        lanterne(o,q+Y*1.241,2.243,"7dffe7")
        for i in range(5):
            q=p+X*s*(6.324+i*1.55)
            h=17.435-i*2.64
            o.fut(q-Y*.27,q+Y*h,1.62,.663,"4e4b59",GRÈS,9)
            appui(g,q+Y*4.2,(2.539,8.4,2.4))
            disque(o,q+Y*h,Y,.845,.416,OR,LAITON,10)
            o.fut(q+Y*h,q+Y*(h+2.238),.623,.024,JADE,GRAVURE,6)
            a=q+Z*1.412
            buisson(o,a,1.572,g.r,"819b4a",12,True)
            liane(o,q+Z*.76+Y*h,Z,16,g.r)
        for i in range(8):
            t=p+Z*(4.4+i*2.766)+X*s*(4.681+.15*i)-X*i*.438
            # La voie au sud arrive légèrement à l'ouest du porche.
            t=g.sol(t.x,t.z)
            if i%3==0:
                o.fut(t,t+Y*1.351,.366,.277,NUIT,GRÈS,8)
                lanterne(o,t+Y*1.29,1.279,"94f7cd")
                appui(g,t+Y*1.162,(.691,2.356,.681))
            else: buisson(o,t,1.246,g.r,"677d3f",11,True)
    p+=Y*9.573+Z*1.13
    disque(o,p,Z,2.784,.573,NUIT,GRÈS,32)
    anneau(o,p+Z*.327,X,Y,2.405,.128,OR,LAITON,32)
    feuillage(o,p+Z*.352,Z,X,2.342,JADE)


def main():
    mat=preparer()
    g=Decor("TourSombre",plan.sol(plan.lire(plan.DOSSIER/"traces.json")))
    tour(g)
    porche(g)
    livrer("Porche003","zumfut",{"basalte":g.finir(mat)},(-1090,4032.5,17.),28.,("Contacts",))


if __name__=="__main__":
    main()
