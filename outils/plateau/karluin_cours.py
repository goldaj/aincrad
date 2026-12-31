"""Petits métiers et constructions basses de la mine.

Des ateliers de largeurs différentes peuvent prendre une parcelle entre deux
maisons sans toucher les façades, les rampes ou le commerce voisin. Conserver
la silhouette des toitures sur les deux premières couronnes.
"""
from karluin_verger import *
from karluin_parcelles import Emprise
from karluin_gradins import axes, placer as gradins
from karluin_cable import position, AXES
from karluin_mine import PLANCHES

OSSATURE="poutres"
FINITIONS="courtils"
RESERVE="boutures"
COULEURS=("477770","903d2c","b3792f","814044","424f73","639355","904a3c")
SABLE=("92745d","826652","9c705a","946b51","776753","8a6652","bf9a69")
POMMES=("d36337","b44628","dfb824","ab4825","a7af46","e6952b")
FEUILLES=("628637","83a33c","839234","5c7c34","829d38")
OMBRE="4c3331"


def banque(g,n):
    return (motif(g,OSSATURE,n),g.contact(OSSATURE,n),
            motif(g,FINITIONS,n+"Pres"),motif(g,RESERVE,"Canop"+n))


def inscrit(g,n,o,c,d,f):
    g.ajouter(OSSATURE,o,c)
    g.ajouter(FINITIONS,d)
    g.ajouter(RESERVE,f)


def gravats(d,p,u,r,nb=16,l=1.5,e=.27):
    v=u.cross(Y)
    for i in range(nb):
        a,b=r.uniform(-l*.5,l*.5),r.uniform(-e,e)
        s=r.uniform(.033,.117)
        t=p+u*a+v*b
        d.boule(t,(s,s*r.uniform(.37,.847),s*.793),r.choice(SABLE),ROC,6,3)


def massif(o,c,d,f,p,u,l,e,r,k):
    v=u.cross(Y)
    e0=.268 if k%2 else .437
    bloc(o,c,p+Y*(.5*e0-.442),(l,e0+.881,e),"523728",TERRE,u,0)
    for axe,lar,dir0 in [(u,l,v*e*.5),(v,e,u*l*.5)]:
        for s in (-1,1):
            t=p+dir0*s
            if k%3==1:
                assise(o,t+Y*(.5*e0-.09),(lar+.113,e0+.248,.128),r.choice(ROUILLES),BOIS,axe,.027)
                for j in range(ceil(lar/1.82)):
                    b=t+axe*(lar*((j+.5)/ceil(lar/1.82)-.5))
                    d.bloc(b+Y*.213,(.093,.439,.206),OMBRE,BOIS,equerre(axe))
                    clou(d,b+Y*.437,Y,.03)
            else:
                nb=ceil(lar/.976)
                for j in range(nb):
                    t1=t+axe*lar*((j+.5)/nb-.5)
                    moellon(o,t1+Y*(.5*e0-.163),lar/nb-.013,e0+.381,.196,axe,r.choice(SABLE),.037,j)
    teintes=HOUBLON if k%2 else HERBES
    for j in range(ceil(l/.736)):
        t=p+Y*e0+u*l*((j+.5)/ceil(l/.736)-.5)
        brassee(f,t,r.uniform(.36,.697)*min(e,1.355),teintes,r,.516,10,False)
        if k%2: brassee(f,t+v*e*.342,.291,HERBES,r,.492,5,True)
        x=t+v*r.uniform(-e*.38,e*.38)
        gerbe(d,x,r,r.uniform(.847,1.323),True,teintes,11)
        if k%3==0:
            q=x+Y*r.uniform(.551,1.112)
            d.poutre(x,q,.019,r.choice(FEUILLES),BOIS)
            corolle(d,q,u,(Y*.412-v).normalized(),r.uniform(.087,.157),
                    COROLLES[k%len(COROLLES)],PETALE,10,PIN,True)
    gravats(d,p+v*(e*.5+.225),u,r,max(11,int(l*4.3)),l,.148)


