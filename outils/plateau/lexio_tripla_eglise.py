"""Le toit brûlant de Tripla. Depuis le clocher, le chevet et la loggia ouvrent la plaine."""
from gradins_blender import balustrade,gradins,parcours
from karluin_rue import pot,gerbe
from stachion_auberge import meuble,bouquet,registre
from random import Random
from lexio_tripla_pierre import *
from lexio_tripla_plan import NEF,SOL,SEUIL,TOIT,MARCHES,VOLÉE,PALIER,cote

AXE=1.866
CLE="tripla_clocher"
TERRASSE="tripla_terrasse"


def A(x,y,z):
    return point(NEF[0]+x,SOL+y,NEF[1]+z)


def volées(g,o,d,c):
    """Deux paires superposées, en liaison directe avec le toit méridional."""
    a,b=MARCHES
    for i in range(5):
        h=cote(i)
        z=PALIER*(-1)**i
        y=A(-11.781,h,z)
        if i:
            socle(o,c,y-Y*.176,(7.862,.352,3.156),CRAIE,GRÈS)
            relief(o,y-Y*.344,(7.987,.216,3.158),ARGILE,GRÈS)
        for t in (-1,1):
            q=y+Z*t*1.516
            relief(o,q-Y*.174,(7.924,.119,.149),OR,LAITON)
        if i:
            rosier(o,d,y+Y*1.812+Z*(1.055*(-1)**i),Z.cross(Y)*(-1)**i,.866,8)
        if i==4:break
        x,t=(b,-1) if i%2 else (a,1)
        p,q=A(x,h,t*VOLÉE),A(x,cote(i+1),-t*VOLÉE)
        chemin=gradins(o,c,[p,q],2.866,teinte=PAILLE,nez=OR,socle=FUMÉE,bas=None,bord=.136)
        w=X*1.433
        c.face([p-w-Y*.466,p+w-Y*.466,q+w-Y*.466,q-w-Y*.466],ARGILE)
        for s in (-1,1):
            balustrade(o,c,chemin,s*1.35,pierre=ARGILE,metal=JADE,main=OR,
                       rythme=3.046,colonnes=False,bornes=True)
            k=p+X*(s*1.353)
            l=q+X*(s*1.353)
            o.poutre(k-Y*.421,l-Y*.421,.176,ARGILE)
            for n in range(43):
                base=k.lerp(l,(n+.5)/43)
                o.fut(base+Y*.214,base+Y*.931,.024,.021,JADE,FER,6)
                if n%4==0:disque(d,base+Y*.733,Y,.051,.089,OR,LAITON,7)
        g.eclairer(y+Y*2.081,"ffc98d",6.383,1.18)
    # Jour central sur toute la hauteur. Pas de mur de collision sous les volées.
    for x in (-15.745,-7.846):
        for i,z in enumerate((-10.188,-7.014,-3.491,0.,3.491,7.014,10.188)):
            socle(o,c,A(x,TOIT*.5,z),(.371,TOIT,.419),ARGILE,BLOC)
            for j in range(4):
                t=A(x,cote(j),z)
                if x<-15:
                    relief(d,t-X*.156+Y*2.118,(.249,3.533,.514),PAILLE,GRÈS)
                if i==6:continue
                q=t+Z*(1.587 if i in (0,5) else 1.746)
                if x<-15:
                    relief(o,q+Y*.299,(.361,.691,3.27),PAILLE,BLOC)
                    socle(o,c,q+Y*4.144,(.391,.919,3.422),PAILLE,BLOC)
                    cintre(o,q+Y*3.148,Z,-X,1.508,.621,.242,.468,IVOIRE,GRÈS,n=13,claveaux=True)
                    for k in (-1,1):colonne(o,d,c,q+Z*k*1.423,3.161,.413)
                    c.bloc(q+Y*.622,(.211,1.342,3.422),PAILLE)
                    o.poutre(q+Y*1.098-Z*1.561,q+Y*1.098+Z*1.561,.096,LAQUE)
                elif j<3 or i not in (0,5):
                    socle(o,c,q+Y*2.294,(.264,4.608,3.491),GRÈGE,GRÈS)
                elif i==0:
                    socle(o,c,q+Y*2.297,(.236,4.617,3.187),CRAIE,GRÈS)
    for s in (-1,1):
        for i in range(4):
            q=A(-11.805,cote(i),s*10.362)
            if s==1 and i==0:
                for x,w in ((-15.387,.982),(-9.632,3.668)):
                    socle(o,c,A(x,2.284,10.362),(w,4.676,.415),PAILLE,BLOC)
                arcade(o,c,A(a,0.,10.362),X,2.708,2.581,1.448,.423,4.641,PAILLE)
                luminaire(g,o,d,A(-11.613,2.616,10.594),X,1.183)
            else:
                socle(o,c,q+Y*2.277,(7.817,4.609,.431),PAILLE,BLOC)
                for k in (-1,1):
                    lancette(o,d,q+X*2.197*k+Y*.691+Z*s*.225,X*s,1.094,3.116,
                             LAGON if i%2 else AZUR)
                rosier(o,d,q+Y*1.961+Z*s*.239,X*s,1.021,10)
            relief(o,q+Y*4.531,(8.064,.207,.679),ARGILE,GRÈS)
            for k in (-1,1):
                relief(o,q+X*3.612*k+Y*2.246+Z*s*.166,(.389,4.496,.578),GRÈGE,BLOC)


