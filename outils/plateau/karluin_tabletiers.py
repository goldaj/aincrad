"""Une maison d'artisan sur la chapelle. Accès par les marches de la cave.

Les 30,48 cm de large et 60,96 cm de haut concernent deux sections distinctes.
Leurs longueurs, la maison, les volées et la façon de gagner la rue sont des
interprétations. On peut entrer par les deux côtés, sans changer de scène.
"""
from karluin_lapidaire import lichen
from karluin_crypte import cierge, oculus
from karluin_ilots import fermeture, entrelacs
from karluin_sculpture import *

P=point(285.,32.,3160.)
CALCITE="c9bea6"
VIEUX="79696e"
DORMANT="41404a"
CAFÉ="6e4036"
SANG="863c3a"
EAU_VERTE="338084"
SAPHIR="315078"
PAVES="716e7d"
SABLE_CUIT="c7835b"
SOIE="fbc16c"
FLAMMES=("faca72","f8de93","ffa369","ffdb97")
MUR="a58a76"
CIEL="8beccf"


def boite(o,c,x0,x1,y0,y1,z0,z1,col=PAVES,mat=BLOC):
    assert x1>x0 and y1>y0 and z1>z0,(x0,x1,y0,y1,z0,z1)
    p=point((x0+x1)*.5,(y0+y1)*.5,(z0+z1)*.5)
    bloc(o,c,p,(x1-x0,y1-y0,z1-z0),col,mat,coupe=.0)


def limon(o,d,c,a,b,largeur,n,gris=False):
    volée(o,c,a,b,largeur,n,CALCITE if not gris else PONCE)
    v=(b-a-Y*(b.y-a.y)).normalized()
    u=v.cross(Y)
    # Le rampant inférieur ferme le plafond de la volée suivante.
    for obj in [o,c]:
        p=a-Y*.423
        q=b-Y*.423
        t=u*largeur*.5
        obj.face([p-t,q-t,q+t,p+t],DORMANT,BLOC)
    for s in (-1,1):
        p=a+u*(largeur*.5-.073)*s
        q=b+u*(largeur*.5-.073)*s
        o.poutre(p-Y*.17,q-Y*.17,.171,VIEUX,GRÈS,.534)
        v0=u*.159*s
        d.poutre(p-v0+Y*.935,q-v0+Y*.935,.091,BRONZE,GRAVURE,.074)
        for j in range(10):
            t=p.lerp(q,(j+.18)/10.)+Y*.91
            d.poutre(t,t-v0,.052,FER_NOIR,FER)
            d.poutre(t-Y*.133,t-v0,.038,FER_NOIR,FER)
            disque(d,t,u,.136,.038,BRONZE,GRAVURE,9)


