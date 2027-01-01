"""Le café sur la rue haute. Deux portes ouvertes relient la rue à la mine.

Le store rayé et la verseuse émaillée annoncent la maison depuis la rue.
Une table se détache au bout de la galerie, du côté du chevalement.
"""
from karluin_tasses import *
from karluin_mine import passerelle

CENTRE=point(145.,21.78,-84.)
MELASSE="643931"
CONFIT="b23b32"
FAIENCE="347978"
PANNEAU="d9af7c"
PAIN="ebca91"
BOIS_OMBRE="412d2c"
VAISSELLE="d6dfb8"
RAYURES=("703633","772f31","924035","8d4636")
JUS=("dc8350","c9a051","8f4f41","a54623","c37231","bd4a3e")


def lieu(x,z,y=0.):
    return CENTRE+point(x,y,z)


def dallage(o,d,c,r):
    # Emprise de la boutique, légèrement surélevée côté nord.
    p=CENTRE
    bloc(o,c,p-Y*1.637,(16.,3.269,10.88),MELASSE,BLOC,X,.0)
    for i in range(19):
        for j in range(13):
            x=(i-9)*16./19
            z=(j-6)*10.88/13.
            q=lieu(x,z)
            col=r.choice(("b5613c","b26341","bc7650","ae5339","af6346"))
            o.bloc(q-Y*.024,(.831,.087,.825),col,TERRE)
            if (j in (1,11) or i in (1,17)) and r.random()<.814:
                d.bloc(q+Y*.017,(.591,.013,.591),FAIENCE,ÉMAIL)
                d.bloc(q+Y*.023,(.351,.014,.351),CHANT,ÉMAIL,equerre(radial(pi*.25)))
                rosace(d,q+Y*.033,X,-Z,.167,CONFIT,ÉMAIL,6)
    for a,b,w in [(lieu(3.4,-7.41,-.169),lieu(3.4,-5.437),3.359),
                  (lieu(9.419,7.372,-.162),lieu(7.997,7.372),2.72)]:
        passerelle(o,d,c,a,b,w,.174,.278,False)
    for j in range(2):
        p=lieu(3.4,-6.212,0.)
        x=(j*2-1)*1.995
        bloc(o,c,p+X*x-Y*.157,(.534,.847,1.763),PONCE,GRÈS)
        jardiniere(d,p+X*x+Y*.251,Z,r,HOUBLON)


def huisserie(o,d,c,p,u,l,r):
    v=u.cross(Y)
    voute(o,c,p,u,l,2.553,.691,.323,4.355,PANNEAU,14,.187)
    for s in (-1,1):
        q=p+u*s*(l*.5+.083)
        axe_bois(o,d,q,u,2.622,.313,BOIS_OMBRE)
        bloc(o,c,q+Y*.173,(.423,.363,.431),CANNELLE,GRÈS,u)
        for k in (-1,1):
            t=q+v*k*.197
            d.bloc(t+Y*1.357,(.135,2.488,.033),FAIENCE,BOIS,equerre(u))
            for y in (.481,1.369,2.169):
                d.bloc(t+Y*y,(.307,.073,.206),OR,LAITON,equerre(u))
                clou(d,t+Y*y+v*k*.108,v*k,.033,FER_NOIR)
            t=p+v*k*.241+Y*2.554
            # Un seul arc et une seule rosace par face de porte.
            if s==1:
                cintre(d,t,u,v,l*.5+.121,.768,.058,.081,FAIENCE,ÉMAIL,21)
                rosace(d,p+v*k*.244+Y*3.546,u,Y,.285,FAIENCE,ÉMAIL,8)
            for i in range(5):
                a=(i+.48)/10.*pi
                disque(d,t+v*k*.059+u*s*cos(a)*(l*.5+.063)+Y*.723*sin(a),v,.025,.052,OR,LAITON,6)