def parapet(o,c,segments,*,colonnes=True):
    pts=[A(x,TOIT,z) for x,z in segments]
    balustrade(o,c,list(parcours(pts)),0.,pierre=ARGILE,metal=JADE,main=OR,
               hauteur=1.006,rythme=3.176,colonnes=colonnes,bornes=True)


def horloge(o,d,p,u):
    v=u.cross(Y)
    disque(o,p,v,1.687,.227,COBALT,ÉMAIL,36)
    disque(o,p+v*.116,v,1.291,.029,IVOIRE,GRÈS,36)
    for r,e,col in ((1.697,.057,ARGILE),(1.552,.026,OR),(1.302,.023,OR),(.774,.013,ARGILE)):
        anneau(o,p+v*.137,u,Y,r,e,col,LAITON,36)
    for k in range(12):
        t=(u*sin(tau*k/12)+Y*cos(tau*k/12))
        d.poutre(p+t*1.181+v*.151,p+t*.944+v*.151,.071,BRONZE,LAITON)
        etoile(d,p+t*1.43+v*.156,u,Y,.105,LAIT,5)
    for a,l,h in ((.569,1.176,.176),(-1.361,.899,.225)):
        w=u*sin(a)+Y*cos(a)
        o.poutre(p+v*h-w*.205,p+v*h+w*l,.091,FONCÉ,FER)
        disque(d,p+v*h+w*l*.796,v,.133,.137,BRONZE,LAITON,9)
    disque(o,p+v*.211,v,.168,.201,OR,LAITON,12)


