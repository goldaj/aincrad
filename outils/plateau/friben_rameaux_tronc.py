"""Une écorce creuse et deux volées entrelacées. L'entrée reste dans le bois vivant."""
# ruff: noqa: F403,F405
from friben_rameaux_bois import *

RACINE=ici(20,0.,0.,0.)
U=radial(plan.ENTRÉE)
V=U.cross(Y)


def q(x,h,z):return RACINE+U*x+V*z+Y*h


def branche(l,départ,bout,e,teinte,*,contact=True):
    o,d,r=l.o,l.d,l.r
    a=bout-départ
    u=(a.cross(Y)).normalized()
    m=départ+a*.466+u*r.uniform(-.478,.621)-Y*.376
    v=[départ,m,bout-a*.188+Y*.336,bout]
    o.courbe(v,[e,e*.779,e*.399,e*.13],teinte,TRONC,9,lisser=True)
    if contact:l.c.courbe(v,[e*.934,e*.731,e*.36,e*.114],BRUN,PLEIN,7)
    for s in (-1,1):
        p=m.lerp(bout,.486)
        t=bout+u*s*r.uniform(1.872,3.719)-Y*r.uniform(.58,2.284)
        o.courbe([p,p.lerp(t,.61)-Y*.352,t],[e*.392,e*.174,e*.052],teinte,TRONC,6)
        pousse(l.g,r.randrange(3),t,r.random()*tau,r.uniform(1.39,1.683))
        toupet(d,t,u,r,RAMURES[0],False)
    pousse(l.g,r.randrange(3),bout,r.random()*tau,r.uniform(1.331,1.57))


def souche(g):
    l=Lot(g,"rameaux_souche","ArbreDeLaFourche")
    o,d,c,r=l.o,l.d,l.c,l.r
    hauteur=(35.,38.,41.8,46.6,49.8,55.7,62.,68.4,73.6,76.4)
    rayons=(8.11,7.36,6.99,6.36,6.571,5.91,5.52,5.47,5.11,4.87)
    def ronce(i,j,intérieur=False):
        a=j*tau/44+.033*sin(i*.972)
        h=hauteur[i]
        e=(3.97 if intérieur else rayons[i])*(1.+.037*cos(j*2.427)+.034*sin(i*.763+j*3.771))
        return q(e*cos(a)+.21*sin(i*.761),h,e*sin(a)+.221*sin(i))
    for j in range(44):
        teinte=r.choice(("5c3932","744430","684433","80513d","75513a","563c2b"))
        trou=(j+4)%22<8
        for i in range(len(hauteur)-1):
            if trou and i<3:continue
            def coins(dedans):
                return [ronce(a,b,dedans) for a,b in ((i,j),(i+1,j),(i+1,(j+1)%44),(i,(j+1)%44))]
            v=coins(False)
            o.face(v,melange(teinte,.84+.04*i),TRONC)
            c.face(v,BRUN)
            if i<4:
                w=coins(True)
                o.face(list(reversed(w)),BRUN,TRONC)
                c.face(list(reversed(w)),BRUN)
                def tranche(x,y):
                    u=[v[x],w[x],w[y],v[y]]
                    o.face(u,OCRE,TRONC)
                    c.face(u,BRUN)
                if i==3 and trou:tranche(3,0)
                if i<3 and j%22==4:tranche(0,1)
                if i<3 and j%22==17:tranche(2,3)
            for k in range(3):
                a=(k+.289)*.336
                t=v[0].lerp(v[3],a)
                p=v[1].lerp(v[2],a)
                d.courbe([t,t.lerp(p,.517)+radial(plan.ENTRÉE+j*tau/44)*.087,p],
                         [.079,.191 if k==1 else .131,.061],melange(teinte,1.21-.166*k),TRONC,5)
        if trou or j%3:continue
        u=radial(plan.ENTRÉE+(j+.217)*tau/44)
        o.courbe([q(0.,44.,0.)+u*5.979,q(0.,39.,0.)+u*7.951,q(0.,36.,0.)+u*9.739],
                 [1.01,1.193,.761],teinte,TRONC,8)
        c.fut(q(0.,36.,0.)+u*8.351,q(0.,42.,0.)+u*6.864,1.151,.792,teinte,PLEIN,7)
        pousse(g,5,q(0.,38.027,0.)+u*9.069,j,1.064,146)
    disque(o,q(0.,49.712,0.),Y,4.451,.337,BRUN,TRONC,44)
    disque(c,q(0.,49.761,0.),Y,4.421,.328,BRUN,PLEIN,18)
    disque(o,q(0.,76.396,0.),Y,5.285,.326,BRUN,TRONC,44)
    disque(c,q(0.,76.314,0.),Y,5.268,.461,BRUN,PLEIN,21)
    # Dans la souche, l'anneau des cernes est suspendu aux deux arches de bois.
    for s in (-1,1):
        m=q(5.881*s,40.421,0.)
        cintre(o,m,V,U,2.634,2.811,.324,.752,OCRE,BOIS,24)
        for t in (-1,1):
            p=m+V*2.743*t
            o.fut(p-Y*2.98,p+Y*.111,.398,.303,OCRE,BOIS,8)
            c.fut(p-Y*2.96,p+Y*.111,.392,.306,OCRE,PLEIN,7)
            disque(d,p,Y,.424,.163,OR,LAITON,10)
            l.lampe(p+U*.571*s,V,1.106,1.363)
        for j in range(3):
            p=q(0.,38.,s*3.01)+U*(j-1)*1.084
            pousse(g,5,p,s*j*.873,1.026,169)
    for j in range(5):anneau(o,q(0.,42.+j*.319,0.),U,V,1.73+.176*j,.058,OR,LAITON,32)
    for j in range(9):
        u=radial(j*tau/9)
        a=q(0.,43.28,0.)+u*2.434
        t=q(0.,41.071+.337*(j%3),0.)+u*1.737
        o.courbe([a+Y*6.393,a,t+Y*.282],[.059,.063,.029],OCRE,BOIS,5)
        l.lampe(t,u,1.154,1.,6.214)
    l.ajouter()


