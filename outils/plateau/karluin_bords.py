"""Des brèches plutôt que des murs uniformes le long des routes anciennes.

La masse, les reliefs et les fougères partagent une transformation. La
masse seule porte les appuis. Les deux autres couches sont locales.
"""
from karluin_verger import *
from karluin_lichen import VERT_MOUSSE,JAUNE_LICHEN,FOUGERES,nappe
from karluin_bords_plan import FORMES,MASSE,REHAUT,MOUSSES_RUE


MURS=("5d6072","62687d","7c7a86","64667b","746e79",
      "555969","8a7f75","546a76","777488","706673")
MOULURES=("ae9879","7c8294","b7a99a","9d948d","73697e")
TRACES=("217079","81453d","305872","364954","87855d")
JARDIN=(VERT_MOUSSE,JAUNE_LICHEN,FOUGERES,HERBES)


def socle(o,c,q,l,e,h,ancrage,teinte):
    t=q+Y*(.5*(h-ancrage))
    for obj in (o,c): obj.bloc(t,(l,h+ancrage,e),teinte,BLOC)


def pan(o,d,c,f,r,k,m,a,b):
    l,e,h=m.largeur,m.profondeur,m.hauteur
    profil=((.13,.3,.76,.98,.91,.72,.24),(.89,.926,.74,.38,.45,.21),
            (.343,.669,.873,.61,.322),(.074,.21,.63,.94,.87,.77,.96,.364,.26))[k]
    w=l/len(profil)
    for i,portion in enumerate(profil):
        q=X*((i+.5)*w-l*.5)
        hauteur=h*portion
        socle(o,c,q,w,e,hauteur,m.ancrage,melange(a,1.+.083*sin(i*2.381)))
        t=q+Y*hauteur
        moellon(d,t-Y*.056,w-.022,.179,e+.169,X,b,.062,i)
        if i%2==0:
            brassee(f,t,.74,VERT_MOUSSE,r,.373,6,True)
            lierre(d,t+Z*(.48*e),X,Z,r,h*.377,w,VERT_MOUSSE,2)
        for s in (-1,1):
            t=q+Z*e*.5*s
            for j in range(1,ceil(hauteur/.736)):
                v=t+Y*(.709*j)
                pale(d,v+Z*.009*s,X,Y,w,.021,melange(a,.637),GRÈS)
                if (i+j*3)%4==2:
                    nappe(d,v+Z*.019*s,X,Y,.697*w,.719,r.choice(JARDIN[k]),r,9)
            if portion<.502: continue
            if i%2==k%2:
                p=t+Y*.5*hauteur
                o.bloc(p,(.341,hauteur,.478),b,BLOC)
                for y in (.52,hauteur-.416):
                    d.bloc(t+Y*y,(.461,.219,.622),PONCE,GRÈS)
            else:
                p=t+Y*.42*hauteur+Z*.027*s
                p0=p+Y*.381
                w0=min(.857,w*.623)
                pale(o,p0,X,Y,w0,1.581,TRACES[k],ÉMAIL)
                cintre(d,p0+Y*.791,X,Z,w0*.524,.514,.091,.119,PONCE,n=9)
                for j in (-1,1):
                    d.bloc(p0+X*w0*.527*j,(.089,1.643,.136),PONCE,GRÈS)
                rosace(d,p0+Z*.024*s,X*s,Y,w0*.397,OR,LAITON,7)


def arcade(o,d,c,f,r,k,m,a,b):
    l,e,h=m.largeur,m.profondeur,m.hauteur
    w=(1.847,2.978,1.497,2.173)[k-4]
    jour=l-2*w
    base=.519*h
    levee=jour*(.471 if k!=5 else .666)
    for s in (-1,1):
        p=X*((l-w)*.5*s)
        socle(o,c,p,w,e,h,m.ancrage,a)
        for t in (.258,base-.181,h-.275):
            o.bloc(p+Y*t,(w+.369,.32,e+.387),b,GRÈS)
            for dy in (-.211,.209):
                d.bloc(p+Y*(t+dy),(w+.184,.076,e+.334),TRACES[k%5],GRÈS)
        for j in (-1,1):
            t=p+Z*(e*.493*j)+Y*base*.542
            o.bloc(t,(w*.538,base*.689,.181),melange(a,.716),GRÈS)
            rosace(d,t+Z*.218*j,X*j,Y,w*.258,BRONZE,LAITON,8)
            for i in (-1,1):
                q=t+X*w*.319*i
                d.bloc(q,(.074,base*.716,.271),PONCE,GRÈS)
            t=p+Z*(e*.5*j)+Y*(h-.17)
            lierre(d,t+Z*.15*j,X*j,Z*j,r,h*.43,w*.964,JARDIN[k%4],3)
        brassee(f,p+Y*h,w*.761,FOUGERES,r,.617,10)
    voute(o,c,ZERO,X,jour,base,levee,e,h,a,10,.261)
    for i in (-1,1):
        p=Z*e*.501*i
        cintre(d,p+Y*base,X,Z,jour*.5+.279,levee+.272,.251,.301,b,n=17,claveaux=True,cle=.09)
        if h-base-levee>1.441:
            q=p+Y*(h-.679)
            frise(d,q+Z*.032*i,X*i,Z*i,jour+.217,.667,CHANT,TRACES[k%5],7)
        if k%2!=0:
            q=p+Y*(h-.397)+X*(jour*.293*i)
            lierre(d,q+Z*.034*i,X*i,Z*i,r,2.172,1.483,FOUGERES,3)
    for i in range(-2,3):
        q=X*jour*.2*i+Y*h
        moellon(d,q,jour*.197,.236,e+.174,X,b,.047,i)
        if (k+i)%2==1: brassee(f,q+Y*.047,.851,FOUGERES,r,.24,7,True)


