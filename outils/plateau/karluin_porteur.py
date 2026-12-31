"""Le câble de Mananarena. Ascension du minerai, vidage et retour.

Les galets, le contour de la gare et les chapes ont le même repère que le
câble en jeu. Les seules parties mobiles sont les deux poulies motrices, les
quatorze suspentes et leurs godets. L'accès public est un pont latéral fixe.
"""
from karluin_bascule import (dalle, lisse)
from karluin_corons import *
import karluin_cable as ligne

V=point(ligne.VX,.0,ligne.VZ)
U=Y.cross(V)
R=ligne.RAYON
TERRE_CUITE="985139"
MÂT="6d4937"
LAQUE="267571"
FER_BLEU="344757"
USURE="776458"
OR_CLAIR="eabc65"
GRENAT="ad3d2c"
ANNEAUX="d59b49"
CHARGES="suspentes"
H=ligne.QUAI


def fer(o,d,t,u,longueur,w,ton=MÂT):
    v=u.cross(Y)
    axe_bois(o,d,t,u,longueur,w,ton)
    for i in range(1,ceil(longueur/3.647)):
        frettage(d,t+Y*(i*longueur/ceil(longueur/3.647)),u,w,.181,FER_BLEU,False)
        for k in (-1,1):
            clou(d,t+Y*(i*longueur/ceil(longueur/3.647))+v*(w*.5+.039)*k,v*k,.039)


def poteau(o,d,c,t,h,w,bois):
    # Le pied des flèches ne réemploie ni le plancher ni la charge du câble.
    for s in (-1,1):
        for j in (-1,1):
            p=t+(U*s+V*j)*w
            fer(o,d,p-Y*.238,U,h+.386,.407,bois)
            c.bloc(p+Y*(h*.5-.169),(.422,h+.481,.437),PIERRE,PLEIN,equerre(U))
            bloc(o,c,p+Y*.351,(.823,1.016,.826),PÂLE,BLOC,U)
            for k in (.076,.727,.919):
                d.bloc(p+Y*k,(.881,.084,.886),FER_BLEU,FER,equerre(U))
    n=ceil((h-1.)/3.38)
    for i in range(n):
        for j in range(4):
            u,v=[(U,V),(-V,U),(-U,-V),(V,-U)][j]
            a=t+v*(w+.067)+Y*(1.+(h-1.)*i/n)
            b=a+Y*((h-1.)/n)
            o.poutre(a-u*(w+.257),a+u*(w+.257),.244,bois,BOIS)
            for k in (-1,1):
                m=v*(k*.071)
                o.poutre(a+u*w*k+m,b-u*w*k+m,.134,PEAU if k==1 else FER_BLEU,BOIS if k==1 else FER)
            q=a.lerp(b,.5)
            disque(d,q+v*.112,v,.174,.198,FER_BRUNI,FER,10)
            clou(d,q+v*.217,v,.077,OR_CLAIR)
    # La croix basse ferme le passage entre les quatre plots.
    c.bloc(t+Y*1.791,(w*2.186,3.669,w*2.186),PIERRE,PLEIN,equerre(U))
    disque(o,t+Y*(h-.139),Y,1.78*w,.416,FER_BLEU,FER,12)
    disque(o,t+Y*(h+.052),Y,1.809*w,.131,BRONZE,LAITON,12)