def jour(o,d,c,p,u,l,r,n=3,ouvert=False):
    v=u.cross(Y)
    bloc(o,c,p+Y*.422,(l,.848,.328),MELASSE,BOIS,u,.0)
    bloc(o,c,p+Y*3.765,(l,1.184,.33),PANNEAU,CHAUX,u,.0)
    # De part en part on voit la vaisselle depuis la rue.
    if not ouvert: c.bloc(p+Y*1.943,(l,2.39,.133),PIERRE,PLEIN,equerre(u))
    for k in (-1,1):
        t=p+v*k*.184
        bloc(o,None,t+Y*.889,(l+.081,.143,.476),PONCE,GRÈS,u,.025)
        o.bloc(t+Y*.517,(l,.412,.089),FAIENCE,BOIS,equerre(u))
        for y in (.232,.806,3.126,3.34):
            o.bloc(t+Y*y,(l+.027,.104,.179),BOIS_OMBRE,BOIS,equerre(u))
            d.bloc(t+Y*(y+.027)+v*k*.084,(l+.05,.031,.048),CHANT,LAITON,equerre(u))
        for j in range(n):
            q=t+u*l*((j+.5)/n-.5)
            if not ouvert:
                s=q-v*k*.126+Y*2.792
                pale(d,s,u*k,Y,l/n-.06,.511,r.choice(("915332","618571","deaf52")),VITRE)
                disque(d,s+v*k*.018,v,.173,.035,BRONZE,LAITON,13)
                rosace(d,s+v*k*.04,u,Y,.142,IVOIRE,ÉMAIL,5)
            d.bloc(q+Y*.412+v*k*.051,(l/n*.716,.272,.048),MELASSE,BOIS,equerre(u))
            rosace(d,q+Y*.496+v*k*.081,u,Y,.124,OR,ÉMAIL,5)
    for j in range(n+1):
        s=p+u*l*(j/n-.5)
        o.bloc(s+Y*2.034,(.139,2.179,.309),MOKA,BOIS,equerre(u))
        for y in (.998,2.515,3.02):
            d.bloc(s+Y*y,(.18,.076,.336),BRONZE,LAITON,equerre(u))
        if not ouvert and j<n:
            t=s+u*l/(2*n)
            o.bloc(t+Y*2.483,(l/n,.104,.272),MOKA,BOIS,equerre(u))
            cintre(d,t+Y*2.176,u,v,l/(2*n)-.083,.351,.068,.168,OR,LAITON,12)