def cloche(g,o,d,c):
    x,z=-11.782,-5.736
    socle(o,c,A(-13.646,TOIT-.176,-1.478),(4.132,.352,17.908),PAILLE,BLOC)
    # La trémie orientale reste ouverte au-dessus de la quatrième volée.
    socle(o,c,A(-9.632,TOIT-.176,-6.162),(3.896,.352,8.54),PAILLE,BLOC)
    parapet(o,c,[(-11.552,7.421),(-11.552,-1.799),(-7.884,-1.799)],colonnes=False)
    parapet(o,c,[(-15.657,10.451),(-15.657,-10.387),(-7.843,-10.387)],colonnes=False)
    p=A(x,TOIT,z)
    for i in range(4):
        u=radial(pi*.5*i)
        v=u.cross(Y)
        q=p+v*3.223
        a=q+u*3.223
        socle(o,c,a+Y*2.569,(.806,5.206,.806),ARGILE,BLOC,u)
        for h,l,w in ((.261,.547,1.127),(3.37,.136,.996),(4.794,.237,1.058)):
            relief(o,a+Y*h,(w,l,w),IVOIRE,GRÈS,u)
        arcade(o,c,q,u,5.688,3.349,1.316,.558,5.106,PAILLE)
        for t in (-1,1):
            colonne(o,d,None,q+u*t*2.867+v*.288,3.319,.69)
        for h,w,col in ((5.084,7.68,IVOIRE),(5.329,7.306,LAGON),(9.312,7.572,ARGILE)):
            relief(o,q+Y*h+v*.202,(w,.209,.781),col,GRÈS,u)
        horloge(o,d,q+Y*7.297+v*.411,u)
        d.fut(a+Y*9.144,a+Y*10.943,.416,.022,JADE,CUIVRE,8)
        disque(d,a+Y*10.549,Y,.146,.119,OR,LAITON,9)
    socle(o,c,p+Y*7.209,(7.184,4.259,7.184),PAILLE,BLOC)
    relief(o,p+Y*9.472,(7.916,.311,7.916),IVOIRE,GRÈS)
    for i in range(2):
        a=p+Y*4.697+Z*(i-.5)*1.334
        o.poutre(a-X*3.541,a+X*3.541,.263,LAQUE)
    # Lèvre retournée autour du battant. La cloche reste muette.
    for i,(h,r) in enumerate(((4.74,.301),(4.617,.57),(4.243,.684),(3.664,.813),(3.391,1.037),
                              (3.306,1.137),(3.258,1.011),(3.618,.732),(4.206,.608),(4.51,.28))):
        if i:o.fut(p+Y*h0,p+Y*h,r0,r,"bc7741",CUIVRE,24,cap=False)
        h0,r0=h,r
    for h,r in ((3.366,1.108),(3.597,.858),(4.218,.714)):
        anneau(d,p+Y*h,X,Z,r,.042,OR,LAITON,24)
    o.fut(p+Y*2.954,p+Y*5.157,.054,.091,BRONZE,FER)
    o.boule(p+Y*3.037,(.169,.234,.169),OR,LAITON,10,5)
    for s in (-1,1):o.poutre(p+Z*s*.672+Y*4.896,p+Y*4.612,.141,LAQUE)
    g.eclairer(p+Y*2.647,"ffce83",6.391,1.23)
    for i,(h,r) in enumerate(((9.538,4.11),(9.919,3.514),(11.271,2.597),(12.641,1.381),
                              (13.349,1.071),(13.774,1.469),(15.998,.094))):
        if i:
            o.fut(p+Y*h0,p+Y*h,r0,r,COBALT if i!=5 else JADE,CUIVRE,12,nuance=.174)
            for k in range(12):
                u=radial(k*pi/6)
                o.poutre(p+Y*h0+u*r0,p+Y*h+u*r,.093,OR,LAITON)
        h0,r0=h,r
    for h,r in ((9.64,4.086),(13.526,1.257),(15.874,.268)):
        disque(o,p+Y*h,Y,r,.144,BRONZE,LAITON,12)
    o.fut(p+Y*15.956,p+Y*18.62,.091,.044,OR,LAITON)
    anneau(o,p+Y*17.439,X,Y,.742,.061,OR,LAITON,24)
    for t in (-1,1):
        disque(d,p+Y*17.439+Z*.056*t,Z,.282,.091,AZUR,ÉMAIL,12)
        etoile(d,p+Y*17.439+Z*.107*t,X*t,Y,.246,IVOIRE,7)