def treille(g,i):
    # Même emprise de base que les autres appentis. L'une des versions est
    # au bord de la rue, on peut en faire le tour et passer en dessous.
    n="Treille%d"%i
    o,c,d,f=banque(g,n)
    r=Random(550382+i*673)
    col=PEAU if i==0 else CHOCOLAT
    h=3.186 if i==0 else 3.654
    for s in (-1,1):
        for k in (-1,1):
            q=X*s*3.272+Z*k*1.871
            axe_bois(o,d,q-Y*.62,X,h+.92,.245,col)
            bloc(o,c,q+Y*.114,(.516,.721,.51),PLANCHES[i],GRÈS)
            c.bloc(q+Y*(h*.5),(.27,h,.269),PIERRE,PLEIN)
            for x in (-X*s,-Z*k):
                o.poutre(q+Y*(h-.644),q+x*.745+Y*h,.119,BRONZE,BOIS)
            if k==1:
                ronce(d,q+Y*(h+.16)+Z*.198,X,Z,1.35+.447*s,r,.025,FEUILLES)
        p=X*s*3.272
        massif(o,c,d,f,p,X,.979,3.319,r,3+i)
        o.poutre(p+Y*h-Z*2.351,p+Y*h+Z*2.351,.205,col,BOIS)
        for j in (-1,0,1):
            v=p+Z*j*.964
            d.poutre(v+Y*.153,v+Y*h,.027,CHOCOLAT,BOIS)
            for t in range(7):
                x=v+Y*(.247+t*.418)
                brassee(f,x,r.uniform(.176,.397),FEUILLES,r,.75,6)
    for j in range(7):
        a=Z*((j-3)*.708)+Y*(h+.126)
        o.poutre(a-X*3.706,a+X*3.706,.124,MELÈZE if i==0 else PEAU,BOIS,.134)
        for k in range(5):
            q=a+X*(k-2)*1.439+Y*.036
            brassee(f,q,r.uniform(.512,.917),FEUILLES,r,.637,7)
            if j%2==1 and k!=2:
                p=q-Y*.343
                d.poutre(q,p,.023,OMBRE,TRONC)
                for u0 in range(10):
                    t=p+radial(2.4*u0)*(.104-u0*.009)-Y*.027*u0
                    d.boule(t,(.061,.077,.063),r.choice(("712948","8c4052","482847") if i==0 else POMMES),FRUIT,6,3)
    if i==1:
        banne(o,Y*h-Z*1.896,X,5.824,2.284,.364,"a03b28",11)
        banc(o,d,c,point(.0,0.,-1.446),X,4.418,r)
    else:
        for s in (-1,1):
            lanterne(d,X*s*2.036+Y*(h-.448)+Z*1.774,X,1.096,LAIT)
            d.poutre(X*s*2.036+Y*(h-.241)+Z*1.774,X*s*2.036+Y*h+Z*2.124,.037,FER_BRUNI,FER)
    inscrit(g,n,o,c,d,f)


def banc(o,d,c,p,u,l,r):
    v=u.cross(Y)
    for k in (-1,1):
        q=p+u*k*(l*.5-.331)
        assise(o,q+Y*.201,(.242,.663,.712),r.choice(SABLE),GRÈS,u,.031)
        o.poutre(q-v*.267+Y*.326,q-v*.408+Y*1.137,.083,FER_NOIR,FER)
        d.poutre(q+Y*.757-v*.312,q+Y*.713+v*.288,.047,FER_NOIR,FER)
        d.poutre(q+Y*.714+v*.252,q+Y*.433+v*.22,.041,BRONZE,LAITON)
        for j in range(4):
            q1=q+Y*.5+v*(j-1.5)*.167
            clou(d,q1+Y*.057,Y,.026)
    for j in range(4):
        q=p+Y*.49+v*(j-1.5)*.167
        assise(o,q,(l,.108,.156),r.choice(PLANCHES),BOIS,u,.016)
    for j in (-1,1):
        q=p-v*(.363+.019*j)+Y*(.926+.099*j)
        assise(o,q,(l-.113,.174,.059),r.choice(PLANCHES),BOIS,u,.014)
    c.bloc(p+Y*.217,(l,.625,.698),PIERRE,PLEIN,equerre(u))
    c.bloc(p+Y*.806-v*.393,(l,.592,.113),PIERRE,PLEIN,equerre(u))