def murs(g,o,d,c,r):
    for x,z,w in [(-7.281,-5.263,1.44),(-2.817,-5.263,.622),(1.142,-5.263,1.561),
                  (5.217,-5.263,.833),(7.7,-5.263,.596),(-7.46,5.263,1.081),
                  (-1.99,5.263,.923),(1.99,5.263,.923),(7.459,5.263,1.083)]:
        bloc(o,c,lieu(x,z,2.164),(w,4.39,.37),PANNEAU,CHAUX,X,0.)
    huisserie(o,d,c,lieu(3.4,-5.264),-X,3.013,r)
    huisserie(o,d,c,lieu(0,5.264),X,3.125,r)
    for x,w,n in [(-4.846,3.507,3),(-1.093,2.942,2),(6.529,1.899,2)]:
        jour(o,d,c,lieu(x,-5.264),-X,w,r,n)
        jardiniere(d,lieu(x,-5.726,.73),-X,r,HOUBLON)
    for s in (-1,1):
        jour(o,d,c,lieu(4.683*s,5.264),X,4.517,r,3,True)
        x=s*7.805
        u=-Z*s
        bloc(o,c,lieu(x,-2.974,2.171),(4.403,4.372,.38),PANNEAU,CHAUX,u,0.)
        bloc(o,c,lieu(x,4.414,2.171),(1.549,4.372,.38),PANNEAU,CHAUX,u,0.)
        jour(o,d,c,lieu(x,1.426),u,4.473,r,3)
        for z in (-5.146,-.728,3.677,5.146):
            t=lieu(x,z)
            axe_bois(o,d,t,u,4.459,.461,BOIS_OMBRE)
    for z in (-5.29,5.29):
        q=lieu(0.,z)
        o.bloc(q+Y*4.144,(16.313,.422,.429),MELASSE,BOIS)
        for k in (-1,1):
            frise(d,q+Y*4.143+Z*k*.239,X,Z*k,16.176,.192,CHANT,BOIS_OMBRE,34)
    for x,z in [(-6.744,-5.279),(-2.882,-5.279),(.673,-5.279),(1.75,-5.279),
                (5.093,-5.279),(-7.1,5.279),(-2.184,5.279),(2.184,5.279),(7.1,5.279)]:
        q=lieu(x,z)
        axe_bois(o,d,q,X,4.424,.312,MELASSE)
        if z>0: continue
        v=-Z
        console(o,q+Y*3.991+v*.193,-X,v,.947)
        if 1.<x<6.: lumiere_mur(d,q+v*.226+Y*2.302,-X,.971,"ffc375")
    for x in (-7.79,-3.992,.0,3.992,7.79):
        p=lieu(x,0.,4.131)
        o.bloc(p,(.299,.26,10.713),BOIS_OMBRE,BOIS)
        for k in (-1,1):
            o.poutre(p+Z*k*5.31,p+Y*2.843,.222,MELASSE,BOIS)
            o.poutre(p+Z*k*2.68,p+Z*k*4.182+Y*.772,.155,MELASSE,BOIS)
            o.poutre(p+Z*k*5.191-Y*.754,p+Z*k*4.38,.171,BOIS_OMBRE,BOIS)
            frettage(d,p+Z*k*2.709,X,.284,.347,BRONZE)
    toit(o,d,lieu(0.,0.,4.287),X,16.653,11.418,2.87,"95412f",r,False)
    # Une nappe de contact couvre chaque pan, en dehors du volume intérieur.
    for s in (-1,1):
        a,b=lieu(0.,6.29*s,4.21),lieu(0.,0.,7.193)
        c.face([a-X*8.46,a+X*8.46,b+X*8.46,b-X*8.46][::s],PIERRE)
        q=lieu(8.*s,0.,4.241)
        c.face([q-Z*5.3,q+Y*2.966,q+Z*5.3][::s],PIERRE)
    banne(o,lieu(-3.17,-5.52,3.649),-X,8.527,1.791,.788,CONFIT,13,True,CRÈME)
    banne(o,lieu(3.501,-5.52,3.657),-X,3.802,1.343,.384,FAIENCE,9,True,LAQUE)
    g.eclairer(lieu(3.4,-5.917,2.944),"ffac68",6.12,1.31)
    g.eclairer(lieu(-3.417,-4.393,2.436),"ffc486",5.101,1.327)
    # Verseuse en faïence suspendue à la volute côté rue.
    q=lieu(.772,-5.642,4.172)
    o.poutre(q,q-Z*2.578,.143,BOIS_OMBRE,BOIS)
    o.poutre(q+Y*.523,q-Z*2.06,.078,FER_BRUNI,FER)
    for i in (-1,1):
        k=q-Z*(2.021+i*.421)
        cable(d,k,k-Y*.691,.021,.022,BRONZE,4)
        disque(d,k-Z*.023,Y,.047,.061,OR,LAITON,8)
    q-=Z*2.021+Y*.729
    disque(o,q,Y,.737,.126,MELASSE,BOIS,24)
    disque(o,q+Y*.037,Y,.742,.044,OR,LAITON,24)
    verseuse(d,q+Y*.064,-Z,3.615,FAIENCE)
    for s in (-1,1):
        disque(d,q+X*.514*s+Y*.478,X,.198,.016,BRONZE,LAITON,15)
        rosace(d,q+X*.53*s+Y*.478,Z,Y,.175,LAIT,ÉMAIL,6)


