"""Galerie en marbre, chambre circulaire de 30 m et sortie vers le 006."""
from karluin_volees import *


def jonctions(pts,w):
    # Bissectrice réelle à la jonction des coupes du couloir.
    norm=[(b-a).normalized().cross(Y) for a,b in zip(pts,pts[1:])]
    norm=[Z]+norm+[X]
    for i,p in enumerate(pts):
        u=(norm[i]+norm[i+1]).normalized()
        yield p-u*(w/u.dot(norm[i])),p+u*(w/u.dot(norm[i]))


def piliers(g,o,d,c,p,u,j):
    """Trois registres sculptés à la naissance de chaque nervure."""
    v=u.cross(Y)
    assise(o,p+Y*1.942,(.722,3.911,.729),ONYX,GRÈS,u,.065)
    c.bloc(p+Y*1.886,(.829,3.772,.829),BLANC_CONTACT,PLEIN,equerre(u))
    for k in range(3):
        q=p+Y*(.943+k*1.032)+v*.389
        assise(o,q,(.581,.943,.073),OMBRE,BLOC,u,.029)
        trame(d,q+v*.046,u,v,.836,j+k,CUIVRES[k+1],LAITON)
        for s in (-1,1):
            t=q+u*.318*s
            o.poutre(t-Y*.471,t+Y*.471,.034,NEIGE,FEU,.021)
    for h,l,e,ton,mat in [(.107,.92,.289,OMBRE,BLOC),(.352,.841,.235,BRONZE,LAITON),
              (1.451,.779,.102,VELIN,LAITON),(2.485,.779,.102,VELIN,LAITON),
              (3.547,.811,.123,BRONZE,LAITON),(3.748,.942,.266,CLAIR,GRÈS)]:
        assise(o,p+Y*h,(l,e,l),ton,mat,u,.027)
    t=p+v*.416+Y*2.559
    dangler(g,d,t,u,5.67,1.569,.823,"719fff" if j%2 else ROSE)
    o.poutre(t-Y*.26,p+Y*2.19,.062,BRONZE,LAITON)


def registres(g,o,d,m,c):
    sections=coupe.tracer()
    pts=[point(*p) for p in next(s["points"] for s in sections if s["cle"]=="registres")]
    w=2.09
    haut=SALLE-COULOIR-.319
    bords=list(jonctions(pts,w))
    for j in range(len(pts)-1):
        a,b=bords[j]
        e,f=bords[j+1]
        m.face([a,e,f,b],ONYX,ÉMAIL)
        c.face([a,e,f,b],BLANC_CONTACT)
        o.face([a-Y*.421,b-Y*.421,f-Y*.421,e-Y*.421],JAIS,BLOC)
        for s,q,t in [(-1,a,e),(1,b,f)]:
            v=(t-q).normalized()
            u=v.cross(Y)
            h=Y*haut
            l=(t-q).length
            for obj in (m,c): obj.face([q-Y*.43,q+h,t+h,t-Y*.43],JAIS,BLOC)
            for y,ep,ton,mat in [(.137,.268,ONYX,BLOC),(.317,.081,CLAIR,GRÈS),
                        (.811,.046,BRONZE,LAITON),(2.877,.071,BRONZE,LAITON),
                        (3.019,.044,NEIGE,FEU),(3.647,.473,ONYX,BLOC)]:
                o.poutre(q+Y*y,t+Y*y,ep,ton,mat,.109)
            for i in range(max(1,round(l/1.1))):
                p=q.lerp(t,(i+.5)/max(1,round(l/1.1)))+Y*1.856-u*s*.007
                trame(d,p,v*s,-u*s,1.334,i+2*j,VELIN,LAITON)
            for h0 in (.0,.139,.564):
                p0=q-u*s*(.363+h0)+Y*.004
                p1=t-u*s*(.363+h0)+Y*.004
                d.poutre(p0,p1,.013,BRONZE if h0 else CLAIR,LAITON,.062)
    for j in range(5):
        t=point(8.82,COULOIR,-6.183+3.073*j)
        for s in (-1,1):
            piliers(g,o,d,c,t+X*1.971*s,Z*s,j)
        q=t+Y*2.87
        cintre(d,q,X,Z,1.633,.679,.243,.584,CLAIR,GRÈS,15,claveaux=True,cle=.059)
        cintre(d,q,X,Z,1.627,.67,.061,.639,BRONZE,LAITON,15)
        cintre(d,q,X,Z,1.726,.787,.061,.644,NEIGE if j%2 else ROSE,FEU,15)
    p=pts[-1]
    # Les deux pans au-dessus de la jonction dégagent la première marche.
    for obj in (o,c):
        obj.face([p+X*w-Z*w,p-X*w-Z*w,p-X*w+Z*w,p+X*w+Z*w],JAIS,BLOC)
    for s in (-1,1):
        q=p+X*w*s+Z*(w if s<0 else -w)
        t=point(q.x,COULOIR,3.)
        for obj in (m,c):
            obj.face([q-Y*.412,q+Y*haut,t+Y*haut,t-Y*.412],ONYX,BLOC)
        for j in range(6):
            a=p+X*w*s-Z*(1.986+j*.989)
            t=a+Y*(.736+j*.496)
            d.bloc(t,(.151,.524,.048),NEIGE,FEU)
    emmarchement(g,o,d,c,point(0.,COULOIR,11.44),point(0.,SALLE,3.),2*w,24,7)
    for s in (-1,1):
        balustre(o,d,c,point(0.,COULOIR,-R+1.63*s),point(.09,COULOIR,-R+w*s))