def parois(g,o,d,c):
    # Le mur méridional est percé en profondeur et lisible des deux côtés.
    u0=AXE
    for s in (-1,1):
        a=A(u0+s*5.881,9.108,9.926)
        socle(o,c,a,(7.314,18.434,.697),PAILLE,BLOC)
        for t in (-1,1):
            for i,h in enumerate((.132,1.042,6.927,7.611,15.77,17.936)):
                relief(o,A(u0+s*5.881,h,9.926+t*.377),(7.329,.146,.177),
                       ARGILE if i%2 else IVOIRE,GRÈS)
            for k in range(2):
                q=A(u0+s*(4.181+k*2.782),1.576,9.926+t*.365)
                lancette(o,d,q,X*t,1.749,4.613,LAGON if k else AZUR)
                lancette(o,d,q+Y*7.194,X*t,1.756,5.907,VIOLET if k else LAGON)
        for x in (3.134,8.527):
            q=A(u0+x*s,0.,10.288)
            colonne(o,d,None,q,7.012,1.142)
            colonne(o,d,None,q+Y*7.054,8.803,.99,GRÈGE)
            o.fut(q+Y*15.843,q+Y*17.241,.417,.027,JADE,CUIVRE,8)
        q=A(u0+s*2.211,0.,8.248)
        # Vantaux repliés contre la pierre.
        socle(o,c,q+Y*1.941,(.178,3.913,3.441),NOIX,BOIS)
        for j in range(11):
            relief(o,q-X*s*.104+Z*(j-5)*.291+Y*1.951,(.096,3.753,.272),
                   LAQUE if j%2 else MIEL,BOIS)
        for h in (.319,1.161,2.914,3.671):
            relief(d,q-X*s*.159+Y*h,(.074,.167,3.492),BRONZE,LAITON)
            for k in range(-4,5):disque(d,q-X*s*.209+Y*h+Z*k*.381,X,.031,.034,OR,LAITON,7)
        luminaire(g,o,d,A(u0+s*3.986,6.684,10.237),X,1.382)
    arcade(o,c,A(u0,0.,9.926),X,4.464,4.192,2.059,.681,18.331,PAILLE)
    for t in (-1,1):
        a=A(u0,11.67,9.926+t*.405)
        rosier(o,d,a,X*t,3.169,14)
        q=A(u0,7.31,9.926+.547*t)
        relief(o,q,(6.411,.481,.328),ARGILE,GRÈS)
        for i in range(-5,6):
            etoile(d,q+X*i*.558+Z*.171*t,X*t,Y,.178,LAIT,7,.54)
    # Chevet au nord et coursive à l'est.
    socle(o,c,A(u0,9.161,-10.132),(19.103,18.493,.531),GRÈGE,BLOC)
    socle(o,c,A(-7.598,9.117,-.129),(.376,18.462,20.176),GRÈGE,BLOC)
    for t in (-1,1):
        rosier(o,d,A(u0,10.658,-10.132+t*.289),X*t,3.782,14)
        for s in (-1,1):
            lancette(o,d,A(u0+6.037*s,2.103,-10.132+t*.286),X*t,2.752,9.606,AZUR)
    for z in (-8.043,-4.014,0.,4.014,8.043):
        lancette(o,d,A(-7.393,2.919,z),-Z,2.346,8.541,VIOLET)
        socle(o,c,A(11.274,9.733,z),(.542,9.109,4.021),PAILLE,BLOC)
        arcade(o,c,A(11.274,14.286,z),Z,3.519,2.218,1.176,.471,3.998,PAILLE)
        for k in (-1,1):colonne(o,d,c,A(11.274,14.284,z+k*1.651),2.238,.627,GRÈGE)
        arcade(o,c,A(11.274,0.,z),Z,3.462,3.348,1.481,.519,5.338,CRAIE)
        for t in (-1,1):
            lancette(o,d,A(11.274+.291*t,6.581,z),-Z*t,2.218,7.245,AZUR if z<=0 else LAGON)
            q=A(15.171,0.,z)
            if t==1:
                arcade(o,c,q,Z,3.529,3.367,1.329,.428,5.037,PAILLE)
                arcade(o,c,q+Y*5.081,Z,3.52,5.521,1.187,.472,7.031,GRÈGE)
                arcade(o,c,q+Y*12.296,Z,3.518,4.034,1.209,.472,5.990,PAILLE)
    for z in (-10.052,-6.029,-2.011,2.011,6.029,10.052):
        for x in (11.256,15.171):
            q=A(x,0.,z)
            colonne(o,d,c,q,5.239,1.059,GRÈGE)
            if x>13:
                colonne(o,d,c,q+Y*5.031,7.26,1.017)
                colonne(o,d,c,q+Y*12.162,6.263,.981,GRÈGE)
        for y in (5.074,12.224,17.999):
            relief(o,A(13.266,y,z),(4.667,.237,.302),ARGILE,GRÈS)
    for y in (5.074,12.213):
        socle(o,c,A(13.259,y,0.),(4.328,.157,20.712),ARGILE,GRÈS)
        for z in (-9.671,9.671):
            for k in range(9):disque(d,A(11.675+k*.423,y+.629,z),Y,.048,1.177,JADE,ÉMAIL,7)
            o.poutre(A(11.31,y+1.191,z),A(15.344,y+1.191,z),.141,NOIX)