def montée(g):
    l=Lot(g,"rameaux_vrille","DeuxCheminsDeCime")
    o,d,c=l.o,l.d,l.c
    points=[P(*p) for p in plan.spirale()]
    v=gradins(o,c,points,2.947,teinte="be925f",socle=BRUN,nez=LIN,
              bas=None,hauteur=.156,bord=.129)
    n=len(v)-1
    for j,((a,u,h),(b,w,k)) in enumerate(zip(v,v[1:])):
        i=min(j,n-1-j)
        c.face([a-u*1.466-Y*.453,a+u*1.466-Y*.453,b+w*1.466-Y*.453,b-w*1.466-Y*.453],BRUN)
        if i<2:continue
        for s in (-1,1):
            p,t=a+u*(1.404*s),b+w*(1.404*s)
            c.face([p+Y*1.163,t+Y*1.163,t-Y*.149,p-Y*.149],BRUN)
            for y,e,col in ((.196,.107,BRUN),(1.142,.092,LUNE),(.639,.047,JADE)):
                o.poutre(p+Y*y,t+Y*y,e,col,BOIS)
            o.fut(p-Y*.239,p+Y*1.214,.073,.064,BRUN,BOIS,7)
            disque(d,p+Y*1.147,Y,.104,.131,OR,LAITON,7)
            if i%7==3:
                o.fut(p+Y*1.193,p+Y*1.726,.059,.041,BRUN,FER,6)
                lanterne(o,p+Y*1.932,h,.882,"ffce81")
                if s<0 and i%14==3:g.eclairer(p+Y*1.98,"ffd38f",5.86,1.123,.013)
            if i%3==1:
                b1=(p+t)*.5+Y*.71
                d.poutre(p+Y*.278,t+Y*1.088,.041,JADE,FER)
                d.poutre(t+Y*.278,p+Y*1.088,.041,JADE,FER)
                disque(d,b1,u.normalized(),.137,.083,OR,LAITON,8)
            else:cable(d,p+Y*1.016,t+Y*1.016,.303,.023,LIN,6)
        if i<=plan.N and j%4==0:
            e=RACINE+Y*a.y
            t=(a-e).normalized()
            pied=e+t*3.974-Y*3.967
            tête=a+t*1.537-Y*.782
            o.courbe([pied,pied.lerp(tête,.438)-Y*.56,tête],[.811,.562,.252],BRUN,TRONC,8)
            c.fut(pied,tête,.589,.231,BRUN,PLEIN,7)
            o.poutre(a-t*1.828-Y*.557,tête,.333,OCRE,BOIS)
            if i%8==4:pousse(g,6,tête,atan2(t.z,t.x)-pi*.5,.596,146)
    # Le dernier palier porte directement sur la tête du tronc.
    for z in (-.876,.876):
        a=q(0.,76.051,z)
        o.courbe([q(-7.811,82.562,-3.641+z),q(-4.449,80.611,-2.496+z),a,
                  q(4.449,80.611,2.496+z),q(7.811,82.562,3.641+z)],
                 [.447,.824,1.173,.824,.447],BRUN,TRONC,8)
        o.poutre(q(-7.79,82.784,-3.94+z),q(7.79,82.784,3.94+z),.326,OCRE,BOIS)
        o.fut(a,q(0.,82.813,z),.617,.469,OCRE,TRONC,9)
    l.ajouter()