def retour(g,o,d,c,r,p,q,h):
    poteau(o,d,c,p,h-1.446,1.008,CHOCOLAT)
    disque(o,q-Y*1.053,Y,.568,1.13,FER_NOIR,FER,16)
    disque(o,q-Y*.217,Y,.312,2.218,LAQUE,FER,16)
    for y in (-1.361,-1.119,-.919,.621,.751):
        disque(d,q+Y*y,Y,.653,.103,BRONZE,LAITON,20)
    # Goulotte ouverte vers le godet en bout de course. Ses joues restent
    # à l'intérieur du cercle des chaînes, sous le plan de la roue mobile.
    a=q-Y*.734-V*.439
    b=q-Y*1.092-V*2.365
    o.poutre(a,b,.127,FER_BLEU,FER,.813)
    for k in (-1,1):
        j=U*.371*k+Y*.126
        o.poutre(a+j,b+j,.288,LAQUE,FER,.105)
        d.poutre(a+j+Y*.145,b+j+Y*.145,.047,OR_CLAIR,LAITON)
        for i in range(5): clou(d,a.lerp(b,(i+.5)/5.)+j+U*k*.047,U*k,.035)
    for i in range(23):
        p=a.lerp(b,r.uniform(.153,.926))+U*r.uniform(-.234,.234)+Y*.111
        d.boule(p,(.113,.09,.124),r.choice(MINERAI),ROC,6,3,.227)
    # Vue de la gorge entre les bras en dessous de la poulie basse.
    for k in (-1,1):
        q0=q-Y*1.717+V*1.44*k
        q1=q0-Y*1.927
        o.poutre(q1-V*.413*k,q0,.286,PEAU,BOIS)
        o.poutre(q0-U*1.217,q0+U*1.217,.211,FER_BLEU,FER)
        flamme(o,q0+V*.211*k,U*k,V*k,1.986,6.873,GRENAT,OR_CLAIR,.278)
        t=p+V*k*1.436
        o.bloc(t+Y*1.881,(1.678,1.186,.127),LAQUE,BOIS,equerre(U))
        frise(d,t+Y*1.807+V*k*.08,U*k,V*k,1.673,.251,OR_CLAIR,FER_BLEU)
        for s in (-1,1):
            q2=p+(U*s+V*k)*1.311+Y*3.649
            o.poutre(q2,q2+(U*s+V*k)*.479,.116,PEAU,BOIS)
            lanterne(d,q2+(U*s+V*k)*.399+Y*.513,U,1.279,LAIT)
    g.eclairer(p-V*2.112+Y*3.567,"ff9d55",8.13,1.394)
    t=q+Y*1.091
    coupole(o,t,3.932,1.96,LAQUE,20,6,OR_CLAIR,CUIVRE)
    for a in range(10):
        v=radial(tau*a/10)
        o.poutre(q+Y*.783,t+v*3.817,.139,FER_BLEU,FER)
    disque(o,t+Y*2.446,Y,.124,1.267,OR_CLAIR,LAITON,13)
    anneau(o,t+Y*3.591,U,Y,.69,.096,BRONZE,LAITON,24)
    rosace(d,t+Y*3.59,U,Y,.56,LAQUE,ÉMAIL,7,OR)


def support(o,d,c,p,q,h):
    poteau(o,d,c,p,h+1.174,.824,MÂT)
    # L'entrejambe reste libre en dessous de chaque ligne. Les galets
    # portent sur la partie supérieure du fil aux changements d'inclinaison.
    for k in (-1,1):
        t=q+U*k*R
        a=q+U*k*(R+.817)+Y*1.416
        o.poutre(q+Y*1.416,a,.364,CHOCOLAT,BOIS,.639)
        o.poutre(q+Y*.463+U*k*.796,a-U*k*1.29,.214,FER_BLEU,FER)
        o.poutre(a-U*k*.283,a+Y*.926-U*k*.284,.105,BRONZE,LAITON)
        lanterne(d,a+Y*1.193-U*k*.284,U,.947,LAIT)
        for s in (-1,1):
            t0=t+V*s*.426+Y*(.403+.048*s)
            o.poutre(t0-U*.197,t0-U*.197+Y*.982,.096,FER_NOIR,FER)
            o.poutre(t0+U*.197,t0+U*.197+Y*.982,.096,FER_NOIR,FER)
            disque(o,t0,U,.318,.305,FER_BRUNI,FER,16)
            for j in (-1,1):
                disque(d,t0+U*.112*j,U,.333,.053,BRONZE,LAITON,16)
                disque(d,t0+U*.184*j,U,.135,.11,ACIER,FER,14)
            disque(d,t0,U,.044,.589,CHANT,LAITON,10)
        o.poutre(q+Y*1.846,q+Y*1.844+U*k*3.934,.093,OR_CLAIR,LAITON)
        o.poutre(q+Y*1.141+V*.757*k,q+Y*1.914+U*k*2.13,.124,LAQUE,FER)
        t=p+U*k*1.064+Y*(h*.673)
        d.poutre(t+V*1.211,t-V*1.211,.125,FER_BRUNI,FER)
        flamme(d,t+U*k*.18,-V*k,U*k,1.473,3.751,LAQUE,OR_CLAIR,.162)


