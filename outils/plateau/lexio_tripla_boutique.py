"""La boutique en contrechamp du clocher. Les verriers sont une proposition de métier."""
from math import atan2
from fabrique_blender import TUILE
from gradins_blender import balustrade,gradins,parcours
from karluin_rue import pot,banne
from stachion_auberge import meuble,bouquet,registre,tasse
from lexio_tripla_pierre import *
from lexio_tripla_plan import boutique,PLANCHER,ESCALIER,SEUIL,CIBLE

U,V=-X,-Z
CLE="tripla_optiques"


def B(x,y,z):
    return point(*boutique(x,y,z))


def verre(o,d,p,u,r,ton):
    """Lentille bombée, double sertissage et monture rivetée."""
    v=u.cross(Y)
    disque(o,p,v,r*.985,.094*r,ton,VITRE,24)
    for s in (-1,1):
        q=p+v*s*.047*r
        anneau(o,q,u,Y,r,.073*r,BRONZE,LAITON,28)
        anneau(d,q+v*s*.041*r,u,Y,r*.899,.026*r,OR,LAITON,28)
        for k in range(16):
            t=(u*cos(k*pi/8)+Y*sin(k*pi/8))*r
            disque(d,q+t+v*s*.064*r,v,.026*r,.038*r,OR,LAITON,7)
        for j in range(5):
            def bord(k,a):
                f=.89*(5.17-k)/5.17
                return q+(u*cos(a)+Y*sin(a))*f*r+v*s*(1.-f*f)*.264*r
            for k in range(18):
                a=k*tau/18
                b=(k+1)*tau/18
                o.face([bord(j,a),bord(j,b),bord(j+1,b),bord(j+1,a)],melange(ton,1.+.069*j),VITRE)
        anneau(d,q+v*s*.188*r,u,Y,.544*r,.013*r,GLACE,ÉMAIL,17,1.71,2.597)


def lunette(o,d,p,u,e=1.):
    v=u.cross(Y)
    q=p+Y*.647*e
    for k in range(3):
        w=radial(k*tau/3)
        o.fut(p+w*.303*e,q,.034*e,.022*e,MIEL,BOIS,7)
        disque(d,p+w*.303*e+Y*.019*e,Y,.041*e,.042*e,BRONZE,LAITON,7)
    disque(o,q,Y,.121*e,.094*e,OR,LAITON,12)
    w=(v+Y*.211).normalized()
    m=q+Y*.178*e
    o.poutre(q,m,.079*e,BRONZE,FER)
    for a,b,r,t,col in ((-.719,-.574,.052,.059,FONCÉ),(-.574,-.277,.074,.084,OR),
                        (-.277,.143,.086,.117,LAQUE),(.143,.642,.128,.177,BRONZE)):
        o.fut(m+w*a*e,m+w*b*e,r*e,t*e,col,CUIVRE,13)
        disque(d,m+w*b*e,w,(t+.024)*e,.063*e,OR,LAITON,13)
    disque(d,m+w*.678*e,w,.159*e,.014*e,AZUR,VITRE,16)
    disque(d,m-w*.717*e,w,.044*e,.037*e,FONCÉ,VITRE,9)