def abri(g,i):
    n="Remise%d"%i
    o,c,d,f=banque(g,n)
    r=Random(550411+i*281)
    bois=r.choice((FOYER,PEAU,OMBRE,PIN))
    l=3.271
    h=(4.017,3.396,4.812,3.644)[i]
    e=1.838
    for s in (-1,1):
        for k in (-1,1):
            t=X*l*s+Z*e*k
            axe_bois(o,d,t-Y*.681,X,h+.873,.231,bois)
            bloc(o,c,t+Y*.136,(.564,.618,.584),SABLE[i],GRÈS)
            c.bloc(t+Y*h*.5,(.247,h,.247),PIERRE,PLEIN)
            for u in (-X*s,-Z*k):
                o.poutre(t+Y*(h-.962),t+Y*h+u*.749,.162,PLANCHES[i],BOIS)
        t=X*l*s
        o.poutre(t-Z*e+Y*h,t+Z*e+Y*h,.243,bois,BOIS)
        t=Z*e*s
        o.poutre(t-X*l+Y*h,t+X*l+Y*h,.25,bois,BOIS)
    t=-Z*e
    if i!=2:
        for j in range(10):
            q=t+Y*(j+.5)*.216
            o.bloc(q,(l*2,.21,.115),r.choice(PLANCHES),BOIS)
        c.bloc(t+Y*.818,(l*2.,2.637,.168),PIERRE,PLEIN)
        for k in (-1,1):
            o.poutre(t+X*k*l+Z*.107,t-X*k*l+Z*.107+Y*2.186,.097,bois,BOIS)
    haut=(1.571,1.492,2.184,1.163)[i]
    toit(o,d,Y*h,X,l*2.+.064,e*2.,haut,COULEURS[i+1],r,i%2==1)
    for k in (-1,1):
        a,b=Z*k*(e+.543)+Y*(h-.116),Y*(h+haut+.092)
        c.face([a-X*3.712,a+X*3.712,b+X*3.712,b-X*3.712][::k],PIERRE)
        lanterne(d,a-Y*.746+X*1.65,X,1.032,LAIT)
        d.poutre(a+X*1.65,a+X*1.65-Y*.59,.033,FER_NOIR,FER)
        brassee(f,X*l*k+Z*e+Y*.086,.411,HERBES,r,.41,7,True)
    if i==0:
        # Clayettes de tri avec deux calibres de minerai.
        for j in range(4):
            q=X*(j-1.5)*1.466-Z*.335
            taille=1.178+.27*(j%2)
            bloc(o,c,q+Y*(.5*taille-.143),(1.376,taille+.281,2.146),PEAU,BOIS)
            for k in (-1,1):
                assise(o,q+Y*(taille-.087)+X*k*.689,(.083,.473,2.27),OMBRE,BOIS)
                assise(o,q+Y*(taille-.136)+Z*k*1.107,(1.436,.283,.114),OMBRE,BOIS)
            charbon(o,d,q+Y*taille,X,1.228,1.917,r,n=18,e=.214)
            frise(d,q+Y*.242+Z*1.099,X,Z,1.377,.168,OR,COULEURS[i],7)
        flamme(d,X*(-1.728)+Y*(h-.118)+Z*2.144,X,Z,1.11,1.749,COULEURS[0],CHANT,.152)
        gravats(d,Z*1.287,X,r,28,5.87,.217)
    elif i==1:
        # Donne sur la rue. Un toit bas protège les ballots des teinturiers.
        for j in range(4):
            q=X*(j-1.5)*1.416-Z*.516
            if j<2:
                for k in range(2):
                    t=q+Y*k*1.053
                    caisse(o,t,(1.336,1.053,1.529),X,j==0,PLANCHES[j+k])
                    d.bloc(t+Y*.534,(.21,1.091,1.576),COULEURS[(j+2)*k],ÉTOFFE)
            else:
                for k in range(3):
                    a=q+Z*(k-1)*.579+Y*.319
                    for y in range(3):
                        s=a+Y*.589*y
                        disque(o,s,X,.303,1.33,r.choice(COULEURS),ÉTOFFE,10)
                        for m in (-1,1):
                            disque(d,s+X*m*.461,X,.317,.057,ECRU,ÉTOFFE,10)
                            disque(d,s+X*m*.67,X,.116,.033,CHOCOLAT,BOIS,10)
            c.bloc(q+Y*.878,(1.386,2.263 if j<2 else 1.905,1.723),PIERRE,PLEIN)
        banne(o,Y*(h-.083)+Z*1.937,X,5.84,1.449,.695,MAUVE,11)
        for s in (-1,1): baril(o,X*2.56*s+Z*1.113,1.126,.412,11,True,PLANCHES[2])
    elif i==2:
        # Le chariot peut sortir par les deux pignons.
        rails(o,d,-X*3.876,X*3.876,1.404)
        berline(o,d,c,Y*.041-X*1.214,X,r,COULEURS[0])
        t=X*1.131-Z*1.467
        axe_bois(o,d,t-Y*.419,X,5.87,.325,bois)
        c.bloc(t+Y*2.011,(.358,4.761,.349),PIERRE,PLEIN)
        o.poutre(t+Y*4.302,t+Y*4.302+Z*2.137,.254,PEAU,BOIS)
        o.poutre(t+Y*2.682,t+Y*4.302+Z*1.432,.207,PEAU,BOIS)
        q=t+Z*1.419+Y*3.921
        roue(d,q,Z,Y,.479,7,0,True)
        d.poutre(q,q+Y*.544,.083,FER_NOIR,FER)
        for k in (-1,1):
            x=q+Z*.414*k
            d.poutre(x,x-Y*.966,.037,CHANT,BOIS)
            d.poutre(x-Y*.966,q-Y*1.637,.036,BRONZE,LAITON)
        anneau(d,q-Y*1.778,Z,Y,.162,.033,FER_BRUNI,FER,15,.0,1.616*pi)
        bloc(o,c,X*1.463+Y*.433,(1.833,1.017,1.548),PEAU,BOIS)
        for k in range(5): gravats(d,X*1.466+Y*.973+Z*(k-2)*.215,X,r,9,1.711,.151)
    else:
        banc(o,d,c,-Z*.735,X,5.084,r)
        massif(o,c,d,f,X*2.161+Z*1.344,X,1.716,.822,r,i)
        massif(o,c,d,f,-X*2.146+Z*1.304,X,1.768,.893,r,2)
        for j in range(6):
            t=X*(j-2.5)*.97+Z*1.861+Y*(h-.283)
            ronce(d,t,X,Z,.78+r.uniform(.001,.851),r,.022,HOUBLON)
            brassee(f,t,.494,FEUILLES,r,.481,8)
    inscrit(g,n,o,c,d,f)


