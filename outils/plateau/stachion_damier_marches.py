"""Deux seuils de la ville basse. Un séchoir en hauteur et une rue en paliers."""
# ruff: noqa: F403,F405
from stachion_damier_atelier import *
from stachion_damier_plan import PALIERS,GRANDE_RUE,GALERIE


def dos(lot,p,u,largeur,tons):
    o,d=lot.o,lot.d
    v=u.cross(Y)
    for i,col in enumerate(tons):
        x=largeur*((i+.5)/len(tons)-.5)
        t=p+u*x
        bas=t-Y*lot.r.uniform(1.217,1.816)
        f=largeur*.852/len(tons)
        a,b=t-u*f*.5,t+u*f*.5
        c,e=bas-u*f*.5+v*.112,bas+u*f*.5+v*.112
        o.face([c,e,b,a],col,ÉTOFFE)
        o.face([t-v*.023 for t in (a,b,e,c)],col,ÉTOFFE)
        d.poutre(c+Y*.114,e+Y*.114,.041,OR,ÉMAIL)
        d.poutre(c,e,.034,MIEL)
        q=(c+e)*.5+Y*.596+v*.034
        disque(o,q,v,.172,.074,LAIT,ÉTOFFE,4)
        disque(d,q,v,.107,.079,OR,LAITON,4)


def sechoir(g):
    lot=Lot(g,"SechoirBas","sechoir")
    o=lot.o
    centre=P(2186.5,12.43,-2249.85)
    for x in (2181.,2186.5,2192.):
        pavement(lot,P(x,9.,-2231.),12,.399,1.642,("a68570","bf936a","bc9f83"))
        for j in range(4):
            q=P(x+(j-1.5)*.775,9.023,-2232.829)
            o.bloc(q,(.763,.017,.278),GREGE,GRÈS)
    for i in range(12):
        t=P(2186.5,9.017,-2233.524-i*1.227)
        for s in (-1,1):
            o.bloc(t+X*s*2.013,(.397,.017,1.211),lot.r.choice((GREGE,"b99c76","bc8f68")),GRÈS)
    for i,j in ((0,1),(5,4)):
        lot.vol(P(*GALERIE[i]),P(*GALERIE[j]),3.1,8.874)
    lot.sol(2179.2,2193.8,-2252.7,-2247.,12.43)
    for a,b in (((2179.3,-2247.),(2179.3,-2252.6)),
                ((2193.7,-2247.),(2193.7,-2252.6)),
                ((2179.3,-2252.6),(2193.7,-2252.6)),
                ((2182.463,-2247.09),(2190.537,-2247.09))):
        lot.garde(P(a[0],12.43,a[1]),P(b[0],12.43,b[1]))
    coffrage(lot,P(2186.5,8.937,-2252.46),X,14.33,3.246)
    ecrin(lot,P(2186.5,9.,-2251.81),X,5.344,3.039,MIEL)
    for s in (-1,1):
        for x in (3.77,6.918):
            p=P(2186.5+x*s,8.92,-2247.393)
            for i in (0.,4.51):
                t=p-Z*i
                fut(lot,t,3.276,.296)
                fut(lot,t+Y*3.51,3.685,.248)
                for k in (-1,1):
                    if x==3.77 or k==-s:
                        o.poutre(t+Y*5.887,t+Y*7.022+X*k*1.243,.146,BRIQUE)
            o.poutre(p+Y*7.094+Z*.927,p+Y*7.094-Z*5.91,.197,MOKA)
        x=2186.5+s*5.42
        banc(o,lot.d,lot.c,P(x,9.,-2251.48),2.271,LAGON)
        vasque(lot,P(x-.812*s,9.,-2250.479),CARMIN,.728)
        lot.feu(P(x,11.974,-2249.3),X,.816)
        for j in (0.,1.):
            p=P(2186.5+3.777*s,9.,-2234.5-12.717*j)
            if not j:
                fut(lot,p,4.522,.216)
                vasque(lot,p-X*(s*.872)+Z*.586,LAGON,1.137)
            else:
                vasque(lot,p-X*s*.77+Z*.769,OR,.917)
    # Les joues qui bordent le passage ne restent jamais une longue plaque nue.
    for x in (2179.45,2182.55,2190.45,2193.55):
        for j in range(1,8):
            t=P(x,9.,-2233.-2*j)
            h=3.414*j/7.
            o.bloc(t+Y*h*.5,(.198,h,.165),CEDRE,BOIS)
            o.bloc(t+Y*.133,(.276,.311,.267),GREGE,GRÈS)
            if j>1:
                o.poutre(t+Y*(h-.128),t+Z*2+Y*.264,.097,MIEL)
                disque(lot.d,t+Y*(h-.233),X,.064,.24,OR,LAITON,6)
    p=P(2186.5,11.948,-2250.107)
    lot.feu(p,X,.756,FEU,1.164,4.1)
    o.bloc(p+Y*.127,(.31,.375,.31),MIEL,BOIS)
    for z in (-2247.393,-2251.903):
        for y in (11.98,15.891):
            o.bloc(P(2186.5,y,z),(14.864,.257,.266),MOKA,BOIS)
        guirlande(lot,P(2182.718,15.937,z),P(2190.282,15.937,z),7,.484,e=.808)
    p=P(2186.5,10.367,-2247.35)
    cintre(o,p,X,Z,3.61,1.397,.189,.296,MIEL,BOIS,n=20)
    cintre(lot.d,p+Z*.154,X,Z,3.68,1.467,.033,.036,OR,LAITON,n=20)
    guirlande(lot,P(2182.723,13.43,-2234.5),P(2190.277,13.43,-2234.5),7,.572,e=.869)
    for s in (-1,1):
        x=2186.5+3.777*s
        guirlande(lot,P(x,13.43,-2234.5),P(x,15.931,-2247.393),9,.577,e=.719)
        vasque(lot,P(2186.5+s*3.024,12.433,-2247.855),IRIS,.948)
        lot.feu(P(2186.5+s*5.339,15.844,-2251.887),X,.84,FEU,1.5)
    rive(lot,centre+Y*3.741,X,15.879,7.303,2.067,LAGON)
    dos(lot,P(2186.5,15.764,-2251.897),X,6.911,(ROSE,OR,BLEU,LAIT,IRIS))
    banc(o,lot.d,lot.c,P(2186.5,12.434,-2251.86),4.818,CARMIN)
    lot.finir()