def escalier(g,o,d,c):
    pts=[B(*p) for p in ESCALIER]
    for volée in (pts[1:3],pts[5:7]):
        t=gradins(o,c,volée,2.514,teinte=MIEL,socle=NOIX,nez=OR,bas=None,bord=.092)
        for s in (-1,1):
            balustrade(o,c,t,1.189*s,pierre=LAQUE,metal=JADE,main=OR,
                       rythme=2.697,colonnes=False,bornes=True)
        a,b=volée
        w=U*1.257
        c.face([a-w-Y*.466,a+w-Y*.466,b+w-Y*.466,b-w-Y*.466],MIEL)
    p=B(5.9825,2.46,-4.966)
    socle(o,c,p-Y*.157,(5.652,.314,3.07),NOIX,BOIS,U)
    balustrade(o,c,list(parcours([B(x,2.46,z) for x,z in (
        (8.761,-3.488),(8.761,-6.373),(3.262,-6.373),(3.262,-3.488))])),0.,
        pierre=MIEL,metal=JADE,main=BRONZE,colonnes=False,bornes=True)
    for x in (3.312,8.622):
        for z in (-3.649,-6.217):colonne(o,d,c,B(x,.034,z),2.29,.706)
    for x in (3.117,8.929):
        for z in (-2.889,.344,3.441):
            o.fut(B(x,0.,z),B(x,8.316,z),.099,.088,LAQUE,BOIS,8)
    socle(o,c,B(-.019,PLANCHER-.167,5.287),(19.161,.334,2.748),MIEL,BOIS,U)
    socle(o,c,B(-6.803,PLANCHER-.167,-1.132),(5.537,.334,10.09),MIEL,BOIS,U)
    for ligne in (((-9.418,6.509),(9.311,6.509),(9.311,4.093),(5.793,4.093)),
                  ((3.004,4.036),(-4.008,4.036),(-4.008,-5.921))):
        balustrade(o,c,list(parcours([B(x,PLANCHER,z) for x,z in ligne])),0.,
                   pierre=NOIX,metal=JADE,main=OR,rythme=2.841)
    for k in range(7):
        a=B(-9.221,PLANCHER+.007,-5.471+k*1.372)
        pale(o,a+U*2.412,U,-V,4.721,1.36,MIEL if k%2 else LAQUE,BOIS)
    a=meuble(o,c,B(-8.344,PLANCHER,-1.06),V,6.51,.984,1.259,LAQUE)
    for k in range(4):
        q=a+V*(k-1.5)*1.489
        if k==1:registre(d,q,-V)
        elif k==3:bouquet(o,d,q,1.36)
        else:lunette(o,d,q,-V,1.109+.116*k)
    lunette(o,d,B(-2.861,PLANCHER,6.143),U,1.291)
    a=B(-2.861,PLANCHER+.513,6.143)
    disque(c,a,Y,.269,1.018,NOIX,PLEIN,8)
    g.eclairer(B(-6.096,7.011,1.791),"ffdda4",6.34,1.427)


def chambre(g,o,d,c):
    socle(o,c,B(0.,SEUIL-.214,0.),(19.834,.428,13.512),PAILLE,BLOC,U)
    for s in (-1,1):
        q=B(s*9.641,4.176,-.463)
        socle(o,c,q,(.332,8.541,12.407),IVOIRE,BLOC,U)
        for j in range(4):
            q=B(s*9.823,1.142,j*2.799-4.137)
            for k in range(2):
                croisee(o,d,q+Y*k*4.183,-V*s,1.437,1.668,JADE,1+(j%2))
        for x in (-8.832,-4.121,2.823,8.882):
            t=B(x,0.,s*3.911)
            colonne(o,d,c,t,4.716,.674,GRÈGE)
            o.fut(t+Y*4.331,t+Y*8.373,.144,.141,LAQUE,BOIS,8)
        relief(o,B(0.,8.079,s*4.18),(19.684,.181,.244),NOIX,BOIS,U)
    socle(o,c,B(0.,4.206,-6.422),(19.087,8.598,.342),IVOIRE,BLOC,U)
    for h in (.367,4.553,8.073):
        for x in (-9.714,9.714):relief(o,B(x,h,-.396),(.395,.195,12.776),LAQUE,BOIS,U)
        relief(o,B(0.,h,-6.445),(19.831,.238,.481),NOIX,BOIS,U)
    for i in range(-3,4):
        for k in range(2):
            q=B(i*2.611,1.616+4.357*k,-6.625)
            croisee(o,d,q,-U,1.296,1.761,AZUR,2)
            relief(o,q+Y*.794+U*1.257,(.141,4.057,.115),LAQUE,BOIS,U)
    # Trois plans de travail autour de l'allée, ouverts au visiteur.
    t=meuble(o,c,B(-6.167,SEUIL,-1.137),V,5.187,.859,1.294,LAQUE)
    for i in range(-1,2):lunette(o,d,t+V*(i*1.591),-V,.871+.206*i)
    a=meuble(o,c,B(-1.419,SEUIL,-4.449),U,5.132,.922,1.054,NOIX)
    registre(d,a+U*.776,U)
    tasse(d,a+U*1.449,JADE)
    for t,col in ((-.219,LAGON),(-1.138,AZUR),(-1.963,SANG),(2.086,JADE)):
        q=a+U*t
        verre(o,d,q+Y*.511,U,.327,col)
        disque(d,q+Y*.077,Y,.189,.154,OR,LAITON,10)
        o.fut(q+Y*.105,q+Y*.27,.056,.046,BRONZE,FER)
    b=meuble(o,c,B(2.137,SEUIL,1.019),V,3.437,.921,.919,MIEL)
    bouquet(o,d,b-V*1.391,.871)
    for i in range(4):
        q=b+V*(i*.552-.713)
        disque(o,q+Y*.108,Y,.207,.216,NOIX,BOIS,12)
        disque(o,q+Y*.218,Y,.224,.042,OR,LAITON,12)
        disque(o,q+Y*.243,Y,.166,.021,PANNEAUX[i],VITRE,12)
    for y in (1.839,2.863,3.893):
        a=B(-3.171,y,-6.113)
        relief(o,a,(11.609,.107,.416),NOIX,BOIS,U)
        for i in range(13):
            b=a+U*.859*(i-6)
            pot(d,b+Y*.056,.149,.257+.086*(i%3),PANNEAUX[i%7],True,7)
            if i%3==0:pot(d,b+Y*.056+U*.337,.131,.217,JADE,False,7)
    for x in (-6.111,.271,6.12):
        t=B(x,3.424,-.323)
        o.fut(t+Y*.284,t+Y*5.012,.029,.026,BRONZE,FER,6)
        lanterne(o,t,U,1.214,LAIT)
        g.eclairer(t,"ffdb96",5.672,1.406)
    for h in range(3):
        relief(o,B(.86*h-1.703,SEUIL+.011,.391),(.052,.026,7.369),LAGON,ÉMAIL,U)