def decouper(points,i,s,t):
    v=[]
    for a,b in zip(points,points[1:]+points[:1]):
        p=s*(a[i]-t)
        q=s*(b[i]-t)
        if p>=0.: v.append(a)
        if (p>0. and q<0.) or (p<0. and q>0.):
            v.append(a.lerp(b,p/(p-q)))
    return v


def plaque(m,c,h,x0,x1,z0,z1,renverser=False):
    """Une trémie rectangulaire dans le disque. Les chants sont fermés."""
    t=Y*h
    base=[t+radial(-tau*i/120)*15.016 for i in range(120)]
    for i,s,b in [(0,-1,x0),(0,1,x1),(2,-1,z0),(2,1,z1)]:
        face=decouper(base,i,s,b)
        if i==2:
            face=decouper(decouper(face,0,1,x0),0,-1,x1)
        if len(face)<3: raise ValueError("Trémie hors du fût")
        for obj in (m,c):
            obj.face(face,ONYX,ÉMAIL)
            obj.face([p-Y*.314 for p in reversed(face)],JAIS,ÉMAIL)
    coins=[point(x,h,z) for x,z in [(x0,z0),(x1,z0),(x1,z1),(x0,z1)]]
    for j,a in enumerate(coins):
        b=coins[(j+1)%4]
        for obj in (m,c):
            obj.face([a,b,b-Y*.314,a-Y*.314],ONYX,ÉMAIL)


def ouverture(g,o,d,m,c):
    plaque(m,c,SALLE,-2.131,2.131,3.,8.786)
    for s in (-1,1):
        p=point(2.174*s,SALLE,3.)
        a=p+Z*5.887
        balustre(o,d,c,p,a,"92bfda",1.096)
        borne(g,o,d,p,X,2,1.256,NEIGE)
    q=point(0.,SALLE,8.887)
    balustre(o,d,c,q-X*2.174,q+X*2.174,"92bfda",1.096)
    # Le dernier quart de l'hélice traverse le plafond sous le pavillon.
    plaque(m,c,SORTIE+.314,-4.909,4.416,-6.002,1.781)
    q=Y*SORTIE
    for p,u,l in [(q+point(-4.909,0.,-2.11),Z,7.823),(q+point(4.416,0.,-2.11),Z,7.823),
                 (q+point(-.247,0.,1.781),X,9.42),(q+point(-.247,0.,-6.002),X,9.42)]:
        bloc(o,c,p+Y*1.872,(l,3.948,.207),JAIS,BLOC,u,.0)
        frise(d,p+Y*3.179+u.cross(Y)*(.116 if p.dot(u.cross(Y))<0. else -.116),
              u,u.cross(Y),l-.191,.373,CLAIR,COBALT)
    bloc(o,c,q+point(-.248,3.89,-2.111),(9.626,.359,7.995),ONYX,BLOC,coupe=.0)
    battant(g,o,d,c,q+X*4.038,Z,2,2.37,2.977)