def four(g,i):
    n="Fonderie%d"%i
    o,c,d,f=banque(g,n)
    r=Random(550639+i*173)
    e=1.873
    base=(SABLE[0],SABLE[4],ROUILLE)[i]
    h=(6.871,12.668,8.972)[i]
    bloc(o,c,-Y*.541,(5.797,1.365,4.823),CHOCOLAT,BLOC)
    for y,ry,r2,col in [(.157,2.315,1.963,SABLE[i]),(2.174,1.963,1.732,base),
                         (3.351,1.732,.887,base),(4.709,.887,.681,PEAU)]:
        haut={.157:2.174,2.174:3.351,3.351:4.709,4.709:h}[y]
        o.fut(Y*y,Y*haut,ry,r2,col,BLOC,16)
        c.fut(Y*y,Y*haut,ry,r2,PIERRE,PLEIN,13)
        for a,b,t in ((-.057,.102,FERRURE),(.018,.087,BRONZE)):
            disque(o,Y*(y+a),Y,ry+.076,b,t,FER,16)
    for y,l0 in ((h-.191,.796),(h-.441,.747),(h+.039,.812)):
        disque(o,Y*y,Y,l0,.189,BRONZE if i!=2 else FER_NOIR,CUIVRE,16)
    disque(o,Y*(h+.139),Y,.641,.013,FERRURE,FER,16)
    for j in range(12):
        v=radial(j*pi/6.)
        u=Y.cross(v)
        o.poutre(v*1.998+Y*2.116,v*1.762+Y*3.342,.116,FER_BRUNI,FER)
        q=v*1.899+Y*2.688
        o.bloc(q,(.391,.321,.131),r.choice(("f06327","d37b29","cc7038")),LAMPE,equerre(u))
        d.bloc(q+v*.097,(.073,.377,.121),FERRURE,FER,equerre(u))
        if i==1: o.poutre(v*.857+Y*4.741,v*.723+Y*(h-.416),.072,BRONZE,CUIVRE)
    for s in (-1,1):
        q=Z*s*2.174
        o.bloc(q+Y*.749,(1.538,1.192,.357),FERRURE,FER)
        disque(o,q+Y*1.273,Z,.771,.364,FERRURE,FER,16)
        cintre(d,q+Y*1.221,X,Z,.698,.698,.251,.431,SABLE[2],GRÈS,13,claveaux=True,cle=.063)
        a=q+Z*s*.187
        for k in range(9):
            x=(k-4)*.143
            y=1.221+sqrt(max(.0,.672*.672-x*x))
            d.poutre(a+Y*.262+X*x,a+Y*y+X*x,.069,FER_BRUNI,FER)
            if k%2==1: disque(d,a+X*x+Y*.688,Z,.041,.093,OR,LAITON,8)
        c.bloc(q+Y*.897,(1.76,1.806,.39),PIERRE,PLEIN)
        a=X*s*2.431+Y*1.243
        d.courbe([Y*3.96,Y*3.966+X*s*2.276,Y*3.722+X*s*2.431,a],.193,
                 (ACIER,BRONZE,PETROLE)[i],CUIVRE,10)
        roue(d,a+Z*.224,X,Y,.406,6)
        c.bloc(X*s*2.431+Y*1.847,(.391,3.417,.42),PIERRE,PLEIN)
        for k in range(3):
            b=X*2.573*s+Z*(k-1)*1.243
            baril(o,b+Y*.158,1.247,.456,10,k!=1,PLANCHES[k])
    gravats(d,-Z*2.493,X,r,24,5.941,.284)
    brassee(f,X*2.113-Z*2.434,.42,HERBES,r,.237,9,True)
    inscrit(g,n,o,c,d,f)


