"""Petits vergers et ombrages des villes du 005.

Le feuillage plissé et les deux textures du projet sont communs avec la
canopée du 004. Les ramures, les fruits et les dessins de sous-bois sont
propres au plateau des ruines. Chaque espèce garde un centre d'appui unique.
"""
from karluin_corons import *
from rovia_canopee import feuillage

TRONCS="futaie"
HOUPPIERS="citrons"
POUSSES="clairevoie"
RACINES="plantations"
POTS="massifs"
TRONC_BRUN=("654331","4e3b2e","604337","5f4636","61503a","483636")
FEUILLAISONS=(
    ("92ba47","6f9c2e","94b343","8cae3b","688b35"),
    ("789950","69804a","95aa5a","749052","8ca950"),
    ("7fa849","afd04d","8bb54f","b9c84e","7eaa46"),
    ("b58c40","d0a931","b99039","c6ae46","daba47"),
    ("459471","7ba54a","5e993b","64a747","5b8f4c"),
    ("8fb042","789535","678731","769342","968b34"))
TONNELLES=("a3be47","8a9949","6f9b37","b5be37","9bb236","b4b441")
CENDRES=("a99165","c08247","c09c54","bfa777","b69c58","c6984b")
HERBES=("6a843b","7c9149","839d53","91a953","7d9645","9eae45")
COROLLES=("dd7827","ffd066","fedc75","ede5c6","fef3df","b64b36","ee9d5a")


def brassee(o,p,e,teintes,r,h=.319,nb=17,bas=False):
    for k in range(nb):
        alpha=k*2.39996+r.uniform(-.341,.341)
        u=radial(alpha)
        v=u.cross(Y)
        t=r.uniform(-.31,.91)
        a=(u*sqrt(1.-t*t)+Y*t*h)
        q=p+a*e*r.uniform(.233,.891)
        avant=(a+Y*(.633+t*.56)).normalized()
        axe=(Y*r.uniform(.351,1.273)-u*(t+r.uniform(-.352,.332))).normalized()
        ton=melange(r.choice(teintes),(.737+.497*t)*r.uniform(.947,1.17))
        code=r.choice((1,2,2,0,1,1)) if not bas else r.choice((4,4,5))
        feuillage(o,q,avant,v,axe,r.uniform(.503,.883)*e,ton,code,r.uniform(.072,.163))


def racines(o,d,p,e,k,r):
    for i in range(7):
        a=radial(2.39996*i+k)
        b=a.cross(Y)
        s=r.uniform(.063,.224)
        q=p+a*e*r.uniform(.092,.161)
        x=q+e*a*r.uniform(.506,.843)
        t=x+a*e*r.uniform(.251,.901)
        ps=[q+e*Y*.741,q+a*e*.104+e*Y*.306,x+e*(Y*s+b*.227),
            x.lerp(t,.86)-e*Y*.119,t-e*Y*.143]
        o.courbe(ps,[t*e for t in (.242,.179,.124,.047,.018)],r.choice(TRONC_BRUN),TRONC,7,lisser=True)
        for j in range(2):
            q=ps[1]+b*e*.111*j
            d.courbe([q,q.lerp(ps[2],.619)+Y*.065*e,ps[2]+b*.21*e,ps[-1]+e*b*.019],
                     [.094*e,.067*e,.034*e,.008*e],melange(r.choice(TRONC_BRUN),1.287),TRONC,5)


def arbre(g,k):
    n="Agrume%d"%k
    o=motif(g,TRONCS,n)
    c=g.contact(TRONCS,n)
    f=motif(g,HOUPPIERS,"CanopVerger%d"%k)
    d=motif(g,POUSSES,"Zeste%d"%k)
    r=Random(550102+k*317)
    pal=FEUILLAISONS[k]
    hauteur=(7.203,9.183,8.936,10.718,8.301,7.618)[k]
    etendue=(3.303,3.966,3.515,3.887,4.173,3.221)[k]
    e=hauteur/8.
    tronc=r.choice(TRONC_BRUN)
    b=radial(k*1.939+1.489)
    ps=[-1.837*Y,.123*Y,Y*.51-b*.082,Y*1.782+b*.107,Y*2.674+b*.223,
        Y*3.514+b*.076,Y*4.876-b*.328,Y*5.715+b*.11,Y*6.891+b*.316]
    ps=[p*e for p in ps]
    rs=[e*t for t in (.378,.473,.389,.286,.274,.251,.201,.132,.064)]
    o.courbe(ps,rs,tronc,TRONC,11,lisser=True)
    c.courbe(ps[:6],rs[:6],PIERRE,PLEIN,7)
    racines(o,d,ZERO,e,k,r)
    for j in range(15):
        u=radial(2.39996*j+k)
        v=u.cross(Y)
        a=3+j%5
        l=etendue*(1.-(a-3)*.131)*r.uniform(.776,1.046)
        w=r.uniform(.105,.157)*e
        s=ps[a]
        t=s+u*l*.378+Y*e*r.uniform(.879,1.437)
        m=s+u*l*.731+Y*e*r.uniform(1.562,2.273)+v*r.uniform(-.39,.39)
        q=s+u*l+Y*e*r.uniform(2.215,3.139)
        o.courbe([s,s.lerp(t,.527)+v*.139*e,t,m,q],[w*1.23,w,.813*w,.509*w,.166*w],
                 melange(tronc,r.uniform(.866,1.239)),TRONC,7,lisser=True)
        for j1 in (-1,1):
            sup=m.lerp(t,.384)+v*j1*r.uniform(.648,1.12)*e
            bout=sup+u*r.uniform(.386,.937)+Y*(q.y-sup.y)*.537
            d.courbe([t,t.lerp(sup,.64)+u*.096,sup,bout],[.643*w,.437*w,.237*w,.158*w],tronc,TRONC,6,lisser=True)
            brassee(f,bout,e*r.uniform(.583,.984),pal,r,.525,r.randint(8,12))
            if k in (0,2,5):
                fruit=r.choice(("f0b636","fb9f29","ffcf31","e88a31")) if k!=5 else "cb392d"
                for j2 in range(r.randint(1,3)):
                    p=bout-u*.194+v*r.uniform(-.206,.206)
                    z=p-Y*r.uniform(.246,.452)
                    d.poutre(p,z,.019,tronc,TRONC)
                    d.boule(z,(.077,.089,.078),fruit,FRUIT,7,4)
                    feuille(d,p+Y*.037,u*.238-Y*.11,v*.061,r.choice(pal),13.)
        brassee(f,q,e*r.uniform(.918,1.248),pal,r,.688,19)
        for j2 in range(5):
            p=m.lerp(q,r.random())
            u0=radial(2.39996*j2)
            feuille(d,p,u0*.347*e+Y*.162,u0.cross(Y)*.096*e,r.choice(pal),13.)
    brassee(f,ps[-1],1.091*e,pal,r,.496,34)
    g.ajouter(TRONCS,o,c)
    g.ajouter(HOUPPIERS,f)
    g.ajouter(POUSSES,d)