def frondaisons(g):
    l=Lot(g,"rameaux_houppier","FutaieAuDessus")
    r=l.r
    for i,(x,z) in enumerate(((.615,5.998),(-.615,-5.998),(5.913,-3.517),(-5.913,3.517))):
        a=q(x*.498,68.,z*.508)
        m=q(x*.818,75.046,z*.826)
        b=q(x,87.683,z)
        ps=[a,m,q(x+.493,81.224,z-.341),b]
        l.o.courbe(ps,[2.246,1.875,1.573,1.126],BRUN,TRONC,10,lisser=True)
        l.c.courbe(ps,[2.23,1.791,1.548,1.018],BRUN,PLEIN,8)
        axe=atan2((b-RACINE).z,(b-RACINE).x)
        for j in range(14):
            u=radial(axe-.923+.141*j)
            t=b+u*r.uniform(6.414,22.621)+Y*r.uniform(1.727,3.688)
            branche(l,b-Y*r.uniform(-.144,1.318),t,r.uniform(.483,1.147),r.choice((BRUN,"704733","844c39")))
        for j in range(4):
            t=b+radial(axe+j*1.741)*r.uniform(2.611,5.557)+Y*r.uniform(2.298,3.984)
            branche(l,b,t,.62,BRUN)
    l.ajouter()


def contreforts(g):
    l=Lot(g,"rameaux_piliers","RetombéesDuGrandArbre")
    r=l.r
    for j in (2,4,7,10,14,17,20,22):
        u=radial(plan.ENTRÉE+j*tau/24)
        t=u.cross(Y)
        ps=[RACINE+u*a+Y*h+t*v for a,h,v in
            ((29.,36.,0.),(23.,39.,1.43),(19.9,45.,.024),(17.812,59.,-2.116),(20.,72.,2.61),(23.,77.,3.644))]
        l.o.courbe(ps,[.97,2.441,1.88,1.571,.991,.473],BRUN,TRONC,10)
        l.c.courbe(ps,[.92,2.317,1.79,1.529,.878,.382],BRUN,PLEIN,7)
        for i in range(5):
            p=ps[1]+u*r.uniform(4.71,12.976)+t*r.uniform(-3.877,4.4)
            l.o.courbe([ps[2],(p+ps[2])*.5-Y*1.894,p-Y*2.417],[.524,.438,.218],OCRE,TRONC,7)
            l.c.fut(ps[1],p-Y*2.34,.717,.184,OCRE,PLEIN,6)
            a=p.copy()
            a.y=37.952
            pousse(g,5,a,i,1.044,137)
        for i in range(11):
            a=ps[2+i%4]
            t1=a+u*r.uniform(2.827,10.45)+t*r.uniform(-6.377,6.504)+Y*r.uniform(-.361,6.14)
            branche(l,a,t1,r.uniform(.432,.746),BRUN,contact=i%4==0)
            if i%3==2:pousse(g,6,t1,j*tau/24,.873,254)
    l.ajouter()


def construire(g):
    souche(g)
    montée(g)
    frondaisons(g)
    contreforts(g)
