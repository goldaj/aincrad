"""Des angles de la place à la brèche du couchant.

L003 situe une halte près d'un feu. Les deux percées de la rue et celle
de la sente, les arcades effondrées et le puits sont des choix du projet.
"""
from karluin_lichen import *
from karluin_verger import planter
from karluin_vieux import chaine as chaine_puits

ICI=point(360.,19.,3540.)
BRUN="4a4543"
OLIVE="656944"
CORNE="3a302a"
DALLAGE=("555964","535967","666774","79767b","847975","606777","5c6469")
VERTS=("45574d","62693d","85864d","69782d","566239","42503b")
BAS=("394750","384958","4d555e","6c6860","5c6371")
EAUX=("379799","668f83","a2aa72")
COEURS=("ff6339","ffa541","ffdb56","f95627")


def sol(x,z):
    return ICI+X*x+Z*z


def foyer(g,o,d,c,r):
    p=sol(14.61,14.116)
    disque(c,p+Y*.172,Y,.842,.376,PIERRE,PLEIN,10)
    # Les deux pierres servant de sièges restent à l'extérieur de l'âtre.
    for j in range(13):
        v=radial(j*tau/13)
        u=Y.cross(v)
        q=p+v*.903
        moellon(o,q+Y*.119,.411,r.uniform(.314,.436),r.uniform(.269,.443),
                u,r.choice(BAS),.107,j*17)
        if j in (1,6,9,10): continue
        t=q+v*r.uniform(.233,.717)
        nappe(d,t+Y*.061,u,-v,.369,.489,r.choice((BRUN,"544343","393336")),r)
    for x,z,w,h,ang in [(-.12,2.139,2.137,.536,.0),(-2.093,-1.037,1.411,.487,2.13)]:
        q=p+X*x+Z*z
        u=radial(ang)
        moellon(o,q+Y*(h*.333),w,h*1.35,1.099,u,r.choice(DALLAGE),.183,2.57)
        c.bloc(q+Y*(h*.426),(w-.119,h*1.053,1.014),PIERRE,PLEIN,equerre(u))
        lisiere(o,None,q+Y*h,u,w-.143,1.033,r)
    disque(o,p+Y*.068,Y,.863,.112,"2f2c31",GRÈS,14)
    for i in range(21):
        u=radial(i*2.4007)
        v=u.cross(Y)
        t=p+u*.591*(i/21.)**.5
        o.boule(t+Y*.167,(.156,.098,.179),r.choice(COEURS if i%2 else (CORNE,BRUN)),FEU if i%2 else ROC,7,5)
        if i%3==0:
            q=t+Y*.312
            a=q-v*.428+u*.087
            b=q+v*.411-u*.23+Y*r.uniform(-.041,.137)
            o.fut(a,b,.104,.119,CORNE,TRONC,8)
            d.fut(a-v*.009,a,.083,.086,r.choice(COEURS),FEU,7)
            o.poutre(a+Y*.101,b+Y*.101,.023,r.choice(COEURS),FEU,.022)
        h=r.uniform(.76,1.371)-.479*(i/21.)
        t+=Y*.173
        s=r.uniform(.142,.286)
        o.courbe([t,t+Y*.236,t+Y*(.627*h)-u*.136,t+Y*h+v*.154-u*.296],
                 [.117,s,.084,.013],r.choice(COEURS),FEU,7)
        for k in range(2):
            q=t+Y*r.uniform(.876,1.526)+v*r.uniform(-.317,.433)
            d.boule(q,(.011,.023,.012),r.choice(COEURS),FEU,5,4)
    g.eclairer(p+Y*1.084,"ff9b54",10.737,6.693,1.779)


