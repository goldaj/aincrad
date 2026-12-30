"""Plantations du cours d'eau et amorces de sentiers.

Les portées ne changent pas les positions. Un coup de crayon sur un bief
ne doit pas déplacer les arbres de la vallée voisine.
"""
from rovia_rivages import *
from rovia_canopee import feuillage

ROUILLE=("b94720","ca6226","e19931","d59633","a24c1e","c16834","a93922","d58a26")
TILLEUL=("97b247","adbd54","83ad4d","629039","769847","b7c961","a4c34d","96b453")
VERGNE=("42793c","5c9748","678439","7aa042","5e8e53","619645","49735a","82aa53")
FRIMAS=("386259","344d4a","435f53","346254","325646","457269","364c48","5b8064")
PETALES=("f59191","fad6b8","f6caaa","dd9a9d","f6d2d7","dd9399","eca4ab","ffdec9")
TEXTURES=(TILLEUL,VERGNE,ROUILLE,PETALES,FRIMAS)


def branche_saule(o,b,q,r,k,rayon):
    u=(q-b).normalized()
    m=b.lerp(q,.31)+Y*(q-b).length*.163
    n=b.lerp(q,.687)+Y*(q-b).length*.249
    teinte=r.choice(ECORCES)
    o.courbe([b,m,n,q],[rayon,.746*rayon,.47*rayon,.082*rayon],teinte,TRONC,8,lisser=True)
    for i in range(2):
        a=n if i==0 else m
        t=a.lerp(q,.732)+Y*r.uniform(.13,.74)+u.cross(Y)*(.813-i*1.717)
        o.courbe([a,a.lerp(t,.493)+Y*.282,t],[rayon*.546,rayon*.284,.029],teinte,TRONC,5)
    return n


def rameau(o,t,d,h,w,r,palette):
    """Les feuilles partent de la ramille. Elle suit une vraie courbe pendante."""
    m=t+d*w*.21+Y*.321
    u=d.cross(Y)
    q=t+d*w*.661-Y*.118
    b=q-Y*(h*.449)+d*.091
    a=b-Y*(h*.551)+u*r.uniform(-.272,.271)-d*.113
    col=r.choice(palette)
    for l,f in ((t,q),(q,b),(b,a)):
        v=(f-l).normalized()
        avant=(d+u*r.uniform(-.548,.591)+Y*r.uniform(.13,.714)).normalized()
        s=melange(col,r.uniform(.849,1.235))
        # La ramille conserve son port sur quatre faces, même vue de dessous.
        feuillage(o,l+v*.106,avant,u,v,min(h*.333,w*.724),s,2,.284)
    for i in range(3):
        v=(r.choice([d,u,-u])*.574-Y*.851).normalized()
        normal=(d+Y*.516+u*r.uniform(-.281,.28)).normalized()
        feuillage(o,m.lerp(q,i*.32),normal,u,v,w*.783,r.choice(palette),1,.305)