def mobiles(g):
    r=Random(550475)
    # Le diamètre de gorge, la rotation et le rayon du renvoi sont communs.
    o=motif(g,CHARGES,"Retour")
    roue(o,ZERO,X,Z,R*.973,13,0,False)
    for k in (-1,1):
        anneau(o,Y*k*.181,X,Z,R-.127,.08,BRONZE,LAITON,61)
    anneau(o,ZERO,X,Z,R-.156,.094,FER_BLEU,FER,57)
    for j in range(13):
        a=radial(tau*j/13.)
        o.poutre(a*.592,a*(R-.201),.141,LAQUE if j%2 else GRENAT,FER,.112)
    g.ajouter(CHARGES,o)
    # Chape rigide et segments de chaîne à l'axe du basculement.
    o=motif(g,CHARGES,"Chape")
    disque(o,-Y*.051,Z,.102,.492,FER_BLEU,FER,11)
    disque(o,-Y*.147,Y,.086,.165,OR,LAITON,12)
    for k in (-1,1):
        q=Y*(-1.844)+Z*.886*k
        o.courbe([-Y*.208,-Y*.358+Z*.239*k,-Y*.832+Z*.886*k,q],
                 (.044,.047,.061,.079),FER_BRUNI,FER,8)
        disque(o,q,Z,.138,.268,ACIER,FER,13)
        disque(o,q+Z*k*.14,Z,.116,.048,OR_CLAIR,LAITON,12)
        clou(o,q+Z*k*.171,Z*k,.05)
        for y in (-1.011,-1.437):
            disque(o,Y*y+Z*k*.886,Y,.075,.103,BRONZE,LAITON,8)
    g.ajouter(CHARGES,o)
    o=motif(g,CHARGES,"Godet")
    o.bloc(-Y*.661,(1.008,.111,1.126),FERRURE,FER)
    for u,v in [(X,Z),(-X,-Z),(Z,-X),(-Z,X)]:
        for j in range(5):
            q=v*(.487+.04*j)+Y*(-.534+.199*j)
            o.bloc(q,(.98+.081*j,.196,.091),LAQUE if j not in (0,4) else PIN,BOIS,equerre(u))
        t=Y*.391+v*.701
        o.bloc(t,(1.506,.071,.103),BRONZE,LAITON,equerre(u))
        for k in (-1.,1.):
            a=Y*(-.651)+v*.489+u*.284*k
            o.poutre(a,t+u*.417*k,.077,FER_BLEU,FER)
            clou(o,t+u*.413*k+v*.063,v,.04)
        disque(o,-Y*.122+v*.647,v,.18,.112,BRONZE,LAITON,10)
        rosace(o,-Y*.121+v*.713,u,Y,.138,GRENAT,ÉMAIL,5)
    g.ajouter(CHARGES,o)
    o=motif(g,CHARGES,"Charge")
    disque(o,Y*.218,Y,.646,.247,"40373a",ROC,8)
    charbon(o,o,Y*.259,X,1.126,1.126,r,n=38,e=.144)
    g.ajouter(CHARGES,o)
    o=motif(g,CHARGES,"Eclats")
    charbon(o,o,-Y*.054,X,.217,.227,r,n=3,e=.096)
    g.ajouter(CHARGES,o)


def charpente(o,d,c,relief):
    # Seuil haut de la gare sur la même rive que la pesée.
    xs=(-40.062,-32.241,-24.12)
    zs=(278.417,284.416,290.367)
    for x in xs:
        for z in zs:
            t=point(x,relief.hauteur(x,z),z)
            h=H-t.y
            fer(o,d,t-Y*.487,X,h+.473,.673,PEAU)
            c.bloc(t+Y*(h*.5-.429),(.681,h+.289,.677),PIERRE,PLEIN)
            bloc(o,c,t+Y*.331,(1.338,1.493,1.348),SABLE_FONCE,BLOC)
            for y in (.231,1.016,1.128):
                o.bloc(t+Y*y,(1.397,.084,1.41),FER_BLEU,FER)
            for y in (H-16.806,H-11.371,H-6.113):
                disque(o,point(x,y,z),Y,.671,.417,BRONZE,LAITON,8)
    for ligne0 in [[(x,z) for x in xs] for z in zs]+[[(x,z) for z in zs] for x in xs]:
        for (x,z),(l,e) in zip(ligne0,ligne0[1:]):
            for j in range(4):
                haut=H-.682-j*5.417
                a,b=point(x,haut,z),point(l,haut,e)
                o.poutre(a,b,.411,CHOCOLAT,BOIS)
                if j==0:
                    t=a.lerp(b,.39)
                    o.poutre(a-Y*2.381,t,.324,MÂT,BOIS)
                    o.poutre(b-Y*2.381,a.lerp(b,.61),.324,MÂT,BOIS)
                if j==3: continue
                q=a.lerp(b,.5)-Y*2.704
                o.poutre(a-Y*5.417,b,.184,PEAU,BOIS)
                o.poutre(b-Y*5.417,a,.181,FER_BLEU,FER)
                v=(a-b).normalized().cross(Y)
                disque(d,q,v,.274,.251,FER_BRUNI,FER,10)
                for s in (-1,1): clou(d,q+v*.146*s,v*s,.123)
    # Couronnes porteuses sous le débord de galerie.
    for z in (279.331,282.608):
        o.poutre(point(-24.44,H-.59,z),point(-9.992,H-.59,z),.575,CHOCOLAT,BOIS)
        for k in range(6):
            a=point(-23.517+k*2.244,H-2.441,z)
            b=a+X*2.31
            o.poutre(a,b,.148,FER_BLEU,FER)
            o.poutre(a,a+Y*1.847+X*1.136,.179,PEAU,BOIS)
            o.poutre(b,b+Y*1.847-X*1.136,.179,PEAU,BOIS)
            disque(d,a,Z,.129,.232,BRONZE,LAITON,10)
        o.poutre(point(-24.108,H-6.036,z),point(-19.436,H-2.436,z),.387,PEAU,BOIS)
        o.poutre(point(-9.973,H-6.036,z),point(-14.21,H-2.436,z),.387,PEAU,BOIS)
        for x in (-24.104,-9.991):
            t=point(x,relief.hauteur(x,z),z)
            fer(o,d,t-Y*.451,X,H-t.y+.279,.468,CHOCOLAT)
            c.bloc(t+Y*((H-t.y)*.5-.311),(.476,H-t.y+.176,.477),PIERRE)