def descente(g,o,d,c):
    # Quatre rampes en lacets sur les mêmes deux emprises.
    boite(o,c,279.52,280.,15.61,32.,3151.45,3169.37)
    boite(o,c,290.,290.48,15.61,32.,3151.45,3169.37)
    # Sous-face du plancher à droite et aux deux extrémités de la trémie.
    # Les joints visibles entre les planches s'arrêtent sur ces entrevous.
    for x,z,b,e in [(280.,3151.53,290.,3155.),(280.,3155.,285.,3165.),
                    (280.,3165.,290.,3168.68)]:
        boite(o,None,x,b,31.82,31.982,z,e,FOYER,BOIS)
    boite(o,c,279.72,290.32,15.56,32.,3151.45,3151.88)
    boite(o,c,284.78,285.,15.66,32.,3155.,3165.)
    # Le noyau et les plafonds de palier laissent les deux retours libres.
    boite(o,c,284.392,284.79,15.73,31.824,3154.91,3165.09,VIEUX)
    boite(o,c,279.73,290.281,20.07,32.,3168.47,3168.85,VIEUX)
    for y in (28.,20.):
        boite(o,c,280.,290.,y-.431,y,3151.87,3155.,PAVES,GRÈS)
    boite(o,c,280.,290.,23.548,24.,3165.,3168.49,PAVES,GRÈS)
    boite(o,c,280.,290.,15.568,16.,3165.,3169.,PAVES,GRÈS)
    boite(o,c,280.,290.,15.564,16.,3151.88,3165.,VIEUX)
    boite(o,c,282.601,290.,15.99,20.176,3169.,3169.39,VIEUX)
    boite(o,c,279.7,280.,15.99,20.176,3165.,3169.396,VIEUX)
    boite(o,c,280.,290.,19.736,20.049,3165.,3169.,VIEUX)
    for j in range(4):
        x=287.5 if j%2==0 else 282.193
        a=point(x,32.-j*4.,3165. if j%2==0 else 3155.)
        b=point(x,28.-j*4.,3155. if j%2==0 else 3165.)
        largeur=4.997 if j%2==0 else 4.397
        limon(o,d,c,a,b,largeur,24)
        for k in range(3):
            q=a.lerp(b,(k+.5)/3.)
            if j==0 and k<2: continue
            t=q+Y*2.997
            # Les lampes en applique sont vissées aux deux murs, sans
            # entraver le retournement au bout de chaque rampe.
            s=(-1)**(j+k)
            u=Z*s
            p=q+X*(largeur*.5-.064)*s+Y*1.891
            lumiere_mur(d,p,u,1.08,FLAMMES[j])
            g.eclairer(p-X*.892*s,FLAMMES[j],6.945,1.621,.074)
            if j==0: continue
            for s in [-1,1]:
                p=q+X*(largeur*.5-.107)*s-Y*.18
                assise(d,p+Y*1.783,(.277,3.717,.374),PONCE,GRÈS)
                assise(d,p+Y*3.411,(.367,.224,.461),CENDRE,GRÈS)
            cintre(o,t,X,Z,largeur*.5-.242,1.021,.239,.412,
                   CALCITE,n=13,claveaux=True)
        s=1 if j%2==0 else -1
        q=point(285.,b.y,3151.898 if s>0 else 3168.448)
        if j==3: q=point(286.,16.,3168.98)
        oculus(d,q+Z*.129*s+Y*1.95,X*s,1.271,EAU_VERTE,ÉMAIL,9)
        g.eclairer(q+Z*1.631*s+Y*2.391,"70bdc7",5.47,1.514)
    # Les deux rampes du couloir profond passent au sud de la chapelle.
    # Leur nez de départ est placé au-delà du chevet, à +16 puis +10,5 m.
    a=point(281.25,16.,3169.)
    b=point(281.25,10.5,3183.)
    m=point(281.25,10.5,3186.)
    n=point(281.25,5.,3200.)
    boite(o,c,279.857,282.643,10.084,10.5,3183.,3186.,VIEUX,GRÈS)
    for deb,fin in [(a,b),(m,n)]:
        limon(o,d,c,deb,fin,2.733,32,True)
        gauche=deb-X*1.367
        droite=deb+X*1.367
        pas=fin-deb
        for sign in (-1,1):
            t=gauche if sign<0 else droite
            for obj in [o,c]:
                coins=[t-Y*.49,t+Y*3.641,t+pas+Y*3.641,t+pas-Y*.49]
                obj.face(coins if sign<0 else coins[::-1],PAVES,BLOC)
            o.poutre(t+Y*2.39,t+pas+Y*2.39,.237,CENDRE,GRÈS,.143)
        h=Y*3.613
        for obj in [o,c]:
            obj.face([gauche+h,droite+h,droite+h+pas,gauche+h+pas],DORMANT,BLOC)
        for k in range(5):
            q=deb.lerp(fin,(k+.5)/5.)
            cintre(o,q+Y*2.406,X,Z,1.239,.898,.216,.337,PONCE,n=11,claveaux=True)
            s=(-1)**k
            a1=q+Y*1.634+X*1.306*s
            lumiere_mur(d,a1,Z*s,.796,SOIE)
            g.eclairer(a1-X*s*.759,SOIE,3.91,.891,.173)
        for k in [-1,1]:
            q=deb+X*1.311*k+Y*.891
            d.poutre(q,q+pas,.084,BRONZE,GRAVURE)
    for x in (279.793,282.696):
        boite(o,c,x-.1,x+.1,10.08,14.18,3183.,3186.)
    for z in [3183.,3186.]:
        for s in (-1,1):
            boite(o,None,281.25+1.366*s-.088,281.25+1.366*s+.088,
                  10.221,14.168,z-.089,z+.091,PONCE,GRÈS)
    boite(o,c,279.741,282.788,19.594,19.777,3168.71,3169.14,PAVES,GRÈS)
    boite(o,c,279.674,282.791,14.09,14.474,3183.,3186.)
    # Un seul sol de retournement, deux accès au nord.
    boite(o,c,279.82,286.786,4.637,5.,3200.,3204.,PAVES,GRÈS)
    boite(o,c,279.76,286.805,8.59,8.91,3200.,3204.)
    boite(o,c,279.54,279.88,4.867,8.664,3199.97,3204.27)
    boite(o,c,286.71,287.068,4.867,8.664,3199.97,3204.27)
    boite(o,c,279.65,286.926,4.867,8.664,3204.,3204.254)
    boite(o,c,282.61,283.29,4.621,8.612,3199.79,3200.21)
    a=point(283.312,5.,3203.955)
    oculus(d,a-Z*.064+Y*1.99,-X,1.207,CIEL,LAMPE,11)
    g.eclairer(a-Z*1.527+Y*1.907,"7efbdd",5.34,1.668)
    for s in (-1,1):
        for k in range(3):
            q=a+X*(2.432+.191*k)*s-Z*.26
            cierge(d,q,g.r,1.18)