def ilot(g,i):
    n="Enclos%d"%i
    o,c,d,f=banque(g,n)
    r=Random(550212+i*641)
    if i<3:
        massif(o,c,d,f,-Z*.489,X,5.673,1.251,r,i)
        if i==1:
            banc(o,d,c,Z*.819,X,3.719,r)
        else:
            for j in range(3):
                q=X*(j-1)*1.773+Z*.817
                t=r.uniform(.347,.556)
                pot(o,q,t,.817,ARGILES[(j+i)%6],True)
                gerbe(d,q+Y*.733,r,r.uniform(1.421,1.887),True,FEUILLES,15)
                brassee(f,q+Y*.791,.516,FEUILLES,r,.644,11)
                c.fut(q-Y*.245,q+Y*.77,t*.863,t*.938,PIERRE,PLEIN,8)
        if i==2:
            for k in (-1,1):
                q=X*2.661*k-Z*1.168
                axe_bois(o,d,q-Y*.273,X,3.41,.148,PEAU)
                c.bloc(q+Y*1.431,(.159,3.1,.16),PIERRE)
            p=Y*2.976-Z*1.169
            o.poutre(p-X*2.971,p+X*2.971,.137,MELÈZE,BOIS)
            for k in range(6):
                q=p+X*(k-2.5)*.821
                ronce(d,q+Z*.132,X,Z,1.324,r,.017,FEUILLES)
                brassee(f,q,.624,FEUILLES,r,.412,11)
    elif i in (3,4):
        # Déchargement des madriers. Auvent seulement sur une pile sur deux.
        for j in range(4):
            q0=Y*(.174+j*.37)
            for k in range(5-j):
                q=q0+Z*(k-(4-j)*.5)*.464
                l=r.uniform(2.31,2.911)
                o.fut(q-X*l,q+X*l,.227,.232,r.choice(TRONC_BRUN),TRONC,9)
                for s in (-1,1):
                    a=q+X*s*(l+.009)
                    disque(d,a,X,.199,.03,MELÈZE,BOIS,10)
                    disque(d,a+X*s*.018,X,.121,.011,PEAU,BOIS,9)
                    clou(d,a+X*.028*s,X*s,.023,FER_BRUNI)
            c.bloc(q0,(5.328,.425,2.318-j*.467),PIERRE,PLEIN)
        for u in (-X,X):
            t=u*1.694
            for s in (-1,1):
                o.poutre(t+Z*1.184*s-Y*.431,t+Z*1.184*s+Y*.914,.143,PEAU,BOIS)
                o.poutre(t+Z*1.184*s+Y*.465,t+Z*.476*s+Y*1.571,.056,FER_NOIR,FER)
            o.poutre(t+Z*.514+Y*1.577,t-Z*.514+Y*1.577,.091,FER_NOIR,FER)
        gravats(d,Z*1.256,X,r,15,4.496,.147)
        if i==4:
            for s in (-1,1):
                t=X*s*2.714-Z*1.219
                axe_bois(o,d,t-Y*.313,X,3.603,.203,OMBRE)
                c.bloc(t+Y*1.416,(.246,3.481,.241),PIERRE)
            banne(o,Y*3.149-Z*1.268,X,5.647,2.51,.457,COULEURS[1],11,True,ECRU,.26)
            brassee(f,X*2.816-Z*1.154,.373,HERBES,r,.233,9,True)
    elif i in (5,6):
        rails(o,d,-X*3.026,X*3.026)
        berline(o,d,c,-X*.981+Y*.036,X,r,COULEURS[i-1],True)
        t=X*1.917+Y*.116
        caisse(o,t,(1.774,.816,1.41),X,False,PEAU)
        c.bloc(t+Y*.436,(1.796,1.,1.514),PIERRE)
        if i==6:
            charbon(o,d,t+Y*.817,X,1.727,1.241,r,19,.186)
        else:
            for j in (-1,1): baril(o,t+X*j*.421+Y*.816,.737,.314,10)
        gravats(d,Z*1.038,X,r,24,5.781,.224)
        for k in (-1,1): brassee(f,X*2.26+Z*k*.913,.286,HERBES,r,.238,6,True)
    inscrit(g,n,o,c,d,f)