def veranda(g,o,d,c,r):
    a=lieu(0,7.665)
    bloc(o,c,a-Y*.186,(16.,.373,4.466),BOIS_OMBRE,BOIS,X,0.)
    for j in range(19):
        q=a+Z*((j-9)*4.467/19.)
        d.bloc(q-Y*.043,(16.016,.126,4.468/19.-.009),r.choice(("965838","935437","aa6240","814437")),BOIS)
        for k in (-1,1):
            clou(d,q+X*7.772*k+Y*.019,Y,.024)
    for x in (-7.791,-3.896,.0,3.896,7.791):
        p=lieu(x,9.661,-4.491)
        bloc(o,c,p+Y*2.166,(.421,4.377,.401),BOIS_OMBRE,BOIS)
        axe_bois(o,d,p+Y*4.228,X,3.831,.281,MELASSE)
        o.poutre(p+Y*7.969,p+Y*8.351-Z*4.41,.138,PEAU,BOIS)
        o.poutre(p+Y*6.834,p+Y*7.947-Z*1.104,.126,PEAU,BOIS)
        o.poutre(p+Y*2.243,p+Y*4.224-Z*1.977,.243,PEAU,BOIS)
        c.bloc(p+Y*6.057,(.321,3.716,.321),PIERRE,PLEIN)
        if x==0. or abs(x)>6.: continue
        baladeuse(g,o,d,p+Y*7.311-Z*.53,X,.881,LAIT,.689,5.91,1.034)
    o.bloc(lieu(0.,9.657,3.289),(16.614,.224,.36),CHOCOLAT,BOIS)
    o.bloc(lieu(0.,9.802,-.099),(16.175,.452,.248),MELASSE,BOIS)
    frise(d,lieu(0.,9.948,-.078),X,Z,16.,.219,CHANT,BOIS_OMBRE,34)
    for i in range(4):
        q=lieu((i-1.5)*3.901,5.357,3.914)
        banne(o,q,X,3.925,4.646,.483,CONFIT if i%2 else FAIENCE,7,True,CRÈME)
    rambarde(o,c,lieu(-7.851,9.729),lieu(7.856,9.729),1.793,FAIENCE,1.017)
    rambarde(o,c,lieu(-7.879,5.398),lieu(-7.879,9.685),2.271,MOKA)
    for x1,x2 in ((5.376,5.969),(8.793,9.757)):
        rambarde(o,c,lieu(7.92,x1),lieu(7.92,x2),1.131,MOKA)
    for x in (-6.913,-4.908,-2.083,2.073,4.151,6.352):
        jardiniere(d,lieu(x,10.013,1.024),X,r,HOUBLON)
    for x,k in ((-5.839,0),(-2.622,1),(4.631,2)):
        gueridon(o,d,c,lieu(x,8.739 if k==2 else 8.066),X,r,BOIS_OMBRE,(LAQUE,CONFIT,CANNELLE)[k],False)
    for x in (-7.283,7.248):
        p=lieu(x,9.081)
        pot(o,p,.389,.681,CONFIT,True)
        gerbe(d,p+Y*.596,r,2.673,True,HOUBLON,22)
        gerbe(d,p+Y*.627,r,1.603,True,MOUSSES,21)
        c.bloc(p+Y*.327,(.701,.687,.697),PIERRE,PLEIN)
    # Trois tabliers successifs masquent l'about du sol de la boutique.
    for i in range(3):
        q=lieu(-8.04,6.2+i*1.37,-2.479)
        d.bloc(q,(.203,4.416,1.35),melange(MELASSE,1.657-.178*i),BOIS)
        for s in (-1,1): o.poutre(q-X*.061-Z*s*.627-Y*2.081,q-X*.063+Z*s*.627+Y*2.268,.091,BOIS_OMBRE,BOIS)
    bloc(o,c,lieu(-7.815,7.603,-2.441),(.418,4.451,4.432),PEAU,BOIS)
    for j,x in enumerate((-5.842,-1.941,1.962,5.859)):
        t=lieu(x,9.605,-4.41)
        o.bloc(t+Y*2.144,(3.69,4.162,.24),MELASSE,BOIS)
        c.bloc(t+Y*2.136,(3.641,4.149,.264),PIERRE,PLEIN)
        for s in (-1,1):
            o.poutre(t+X*s*1.822+Z*.193,t-X*s*1.822+Z*.183+Y*4.161,.178,CHOCOLAT,BOIS)
            if j<2:
                ronce(d,t+X*1.73*s+Y*4.307+Z*.279,X,Z,r.uniform(1.412,3.216),r,.022,HOUBLON)