def erode(o,d,c,p,u,v,w,l,h):
    t=p+v*l*.5
    bloc(o,c,t-Y*.183,(w,.366,l),VIEUX,GRÈS,u,.0)
    bloc(o,c,t+Y*(h+.17),(w+.122,.34,l),DORMANT,BLOC,u,.0)
    for sign in (-1,1):
        q=t+u*sign*(w*.5+.147)
        bloc(o,c,q+Y*h*.5,(.294,h,l),PAVES,ROC,u,.0)
        if h>2.3:
            d.bloc(q-u*sign*.138+Y*.133,(.148,.249,l),PIERRE,GRÈS,equerre(u))
            d.bloc(q-u*sign*.139+Y*2.239,(.239,.133,l),CENDRE,GRÈS,equerre(u))


def resserrement(g,o,d,c):
    # La salle de retour est le palier d'approche des deux étranglements.
    # La capsule de profil passe dans la fente. Le regard descend ensuite
    # à 43,3 cm dans le court conduit à genoux.
    r=g.r
    for debut,fin,larg,h in [(3200.,3184.,3.42,3.605),
                              (3184.,3180.,.3048,2.039),
                              (3180.,3177.,2.46,2.68),
                              (3177.,3173.,1.074,.6096),
                              (3173.,3168.,3.166,3.744)]:
        p=point(285.,5.,debut)
        erode(o,d,c,p,X,-Z,larg,debut-fin,h)
    for z,largeur,h,l,H in [(3184.,3.42,3.61,.3048,2.039),
                              (3180.,2.46,2.68,.3048,2.039),
                              (3177.,2.46,2.68,1.074,.6096),
                              (3173.,3.166,3.744,1.074,.6096)]:
        q=point(285.,5.,z)
        v=Z if z in (3184.,3177.) else -Z
        u=Y.cross(v)
        for s in (-1,1):
            t=q+X*(largeur+l)*.25*s-v*.108
            bloc(o,c,t+Y*h*.5,((largeur-l)*.5,h,.216),PAVES,ROC,coupe=.0)
        bloc(o,c,q+Y*(H+h)*.5-v*.108,(l,h-H,.216),PIERRE,ROC,coupe=.0)
        if l<.5:
            for s in (-1,1):
                for j in range(5):
                    p=q+u*s*(.363+.076*r.random())+Y*(.269+j*.557)+v*.008
                    moellon(d,p,.398,.574,.21,u,PONCE,.07,j,ROC)
        if l>1.:
            for j in range(7):
                t=q+u*(j-3)*.286+Y*.795+v*.071
                moellon(d,t,.294,.311,.144,u,PONCE,.039,j,ROC)
        g.eclairer(q+v*.673+Y*.697,"63e8df",3.41,1.356)
    for z in [3198.,3194.,3190.,3186.]:
        q=point(285.,5.,z)
        for s in [-1,1]:
            t=q+X*1.58*s
            colonne(d,None,t,.197,2.434,PIERRE,n=9)
            if (s==1)==(z in (3194.,3186.)):
                lichen(d,r,t-X*.173*s,Z,-X*s,2.14)
                g.eclairer(t-X*.598*s+Y*1.32,"71ede4",4.383,1.567)
            else: lierre(d,t+Y*2.205-X*s*.319,Z,-X*s,r,1.27,.978)
        cintre(d,q+Y*2.423,X,Z,1.43,.93,.236,.343,PONCE,n=11,claveaux=True)
    for z in [3183.,3181.,3176.,3174.]:
        t=point(285.,5.,z)
        l=.151 if z>3180. else .533
        h=1.31 if z>3180. else .333
        for s in (-1,1):
            for j in range(9):
                p=t+X*s*(l-.006)+Z*(j-4)*.173+Y*(h+.107*cos(j*2.221+s))
                d.boule(p,(.016,.031,.047),r.choice(["51c7a6","82f4d0","55948c"]),LAMPE,6,3)
        g.eclairer(t+Y*h,"60ccb5",2.739,.938)
    for s in [-1,1]:
        t=point(285.,5.,3171.)+X*s*1.472
        lichen(d,r,t,Z,-X*s,1.849)
        t=point(285.,5.,3169.77)+X*s*1.282
        for j in range(5): cierge(d,t+Z*(j-2)*.214,r,1.019)
        g.eclairer(t-X*s*.412+Y*.673,"ffc674",3.774,1.299,.173)