def ruelle(g,i):
    n="Ruelle%d"%i
    o,c,d,f=banque(g,n)
    r=Random(554271+i*794)
    t=COULEURS[i%7]
    h=4.231+.31*(i%3)
    if i<3:
        a=Y*h
        axe_bois(o,d,-Y*.515,X,h+.828,.233,OMBRE)
        bloc(o,c,-Y*.113,(.779,1.022,.758),SABLE[i],GRÈS)
        c.bloc(a*.5,(.247,h,.247),PIERRE)
        disque(o,Y*.498,Y,.413,.136,BRONZE,LAITON,8)
        disque(o,a+Y*.107,Y,.261,.152,BRONZE,LAITON,8)
        o.poutre(a+X*1.067,a-X*1.072,.156,OMBRE,BOIS)
        for s in (-1,1):
            o.poutre(a+X*.833*s,a-Y*.896,.112,BRONZE,LAITON)
            q=a+X*.859*s
            d.poutre(q,q-Y*.196,.046,BRONZE,FER)
            lanterne(d,q-Y*.581,X,1.183,LAIT)
        o.poutre(a+Y*.428-Z*.561,a+Y*.428+Z*1.127,.092,FER_NOIR,FER)
        flamme(o,a+Y*.361+Z*.669,Z,-X,.743,1.616,t,CHANT,.264)
        if i!=1:
            o.boule(a+Y*.677,(.121,.181,.121),OR,LAITON,10,5)
            pot(o,X*.51+Z*.337,.341,.66,t,True)
            gerbe(d,X*.51+Z*.337+Y*.612,r,1.71,True,HOUBLON,17)
            brassee(f,X*.44+Z*.37+Y*.631,.416,FEUILLES,r,.276,10)
    elif i in (3,4):
        for j in (0,1,2):
            q=(X*(-.912+j*.738)+Z*(.312 if j==2 else -.207))
            r0=r.uniform(.267,.477)
            h0=r.uniform(.613,1.254)
            baril(o,q,h0,r0,12,j!=2,PLANCHES[j])
            c.fut(q-Y*.134,q+Y*h0,r0,r0,PIERRE,PLEIN,8)
            if j<2:
                if i==3:
                    gerbe(d,q+Y*(h0-.074),r,1.371,j==0,HOUBLON)
                    brassee(f,q+Y*(h0-.036),.439,FEUILLES,r,.22,9)
                else:
                    charbon(o,d,q+Y*h0,X,r0*1.482,r0*1.374,r,11,.073)
    else:
        massif(o,c,d,f,ZERO,X,2.318,.817,r,i)
    gravats(d,Z*.471,X,r,7,2.271,.324)
    inscrit(g,n,o,c,d,f)