def pilier(o,d,c,f,r,k,m,a,b):
    e,h=m.largeur*.5,m.hauteur
    socle(o,c,ZERO,2*e,2*e,e*.687,m.ancrage,a)
    o.bloc(Y*e*.686,(2*e+.13,.19,2*e+.13),b,GRÈS)
    t=Y*e*.717
    sommet=Y*(h-.273)
    o.fut(t,sommet,e*.753,e*.592,a,BLOC,10)
    c.fut(t,sommet,e*.763,e*.627,PIERRE,PLEIN,9)
    for j in range(ceil(h/2.647)):
        y=(j+.41)/ceil(h/2.647)
        q=t.lerp(sommet,y)
        disque(d,q,Y,e*(.788-.159*y),.096,b,GRÈS,12)
        disque(d,q+Y*.093,Y,e*(.762-.159*y),.041,BRONZE,LAITON,12)
    if k%2==0:
        o.bloc(sommet,(e*1.72,.59,e*1.72),b,GRÈS)
        for j in range(4):
            u,v=radial(j*.5*pi),radial((j+1)*pi*.5)
            p=sommet+v*e*.887
            frise(d,p,u,v,e*1.369,.378,CHANT,TRACES[k%5],4)
            lierre(d,p+Y*.259,u,v,r,h*.413,e*1.39,JARDIN[j],3)
    else:
        for i in range(3):
            q=sommet+X*(i-1)*e*.362
            moellon(d,q,e*.448,r.uniform(.363,.661),e*.911,X,b,.088,i)
    for j in range(2):
        p=sommet+Y*.33+radial(j*pi)*.31
        brassee(f,p,e*.863,FOUGERES,r,.396,10)
    q=Z*(e+.08)+Y*e*.273
    disque(o,q,Z,e*.221,.181,TRACES[k%5],ÉMAIL,9)
    rosace(d,q+Z*.102,X,Y,e*.196,CHANT,LAITON,7)


def eboulis(o,d,c,f,r,k,m,a,b):
    l,e,h=m.largeur,m.profondeur,m.hauteur
    n=3 if k!=13 else 5
    for j in range(n):
        q=X*l*((j+.5)/n-.5)
        z=r.uniform(-.116,.114)*e
        profondeur=e*r.uniform(.491,.734)
        y=h*r.uniform(.36,1.)
        p=q+Z*z+Y*((y-m.ancrage)*.5)
        moellon(o,p,l/n*.973,y+m.ancrage,profondeur,X,a,.176,k+j,ROC)
        c.bloc(p,(l/n*.983,y+m.ancrage,profondeur),PIERRE)
        for i in range(3):
            v=radial((i+j+k)*2.4)
            t=p+Y*((y+m.ancrage)*.5-.078)+v*.173
            moellon(d,t,.344,.289,.394,v,b,.081,i)
        t=q+Y*(y-.017)+Z*z
        nappe(d,t+Y*.05,X,Z,.546,.433,r.choice(VERT_MOUSSE),r,11)
        brassee(f,t,.643,JAUNE_LICHEN,r,.47,10,True)
        p=q+Z*(e*.397)+Y*.031
        gerbe(d,p,r,1.346,True,JAUNE_LICHEN,8)


def borne(o,d,c,f,r,k,m,a,b):
    l,e,h=m.largeur,m.profondeur,m.hauteur
    socle(o,c,ZERO,l,e,h*.26,m.ancrage,a)
    sommet=Y*(h-.549)
    o.fut(Y*h*.211,sommet,l*.376,l*.247,a,GRÈS,9)
    c.fut(Y*h*.211,Y*h,l*.39,l*.37,PIERRE,PLEIN,8)
    for u in (-X,X):
        v=u.cross(Y)
        p=v*(e*.382)+Y*(h*.441)
        pale(d,p,u,Y,l*.331,h*.289,TRACES[k%5],ÉMAIL)
        rosace(d,p+v*.025,u,Y,l*.133,OR,LAITON,6)
    for t in (Y*h*.251,sommet):
        o.bloc(t,(l*.89,.135,e*.891),b,GRÈS)
        anneau(d,t+Y*.12,X,Z,l*.34,.054,BRONZE,LAITON,11)
    disque(o,sommet+Y*.259,Y,l*.254,.371,CHAUDS[k%5] if k!=18 else MER,LAMPE if k!=18 else ÉMAIL,9)
    o.fut(sommet+Y*.361,sommet+Y*.789,l*.411,.031,TRACES[k%5],CUIVRE,9)
    for j in range(6):
        p=radial(tau*j/6.)*l*.254
        d.poutre(p+sommet,p+sommet+Y*.4,.057,BRONZE,LAITON)
    brassee(f,Z*l*.61+Y*.074,.491,JARDIN[k%4],r,.417,17,True)
    gerbe(d,X*l*.47,r,1.053,True,JAUNE_LICHEN,10)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    for k,m in enumerate(FORMES):
        t=f"{k:02d}"
        o=motif(g,MASSE,"Pan"+t)
        c=g.contact(MASSE,o.nom)
        d=motif(g,REHAUT+str(k//5),"Eclat"+t)
        f=motif(g,MOUSSES_RUE,"CanopPan"+t)
        r=Random(5654146+k*773)
        fabrique={"mur":pan,"passage":arcade,"pilier":pilier,"éboulis":eboulis,"borne":borne}[m.genre]
        fabrique(o,d,c,f,r,k,m,MURS[k%10],MOULURES[k%5])
        g.ajouter(MASSE,o,c)
        g.ajouter(REHAUT+str(k//5),d)
        g.ajouter(MOUSSES_RUE,f)
    g.finir(Y*4.881,24.,appuis=[MASSE])