def brulerie(g,o,d,c,r):
    # Le four est encastré dans le mur ouest.
    a=lieu(-6.822,-3.287)
    u=-Z
    v=X
    bloc(o,c,a+Y*1.278,(3.026,2.576,1.178),"924634",BLOC,u)
    bloc(o,c,a+Y*2.912,(2.57,.988,1.091),CANNELLE,BLOC,u)
    cheminee(o,d,a+Y*3.364,u,r,3.041)
    for h,l,m,e in ((.174,3.318,.354,1.798),(.583,3.067,.224,1.875),
                    (2.312,3.373,.219,1.418),(2.461,3.278,.121,1.353),(3.461,2.679,.294,1.321)):
        t=a+Y*h+v*.214
        bloc(o,c,t,(l,m,e),PONCE,GRÈS,u,.042)
        frise(d,t+v*(e*.5+.013),u,v,l-.017,m*.467,CHANT,FAIENCE)
    t=a+v*.605+Y*.66
    disque(o,t+Y*.503,v,1.027,.058,"170f17",BLOC,24)
    o.bloc(t+Y*.403,(1.937,.827,.056),CAFE,BLOC,equerre(u))
    cintre(o,t+Y*.493+v*.037,u,v,1.021,.917,.181,.314,PAIN,GRÈS,19,claveaux=True,cle=.079)
    for s in (-1,1):
        bloc(o,c,t+Y*.224+u*s*1.117,(.194,.47,.319),PAIN,GRÈS,u,.029)
        d.bloc(t+u*s*1.312+Y*.8,(.215,1.466,.03),FAIENCE,ÉMAIL,equerre(u))
    braises=Random(519174)
    for j in range(14):
        x=braises.uniform(-.591,.591)
        q=t+u*x+v*braises.uniform(.063,.381)
        b=q-u*.247+Y*.042
        h=q+u*.245+Y*braises.uniform(.054,.235)
        d.fut(b,h,.062,.047,braises.choice((MELASSE,FERRURE,CAFE)),TRONC,8)
        d.poutre(b+v*.061,h+v*.046,.016,"bd3e19",FEU,.011)
    for j in range(34):
        x=braises.uniform(-.611,.611)
        q=t+u*x+v*braises.uniform(.07,.313)+Y*.091
        d.boule(q,(.046,.043,.072),"b23516",FEU,7,3)
        h=braises.uniform(.151,.603)*(1.-.49*abs(x))
        a=radial(j*2.37)*h
        ps=[q,q+Y*h*.281+a*.103,q+Y*h*.649-a*.086,q+Y*h+a*.118]
        d.courbe(ps,[.043,.061,.034,.002],braises.choice(("ff6315","ee421d","f08616","fdad33")),FEU,6)
    # Les chenets tiennent le bois derrière la ligne du foyer.
    for x in (-.81,.81):
        q=t+u*x+v*.397
        o.poutre(q-v*.336,q,.061,FER_BRUNI,FER)
        o.poutre(q,q+Y*.366,.048,FERRURE,FER)
        d.boule(q+Y*.364,(.052,.063,.052),BRONZE,LAITON,10,5)
    for y in (.072,.201):
        d.poutre(t+u*.816+v*.406+Y*y,t-u*.816+v*.406+Y*y,.024,FER_BRUNI,FER)
    g.eclairer(t+X*.671+Y*.286,"ff8b38",4.933,2.313,.064)
    # Le laiton du fût et le café descendent par deux robinets.
    p=lieu(-6.95,1.69)
    bloc(o,c,p+Y*.491,(4.36,.992,1.239),MELASSE,BOIS,u)
    bloc(o,c,p+Y*1.026,(4.589,.137,1.374),PAIN,GRÈS,u)
    p+=Y*1.097
    a=p-u*.155-v*.134
    for y,h,ray,teinte in ((.067,.133,.627,FER_BRUNI),(.334,.486,.472,BRONZE),
                            (.885,.825,.551,"d58c43"),(1.322,.213,.593,NICKEL)):
        disque(o,a+Y*y,Y,ray,h,teinte,CUIVRE,22)
    c.bloc(a+Y*.77,(1.116,1.563,1.139),PIERRE,PLEIN)
    o.boule(a+Y*1.426,(.566,.304,.566),BRONZE,CUIVRE,16,6)
    for y,ray in ((.188,.493),(.499,.562),(.623,.557),(1.122,.561),(1.219,.596),(1.426,.613),(1.687,.339)):
        disque(d,a+Y*y,Y,ray,.052,OR,LAITON,21)
    for j in range(12):
        t=a+radial(j*pi/6)*.467
        d.poutre(t+Y*.046,t+Y*.48,.044,FER_NOIR,FER)
        clou(d,t+Y*.521+radial(j*pi/6)*.095,radial(j*pi/6),.033,CHANT)
    disque(o,a+Y*1.906,Y,.15,.57,FERRURE,FER,14)
    disque(o,a+Y*2.213,Y,.236,.065,OR,LAITON,14)
    cuivre=a+v*.554+Y*.91
    disque(d,cuivre,v,.227,.098,MELASSE,FER,21)
    disque(d,cuivre+v*.059,v,.19,.04,IVOIRE,ÉMAIL,17)
    anneau(d,cuivre+v*.081,u,Y,.194,.013,BRONZE,LAITON,18)
    d.poutre(cuivre+v*.091,cuivre+Y*.119+u*.045+v*.095,.013,CONFIT,LAITON)
    for s in (-1,1):
        q=a+u*.245*s+Y*.649+v*.421
        d.courbe([q,q+v*.243,q+v*.311-Y*.061,q+v*.311-Y*.357],.033,BRONZE,LAITON,9)
        disque(d,q+v*.311-Y*.336,Y,.043,.037,CHANT,LAITON,9)
        disque(d,q+v*.157+Y*.069,Y,.018,.192,OR,LAITON,8)
        d.boule(q+v*.178+Y*.183,(.048,.052,.045),MOKA,BOIS,9,3)
        tasse(d,q-Y*.642+v*.311,u*s,PORCELAINE if s<0 else LAQUE)
    for t in (p-u*1.413,p+u*1.403):
        pot(d,t,.289,.461,r.choice(POTERIE),True,13)
        disque(d,t+Y*.457,Y,.177,.024,CANNELLE,TERRE,13)
        for j in range(22):
            d.boule(t+Y*r.uniform(.471,.487)+radial(2.4*j)*r.uniform(.0,.151),
                    (.031,.018,.021),r.choice((CAFE,MELASSE,MOKA)),TERRE,6,3)
        verseuse(d,t+v*.421,u,.84,CONFIT)
    baladeuse(g,o,d,lieu(-5.385,1.613,2.911),u,1.43,"ffb65c",1.229,6.937,1.547)