def plein_cintre(o,d,f,c,p,u,l,h,r,gris,tronque=False):
    """Deux piliers fendus avec une naissance seule ou l'arc complet."""
    v=u.cross(Y)
    haut=h+.476*l+.966
    for s in (-1,1):
        q=p+u*s*(l*.5+.481)
        raccourci=tronque and s>0
        hs=h if not raccourci else h*.518
        colonne(o,c,q,.762,hs,r.choice(gris),raccourci,13,True)
        if raccourci:
            brassee(f,q+Y*hs,1.014,FOUGERES,r,.627,14)
        else:
            assise(o,q+Y*h,(2.248,.569,2.721),PIERRE,GRÈS,u,.132)
            o.bloc(q+Y*(h-.416),(1.918,.341,2.412),BRUN,GRÈS,equerre(u))
            assise(o,q+Y*(h+.353),(2.415,.256,2.844),gris[2],GRÈS,u,.042)
        if not tronque:
            t=p+u*s*(l*.5+.511)
            bloc(o,c,t+Y*((haut+h)*.5),(.995,haut-h,2.471),r.choice(gris),BLOC,u,.037)
            disque(o,q+v*1.329+Y*(h-.391),v,.217,.227,OLIVE,ÉMAIL,12)
        for j in (-1,1):
            t=q+v*j*.747
            nappe(d,t+Y*.067,u*j,-v*j,1.414,1.2,r.choice(VERTS),r)
            brassee(f,t+Y*.131,1.146,FOUGERES,r,.437,12)
            if j<0 or s<0:
                t=q+Y*(hs-.713)+v*j*.652
                lierre(d,t,u*j,v*j,r,hs*.692,1.316,VERTS,3)
    if not tronque:
        voute(o,c,p,u,l,h,.476*l,2.491,haut,gris[0],17,.627)
        assise(o,p+Y*(haut+.131),(l+2.318,.433,2.824),gris[2],GRÈS,u,.059)
        for s in (-1,1):
            t=p+Y*(haut+.367)
            lisiere(o,f,t,u*s,l+2.177,2.826,r,True)
            for i in (-1,0,1):
                q=t+v*s*1.407+u*i*l*.377
                lierre(d,q,u*s,v*s,r,r.uniform(1.746,4.987),l*.367,VERTS,4)
            q=p+Y*(h+.476*l+.279)+v*s*1.311
            disque(o,q,v,.534,.477,gris[3],GRÈS,10)
            rosace(d,q+v*s*.262,u*s,Y,.399,OLIVE,GRÈS,5,EAUX[0])
        return
    # Une voussure interrompue. Les lits de rupture s'inclinent vers le vide.
    for j in range(5):
        a,b=[pi*(1.-t/17.) for t in (j,j+1)]
        def appui(t):
            return p+Y*h+u*(l*.5*cos(t))+Y*(.476*l*sin(t))
        q0,q1=appui(a),appui(b)
        for s in (-1,1):
            k=.579*s
            t=q0.lerp(q1,.5)+v*k
            axe=(q1-q0).normalized()
            n=u*cos((a+b)*.5)+Y*sin((a+b)*.5)
            if n.cross(axe).dot(v)<0: axe=-axe
            o.bloc(t+n*.546,(1.256,(q1-q0).length+.159,1.237),gris[(j+s)%len(gris)],BLOC,(n,axe,v))
        if j==4:
            t=q1+Y*.969
            brassee(f,t,1.171,FOUGERES,r,.624,19)
            lierre(d,t+v*1.11,u,v,r,4.877,1.709,VERTS,6)


def margelle(g,o,d,f,c,eau,r):
    # Un puits précède le kiosque de la V1 déjà présent au sud. La margelle
    # reste basse. L'eau n'est connectée à aucun réseau souterrain.
    p=sol(-27.42,-.22)
    disque(c,p+Y*.517,Y,1.546,1.244,PIERRE,PLEIN,16)
    disque(o,p+Y*.347,Y,1.541,.966,BAS[2],GRÈS,16)
    disque(eau,p+Y*.853,Y,1.171,.029,EAUX[1],PLEIN,24)
    for i in range(16):
        v=radial(tau*i/16.)
        u=Y.cross(v)
        q=p+v*1.327
        moellon(o,q+Y*.934,.535,.446,.411,u,r.choice(PAREMENT),.081,i)
        if i%2:
            lisiere(d,None,q+Y*1.147,u,.531,.448,r)
            brassee(f,q+v*.219+Y*.019,.251,FOUGERES,r,.232,7)
        else:
            disque(d,q+v*.217+Y*.933,v,.157,.073,BRUN,FER,10)
            anneau(d,q+v*.276+Y*.887,u,Y,.111,.023,BRONZE,LAITON,11)
    for j in range(6):
        v=radial(j*tau/6.)
        u=Y.cross(v)
        t=p+v*3.721
        bas=j==4
        colonne(o,c,t,.474,5.317 if not bas else 1.737,r.choice(BAS),bas,12,True)
        brassee(f,t+v*.419+Y*.098,.613,FOUGERES,r,.47,12)
        a=t+Y*5.561
        b=p+radial((j+1)*tau/6.)*3.721+Y*5.561
        if j in (3,4): continue
        o.poutre(a,b,.733,PIERRE,GRÈS,1.374)
        t=a.lerp(b,.5)
        lierre(d,t+v*.774+Y*.344,u,v,r,r.uniform(.81,3.722),3.411,VERTS,5)
        for k in range(6):
            q=a.lerp(b,k/6.)
            z=a.lerp(b,(k+1)/6.)
            for m in (-1,1):
                aa=p+Y*7.097-X*.317
                o.face([q,z,aa] if m==1 else [aa,z,q],r.choice(BAS),ARDOISE)
            o.poutre(q,aa,.136,OLIVE,FER)
    t=p+Y*5.567
    o.poutre(t+Z*3.091-X*1.876,t+Z*3.091+X*1.876,.614,CORNE,BOIS)
    o.poutre(t+Z*3.179,t-Z*3.224,.359,CORNE,BOIS)
    chaine_puits(d,t-Y*.141,p+Y*1.681,.091)
    t=p+Y*1.341
    anneau(o,t+Y*.332,X,Y,.277,.033,FER_NOIR,FER,16)
    o.fut(t,t+Y*.334,.213,.27,BRUN,BOIS,12)
    for h in (.071,.287): couronne(o,t+Y*h,.273 if h>.22 else .24,.056,FER_NOIR,FER,12)