def etagere(g,o,d,c,p,u,l,h=3.092):
    v=u.cross(Y)
    r=g.r
    t=p+v*.268
    c.bloc(t+Y*h*.5,(l,h,.572),PIERRE,PLEIN,equerre(u))
    o.bloc(p+Y*h*.5+v*.042,(l,h,.108),FOYER,BOIS,equerre(u))
    for k in range(3):
        q=t+u*(k-1)*(l*.5-.064)
        o.bloc(q+Y*h*.5,(.113,h,.496),CAFÉ,BOIS,equerre(u))
        for y in [.143,h-.173]:
            assise(d,q+Y*y,(.183,.141,.56),BRONZE,GRAVURE,u)
    for j in range(6):
        a=t+Y*(.174+j*(h-.26)/5.)
        o.bloc(a,(l+.067,.078,.561),FONCE,BOIS,equerre(u))
        if j==5: break
        for s in [-1,1]:
            q=a+Y*.039+u*(l*s*.25)
            if r.uniform(.0,1.)<.638:
                n=int(l*2.9)
                for k in range(n):
                    h0=r.uniform(.287,.414)
                    b=q+u*(k-(n-1)*.5)*.136+v*r.uniform(-.031,.066)
                    couleur=r.choice([FONCE,CHENE,BRONZE,SANG,SAPHIR,"406f68",FOYER])
                    d.bloc(b+Y*h0*.5,(.119,h0,.287),couleur,BOIS,equerre(u))
                    for f in [.164,.797]:
                        d.bloc(b+Y*h0*f+v*.149,(.121,.027,.014),PÂLE,GRAVURE,equerre(u))
            else:
                for k in [-1,0,1]:
                    b=q+u*l*.128*k+v*.042
                    pot(d,b,.138,r.uniform(.22,.388),r.choice(ARGILES),True,8)