def comptoir(g,o,d,c,r):
    a=lieu(-2.486,-.954)
    u=-Z
    v=X
    bloc(o,c,a+Y*.487,(5.628,.981,1.187),MELASSE,BOIS,u)
    bloc(o,c,a+Y*1.019,(5.86,.119,1.408),BOIS_OMBRE,BOIS,u)
    frise(d,a+Y*.837+v*.602,u,v,5.643,.118,CHANT,BOIS_OMBRE,27)
    for k in (-1,1):
        for h,t,w in [(1.029,OR,.044),(.954,MELASSE,.08),(.743,CHANT,.047),(.084,BOIS_OMBRE,.162)]:
            d.bloc(a+Y*h+v*(.611+(.087 if h>1. else 0))*k,(5.642,w,.07),t,LAITON if w<.06 else BOIS,equerre(u))
    for j in range(6):
        q=a+u*(j-2.5)*.907+Y*.443+v*.593
        assise(d,q,(.871,.517,.098),FAIENCE,BOIS,u,.031)
        d.bloc(q+v*.053,(.747,.406,.049),MELASSE,BOIS,equerre(u))
        rosace(d,q+v*.083,u,Y,.174,CHANT,ÉMAIL,7)
    a+=Y*1.084
    # Présentoir étagé, gâteaux et croissants côté rue.
    for i in range(2):
        t=a+u*1.132+Y*.228*i-v*.506*i
        if i: o.bloc(t-Y*.117+v*.133,(2.674,.235,.532),FAIENCE,BOIS,equerre(u))
        for j in range(4):
            q=t+u*(j-1.5)*.631+v*.197
            plat(d,q,.279,VAISSELLE if (i+j)%2==0 else PORCELAINE)
            if (i*3+j)%3==0: croissant(d,q+Y*.017,u,r,1.271)
            else: une_tarte(d,q+Y*.016,r,.23,(CONFITURE,CANNELLE,"532d34","c14f38")[j])
    for j in (-1,1):
        t=a+v*.518+u*(1.171+1.388*j)
        d.poutre(t,t+Y*.976,.037,CHANT,LAITON)
        d.poutre(t+Y*.961,t+Y*1.076-v*1.068,.038,CHANT,LAITON)
        d.poutre(t+Y*1.076-v*1.068,t-v*1.068,.037,BRONZE,LAITON)
    d.bloc(a+u*1.171+Y*1.026,(2.981,.077,1.184),FAIENCE,BOIS,equerre(u))
    for i in range(4):
        q=a-u*(.678+i*.543)
        verseuse(d,q-v*.26,-v,1.189,POTERIE[i])
        tasse(d,q+v*.238,u,POTERIE[i],i%2==0)
    # Les boîtes de thé occupent la partie pleine du mur latéral.
    p=lieu(7.197,-2.962)
    bloc(o,c,p+Y*1.358,(3.59,2.719,.715),MELASSE,BOIS,Z)
    for k in range(4):
        q=p+Y*(.421+k*.609)-X*.615
        o.bloc(q,(.569,.078,3.722),BOIS_OMBRE,BOIS)
        frise(d,q-X*.294,Z,-X,3.729,.052,OR,FAIENCE)
        for i in range(7):
            t=q+Z*((i-3)*.505)+Y*.037
            if (i+3*k)%6==1:
                verseuse(d,t,Z,.941,r.choice(POTERIE))
                continue
            h=r.uniform(.253,.473)
            disque(d,t+Y*h*.5,Y,.171,h,r.choice(JUS if k<2 else POTERIE),TERRE,12)
            disque(d,t+Y*h,Y,.186,.057,CHANT,LAITON,12)
            disque(d,t+Y*(h+.047),Y,.047,.052,BRONZE,LAITON,8)
            d.bloc(t+Y*h*.54-X*.161,(.034,.112,.166),PAIN,ÉMAIL)
            rosace(d,t+Y*h*.535-X*.182,Z,Y,.045,CONFIT,ÉMAIL,6)
    c.bloc(p-X*.623+Y*1.306,(.559,2.623,3.721),PIERRE,PLEIN)
    # Les commandes et les plats conservent leurs couleurs le soir.
    for x,z in ((-3.82,-1.741),(-3.82,1.84),(.0,-1.64),(4.,-1.89),(4.,2.34),(.0,2.1)):
        baladeuse(g,o,d,lieu(x,z,2.946),X,1.02,"ffce89",1.214,5.36,1.633)
    for x,z,u,t in [(5.459,1.897,Z,LAQUE),(2.93,3.479,X,CONFIT),(-4.382,3.451,X,FAIENCE)]:
        gueridon(o,d,c,lieu(x,z),u,r,MELASSE,t,False,(-u,u))
    t=lieu(-.267,-4.104)
    for i in (-1,1):
        q=t+X*.296*i
        pot(o,q,.257,.465,LAQUE if i==1 else PORCELAINE,True)
        gerbe(d,q+Y*.417,r,1.776,True,MOUSSES,18)
    c.bloc(t+Y*.364,(1.135,.743,.568),PIERRE,PLEIN)
    # Barres et casseroles suspendues au-dessus du poste de cuisson.
    a=lieu(-4.47,-3.883,2.842)
    o.poutre(a-X*1.336,a+X*1.116,.062,FER_BRUNI,FER)
    for i in (-1,1):
        q=a+X*.31*i
        cable(d,q,q+Y*1.441,.012,.021,FER_BRUNI,7)
    for i in range(4):
        q=a+X*(i-1.5)*.556
        h=r.uniform(.298,.422)
        anneau(d,q,X,Y,.059,.014,OR,LAITON,9)
        disque(d,q-Y*h*.5,Y,.019,h,MOKA,BOIS,9)
        q-=Y*(h+.135)
        disque(d,q,Z,.195,.129,r.choice((CANNELLE,BRONZE)),CUIVRE,14)
        disque(d,q+Z*.067,Z,.154,.014,BOIS_OMBRE,FER,16)
        anneau(d,q+Z*.071,X,Y,.174,.017,OR,LAITON,17)