def proteger(relief):
    plan=relief.plan
    s=gradins(None,relief)
    # Les ouvertures des boutiques et les deux extrémités des gradins sont
    # prioritaires jusque dans les espaces non représentés sur le plan.
    for typ,x,z,w,e,a in plan["batiments"]:
        rayon=hypot(x,z)
        if rayon>305.: continue
        if typ=="arbre": s.reserver(Emprise(x,z,7.344,7.344,a,"ramure"))
        elif typ=="kiosque": s.reserver(Emprise(x,z,11.36,11.36,a,"bannes"))
        elif typ=="toit":
            j=round((rayon-46.)/45.)
            sens=1. if rayon>(46.+j*45.) else -1.
            u=radial(a+pi*.5)*sens
            s.reserver(Emprise(x,z,w+1.23,e+1.742,a,"égouts"))
            d=e*.5+1.673
            s.reserver(Emprise(x+u.x*d,z+u.z*d,w+.923,4.421,a,"devanture"))
    s.reserver(Emprise(145.,-82.12,26.,22.475,0.,"café"))
    for t in AXES[:-1]:
        x,z=position(t)
        s.reserver(Emprise(x,z,8.74 if t==.0 else 6.43,8.29 if t==.0 else 6.126,.0,"pylône"))
    s.reserver(Emprise(-32.47,284.28,18.,17.,.0,"quai"))
    s.reserver(Emprise(-29.,281.12,46.,30.,.0,"galerie"))
    for j in range(31,44): s.rue(plan["annexes"][j],6.172 if j>=39 else 6.562)
    for t in axes(plan)[8:]: s.rue(t,8.571)
    for nom,t in plan["detours"].items():
        if nom in ("cafe","veranda","bascule") or nom.startswith("halle"): s.rue(t,3.719)
    for t in plan["sentiers"]:
        if t and hypot(*t[0])<320.: s.rue(t,4.416)
    return s


def libre(s,relief,p,a,w,e,hmax,marge,usage):
    q=Emprise(p.x,p.z,w,e,a,usage)
    if not s.disponible(q,marge): return False
    # Les quatre coins, même quand les poteaux sont éloignés de leur support.
    u=radial(a)*w*.5
    v=radial(a+pi*.5)*e*.5
    if any(abs(relief.hauteur(t.x,t.z)-p.y)>hmax for t in (p-u-v,p-u+v,p+u-v,p+u+v)):
        return False
    s.reserver(q)
    return True