def devanture(g,o,d,c):
    for x,l in ((-9.021,.916),(-3.419,3.291),(3.884,4.369),(9.165,.903)):
        socle(o,c,B(x,2.273,4.131),(l,4.616,.298),LAQUE,BOIS,U)
        for k in range(5):relief(d,B(x,.438+.831*k,4.313),(l-.091,.081,.082),MIEL,BOIS,U)
    socle(o,c,B(-6.813,.547,4.116),(3.851,1.176,.342),LAQUE,BOIS,U)
    croisee(o,d,B(-6.809,2.752,4.193),U,3.504,2.949,JADE)
    for x in (-7.937,-6.788,-5.631):
        m=B(x,1.701,4.451)
        verre(o,d,m,U,.449,PANNEAUX[int(13+x)%7])
        relief(o,m-Y*.581,(1.109,.168,.769),MIEL,BOIS,U)
        disque(d,m-Y*.436,Y,.227,.157,OR,LAITON,10)
    for i,x in enumerate((-3.306,3.496)):
        q=B(x,1.864,4.341)
        croisee(o,d,q+Y*.354,U,2.561,2.191,JADE,i+1)
        a=meuble(o,c,B(x,SEUIL,4.961),U,2.708,.921,.847,MIEL)
        if i:
            bouquet(o,d,a+U*.916,.821)
            lunette(o,d,a-U*.514,U)
        else:
            for j in range(3):
                q=a+U*.793*(j-1)
                pot(d,q,.151,.314,JADE,True)
                d.fut(q+Y*.306,q+Y*.632,.021,.014,OR,LAITON,6)
                verre(d,d,q+Y*.814,U,.203,PANNEAUX[j])
    for x in (-8.968,-5.223,-1.774,1.779,5.844,9.282):
        q=B(x,SEUIL,6.212)
        colonne(o,d,c,q,4.617,.803,CRAIE)
        if abs(x)<2:luminaire(g,o,d,q+Y*2.961+V*.136,U,1.103)
        relief(o,q+Y*6.324,(.183,3.546,.254),NOIX,BOIS,U)
    arcade(o,None,B(0.,SEUIL,6.113),U,3.411,3.18,1.106,.201,4.552,ARGILE)
    for x in (-7.1,-3.559,3.719,7.573):
        u=U if x>0 else -U
        q=B(x,4.711,6.591)
        banne(o,q,U,3.206,.739,.331,JADE if abs(x)>5 else SANG,7)
        relief(o,q,(3.554,.256,.237),NOIX,BOIS,U)
        for j in range(7):
            a=q+u*.384*(j-3)+V*.137
            etoile(d,a,U,Y,.092,LAIT,5)
    q=B(*CIBLE)
    verre(o,d,q,U,1.387,LAGON)
    for s in (-1,1):
        m=q+U*s*1.694
        anneau(o,m,U,Y,.437,.071,OR,LAITON,24)
        o.poutre(m+U*s*.441,q+U*s*5.426,.163,OR,LAITON)
        for k in range(3):
            m=q+U*s*(2.831+.854*k)
            a=m-Y*.634
            d.fut(m,a,.017,.021,BRONZE,FER,6)
            disque(o,a,V,.328,.087,PANNEAUX[k+2],ÉMAIL,16)
            etoile(d,a+V*.061,U,Y,.251,LAIT,6+k)
    g.eclairer(q+V*.739+Y*.47,"a2e3e1",4.917,.963)