def etablis(g,o,d,c):
    r=g.r
    for s in (-1,1):
        a=P-X*5.347+Z*4.74*s
        c.bloc(a+Y*.463,(5.181,.937,1.42),PIERRE,PLEIN)
        for i in [-1,1]:
            for j in [-1,1]:
                t=a+X*2.296*i+Z*.476*j
                o.bloc(t+Y*.462,(.21,.913,.221),CAFÉ,BOIS)
                disque(d,t+Y*.191,Y,.171,.128,BRONZE,GRAVURE,9)
            o.bloc(a+X*2.296*i+Y*.243,(.154,.121,1.084),FOYER,BOIS)
        for i in range(5):
            q=a+Z*(i-2)*.28+Y*.904
            o.bloc(q,(5.237,.089,.274),CHENE,BOIS)
        for i in range(6):
            q=a+X*(i-2.5)*.721+Y*.952
            n=1+r.randrange(3)
            for k in range(n):
                b=q+Y*(.038+k*.071)+Z*r.uniform(-.193,.214)
                t,v,_=rotation(r.uniform(-.149,.149))
                assise(d,b,(.64,.073,.422),r.choice([PONCE,SEL,BRONZE,FOYER]),GRAVURE,t,.016)
                if k+1==n:
                    b+=Y*.039
                    u=t.cross(Y)
                    if i%2: rosace(d,b+Y*.003,t,-u,.173,SANG,LAITON,7)
                    else:
                        for j in range(5):
                            d.bloc(b+u*(j-2)*.069,(r.uniform(.244,.511),.009,.014),CAFÉ,GRAVURE,equerre(t))
        for j in range(7):
            b=a+X*(j-3)*.466+Y*.989+Z*.54*s
            d.poutre(b-X*.119,b+X*.167,.027,FERRON,FER)
            d.poutre(b-X*.198,b-X*.067,.044,CHENE,BOIS)
        for j in [-1,1]: lanterne(d,a+X*2.331*j+Y*1.289,X,.911,SOIE)
        g.eclairer(a+Y*1.923,SOIE,6.127,1.923,.066)
        etagere(g,o,d,c,P-X*9.471+Z*s*4.586,-Z,4.619)
    for x in [-7.136,-3.489]:
        etagere(g,o,d,c,P-Z*8.227+X*x,X,3.151)
    for j in range(11):
        q=P-X*4.738+Y*4.983+Z*.137
        a=q+X*(j-5)*.779
        b=a-Y*r.uniform(.641,1.975)
        d.fut(a,b,.016,.018,FER_NOIR,FER,5)
        if j%3==0:
            lanterne(d,b-Y*.253,X,1.1,SOIE)
        else:
            disque(d,b-Y*.204,Z,.211,.059,r.choice([SANG,SAPHIR,EAU_VERTE]),GRAVURE,14)
            rosace(d,b-Y*.204+Z*.039,X,Y,.169,OR,LAITON,5+j%4)
    for j in range(9):
        a=P-X*8.345+Z*(j-4)*.337+Y*.014
        assise(d,a,(1.937,.027,.282),r.choice([FOYER,CHENE]),GRAVURE,coupe=.008)