def semer(g,relief):
    """Avec g à None, rendre les mêmes emprises aux aménagements de rue."""
    s=proteger(relief)
    r=Random(550166)
    f={o.name for o in g.lots[RESERVE]} if g else set()
    cumul={}
    def poser(n,p,a,e):
        if not g: return
        g.pose(OSSATURE,n,p,a,e,0 if n.startswith(("Fonderie","Remise","Treille")) else 252)
        g.pose(FINITIONS,n+"Pres",p,a,e,117)
        if ("Canop"+n) in f: g.pose(RESERVE,"Canop"+n,p,a,e,183)
        cumul[n]=cumul.get(n,0)+1
    def placette(rayon,t):
        x,z=rayon*cos(t),rayon*sin(t)
        return point(x,relief.hauteur(x,z),z)
    # On réserve de longues vues sur le puits, en particulier côté galerie.
    arbres=0
    for j in range(6):
        base=46.+45.*j
        nb=ceil(tau*base/16.)
        for k in range(nb):
            if k%4==j%4 or r.random()<.196: continue
            t=tau*(k+.41)/nb+r.uniform(-.041,.041)
            q=placette(base+r.choice((-1.,1.))*r.uniform(8.367,12.532),t)
            taille=r.uniform(.716,1.129)
            if not libre(s,relief,q,t,7.783*taille,7.463*taille,.537,.569,"bosquet"): continue
            arbre0,bord=r.randrange(6),r.randrange(5)
            if g: planter(g,arbre0,q,t+1.439*k,taille,bord)
            arbres+=1
    # L'angle de la parcelle varie avec la rue. Le côté droit du quart
    # nord-est est celui des fours. À l'ouest, les treilles ont plus de place.
    for j in range(6):
        base=46.+45.*j
        for sens in (-1,1):
            nb=ceil(tau*(base+sens*10.15)/8.8)
            decal=r.random()
            prec=""
            for k in range(nb):
                if r.random()<.123: continue
                t=tau*(k+decal)/nb
                a=t+pi*.5*sens
                p=placette(base+sens*r.uniform(8.831,11.416),t)
                if j>=2 and not (abs(p.x)<47. and p.z>40.) and r.random()<(.441 if p.x>8. else .163):
                    n="Fonderie"+str(r.randrange(3))
                    w,e=6.779,5.84
                elif r.random()<(.57 if p.x<.0 else .293):
                    n="Treille"+str(r.randrange(2))
                    w,e=8.041,5.399
                else:
                    n="Remise"+str(r.choice((0,1,1,2,2,3) if j>=2 else (0,1,2,3,3)))
                    w,e=8.264,6.451
                taille=r.uniform(.873,1.112)
                if n==prec and r.random()<.812: continue
                if not libre(s,relief,p,a,w*taille,e*taille,.277,.674,"abri"): continue
                poser(n,p,a,taille)
                prec=n
    # Des îlots plus courts laissent des passages obliques. Les massifs
    # se placent aussi sur la petite différence d'assise au bord des paliers.
    for j in range(6):
        base=46.+45.*j
        for sens in (-1,1):
            for m in range(2):
                rayon=base+(5.571+m*6.428)*sens
                nb=ceil(tau*rayon/7.173)
                d=r.random()
                for k in range(nb):
                    if r.random()<.29: continue
                    t=tau*(k+d)/nb
                    a=t+pi*.5*sens
                    p=placette(rayon+r.uniform(-.324,.676),t)
                    type_ilot=r.choice([0,1,1,2,5,6,6] if j<=1 else [0,1,2,2,3,4,5,6])
                    taille=r.uniform(.778,1.163)
                    if not libre(s,relief,p,a,6.343*taille,3.133*taille,.091,.548,"travail"): continue
                    poser("Enclos%d"%type_ilot,p,a,taille)
    for j in range(6):
        base=46.+j*45.
        for sens in (-1,1):
            rayon=base+sens*4.83
            nb=ceil(tau*rayon/5.441)
            d=r.random()
            for k in range(nb):
                t=tau*(k+d)/nb
                a=t+pi*.5*sens
                p=placette(rayon+r.uniform(-.463,.594),t)
                lanterne_rue=(k+j*3)%6==0
                if not lanterne_rue and r.random()<.284: continue
                typ=(k//6+j)%3 if lanterne_rue else r.choice((3,4,5,5,6,6,7))
                taille=r.uniform(.793,1.109)
                if not libre(s,relief,p,a,2.77*taille,1.768*taille,.049,.386,"rue"): continue
                poser("Ruelle%d"%typ,p,a,taille)
                if g and lanterne_rue: g.eclairer(p+Y*3.351*taille,CHAUDS[typ],6.551,1.013)
    if g: print("Cours",sum(cumul.values()),sorted(cumul.items()),"arbres",arbres)
    return s


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    relief=lecture(racine)
    for i in range(2): treille(g,i)
    for i in range(4): abri(g,i)
    for i in range(3): four(g,i)
    for i in range(7): ilot(g,i)
    for i in range(8): ruelle(g,i)
    semer(g,relief)
    g.finir(Y*2.844,14.,appuis=[OSSATURE])