def toiture(g,o,d,c):
    socle(o,c,A(3.887,TOIT-.164,.083),(23.474,.328,21.072),CRAIE,GRÈS)
    p=A(AXE,TOIT,0.)
    h=4.813
    for s in (-1,1):
        a,b=p+Y*h,p+X*s*9.471
        for i in range(24):
            z=-10.396+.712*(i+.5)
            t=a+Z*z
            q=b+Z*z
            o.face([t-Z*.356,t+Z*.356,q+Z*.356,q-Z*.356],melange(COBALT,.961+.172*sin(i*1.93)),CUIVRE)
            o.poutre(t+Z*.334,q+Z*.334,.094,LAGON,CUIVRE)
            if i%2==0:
                relief(d,q+Y*.212,(.118,.307,.277),OR,LAITON)
        for t in range(1,9):
            m=a.lerp(b,t/9.)
            d.poutre(m-Z*10.386,m+Z*6.674,.034,JADE,CUIVRE)
        for k in (-1,1):
            z=-10.394 if k<0 else 6.688
            o.poutre(a+Z*z,b+Z*z,.173,OR,LAITON)
    for s,z in ((-1,-10.387),(1,6.682)):
        q=p+Z*z
        o.face([q-X*9.47,q+X*9.47,q+Y*h],PAILLE,BLOC)
        rosier(o,d,q+Y*1.969+Z*s*.046,X*s,1.311,12)
        for i in (-1,1):
            for k in range(4):
                t=q+X*i*(2.315+k*1.343)+Z*s*.048
                lancette(o,d,t+Y*.159,X*s,.662,2.526-.455*k,JADE if k%2 else LAGON)
    o.poutre(p+Y*h-Z*10.534,p+Y*h+Z*6.821,.238,OR,LAITON)
    for i in range(17):
        q=p+Y*h+Z*(i*1.037-10.107)
        o.fut(q,q+Y*(.403+.231*(i%3==0)),.141,.017,OR,LAITON,7)
    for lot in (c,):
        lot.face([p+X*x+Z*z for x,z in ((-9.47,6.692),(9.47,6.692))]+
                 [p+X*x+Z*6.692+Y*h for x in (9.47,-9.47)],FUMÉE)
        for t in (-1,1):
            lot.face([p+X*(t*9.47)+Z*z+Y*y for z,y in ((-10.39,0.),(6.69,0.),(6.69,1.886),(-10.39,1.886))],FUMÉE)
        for t in (-1,1):
            lot.face([p+Z*z+X*(t*9.47*f)+Y*(h*(1-f)) for z,f in ((-10.39,0),(-10.39,1),(6.69,1),(6.69,0))],FUMÉE)
    parapet(o,c,[(-15.657,10.443),(15.441,10.443),(15.441,-10.309),(11.442,-10.309)])
    for h,l,w,teinte in ((15.964,.208,20.837,ARGILE),(16.272,.122,20.962,JADE),
                         (17.784,.289,21.043,ARGILE),(18.103,.144,21.16,IVOIRE)):
        for t in (-1,1):
            relief(o,A(AXE,h,w*.5*t),(19.501,l,.462),teinte,GRÈS)
    for i in range(-13,15):
        for t in (-1,1):
            q=A(AXE+.671*i,17.425,t*10.321)
            relief(o,q,(.479,.478,.54),PAILLE,BLOC)
            disque(d,q+Z*t*.281,Z,.109,.051,OR,LAITON,7)
    for k in range(24):
        q=A(-7.279+.94*k,TOIT+.006,8.489)
        pale(o,q,X,-Z,.921,3.546,melange(PAILLE,1.+.144*cos(k*2.35)),GRÈS)
    for i in range(-6,13):
        m=A(i,TOIT+.011,9.886)
        pale(d,m,X,-Z,.939,.221,AZUR,ÉMAIL)
        etoile(d,m+Y*.005,X,-Z,.103,LAIT,7)
    for x in (-5.691,9.807):
        a=A(x,TOIT,7.223)
        o.fut(a,a+Y*.771,.306,.207,ARGILE,BLOC,8)
        disque(c,a+Y*.413,Y,.302,.824,PAILLE,PLEIN,8)
        disque(d,a+Y*.76,Y,.315,.094,OR,LAITON,12)
        anneau(d,a+Y*1.034,X,Y,.266,.027,BRONZE,LAITON,17)