def toit(o,d,c):
    a=B(0.,8.371,.0)
    # Trois lucarnes se détachent du faîte vu du clocher.
    for s in (-1,1):
        b=a+V*s*6.912
        t=a+Y*3.153
        for i in range(-16,17):
            q=b+U*i*.608
            r=t+U*i*.608
            pale(o,q.lerp(r,.5),U,(r-q).normalized(),.608,(r-q).length,
                 melange(VIOLET if s>0 else COBALT,.973+.177*sin(i*1.841)),TUILE)
            o.poutre(q+U*.286,r+U*.286,.066,BRONZE,CUIVRE)
        for i in range(15):
            q=b.lerp(t,i/15)
            d.poutre(q-U*10.017,q+U*10.017,.041,LAQUE,TERRE)
        o.poutre(b-U*10.176,b+U*10.176,.188,MIEL)
        c.face([b-U*10.,b+U*10.,t+U*10.,t-U*10.],NOIX)
        g=a+U*s*9.761
        o.face([g+V*6.916,g-V*6.916,g+Y*3.153],PAILLE,BLOC)
        disque(o,g+Y*1.216,U,.781,.253,JADE,ÉMAIL,22)
        etoile(d,g+Y*1.216+U*s*.138,V*(-s),Y,.581,LAIT)
        for x in (-6.892,0.,6.892):
            q=B(x,9.147,s*5.571)
            relief(o,q+Y*.569,(2.842,1.231,2.467),ARGILE,BOIS,U)
            for k in (-1,1):
                croisee(o,d,q+V*s*1.248+U*k*.632+Y*.581,U*s,.883,.764,AZUR if k<0 else JADE)
                q0=q+U*k*1.657+Y*1.147
                q1=q+Y*1.916
                pale(o,q0.lerp(q1,.5),V,(q1-q0).normalized(),2.896,(q1-q0).length,
                     COBALT,CUIVRE)
                o.poutre(q0-V*1.453,q0+V*1.453,.108,BRONZE,LAITON)
                o.face([q0+V*s*1.32,q1+V*s*1.32,q+V*s*1.32+Y*1.147],PAILLE,BLOC)
    o.poutre(a+Y*3.147-U*10.281,a+Y*3.147+U*10.281,.226,MIEL)
    for x in (-8.774,8.774):
        p=B(x,11.488,0.)
        o.fut(p,p+Y*1.491,.163,.034,JADE,CUIVRE)
        anneau(o,p+Y*1.503,U,Y,.303,.041,OR,LAITON,16)


def construire(g):
    o=g.lot(CLE,"VerresDeLaPlace")
    d=g.lot(CLE,"ProcheLunettesDuLac")
    c=g.contact(CLE,"Optiques")
    chambre(g,o,d,c)
    escalier(g,o,d,c)
    devanture(g,o,d,c)
    toit(o,d,c)
    g.ajouter(CLE,o,d,c)