def potager(g,k):
    n="Jardin%d"%k
    o=motif(g,RACINES,n)
    c=g.contact(RACINES,n)
    d=motif(g,POTS,"Racine%d"%k)
    f=motif(g,HOUPPIERS,"CanopMassif%d"%k)
    r=Random(550562+351*k)
    e=(1.34,1.44,1.57,1.375,1.71)[k]
    h=(.237,.478,.318,.451,.325)[k]
    nb=(10,8,12,16,10)[k]
    ton=HOUBLON if k<3 else HERBES
    base=PONCE if k!=3 else FONCE
    disque(o,Y*(h*.5-.621),Y,e,h+1.106,base,BLOC if k!=3 else BOIS,nb)
    disque(c,Y*(h*.5-.639),Y,e+.119,h+1.255,PIERRE,PLEIN,nb)
    disque(o,Y*(h-.072),Y,e*.959,.069,"67442c",TERRE,nb)
    # Une bordure ponctuelle. L'alternance de blocs laisse les vides en terre.
    for j in range(nb):
        a,b=[radial(t*tau/nb) for t in (j,j+1)]
        p,q=a*e,b*e
        t=(p+q)*.5
        u=(q-p).normalized()
        l=(q-p).length
        if k==3:
            o.bloc(t+Y*(h-.132),(l,.316,.172),r.choice(ROUILLES),BOIS,equerre(u))
            disque(o,p+Y*(h*.5-.237),Y,.118,h+.718,r.choice(ROUILLES),BOIS,9)
            clou(d,p+Y*(h+.128),Y,.061)
        else:
            moellon(o,t+Y*(h-.059),l-.012,.216,.281,u,
                    r.choice((PÂLE,PIERRE,PONCE) if k!=2 else ("ab644e","934332","b25939")),.031,j*.01)
        if k==1 and j%2==1:
            v=t.normalized()
            q=t+v*.193+Y*h
            assise(o,q,(l+.178,.119,.443),MELÈZE,BOIS,u,.025)
            for s in (-1,1):
                p=q+u*.318*s
                o.poutre(p,p-Y*.714,.132,CHOCOLAT,BOIS)
                clou(d,p+Y*.061,Y,.028)
        if j%2==1:
            brassee(f,t*.769+Y*(h-.008),e*r.uniform(.213,.327),ton,r,.471,8,True)
            gerbe(d,t*.834+Y*(h-.029),r,r.uniform(.79,1.18),k%2==1,ton,13)
        else:
            for i in range(3):
                x=t*.806+u*(i-1)*.201+Y*(h-.063)
                y=r.uniform(.343,.79)
                lent=r.choice(ton)
                o.poutre(x,x+Y*y,.016,lent,PLEIN)
                corolle(o,x+Y*y,u,(Y*.483-t*.362).normalized(),r.uniform(.072,.139),
                        r.choice(COROLLES),PETALE,r.randint(5,8),CHANT,True)
                for k1 in range(3):
                    a=radial(2.4*k1)
                    feuille(d,x+Y*y*(.289+.103*k1),a*.167+Y*.203,a.cross(Y)*.061,lent)
    g.ajouter(RACINES,o,c)
    g.ajouter(POTS,d)
    g.ajouter(HOUPPIERS,f)


def planter(g,k,p,a,e,bord=-1):
    if bord>=0:
        g.pose(RACINES,"Jardin%d"%bord,p,a,e,253)
        g.pose(POTS,"Racine%d"%bord,p,a,e,98)
        g.pose(HOUPPIERS,"CanopMassif%d"%bord,p,a,e,176)
        p=p+Y*e*(.172,.384,.265,.379,.271)[bord]
    g.pose(TRONCS,"Agrume%d"%k,p,a,e)
    g.pose(HOUPPIERS,"CanopVerger%d"%k,p,a,e)
    g.pose(POUSSES,"Zeste%d"%k,p,a,e,117)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    relief=lecture(racine)
    for k in range(6): arbre(g,k)
    for k in range(5): potager(g,k)
    r=Random(518961)
    nb=0
    for typ,x,z,w,e,a in relief.plan["batiments"]:
        if typ!="arbre" or hypot(x,z)>333.: continue
        p=point(x,relief.hauteur(x,z),z)
        planter(g,r.randrange(6),p,a,r.uniform(.877,1.113)*w/10.,nb%5)
        nb+=1
    assert nb==25
    g.finir(Y*5.36,14.,appuis=[TRONCS,RACINES])