def gradation(g):
    lot=Lot(g,"VoleesHautes","volees")
    o=lot.o
    for i,(a,b) in enumerate(zip(GRANDE_RUE,GRANDE_RUE[1:])):
        if i not in (1,3,5):
            # À la dernière jonction, la volée précédente ferme déjà le socle.
            lot.vol(P(*a),P(*b),5.6,8.87,main=i<7,fermer_debut=i!=7)
            continue
        z,h=PALIERS[i]
        z1=PALIERS[i+1][0]
        centre=(z+z1)*.5
        lot.sol(2176.5,2190.8,z1,z,h)
        lot.bloc(P(2183.65,(8.87+h-.31)*.5,centre),
                 (14.231,h-.31-8.87,z-z1-.047),MOKA)
        lot.garde(P(2190.713,h,z),P(2190.713,h,z1))
        for t in (z-.088,z1+.088):
            lot.garde(P(2176.61,h,t),P(2185.287,h,t))
            fut(lot,P(2182.189,h,t),3.619,.216)
            fut(lot,P(2177.473,h,t),3.619,.216)
            o.poutre(P(2176.,h+3.59,t),P(2183.271,h+3.59,t),.221,MOKA)
        teinte=(LAGON,CARMIN,IRIS)[i//2]
        coffrage(lot,P(2176.69,h,centre),-Z,z-z1-.117,3.607)
        ecrin(lot,P(2177.33,h,centre),-Z,z-z1-.557,3.164,teinte,i!=3)
        rive(lot,P(2179.601,h+3.775,centre),-Z,z-z1+1.182,7.589,1.186,teinte)
        lot.feu(P(2181.26,h+3.64,centre),-Z,.742,FEU,1.188)
        vasque(lot,P(2183.01,h,z-.635),teinte,.861)
        vasque(lot,P(2183.61,h,z1+.484),MIEL,.629)
        q=P(2190.713,h,z1+.16)
        fut(lot,q,4.198)
        guirlande(lot,P(2182.189,h+3.61,z-.088),q+Y*4.137,7,.471,e=.732)
        o.poutre(q+Y*3.99+Z*.468,q+Y*3.99-Z*1.094,.067,MIEL)
        dos(lot,q+Y*3.99-Z*.28,Z,1.18,(teinte,))
    lot.finir()


def officine(g):
    """Petit atelier ouvert à l'ouest. Étage de stockage ventilé sous un toit haut."""
    lot=Lot(g,"BlocsDeCedre","cedre")
    o,d=lot.o,lot.d
    centre=P(2211.391,9.,-2238.)
    lot.bloc(centre+X*1.31+Y*3.773,(4.81,7.871,12.068),MOKA)
    for x,u,col in ((-1.189,Z,PLANCHE),(3.8,-Z,CEDRE)):
        p=centre+X*x
        coffrage(lot,p,u,12.31,7.634,col)
        v=u.cross(Y)
        for j in range(-2,3):
            t=p+v*.283+Z*j*2.382+Y*5.846
            o.bloc(t,(.137,1.973,1.473),MOKA,BOIS)
            o.bloc(t+v*.075,(.037,1.773,1.268),LAIT,LAMPE if j%3 else VITRE)
            for i in range(-3,4):
                d.bloc(t+v*.112+Z*i*.19,(.059,1.812,.033),MOKA,BOIS)
            for k in (-1,0,1):
                o.bloc(t+v*.126+Y*k*.935,(.169,.126,1.74),CEDRE,BOIS)
        for i in (-6.14,6.14):
            lot.bloc(p+Z*i+Y*3.821,(.42,7.746,.346),BRIQUE)
    for s in (-1,1):
        p=centre+Z*s*6.084+X*1.321
        coffrage(lot,p,X*s,4.959,7.609,MIEL)
        for y in (1.977,5.892):
            q=p+Y*y+Z*.317*s
            o.bloc(q,(2.529,1.972,.22),MOKA,BOIS)
            o.bloc(q+Z*s*.115,(2.294,1.734,.091),LAIT,LAMPE)
            for j in range(-5,6):
                d.bloc(q+Z*s*.18+X*.209*j,(.041,1.786,.067),MOKA,BOIS)
            for k in (-1,0,1):
                o.bloc(q+Z*s*.21+Y*k*.921,(2.788,.124,.12),CEDRE,BOIS)
        for t in (p+X*1.731,p-X*1.731):
            vasque(lot,t+Z*s*.949,CARMIN,1.357)
    rive(lot,centre+X*1.321+Y*7.82,Z,14.517,7.991,2.638,IRIS)
    rive(lot,centre-X*3.23+Y*3.956,Z,13.933,5.99,.662,CARMIN)
    for z in (-5.916,-2.671,2.671,5.916):
        p=centre+Z*z-X*5.831
        fut(lot,p,3.98,.256)
        o.poutre(p+Y*3.757-X*.366,p+X*4.546+Y*3.757,.176,MIEL)
        o.poutre(p+Y*2.677,p+X*1.142+Y*3.736,.162,MOKA)
        vasque(lot,p+X*.678,LAGON,.94)
    ecrin(lot,centre-X*1.876,Z,4.918,3.249,MIEL,False)
    for s in (-1,1):
        p=centre+Z*s*4.23
        ecrin(lot,p-X*1.876,Z,2.653,3.148,IRIS)
        dos(lot,p-X*5.817+Y*3.845,Z,3.089,(LAGON,ROSE,OR))
    guirlande(lot,centre-X*5.82-Z*2.67+Y*3.88,centre-X*5.82+Z*2.67+Y*3.88,
              5,.297,e=.744)
    lot.feu(centre-X*3.628+Y*3.719,Z,.946,FEU,1.733)
    lot.finir()