def marqueterie(o,d,r):
    # Le motif incrusté traverse la salle. Les deux couronnes de la porte
    # s'y retrouvent entre les petites amandes et les pierres de couleur.
    p=lieu(2.028,-.748,.025)
    disque(o,p,Y,2.104,.013,MOKA,ÉMAIL,60)
    disque(o,p+Y*.006,Y,2.012,.013,FAIENCE,ÉMAIL,60)
    disque(o,p+Y*.012,Y,1.67,.013,MELASSE,TERRE,60)
    disque(o,p+Y*.019,Y,1.512,.013,PAIN,ÉMAIL,48)
    disque(o,p+Y*.027,Y,.946,.013,BOIS_OMBRE,ÉMAIL,42)
    for k in range(10):
        u=radial(.2*pi*k)
        v=u.cross(Y)
        a=p+Y*.037
        b=a+u*.394
        d.face([a,b+v*.148,a+u*.864,b-v*.148],CONFIT,ÉMAIL)
        d.face([a+Y*.002,b+v*.091+Y*.002,a+u*.727+Y*.002,b-v*.091+Y*.002],CROÛTE,ÉMAIL)
    disque(d,p+Y*.038,Y,.151,.009,CHANT,LAITON,16)
    for i in range(20):
        u=radial(tau*i/20.)
        v=u.cross(Y)
        for t in (1.466,1.821):
            q=p+u*t+Y*(.033 if t>1.5 else .028)
            forme=[q+u*.129,q-v*.213,q-u*.123,q+v*.214]
            d.face(forme,PAIN if t>1.5 else MOKA,ÉMAIL)
        for j in range(3):
            q=p+u*(1.119+j*.153)+Y*.035
            d.bloc(q,(.037,.006,.219-.071*j),CONFIT,ÉMAIL,equerre(u))
        q=p+u*1.82+Y*.038
        disque(d,q,Y,.062,.007,r.choice((CANNELLE,CONFIT,FAIENCE)),ÉMAIL,8)
    for e in (.916,1.614,1.971):
        anneau(d,p+Y*.031,X,Z,e,.014,CHANT,LAITON,58)
    for k in (-1,1):
        for i in range(3):
            # Petits carreaux de rive aux fenêtres.
            u=X*k
            v=Z*k
            a=lieu(k*4.697+(i-1)*1.48,k*5.055,3.737)
            rosace(d,a-v*.029,u,Y,.212,FAIENCE,ÉMAIL,8,CROÛTE)
            disque(d,a,v,.258,.037,MELASSE,ÉMAIL,17)
            anneau(d,a-v*.032,u,Y,.253,.023,CHANT,LAITON,23)
    # Panier de verdure sur le buffet, près des boîtes de thé.
    for i in range(3):
        q=lieu(6.953,-1.709-i*1.223,2.745)
        pot(o,q,.202,.253,ARGILES[i+2],True,11)
        gerbe(d,q+Y*.224,r,1.313,i%2==1,HOUBLON,17)
        if i==0: continue
        ronce(d,q-X*.469+Y*.151,Z,-X,.572,r,.009,HOUBLON)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    cle="couronne"
    r=Random(513395)
    o,c=paire(g,cle,"Cafe")
    d=g.lot(cle,"ProcheCafe")
    dallage(o,d,c,r)
    murs(g,o,d,c,r)
    veranda(g,o,d,c,r)
    g.ajouter(cle,o,d,c)
    cle="patisserie"
    o,c=paire(g,cle,"Dattes")
    d=g.lot(cle,"ProcheDattes")
    brulerie(g,o,d,c,r)
    comptoir(g,o,d,c,r)
    marqueterie(o,d,r)
    g.ajouter(cle,o,d,c)
    g.finir(CENTRE+Y*2.347,16.)