def intérieur(g,o,d,c):
    a=AXE
    q=A(a,SEUIL,0.)
    for s in (-1,1):
        pale(o,q+Y*.006+X*s*1.548,Z,X,17.948,.296,COBALT,ÉMAIL)
        for j in range(15):
            t=A(a+s*1.549,SEUIL+.009,j-6.827)
            etoile(d,t,X,-Z,.127,LAIT,7)
        # Le transept reste libre autour du repère exact de l'église.
        for j in range(5):
            p=A(a+s*(2.198+.829*j),SEUIL+.008,0.)
            etoile(d,p,X,-Z,.246,JADE if j%2 else LAGON,8)
        for i in (0,1,3,4):
            z=(i-2)*2.256
            t=A(a+s*4.283,SEUIL,z)
            socle(o,c,t+Y*.438,(4.226,.114,.696),MIEL,BOIS)
            relief(o,t+Y*.764+Z*.297,(4.216,.462,.137),NOIX,BOIS)
            c.bloc(t+Y*.516,(4.224,.989,.692),NOIX)
            for x in (-1,1):
                relief(o,t+X*x*1.831+Y*.223,(.184,.424,.614),NOIX)
                relief(o,t+X*x*2.041+Y*.612,(.148,.826,.717),LAQUE)
                for k in (0,1,2):
                    etoile(d,t+X*x*(.376+.622*k)+Z*.378+Y*.752,X,Y,.133,OR,7)
            relief(d,t+Y*.821+Z*.474,(3.852,.073,.207),MIEL)
            if i%2:registre(d,t+Y*.486-Z*.076+X*s*.489,X)
        for j in range(-2,3):
            z=3.831*j
            col=A(a+s*6.947,SEUIL,z)
            colonne(o,d,c,col,11.46,1.471)
            luminaire(g,o,d,col+Y*3.514-X*s*.275,Z*s,1.326)
        for j in range(-2,2):
            v=A(a+s*6.947,11.495,3.831*(j+.5))
            cintre(o,v,Z,-X,1.772,1.687,.284,.426,IVOIRE,GRÈS,14,claveaux=True)
    for j in range(-2,3):
        q=A(a,11.44,j*3.831)
        cintre(o,q,X,Z,6.662,5.566,.517,.681,ARGILE,GRÈS,n=25,claveaux=True,cle=.086)
        for t in (-1,1):anneau(d,q+Z*.359*t,X,Y,6.839,.038,OR,LAITON,29,0.,pi,5.738)
        for s in (-1,1):
            o.poutre(q+X*s*6.911+Y*4.752,q+X*s*6.911+Y*6.824,.218,NOIX)
    for z in (-3.81,3.81):
        q=A(a,7.996,z)
        anneau(o,q,X,Z,2.331,.096,BRONZE,LAITON,36)
        for k in range(12):
            w=radial(k*pi/6)
            lanterne(d,q+w*2.33+Y*.406,X,1.129,LAIT)
            if k%3==0:o.fut(q+w*2.298,q+Y*3.711,.027,.028,OR,LAITON,6)
        o.fut(q+Y*3.706,q+Y*9.677,.067,.067,BRONZE,LAITON,8)
        g.eclairer(q-Y*.398,"ffdfad",11.127,3.265)
    a0=A(a,SEUIL,-8.259)
    t=meuble(o,c,a0,X,5.147,1.013,1.147,NOIX)
    relief(o,a0+Y*.457+Z*.402,(4.572,.806,.178),AZUR,BOIS)
    for i in range(-4,5):etoile(d,a0+Y*.476+Z*.512+X*i*.474,X,Y,.171,LAIT,7)
    registre(d,t+Z*.069,X)
    for s in (-1,1):
        bouquet(o,d,t+X*s*1.98,1.489)
        pot(o,a0+X*s*4.121,.518,1.174,JADE,True)
        disque(c,a0+X*s*4.121+Y*.574,Y,.472,1.129,JADE,PLEIN,8)
        gerbe(d,a0+X*s*4.121+Y*1.14,Random(762+s),2.936,n=22)
    for s in (-1,1):
        g.eclairer(A(a+s*3.976,11.218,-.661),"ffdeae",11.437,2.459)
    for z in (-7.916,6.136):
        g.eclairer(A(a,5.616,z),"ffcf98",8.394,2.761)
    rosier(o,d,A(a,4.174,-9.771),X,1.856,12)


def construire(g):
    o=g.lot(CLE,"TroisNefsDeTripla")
    d=g.lot(CLE,"ProcheLumiereDuLac")
    c=g.contact(CLE,"NefDuClocher")
    socle(o,c,A(-.04,SEUIL-.236,0.),(31.834,.472,21.428),GRÈGE,GRÈS)
    parois(g,o,d,c)
    intérieur(g,o,d,c)
    g.ajouter(CLE,o,d,c)
    o=g.lot(TERRASSE,"ToitDesChaleurs")
    d=g.lot(TERRASSE,"ProcheHorlogeEtBronzes")
    c=g.contact(TERRASSE,"DegresClocher")
    volées(g,o,d,c)
    toiture(g,o,d,c)
    cloche(g,o,d,c)
    g.ajouter(TERRASSE,o,d,c)