def modele_arbre(g,k):
    r=Random(46474+113*k)
    o=g.lot("aulnes","Saule%d"%k,"Branches",True)
    f=g.lot("feuilles_du_fleuve","CanopAulne%d"%k,"Canopée",True)
    palette=TEXTURES[k]
    # Échelle nominale de huit mètres. Le front de la ramure est en +Z.
    c=r.choice(ECORCES)
    base=-Y*.784
    q=point(.13,1.267,.237)
    b=point(-.211,3.407,.658)
    t=point(.626,5.871,1.126)
    v=point(.258,7.416,1.44)
    o.courbe([base,Y*.198,q,b,t,v],[.926,.765,.549,.42,.217,.078],c,TRONC,12,lisser=True)
    for i in range(10):
        d=radial(tau*i/10+r.uniform(-.26,.21))
        m=d*r.uniform(1.47,2.833)
        o.courbe([q,d*.726+Y*.268,m*.716+Y*.057,m-Y*.559],
                 [.324,.245,.144,.044],r.choice(ECORCES),TRONC,7,lisser=True)
    for i in range(13):
        d=radial(2.399*i+.311*k)
        u=d.cross(Y)
        haut=(i%3)*1.216+r.uniform(-.316,.477)
        w=r.uniform(2.941,4.522)-.484*haut
        t0=t.lerp(b,.522) if haut>1.55 else b.lerp(q,.214)
        t1=point(.0,4.739+haut,1.214)+d*w
        a=branche_saule(o,t0,t1,r,k,r.uniform(.132,.251))
        for j in range(12):
            b0=radial(j*2.39+i)
            h=r.uniform(.16,.961)
            normal=(b0*.86+Y*h).normalized()
            avant=(normal+Y*.463).normalized()
            p0=a.lerp(t1,r.random())+normal*r.uniform(.446,1.464)
            fe=(Y-b0*h).normalized()
            feuillage(f,p0,avant,b0.cross(Y),fe,r.uniform(.916,1.384),r.choice(palette),r.randrange(3),.219)
        n=6 if k in [0,3] else 4
        for j in range(n):
            p0=t1+u*(j-(n-1)*.5)*.527
            h=r.uniform(2.684,4.972) if k==0 else r.uniform(1.436,3.208)
            if k in [2,4]:h*=.761
            rameau(f,p0,d,h,r.uniform(.72,1.062),r,palette)
    for j in range(17):
        b0=radial(j*2.39)
        h=r.uniform(.13,.961)
        normal=(b0*.832+Y*h).normalized()
        p0=v+normal*r.uniform(.454,1.591)
        feuillage(f,p0,(normal+Y*.817).normalized(),b0.cross(Y),(Y-b0*h).normalized(),
                  r.uniform(1.18,1.752),r.choice(palette),1,.216)
    g.ajouter("aulnes",o)
    g.ajouter("feuilles_du_fleuve",f)


def modele_junc(g,k):
    r=Random(6137551+k)
    o=g.lot("joncs","Lisiere%d"%k,"Marais",True)
    palette=(VERGNE,TILLEUL,FRIMAS)[k%3]
    for i in range(25):
        a=radial(i*2.399)
        u=a.cross(Y)
        p=a*r.uniform(.188,1.276)-Y*r.uniform(.211,.683)
        h=r.uniform(.862,1.912)
        t=p+Y*h+a*.141
        if not i%3:
            o.courbe([p,p.lerp(t,.644)+a*.037,t],[.022,.017,.011],palette[i%7],TRONC,4)
            if k==0:
                o.fut(t-Y*.048,t+Y*h*.213,.044,.032,"743e24",FRUIT,6)
            else:
                for j in range(3):
                    t0=t+Y*.071*j+u*.026*j
                    col=["f7ca45","cf6455","9365ce"][k%3]
                    corolle(o,t0,u,Y+a*.418,.116-.016*j,col,nb=5)
        for j in (-1,1):
            b=p+Y*h*r.uniform(.671,.931)+a*.215+u*r.uniform(.01,.287)*j
            t0=b+u*r.uniform(.14,.37)*j+a*.176+Y*r.uniform(-.216,.223)
            col=r.choice(palette)
            l=a*.067
            o.face([p-l*.33,b-l,b+l,p+l*.33],col,LIMBE,vent=14.)
            o.face([b-l,t0,b+l],melange(col,1.316),LIMBE,vent=14.)
    g.ajouter("joncs",o)


def ripisylve(sortie):
    g=Fabrique("Ripisylve004","rovia",sortie)
    for k in range(5): modele_arbre(g,k)
    for k in range(3): modele_junc(g,k)
    g.finir((.0,3.,.0),24.)


def saule(g,c,q,a,h,k=0,rond=1.,limite=0):
    e=h/8.14
    g.pose("aulnes","Saule%d"%k,q,a,(e*rond,e,e*rond),limite)
    g.pose("feuilles_du_fleuve","CanopAulne%d"%k,q,a,(e*rond,e,e*rond),limite)
    if c and h>4.5:
        v=radial(a).cross(Y)
        c.fut(q-Y*.472,q+Y*2.917*e+v*.521*e,.644*e*rond,.441*e*rond,FONCE,PLEIN,8)


def roseau(g,q,a,r,e=1.,k=0):
    g.pose("joncs","Lisiere%d"%(k%3),q,a,(e*r.uniform(.819,1.327),e,e*r.uniform(.846,1.158)),154)


def sol(t,q):
    return point(q.x,t.hauteur(q.x,q.z),q.z)