def atelier(g,o,d,c):
    # Le plancher de plain-pied s'arrête exactement au bord de la trémie.
    # Les bords de la grille du terrain restent les quatre niveaux de seuil.
    r=g.r
    sol=point(285.,32.012,3160.)
    for x0,x1,z0,z1 in [(-9.57,0.,-8.28,8.28),(5.,9.57,-8.28,8.28),
                         (0.,5.,-8.28,-5.),(0.,5.,5.,8.28)]:
        n=ceil((z1-z0)/.42)
        delta=(z1-z0)/n
        for k in range(n):
            t=sol+X*((x0+x1)*.5)+Z*(z0+(k+.5)*delta)
            o.bloc(t,(x1-x0,.021,delta-.004),melange(FOYER,r.uniform(.876,1.21)),BOIS)
    for v in [Z,X,-Z,-X]:
        u=Y.cross(v)
        l=19.947 if v in [Z,-Z] else 17.036
        a=P+v*(8.536 if v in [Z,-Z] else 9.779)
        h=5.232
        if v==Z:
            for s in [-1,1]:
                bloc(o,c,a+X*5.836*s+Y*h*.5,(8.282,h,.641),VIEUX,BLOC,coupe=.0)
            voute(o,c,a,X,3.39,2.553,1.098,.652,5.232,PIERRE,15,.337)
            for s in [-1,1]:
                t=a+X*s*1.873+Z*.422
                colonne(o,c,t,.281,2.636,PIERRE,n=12)
                vantail(d,t-Z*.938-X*s*.172,Z*s,1.08,2.458,CAFÉ,BRONZE,6)
                lumiere_mur(d,t+Z*.276+Y*1.899,X,.881,SOIE)
            g.eclairer(a+Y*2.283+Z*1.038,"ffc370",5.2,1.647,.11)
            frise(d,a+Z*.446+Y*4.437,X,Z,4.189,.341,BRONZE,SAPHIR)
        else:
            bloc(o,c,a+Y*h*.5,(l,h,.58),VIEUX,BLOC,u,.0)
        for s in [-1,1]:
            t=a+u*(l*.5-.512)*s
            for j in range(5):
                assise(o,t+Y*(.519+j*1.042),(.956,1.035,.989),CENDRE,GRÈS,u,.029)
            for k in range(2):
                q=a+u*s*(3.816+k*2.937)
                zb=v*.337
                entrelacs(o,d,q+zb+Y*1.321,u,1.816,1.996,PONCE,r.choice(FLAMMES),True)
                fermeture(d,q+zb+Y*1.291,u,1.796,1.992,EAU_VERTE if k else SANG)
                jardiniere(d,q+v*.454+Y*1.179,u,r)
                if v in [Z,X] or k==0:
                    d.bloc(q+v*.524+Y*.573,(2.291,1.127,.356),VIEUX,GRÈS,equerre(u))
                if v!=Z and (s>0 or v!=X):
                    baie(d,q-v*.327+Y*1.228,-u,1.744,2.21,CALCITE,SOIE,LAMPE,1.22)
            t=a+u*(l*.25+.951)*s+v*.169
            o.bloc(t+Y*.344,(l*.5-1.833,.749,.543),CENDRE,GRÈS,equerre(u))
            o.bloc(t+Y*4.211,(l*.5-1.722,.174,.641),CAFÉ,BOIS,equerre(u))
        for j in range(5):
            q=a+u*l*(j-2)*.201-v*.335
            if j==2 and v==Z: continue
            o.bloc(q+Y*2.553,(.198,5.231,.192),FOYER,BOIS,equerre(u))
            for s in [-1,1]: d.poutre(q+Y*3.721,q+u*s*1.31+Y*4.931,.129,CHENE,BOIS)
        assise(o,a+Y*4.996,(l+.61,.462,.911),CALCITE,GRÈS,u,.061)
    # La garde oriente le premier pas vers l'escalier. La large allée
    # méridionale reste libre depuis le double battant.
    for q,u,l in [(P-X*.047,Z,10.261),(P+X*5.041,Z,10.261),(P+X*2.5-Z*5.036,X,5.201)]:
        rambarde(d,c,q,u,l,1.084,.072,CAFÉ,BOIS,CALCITE)
    for s in (-1,1):
        a=P+X*(2.5+s*2.536)+Z*5.043
        disque(d,a+Y*1.147,Y,.16,.154,BRONZE,GRAVURE,10)
        lanterne(d,a+Y*1.514,X,.961,SOIE)
        g.eclairer(a+Y*1.731+Z*.363,"ffb65c",4.277,.943)
    for j in range(7):
        a=P+Z*(j-3)*2.617+Y*4.841
        o.bloc(a,(19.721,.379,.326),CAFÉ,BOIS)
        for s in [-1,1]:
            b=a+X*8.933*s
            o.poutre(b-Y*1.322,b-X*1.484*s,.183,FOYER,BOIS)
        if j%2==1:
            t=a+X*2.66-Y*1.102
            d.poutre(a+X*2.66,t,.031,FERRON,FER)
            dangler(g,d,t-Y*.343,X,6.546,1.728,1.337,SOIE)
    t=P+X*7.547
    for j in range(7):
        p=t+Z*((j-3)*1.586)
        if j%3:
            baril(d,p,1.023,.383,12,False)
            c.fut(p,p+Y*1.012,.358,.358,PIERRE,PLEIN,8)
        else:
            caisse(d,p,(1.691,.931,1.24),X,False,CAFÉ)
            c.bloc(p+Y*.456,(1.664,.909,1.216),PIERRE,PLEIN)
            pot(d,p+Y*.936,.311,.713,r.choice(ARGILES),True)
    bloc(o,c,P+Y*5.342,(20.329,.381,17.963),FOYER,BOIS,coupe=.0)
    etablis(g,o,d,c)