SABLE_FONCE="997358"


def quai(g,o,d,c,r,relief):
    charpente(o,d,c,relief)
    dalle(o,d,c,-40.952,-23.3,H,277.397,291.414,MELÈZE)
    dalle(o,d,c,-23.3,-10.492,H,278.997,282.952,PEAU)
    for x,z,w,e in [(-40.897,277.461,-23.385,277.461),(-40.897,277.461,-40.897,291.344),
                    (-40.897,291.344,-23.389,291.344),(-23.389,291.344,-23.389,282.888),
                    (-23.389,277.461,-23.389,279.059),(-23.389,279.059,-10.371,279.059),
                    (-23.389,282.884,-10.371,282.884)]:
        lisse(o,c,H,x,z,w,e)
    for z in (279.046,282.909):
        for x in (-11.41,-16.777,-22.324):
            p=point(x,H,z)
            axe_bois(o,d,p,X,1.771,.187,CHOCOLAT)
            lanterne(d,p+Y*2.109,X,1.224,LAIT)
            c.bloc(p+Y*.982,(.192,2.184,.198),PIERRE)
    g.eclairer(point(-16.777,H+2.331,281.),"ffce7e",7.31,1.584)
    q=point(*ligne.parcours()["stations"][1])
    # La roue de renvoi est suspendue par son moyeu, le dessous est libre.
    disque(o,q+Y*1.487,Y,.322,3.713,FER_BLEU,FER,18)
    disque(o,q-Y*.483,Y,.478,.217,BRONZE,LAITON,18)
    disque(o,q+Y*1.716,Y,.651,.423,ACIER,FER,18)
    for k in range(2):
        anneau(d,q+Y*(1.576+.289*k),X,Z,.691,.068,CHANT,LAITON,29)
    o.bloc(q+Y*1.914,(16.481,.492,.647),FER_BLEU,FER)
    for s in (-1,1):
        for k in (-1,0,1):
            t=point(-32.137+s*7.907,H,284.28+k*4.663)
            fer(o,d,t,X,8.714,.526,CHOCOLAT)
            bloc(o,c,t+Y*.188,(.898,.356,.976),SABLE_FONCE,BLOC)
            c.bloc(t+Y*4.332,(.581,8.732,.577),PIERRE)
            o.poutre(t+Y*5.611,t+Y*8.179-X*s*2.157,.297,PEAU,BOIS)
            if k!=1:
                t0=t+Y*7.864
                o.poutre(t0,t0+Z*4.764,.361,CHOCOLAT,BOIS)
                cintre(o,t0+Z*2.342-Y*1.747,Z,-X,2.178,1.617,.176,.274,MÂT,BOIS,14)
            if k!=0:
                t0=t+Y*8.314
                o.poutre(t0,t0-X*s*8.127,.379,PEAU,BOIS)
                o.poutre(t0,t0-X*s*7.937+Y*3.179,.327,PEAU,BOIS)
                if k<0:
                    q0=t+Y*7.942-Z*.346
                    flamme(o,q0,X,-Z,1.746,4.637,GRENAT,OR_CLAIR,.262)
                    roue(d,q0-Y*.971-Z*.156,X,Y,.461,8)
                    d.poutre(q0-X*1.041,q0+X*1.041,.128,BRONZE,LAITON)
        t=point(-32.137+s*7.971,H+8.217,284.287)
        frise(d,t+X*s*.193,-Z*s,X*s,10.167,.37,CHANT,LAQUE,19)
        o.poutre(t+Z*5.094,t-Z*5.094,.391,MÂT,BOIS)
        for k in (-1,1):
            q0=t-X*s*1.081+Z*k*3.028-Y*3.111
            baladeuse(g,o,d,q0,X,1.649,LAIT,3.121,8.625,1.714)
    toit(o,d,point(-32.137,H+8.608,284.272),Z,11.38,16.217,3.074,"276063",r,True)
    p=point(-32.137,H+8.657,284.272)
    for s in (-1,1):
        a,b=p+X*s*8.693,p+Y*3.074
        c.face([a-Z*6.113,b-Z*6.113,b+Z*6.113,a+Z*6.113][::s],PIERRE)
    # Une auge sous la face de déversement, des scellés et les caisses prêtes
    # à repartir. Le voyageur peut passer entre l'auge et les deux garde-fous.
    p=point(-32.732,H,288.16)
    bloc(o,c,p+Y*.44,(5.131,.931,2.419),MÂT,BOIS)
    for j in range(4):
        t=p+Y*(.934+j*.214)
        for s in (-1,1):
            o.bloc(t+Z*s*(1.194+.079*j),(5.317+.146*j,.213,.226),LAQUE if j<3 else CHANT,FER)
            o.bloc(t+X*s*(2.519+.079*j),(.223,.213,2.477+.163*j),LAQUE if j<3 else CHANT,FER)
    c.bloc(p+Y*1.276,(5.662,.867,2.923),PIERRE)
    charbon(o,d,p+Y*1.183,X,4.971,2.491,r,n=152,e=.393)
    for x,z in [(-38.47,289.473),(-26.884,289.721),(-26.832,287.064)]:
        q=point(x,H,z)
        caisse(o,q,(1.829,1.101,1.636),X,False,PEAU)
        c.bloc(q+Y*.537,(1.863,1.136,1.68),PIERRE)
        for k in (-1,1): baril(d,q+X*.418*k+Y*1.101,.796,.336,10,True,PLANCHES_BENNE[k])
    for s in (-1,1):
        p=point(-32.137+6.896*s,H,278.573)
        pot(o,p,.434,.839,ROUILLE,True,13)
        gerbe(d,p+Y*.753,r,2.516,True,HOUBLON,19)
        c.bloc(p+Y*.374,(.807,.778,.813),PIERRE)