def diademe(g,o,d,m,c):
    n=48
    for j in range(n):
        a=radial(j*tau/n)
        b=radial((j+1)*tau/n)
        p=a*15.+Y*SALLE
        q=b*15.+Y*SALLE
        for obj in (m,c): obj.face([p,q,q+Y*15.02,p+Y*15.02],NUIT,ÉMAIL)
        v=(a+b).normalized()
        u=Y.cross(v)
        x=v*14.877+Y*SALLE
        ton=NEIGE if j%6 else ROSE
        for k in range(5):
            y=(k+.5)*3.
            d.bloc(x+Y*y,(.039,2.912,.051),ton,FEU,equerre(u))
        if j%2: continue
        x-=v*.179
        for k in range(6):
            y=(k+.5)*2.5
            moellon(o,x+Y*y,.891,2.461,.57,u,PIERRES[(j+k)%7],.148,k+31*j,GRÈS)
            trame(d,x+Y*y-v*.273,-u,-v,1.276,j+k,ton,FEU)
        for s in (-1,1):
            a=x+u*.697*s
            for k in (0,1):
                y=15.*k
                b=a+Y*y
                e=b+Y*((1-2*k)*(3.716+.344*cos(j*1.741)))-v*.61
                o.fut(b,e,.371,.038,CLAIR,GRÈS,6)
                d.poutre(b-v*.294,e-v*.018,.084,ton,FEU,.101)
        disque(c,x+Y*7.5,Y,.661,15.,PIERRE,PLEIN,10)
        if j%4==0:
            t=x+Y*6.78-v*.381
            d.boule(t,(.48,.93,.48),ton,FEU,6,5)
            anneau(o,t,u,Y,1.053,.066,CLAIR,LAITON,18)
            g.eclairer(t-v*.816,ton,12.681,3.71,.031)
    for h,r,e,ton,mat in [(.227,14.618,.198,ONYX,BLOC),(.473,14.531,.049,NEIGE,FEU),
               (4.62,14.723,.129,CLAIR,GRÈS),(4.777,14.699,.039,BRONZE,LAITON),
               (11.443,14.723,.117,CLAIR,GRÈS),(11.631,14.717,.038,NEIGE,FEU),
               (14.717,14.571,.316,ONYX,BLOC)]:
        ceinture(o,Y*(SALLE+h),r,e,ton,mat,96)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    cle="tour_cristal"
    sections=coupe.tracer()
    o,c=paire(g,cle,"PorteBasse")
    d=g.lot(cle,"Astre")
    parement(g,o,d,c)
    nefs(g,o,d,c)
    astres(g,o,d,c)
    envol(g,o,d)
    pendule(g,o,d)
    battant(g,o,d,c,Z*14.071,-X,0,4.552,5.88)
    battant(g,o,d,c,X*14.257+Y*SEUIL,Z,1,2.281,3.253)
    g.ajouter(cle,o,d,c)
    o,c=paire(g,cle,"RampeMurale")
    d=g.lot(cle,"Limon")
    spirale(g,o,d,c,[s for s in sections if s["cle"].startswith("rampe")])
    g.ajouter(cle,o,d,c)
    o,c=paire(g,cle,"ChambreRonde")
    d=g.lot(cle,"PavesDeVerre")
    m=g.lot(cle,"Obsidienne")
    registres(g,o,d,m,c)
    ouverture(g,o,d,m,c)
    spirale(g,o,d,c,[s for s in sections if s["cle"]=="spirale"],True)
    diademe(g,o,d,m,c)
    g.ajouter(cle,o,d,c,m)
    livrer(nom,"karluin",g.lots,(0.,0.,48.),81.,("Contacts",))
    coupe.ecrire(racine,g.lumieres)