def cour(g,o,d,c):
    r=g.r
    # Une avancée centrale étaye les étages décalés de la maison. Les deux
    # pieds sont de part et d'autre du passage et reprennent le niveau du sol.
    p=P+Z*11.41
    for s in (-1,1):
        a=p+X*3.037*s
        colonne(o,c,a,.367,4.479,PIERRE,n=12,flutes=True)
        for t in (a,a-Z*1.763):
            q=t+Y*4.204
            o.poutre(q-X*.487*s-Y*.783,q+X*.476*s,.151,FONCE,BOIS)
        b=P+X*6.561*s+Z*9.163
        banne(d,b+Y*4.084,X,6.502,2.184,.896,SANG if s<0 else EAU_VERTE,11)
        for k in [-1,1]:
            q=b+X*2.821*k+Z*2.167
            o.poutre(q,q+Y*3.207,.128,CAFÉ,BOIS)
            disque(d,q+Y*.151,Y,.194,.296,BRONZE,GRAVURE,9)
            d.poutre(q+Y*2.824,q+Y*3.716-Z*1.654,.092,CHENE,BOIS)
            d.poutre(q+Y*2.914,q+Y*3.974-Z*2.181,.097,FOYER,BOIS)
        for k in range(3):
            q=b+X*(k-1)*1.76+Z*1.316
            if s==-1:
                t=q+Y*.924
                bloc(o,c,q+Y*.423,(1.762,.887,.932),CAFÉ,BOIS)
                assise(d,t,(1.786,.131,1.016),CHENE,BOIS)
                for j in range(5):
                    a=t+Y*.071+X*(j-2)*.299
                    taille=r.uniform(.306,.632)
                    d.bloc(a+Y*taille*.5,(.247,taille,.106),r.choice([PONCE,BRONZE,EAU_VERTE]),GRAVURE)
                    rosace(d,a+Y*taille*.593+Z*.069,X,Y,.09,OR,LAITON,6)
            elif k==1:
                caisse(d,q,(1.522,.76,.863),X,False)
                c.bloc(q+Y*.387,(1.509,.773,.861),PIERRE,PLEIN)
                for j in range(3): pot(d,q+Y*.763+X*.374*(j-1),.177,.456,r.choice(ARGILES),True)
            else:
                baril(d,q,1.171,.445,12,False)
                c.fut(q,q+Y*1.153,.438,.433,PIERRE,PLEIN,10)
                pot(d,q+Y*1.17,.251,.517,r.choice(ARGILES),True)
                gerbe(d,q+Y*1.634,r,1.791)
        g.eclairer(b+Z*1.446+Y*2.21,"ffd381",5.439,1.254,.034)
        q=p+X*2.761*s+Z*1.081
        pot(d,q,.58,1.116,r.choice(ARGILES),True,14)
        gerbe(d,q+Y*1.095,r,2.383,n=26)
        a=p+Z*.66+X*5.746*s
        bloc(o,c,a+Y*.253,(4.872,.579,.993),CENDRE,GRÈS,coupe=.063)
        assise(d,a+Y*.546,(5.001,.164,1.194),PONCE)
        d.bloc(a+Y*.621,(4.676,.041,.873),CAFÉ,TERRE)
        for j in range(29):
            q=a+Y*.648+X*r.uniform(-2.234,2.234)+Z*r.uniform(-.381,.381)
            gerbe(d,q,r,r.uniform(.79,1.636),j%4!=3,n=9)
    voute(o,None,p,X,5.464,2.614,1.384,.84,4.681,PIERRE,15,.337)
    o.bloc(p+Y*4.42-Z*1.294,(7.08,.551,3.376),CAFÉ,BOIS)
    o.bloc(p+Y*4.623-Z*1.286,(7.54,.236,3.65),CALCITE,GRÈS)
    rambarde(d,None,p+Z*.433+Y*4.721,X,7.144,1.049,.079,BRONZE,GRAVURE,CAFÉ)
    for s in (-1,1):
        rambarde(d,None,p+X*3.512*s+Y*4.721-Z,Z,2.974,1.049,.079,BRONZE,GRAVURE,CAFÉ)
        for j in range(3):
            q=p+X*s*(j*.995+.691)+Y*4.834+Z*.414
            lierre(d,q,X,Z,r,r.uniform(.847,2.743),1.477,brins=4)
        lierre(d,p+X*3.137*s+Y*4.521+Z*.477,X,Z,r,3.411,1.76,brins=6)
    oculus(d,p+Y*4.452+Z*.684,X,.642,"e4aa59",ÉMAIL,8)
    d.poutre(p+Y*3.95-Z*.374,p+Y*3.177-Z*.374,.027,FER_NOIR,FER)
    dangler(g,d,p+Y*2.901-Z*.374,X,5.995,1.221,1.276,SOIE)