def entourer(o,d,f,c,r):
    # Les joints laissent libres les deux axes de la ville à x=366,25
    # et z=3547,5. La trouée occidentale est plus basse que l'arcade.
    for x,z,u,profil in [
            (-21.,-21.87,X,(3,6,9,13,16,15,12,9)),
            (11.85,-21.87,X,(12,16,14,9,6)),
            (22.347,-19.67,Z,(6,10,9,12,7,6,4,0,1,1)),
            (22.347,11.774,Z,(1,4,6,7,4)),
            (-21.622,-20.3,Z,(3,7,5,4,4,2,1)),
            (-21.,21.763,X,(2,6,8,7,5,3,4,3)),
            (11.877,21.763,X,(5,7,9,7,4))]:
        vestige(o,d,f,c,sol(x,z),u,profil,2.127,r,pas=2.152,haut=1.114)
    plein_cintre(o,d,f,c,sol(3.017,-21.873),X,12.989,8.916,r,BAS)
    plein_cintre(o,d,f,c,sol(3.859,21.775),-X,12.516,6.113,r,BAS,True)
    plein_cintre(o,d,f,c,sol(-21.656,-.517),Z,7.916,6.811,r,BAS,True)
    # Trois niches dans l'épaisseur des baies, la quatrième reste vide.
    for i in range(3):
        q=sol(-17.47+6.916*i,-14.876)
        h=10.172 if i!=2 else 4.231
        colonne(o,c,q,.887,h,BAS[i+1],i==2,16,True)
        if i<2:
            t=q-Z*3.384
            o.poutre(t+Z*3.465+Y*10.546,t-Z*3.914+Y*10.546,1.131,PAREMENT[i],GRÈS,1.883)
            lisiere(o,f,t+Y*11.106,-Z,7.511,1.942,r)
            d.bloc(q+Y*8.367+Z*.845,(.371,.277,.317),BRONZE,LAITON)
        if i==0:
            t=q+X*3.458
            voute(o,c,t,X,6.911,10.113,2.811,1.93,13.787,PIERRE,14,.693)
            for s in (-1,1):
                q=t+Z*s*.956+Y*13.789
                lierre(d,q,X*s,Z*s,r,5.821,6.714,VERTS,8)
            lisiere(o,f,t+Y*13.793,X,7.231,2.,r)
        elif i==2:
            brassee(f,q+Y*4.137,1.427,FOUGERES,r,.764,18)
    for x,z,h,w,a in [(-15.,12.837,6.178,1.114,0.),(-9.846,16.911,2.676,.962,.73),
                       (16.71,-11.721,8.134,1.132,1.978),(13.94,-5.337,2.814,1.61,.812)]:
        q=sol(x,z)
        u=radial(a)
        v=u.cross(Y)
        colonne(o,c,q,w,h,r.choice(BAS),True,14,True)
        nappe(d,q+Y*.076,u,-v,w*2.311,w*1.76,r.choice(VERTS),r)
        for j in range(7):
            t=q+radial(j*tau/7.)*w*1.443
            brassee(f,t+Y*.143,r.uniform(.447,.873),FOUGERES,r,.67,11)
        lierre(d,q+u*w*.778+Y*(h-.17),-v,u,r,h*.783,2.217,VERTS,6)
    for x,z,u,e in [(-14.21,-.57,-Z,4.36),(15.014,-16.393,X,3.647),(-9.775,12.441,-X,3.128)]:
        q=sol(x,z)+Y*.671
        t=q+u*e
        v=u.cross(Y)
        o.fut(q,t,.787,.684,r.choice(PAREMENT),GRÈS,14)
        c.fut(q,t,.816,.714,PIERRE,PLEIN,14)
        for j in range(4):
            w=.849-.034*j
            disque(o,q+u*(e*j/4),u,w,.231,r.choice(BAS),BLOC,14)
            brassee(f,q+u*(e*j/4.)+v*.691-Y*.451,.781,FOUGERES,r,.389,8)
        lisiere(o,f,q+u*e*.5+Y*.729,u,e,.548,r)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    cle="parvis"
    o,c=paire(g,cle,"ParvisAncien")
    d=g.lot(cle,"ProcheLichens")
    f=g.lot(cle,"CanopCrypte")
    eau=g.lot(cle,"NappePuits")
    r=Random(550684)
    calade(o,d,ICI,X,42.841,42.591,r,pas=1.54,tons=DALLAGE,vert=VERTS)
    entourer(o,d,f,c,r)
    margelle(g,o,d,f,c,eau,r)
    foyer(g,o,d,c,r)
    planter(g,5,sol(-25.47,-24.22),1.344,1.36,3)
    g.ajouter(cle,o,d,f,c,eau)
    g.finir(ICI+Y*4.873,38.,appuis=["futaie","plantations"])
