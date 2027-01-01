"""Des collines de la voie 13 à la première vue sur Talpha."""
# ruff: noqa: F403,F405
from math import hypot
from stachion_talpha_roche import *


def repere(r,trace,i):
    a,d=trace[max(i-1,0)],trace[min(i+1,len(trace)-1)]
    v=P(d[0]-a[0],0.,d[1]-a[1]).normalized()
    return pied(r,*trace[i]),Y.cross(v),v


def distance_axe(t,x,z):
    def ecart(a,b):
        u,v=b[0]-a[0],b[1]-a[1]
        f=((x-a[0])*u+(z-a[1])*v)/max(.0001,u*u+v*v)
        f=min(1.,max(0.,f))
        return hypot(x-a[0]-f*u,z-a[1]-f*v)
    return min(ecart(a,b) for a,b in zip(t,t[1:]))


def immortelles(lot,p,e,tons):
    o,d,r=lot.o,lot.d,lot.r
    for j in range(11):
        u=radial(j*2.399)
        a=p+u*.039*e
        t=a+(u*r.uniform(.09,.317)+Y*r.uniform(.129,.546))*e
        feuille(o,a,t-a,u.cross(Y)*(.118*e),r.choice(tons))
        if not j%3:
            d.poutre(a,t,.012*e,tons[1],TRONC)
            d.boule(t,(.046*e,.068*e,.048*e),r.choice(("f0a335","ffd276","ffdc94")),FRUIT,5,3)


def corniche(lot,r,t,i,signe,largeur,hauteur,ecart,tons):
    """Ensembles dissymétriques à recul garanti sur les sinuosités du tracé."""
    p,u,v=repere(r,t,i)
    b=p+u*(signe*ecart)
    if distance_axe(t,b.x,b.z)<largeur*1.63+3.1:
        return
    piliers(lot,r,b.x,b.z,largeur*.886,largeur,hauteur,u,tons,lean=signe*.183,
            couches=((0.,1.,0),(.183,1.,1),(.39,.72,1),(.418,.812,2),
                     (.663,.611,1),(.761,.656,1),(.789,.876,2),(.926,.852,2),(1.,.593,3)),
            n=10,veine=True)
    for h in (-1,1):
        m=b+v*largeur*h*.945-u*signe*largeur*.171
        e=largeur*lot.r.uniform(.468,.732)
        if distance_axe(t,m.x,m.z)>e*1.69+3.11:
            piliers(lot,r,m.x,m.z,e,e*.842,hauteur*lot.r.uniform(.289,.638),v,tons,n=8)


def coteau(lot,r,t,debut,fin,tons):
    s=lot.r
    for i in range(debut,fin):
        p,u,v=repere(r,t,i)
        if (i-4)%5==0:
            signe=s.choice((-1,1))
            l=s.uniform(5.71,13.933)
            corniche(lot,r,t,i,signe,l,s.uniform(.829,1.66)*l,l*2.+s.uniform(4.31,18.3),tons)
        if i%2==0:
            signe=s.choice((-1,1))
            l=s.uniform(1.717,4.489)
            corniche(lot,r,t,i,signe,l,s.uniform(.44,1.197)*l,l*1.917+3.87,tons)
        # Entre les grands affleurements, la pierre et les fleurs sèches
        # suivent le pied réel du talus au lieu de répéter une bordure.
        for m in (-1,1):
            if s.random()<.31:
                continue
            d=s.uniform(3.692,8.781)
            b=p+u*(m*d)+v*s.uniform(-4.171,4.493)
            for k in range(s.randint(4,8)):
                q=b+u*s.uniform(-.857,.648)+v*s.uniform(-2.51,2.483)
                e=s.uniform(.087,.442)
                if distance_axe(t,q.x,q.z)<3.061+e*1.49:
                    continue
                a=pied(r,q.x,q.z)
                if k%4==0:
                    immortelles(lot,a,s.uniform(.712,1.229),("5d7762","acb56b","be9033"))
                elif k%4==1:
                    lot.o.boule(a,(e,e*.64,e*.823),s.choice(tons[1:]),ROC,7,3)
                else:
                    lot.d.boule(a,(e*.621,e*.341,e*.502),s.choice(tons),ROC,6,3)


def portail(lot,r,t,i):
    p,u,v=repere(r,t,i)
    q=p-Y*3.911
    portique(lot,q,u,11.353,18.464,6.943,ROSES,29)
    for s in (-1,1):
        a=p+u*s*15.788
        piliers(lot,r,a.x,a.z,5.871,7.387,15.954+s*4.681,u,ROSES,n=10,veine=True)
        for k in (-1,1):
            b=a+v*6.765*k+u*s*2.645
            piliers(lot,r,b.x,b.z,4.772,6.021,12.668+s*2.234,v,ROSES,veine=True)
        # Bandes d'oxyde en dents sur le linteau, vues en contre-plongée.
        for n in range(12):
            t0=q+u*(s*(n*.351+.482))+Y*(17.016-.051*n)+v*lot.r.uniform(-3.331,3.98)
            lot.o.fut(t0+Y*2.757,t0-Y*lot.r.uniform(.602,1.847),.760,.063,lot.r.choice(GREVES),ROC,7)


def construire_campagne(g,r):
    t=r.plan["voies"][13]
    for j,(a,b,tons) in enumerate(((56,97,ROSES),(97,138,BASALTE),
                                    (138,177,ROSES),(177,212,GREVES))):
        lot=Lot(g,"lande_"+str(j),"Lande"+str(j))
        coteau(lot,r,t,a,b,tons)
        if j==2:
            portail(lot,r,t,158)
        lot.finir()