def loggia(g,o,d,c):
    r=g.r
    p=P+Y*5.533
    bloc(o,c,p+Y*2.271,(19.862,4.56,17.386),MUR,CHAUX,coupe=.0)
    for v in [Z,X,-Z,-X]:
        u=Y.cross(v)
        l=19.862 if v in [Z,-Z] else 17.386
        a=p+v*(8.693 if v in [Z,-Z] else 9.931)
        for j in range(6):
            q=a+u*(l*(j/5.-.5))
            o.bloc(q+Y*2.287,(.33,4.549,.331),CAFÉ,BOIS,equerre(u))
            for y in [.936,3.703]:
                d.bloc(q+Y*y,(.397,.253,.428),EAU_VERTE,GRAVURE,equerre(u))
                disque(d,q+Y*y+v*.241,v,.073,.057,BRONZE,GRAVURE,9)
            if j<5:
                t=q+u*(l*.1)+v*.117
                if j==2 and v==Z:
                    vantail(d,t-Y*.621,u,2.373,3.487,SANG,OR,8,True)
                    cintre(o,t+Y*2.897,u,v,1.219,.79,.187,.241,PONCE,n=12,claveaux=True)
                else:
                    entrelacs(o,d,t+Y*.941,u,1.511,2.234,CALCITE,r.choice(FLAMMES),True)
                    fermeture(d,t+Y*.901,u,1.501,2.239,r.choice([SANG,EAU_VERTE,SAPHIR]))
                    jardiniere(d,t+Y*.807+v*.114,u,r)
                for s in [-1,1]:
                    b=t+u*(l*.1-.151)*s+Y*2.836
                    d.poutre(b,b-u*s*1.378+Y*1.379,.176,FOYER,BOIS)
        for h,ep,w,col in [(.067,.234,.473,CAFÉ),(.47,.153,.31,FOYER),
                           (4.041,.213,.371,CAFÉ),(4.342,.227,.612,CHENE),(4.637,.46,1.077,PIERRE)]:
            o.bloc(a+Y*h,(l+.316,ep,w),col,GRÈS if col==PIERRE else BOIS,equerre(u))
        merlons(o,None,a+Y*4.818,u,l,1.472,.64,VIEUX,10,base=.427,r=r,pertes=.16)
        for s in (-1,1):
            t=a+u*(l*.5-.057)*s
            for j in range(3):
                q=t+u*r.uniform(-1.844,1.229)+Y*5.116+v*.439
                lierre(d,q,u,v,r,r.uniform(1.462,5.872),1.733,brins=5)
    # Une petite lanterne de toit conserve son anneau de cuivre.
    t=p-X*4.894+Z*1.742+Y*4.521
    disque(o,t,Y,3.418,.891,VIEUX,GRÈS,14)
    for j in range(10):
        v=radial(j*tau/10)
        u=Y.cross(v)
        q=t+v*2.69+Y*.347
        colonne(o,None,q,.231,3.421,PIERRE,n=10)
        tang=radial((j+.5)*tau/10)
        cintre(d,t+tang*2.556+Y*2.751,Y.cross(tang),tang,.637,.738,.191,.384,CALCITE,n=9)
    o.fut(t+Y*.324,t+Y*3.764,2.286,2.286,EAU_VERTE,ÉMAIL,10)
    disque(o,t+Y*3.873,Y,3.204,.399,PONCE,GRÈS,20)
    coupole(o,t+Y*3.985,3.087,3.412,SAPHIR,20,7)
    o.fut(t+Y*7.287,t+Y*8.792,.091,.058,BRONZE,LAITON,9)
    o.boule(t+Y*7.68,(.236,.326,.236),OR,LAITON,10,7)
    t=p+X*4.024-Z*2.672+Y*4.318
    for j in range(3):
        q=t+X*(j-1)*1.118
        h=2.718+j*.723
        o.bloc(q+Y*h*.5,(1.07,h,.93),VIEUX,BLOC)
        assise(o,q+Y*h,(1.278,.273,1.201),CALCITE)
        d.bloc(q+Y*(h+.134),(.923,.031,.769),DORMANT,FER)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    cle="tabletiers"
    o,c=paire(g,cle,"LogisDesTabletiers")
    d=g.lot(cle,"ProcheTabletiers")
    descente(g,o,d,c)
    resserrement(g,o,d,c)
    atelier(g,o,d,c)
    cour(g,o,d,c)
    loggia(g,o,d,c)
    g.ajouter(cle,o,d,c)
    g.finir(P,37.)