PLANCHES_BENNE=("ac7652","8a5333","9e7b4c")


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    relief=lecture(racine)
    r=Random(550317)
    cle="telepherique"
    o,c=paire(g,cle,"Fils")
    d=g.lot(cle,"ProcheFils")
    zs=(9.,13.2,21.6)
    for j,s in enumerate(ligne.AXES[:-1]):
        x,z=ligne.position(s)
        y=relief.hauteur(x,z)
        assert abs(zs[j]-y)<.071,(j,y)
        t=point(x,y,z)
        q=point(x,ligne.COTES[j],z)
        for i in (-1,1):
            for k in (-1,1):
                pied=t+(U*i+V*k)*1.01
                assert abs(relief.hauteur(pied.x,pied.z)-y)<.09
        if j==0: retour(g,o,d,c,r,t,q,q.y-y)
        else: support(o,d,c,t,q,q.y-y)
    trajet=ligne.parcours()
    points=[point(*t) for t in trajet["points"]]
    o.courbe(points,.056,FER_BLEU,FER,8,False,lisser=True)
    for k in (-1,1):
        for i in range(3):
            s1,s2=ligne.AXES[i:i+2]
            def haut(s):
                x,z=ligne.position(s,1.266*k)
                return point(x,ligne.altitude(s)+1.407,z)
            cable(o,haut(s1),haut(s2),ligne.FLECHES[i]*1.17,.029,FER_NOIR,25)
    g.ajouter(cle,o,d,c)
    cle="recette"
    o,c=paire(g,cle,"Recette")
    d=g.lot(cle,"ProcheRecette")
    quai(g,o,d,c,r,relief)
    g.ajouter(cle,o,d,c)
    mobiles(g)
    g.finir(point(-30.,53.,281.),31.,automates={"telepherique":CHARGES})
