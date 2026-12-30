"""Les lanternes de l'auberge, à l'ouest de Karluin.

La ruelle monte au-dessus des voies 6 et 4 sans les interrompre.
Chaque terrasse intermédiaire est aussi une porte de la ville basse.
L'escalier rejoint le seuil de bois à 38,89 m dans le repère du jeu.
"""
from karluin_corons import *
from karluin_ouvrages import baie as ogive, rambarde as balcon
from karluin_ilots import fermeture

BAS=19.
TABLE=38.89
ETAGE=TABLE+4.841
SOL=3800.
CALADES=("888095","928489","a79798","999095","9a9999","b59e90","b7a89d")
MURS=("5c5b74","665c6c","726f84","615970","655965","7e7279")
TUILE=("376475","385c6e","777188","644853","703f37","3d5062")
FACADES=("b88165","9c746f","b48c7e","c89368","c4ab93","b7a183","789197","699198","a47673")
BAIES=("352b3b","38485c","547082","47394b","755563")
ENTREES=("584854","6c4347","455c60","743143","436672")
COUCHER=("efb956","e8d699","eca16e","ffb164")
CUIRS=("442938","753437","936449","423d4e")
PORPHYRE="593d58"
ANTHRACITE="29324b"
LUNE="ddd2b0"
LUMIERE="ffbd73"
CIEL="4797ac"
NACRE="d1c9b1"
SOIE="9a3340"
FONTE="2c2835"
MÉTAL="61443c"
BOUTON="e7a14b"
CRAQUELÉ="615062"
ARGENT="bcccc8"
REFLET="d9b786"
NIDS=("b69343","87a34a","6e8539","527441","334f49")
VOLÉES=[(446.,417.,19.,45,3),(406.,372.25,26.65,56,4),(360.25,351.5,36.17,16,1)]
PALIERS=[(417.,406.,26.65),(372.25,360.25,36.17)]
LARGEUR=4.478
VOIE=11.352


def lieu(x,y,z=.0):
    return point(x,y,SOL+z)


def applique(g,o,d,p,u,e=1.,ton=LUMIERE,energie=1.94):
    v=u.cross(Y)
    q=p+v*.083*e
    t=q+v*e*.741+Y*e*.167
    o.bloc(q-Y*.171*e,(.242*e,.844*e,.136*e),FER_BRUNI,FER,equerre(u))
    o.poutre(q,t,.077*e,BRONZE,LAITON)
    d.poutre(q-Y*.543*e,t-v*.109*e,.059*e,FER_BRUNI,FER)
    for k in (-1,1):
        disque(d,q+Y*k*.378*e,v,.149*e,.141*e,BRONZE,LAITON,10)
        clou(d,q+Y*k*.378*e+v*.077*e,v,.062*e)
    anneau(d,q+Y*.181*e+v*.416*e,Y,v,.104*e,.022*e,BRONZE,LAITON,16)
    o.poutre(t,t-Y*.289*e,.033*e,FER_NOIR,FER)
    lanterne(o,t-Y*.512*e,u,1.27*e,ton)
    if energie>.0: g.eclairer(t-Y*.513*e+v*.161*e,ton,e*5.897,energie,.037)


def rosier(o,d,p,u,r,teinte,largeur=1.076):
    v=u.cross(Y)
    o.bloc(p+Y*.177,(largeur,.299,.364),teinte,BOIS,equerre(u))
    for i in (-1,1):
        d.bloc(p+Y*.271+v*.197*i,(largeur+.047,.037,.054),REFLET,FER,equerre(u))
        d.bloc(p+Y*.166+u*(largeur*.386*i),( .073,.342,.419),MÉTAL,FER,equerre(u))
    for i in range(ceil(largeur/.443)):
        q=p+Y*.259+u*((i+.5)/ceil(largeur/.443)-.5)*largeur
        gerbe(d,q,r,r.uniform(.597,1.063),True,NIDS,9)


def assiette(o,c,p,u,l,e,h=.394,ton=LUNE):
    bloc(o,c,p-Y*h*.5,(l,h,e),ton,GRÈS,u,coupe=.048)


def pavement(o,d,p,u,l,e,r):
    # Le devers est inférieur à l'épaisseur des traits du seuil.
    v=u.cross(Y)
    n=ceil(e/1.162)
    for j in range(n):
        m=ceil(l/1.888)
        for i in range(m):
            q=p+u*((i+.5)/m-.5)*l+v*((j+.5)/n-.5)*e
            o.bloc(q-Y*.036,(l/m-.014,r.uniform(.104,.126),e/n-.014),r.choice(CALADES),GRÈS,equerre(u))
    for s in (-1,1):
        t=p+v*s*(e*.5-.593)+Y*.026
        d.bloc(t,(l,.022,.253),PORPHYRE,GRÈS,equerre(u))
        for k in (-1,1):
            o.bloc(t+v*k*.126,(l,.044,.023),REFLET,LAITON,equerre(u))
        n=ceil(l/.781)
        for i in range(n):
            q=t+u*((i+.5)/n-.5)*l
            a=(u+v).normalized()
            d.bloc(q+Y*.014,(.131,.024,.131),BOUTON,ÉMAIL,equerre(a))


def passage(g,o,d,c,r,i):
    a,b,y=PALIERS[i]
    p=lieu((a+b)*.5,BAS)
    h=y-BAS
    l=a-b
    e=VOIE*2.
    hauteur=3.665 if i==0 else 6.431
    fleche=2.731 if i==0 else 4.977
    voute(o,c,p,X,l,hauteur,fleche,e,h-.283,MURS[2],20,.576)
    assiette(o,c,p+Y*h,X,l,e,.301,CRAQUELÉ)
    for s in (-1,1):
        q=p+Z*(VOIE+.072)*s
        t=q+Y*(h-.33)
        o.bloc(t,(l+.84,.24,.619),CALADES[6],GRÈS)
        frise(d,t+Z*s*.321,X*s,Z*s,l+.694,.193,BOUTON,PORPHYRE,19)
        for k in (-1,1):
            t=q+X*k*(l*.5+.738)
            colonne(o,c,t, .594,hauteur+.306,MURS[2],False,14,True,True)
            applique(g,o,d,t+Y*(hauteur-.589)+Z*.597*s,X*s,1.294,COUCHER[i])
        if i==1:
            for j in range(-2,3):
                t=q+Y*(h-4.532)+X*2.174*j
                ogive(o,t,X*s,1.482,3.221,CALADES[1],BAIES[2])
                frise(d,t+Y*1.987+Z*s*.081,X*s,Z*s,1.174,.143,BOUTON,PORPHYRE,8)
            lierre(d,q+Y*(h-.371),X*s,Z*s,r,5.233,11.741,NIDS,8)
    for z in (-8.,.0,8.):
        q=p+Z*z
        cintre(o,q+Y*hauteur,X,Z,l*.5-.213,fleche-.248,.244,.353,CALADES[3],GRÈS,16)
        for k in (-1,1):
            t=q+X*(l*.5-.194)*k
            colonne(o,c,t,.331,hauteur+.08,MURS[1],False,12,False)
        t=q+Y*(hauteur+fleche-.361)
        baladeuse(g,o,d,t-Y*(1.576 if i==0 else 3.281),X,1.684,COUCHER[i],1.576 if i==0 else 3.281,8.742,2.073)
    pavement(o,d,p+Y*h,X,l,LARGEUR*2.,r)


def cotes():
    for a,b,y,n,v in VOLÉES:
        pas=(a-b-1.866*(v-1))/n
        x=a
        for i in range(v):
            m=(i+1)*n//v-i*n//v
            x0=x-m*pas
            h=y+m*.17
            yield x,x0,y,h,m
            x,y=x0,h
            if i<v-1:
                yield x,x-1.866,y,y,0
                x-=1.866
        assert abs(b-x)<.00001
    for a,b,y in PALIERS+[(351.5,346.84,TABLE)]:
        yield a,b,y,y,0


def palier(x):
    for a,b,y,h,n in cotes():
        if b-.001<=x<=a+.001: return y+(h-y)*(a-x)/(a-b)
    raise ValueError(f"Hors de la montée {x}")


def montee(o,d,c,r):
    for a,b,y,h,n in cotes():
        if (a,b,y) in PALIERS: continue
        p,q=lieu(a,y),lieu(b,h)
        milieu=p.lerp(q,.5)
        if n:
            volée(o,c,p,q,2.*LARGEUR,n,CALADES[(n+2)%7],.168)
            for s in (-1,1):
                u=Z*s
                t=u*(LARGEUR-.656)
                o.poutre(p+t-Y*.041,q+t-Y*.041,.091,PORPHYRE,GRÈS,.268)
                d.poutre(p+t-Y*.015,q+t-Y*.015,.086,REFLET,LAITON,.081)
                # Chemin de pierre latéral sous les vitrines.
                t=u*(LARGEUR-1.212)
                o.poutre(p+t+Y*.037,q+t+Y*.037,.222,MURS[2],GRÈS,2.351)
                for k in range(n):
                    t0=p.lerp(q,(k+.5)/n)
                    d.bloc(t0+Y*.107+u*2.761,(.087,.036,.461),BOUTON if k%4==0 else PORPHYRE,GRÈS)
            # La cage sous les marches ferme le profil au droit des arcades.
            x=lieu(a,BAS-.68)
            z=lieu(b,BAS-.68)
            for s in (-1,1):
                t=Z*LARGEUR*s
                o.face([x+t,z+t,q+t,p+t][::s],MURS[2],BLOC)
                for obj in (o,c):
                    t0=p if s>0 else q
                    t1=x if s>0 else z
                    obj.face([t1-Z*LARGEUR,t1+Z*LARGEUR,t0+Z*LARGEUR,t0-Z*LARGEUR][::s],MURS[3],BLOC)
        else:
            h0=h-BAS+.437
            bloc(o,c,milieu-Y*h0*.5,(a-b,h0,2.*LARGEUR),MURS[1],BLOC,X,.0)
            pavement(o,d,milieu,X,a-b,2.*LARGEUR,r)
    # Placettes entre les étages, balustrades sur les deux rues.
    for a,b,y in PALIERS:
        for s in (-1,1):
            t=lieu((a+b)*.5,y,7.873*s)
            pavement(o,d,t,X,a-b,6.771,r)
            balcon(o,c,t+Z*3.291*s,X,a-b,1.274,.077,ANTHRACITE,FER,LUNE)


def huis(o,d,p,u,k,r):
    v=u.cross(Y)
    h=2.627
    col=ENTREES[k%5]
    ogive(o,p,u,1.897,h,MURS[k%6],col,BOIS)
    for i in range(7):
        x=(i-3)*.249
        e=1.628+sqrt(max(.0,.891**2-x*x))
        o.bloc(p+u*x+v*.077+Y*.5*e,(.244,e,.09),melange(col,r.uniform(.79,1.129)),BOIS,equerre(u))
    for j in (.47,1.758):
        t=p+v*.164+Y*j
        d.bloc(t,(1.672,.077,.059),FER_NOIR,FER,equerre(u))
        for i in range(-2,3): clou(d,t+u*i*.362+v*.039,v,.036,REFLET)
    disque(d,p+Y*1.173+v*.125+u*.396,v,.15,.117,BRONZE,LAITON,10)
    anneau(d,p+Y*1.093+v*.255+u*.396,u,Y,.111,.022,REFLET,LAITON,17)
    assise(o,p+v*.269+Y*.041,(2.177,.124,.711),CALADES[5],GRÈS,u)


def corps(g,o,d,c,r,x,lon,s,j):
    # Le long de la ruelle, les étages se chevauchent sur un soubassement
    # plein. Les baies basses restent à la cote de la rue transversale.
    z=(LARGEUR+VOIE)*s*.5
    e=VOIE-LARGEUR
    y=palier(x)
    u=-X*s
    v=-Z*s
    base=lieu(x,BAS-.387,z)
    haut=y+8.284+r.uniform(-.476,3.988)
    w=lon-.08
    h=haut-base.y
    ton=FACADES[(j+s+1)%len(FACADES)]
    mur0=MURS[j%6]
    boiserie=CUIRS[j%4]
    bloc(o,c,base+Y*(y-base.y+3.516)*.5,(w,y-base.y+3.516,e),mur0,GRÈS,X,coupe=.063)
    bloc(o,c,lieu(x,(haut+y+3.417)*.5,z),(w+.139,haut-y-3.417,e+.47),ton,BLOC,X,coupe=.067)
    for dz in (-1,1):
        a,b=X*dz,Z*dz
        q=lieu(x,y,z)+b*e*.5
        dedans=dz==-s
        for t in (3.443,haut-y):
            o.bloc(q+Y*t+b*.246,(w+.39,.265,.53),boiserie,BOIS)
            d.bloc(q+Y*(t+.094)+b*.531,(w+.377,.038,.054),REFLET,FER)
        for k in (-1,1):
            t=q+a*k*(w*.5-.135)+b*.236
            o.bloc(t+Y*(haut-y+3.471)*.5,(.247,haut-y-3.469,.231),boiserie,BOIS)
            if dedans: o.poutre(t+Y*3.317,t+Y*4.872-a*k*1.472,.136,boiserie,BOIS)
        for i in range(2 if haut-y>10.23 else 1):
            t=q+b*.257+Y*(4.264+i*3.047)
            n=max(1,int(w/3.03))
            for k in range(n):
                b1=t+a*((k+.5)/n-.5)*(w-.639)
                vitrage=r.choice(CHAUDS if (j+k+i)%3==1 else BAIES)
                baie(o,d,b1,a,1.427,1.862,ENTREES[j%5],vitrage,1,i==0 and dedans,r)
            if i==0 and haut-y>10.23:
                o.bloc(t+Y*2.374,(w+.139,.158,.146),boiserie,BOIS)
        if not dedans:
            etages=max(1,int((y+3.712-BAS)/3.801))
            for i in range(etages):
                t=lieu(x,BAS+.232+3.771*i,z)+b*(e*.5+.023)
                if i==0:
                    huis(o,d,t-Y*.224,a,j,r)
                    for k in (-1,1):
                        if w>7.74: ogive(o,t+X*k*w*.319+Y*.59,a,1.04,1.807,CALADES[1],BAIES[1])
                else:
                    for k in (-1,1): ogive(o,t+X*k*w*.241+Y*.154,a,1.419,2.41,CALADES[1],BAIES[(j+k)%5])
                frise(d,t+Y*3.069+b*.038,a,b,w-.086,.196,REFLET,PORPHYRE,12)
            continue
        porte=q+v*.027+Y*.036
        huis(o,d,porte,a,j,r)
        for k in (-1,1):
            t=q+a*k*w*.334
            ogive(o,t+Y*1.188+b*.029,a,1.252,1.766,CALADES[2],r.choice(CHAUDS),LAMPE)
            rosier(o,d,t+Y*.913+b*.292,a,r,boiserie,1.383)
            o.bloc(t+Y*.869+v*.268,(1.511,.093,.473),CALADES[6],GRÈS)
        applique(g,o,d,q+Y*2.784+b*.024+a*1.397,a,1.004,COUCHER[j%4],1.647 if s>0 else 1.073)
        if j%2==0:
            t=q+Y*3.383+X*w*.328
            lierre(d,t+b*.37,a,b,r,2.318,1.919,NIDS,3)
        p0=q+v*.51+Y*6.857
        if j%3==0:
            bloc(o,c,p0-Y*.173,(w*.689,.266,1.427),CALADES[1],BLOC)
            balcon(o,c,p0+b*.68,a,w*.671,.913,.038,MÉTAL,FER,PÂLE)
    # Façades de pignon visibles depuis les deux traversées.
    for k in (-1,1):
        a,b=-Z*k,X*k
        q=base+X*k*(w*.5+.099)
        n=max(1,int(h/4.552))
        for i in range(n):
            t=q+Y*(.933+h/n*i)
            ogive(o,t,a,1.481,2.842,CALADES[3],BAIES[(i+j)%5])
            for j0 in (-1,1):
                t0=t+a*2.079*j0+Y*.331
                ogive(o,t0,a,.731,1.974,CALADES[5],BAIES[(j+1)%5])
    toit(o,d,lieu(x,haut,z),X,w,e+.368,r.uniform(1.973,3.446),TUILE[j%6],r,True)
    if j%2:
        cheminee(o,d,lieu(x+w*.29,haut-.142,z+s*1.523),X,r,4.91)


def etals(g,o,d,c,r,x,lon,s,j):
    u=-X*s
    v=-Z*s
    y=palier(x)
    a=lieu(x,y,LARGEUR*s)
    for k in (-1,1):
        p=a+v*.846+X*k*(lon*.5-.928)
        p.y=palier(p.x)
        if (j+k+s)%3:
            h=r.uniform(.571,1.053)
            w=r.uniform(.283,.46)
            pot(o,p-Y*.128,w,h+.109,SUREAU if j%2 else PETROLE,True,13)
            c.bloc(p+Y*.321,(w*1.467,.797,w*1.593),PIERRE)
            gerbe(d,p+Y*(h-.059),r,r.uniform(1.313,2.669),True,HOUBLON,19)
        else:
            q=p+Y*.516
            baril(o,p-Y*.17,1.134,.431,10,j%2==1,PIN)
            c.bloc(q-Y*.086,(.863,1.116,.853),PIERRE)
            if j%2==0:
                lanterne(d,p+Y*1.227,u,.867,COUCHER[j%4])
                tasse0=p+Y*.976+v*.191+u*.098
                disque(d,tasse0+Y*.121,Y,.078,.247,REFLET,LAITON,10)
    if j%2==0:
        q=a+Y*3.436+u*1.912
        o.poutre(q,q+v*1.944,.127,FER_BRUNI,FER)
        o.poutre(q-Y*.571,q+v*.866,.096,FER_BRUNI,FER)
        t=q+v*1.447-Y*.761
        for k in (-1,1): disque(d,q+v*(1.447+.231*k)-Y*.342,Y,.021,.694,BRONZE,LAITON,6)
        disque(o,t,u,.526,.223,SOIE if j%4 else CIEL,BOIS,14)
        for k in (-1,1):
            t0=t+u*k*.134
            anneau(o,t0,v,Y,.492,.048,BRONZE,LAITON,23)
            rosace(d,t0,v*k,Y,.331,BOUTON,ÉMAIL,4+j%4,ARGENT)
    elif j%3==0:
        t=a+Y*3.143
        for k in range(-4,5):
            p=t+u*k*.572
            q=p+v*1.776-Y*.563
            ton=PÂTE if k%2 else SOIE
            o.poutre(p,q,.072,ton,ÉMAIL,.568)
            o.bloc(q-Y*.118,(.56,.256,.087),ton,BOIS,equerre(u))
        for k in (-1,1):
            t0=t+u*k*2.381
            o.poutre(t0-Y*1.049,t0+v*1.742-Y*.612,.071,BRONZE,LAITON)
    if j%2!=1: return
    q=a-u*2.311+v*1.019
    q.y=palier(q.x)
    caisse(o,q-Y*.197,(1.536,.964,.918),u,False,MELÈZE)
    c.bloc(q+Y*.314,(1.571,1.178,.933),PIERRE)
    for k in range(5):
        ta=q+Y*.779+u*((k-2)*.274)+v*r.uniform(-.234,.077)
        h=r.uniform(.186,.482)
        pot(d,ta,.119,h,r.choice((SOIE,CIEL,NACRE,PETROLE)),False,9)
        gerbe(d,ta+Y*(h-.041),r,r.uniform(.36,.61),True,NIDS,6)


def passerelles(g,o,d,c,r):
    for i,(x,y) in enumerate(((411.752,26.65),(366.318,36.17))):
        for s in (-1,1):
            t=lieu(x,y,10.471*s)
            for k in (-1,1):
                p=t+X*k*4.596
                pot(o,p,.493,.819,CIEL if i else PORPHYRE,True,13)
                c.bloc(p+Y*.363,(.814,.831,.799),PIERRE)
                gerbe(d,p+Y*.761,r,2.457,True,NIDS,22)
                p=t+X*k*2.391
                colonne(o,c,p,.213,3.717,LUNE,False,12,True)
            a=t+Y*3.737
            o.poutre(a-X*2.731,a+X*2.731,.224,PIN,BOIS)
            cintre(o,t+Y*2.393,X,Z,2.218,1.103,.183,.291,CALADES[1],GRÈS,14)
            lierre(d,a-Z*s*.139,X*s,-Z*s,r,1.417,4.981,NIDS,6)
            baladeuse(g,o,d,a-Y*.918,X,1.181,COUCHER[i],.941,5.876,1.892)
    for i,x in enumerate((440.73,427.62,399.51,383.62,360.173)):
        y=palier(x)+7.677+i*.117
        h=lieu(x,y)
        for s in (-1,1):
            t=h+Z*s*(LARGEUR-.189)
            o.poutre(t-Z*.714*s,t+Z*s*.412,.133,BRONZE,LAITON)
        if i==2:
            # La petite loggia des teinturiers joint les deux façades.
            assiette(o,c,h-Y*.686,Z,9.457,2.413,.446,CALADES[2])
            for s in (-1,1):
                t=h-Y*.657+X*s*1.141
                balcon(o,c,t,Z,9.,1.074,.039,FONTE,FER,LUNE)
                cintre(o,h+X*s*.944-Y*3.349,Z,X,4.231,1.981,.262,.315,MURS[3],GRÈS,19)
                frise(d,t+X*s*.173-Y*.274,-Z*s,X*s,8.739,.367,BOUTON,PORPHYRE,21)
            lierre(d,h-Y*.837+X*1.466,-Z,X,r,1.759,7.19,NIDS,7)
            baladeuse(g,o,d,h-Y*2.246,X,1.277,COUCHER[0],1.041,6.113,2.018)
            continue
        creux=.79 if i%2 else 1.361
        cable(o,h-Z*4.439,h+Z*4.439,creux,.036,FER_BRUNI,21)
        for k in range(-3,4):
            t=h+Z*k*1.132-Y*creux*(1.-(k*1.132/4.439)**2)
            if k%2==0:
                d.poutre(t,t-Y*.356,.021,BRONZE,LAITON)
                lanterne(o,t-Y*.531,X,1.169,COUCHER[(k+i)%4])
            else:
                flamme(o,t,Z,-X,.572,1.23+r.uniform(-.3,.319),SOIE if (k+i)%2 else PETROLE,REFLET,.181)
        g.eclairer(h-Y*(creux+.487),COUCHER[i%4],6.197,1.519)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    r=Random(550336)
    cle="ruelle"
    o,c=paire(g,cle,"Perron")
    d=g.lot(cle,"ProchePerron")
    montee(o,d,c,r)
    for i in range(2): passage(g,o,d,c,r,i)
    passerelles(g,o,d,c,r)
    g.ajouter(cle,o,d,c)
    for s,cle,marque in ((1,"lampions","Lampions"),(-1,"encorbellement","Encors")):
        o,c=paire(g,cle,marque)
        d=g.lot(cle,"Proche"+marque)
        debut=0
        for a,b,n in ((446.,417.,3),(406.,372.25,4),(360.25,351.5,1)):
            for k in range(n):
                lon=(a-b)/n
                x=a-lon*(k+.5)
                j=debut+k+(3 if s>0 else 0)
                corps(g,o,d,c,r,x,lon,s,j)
                etals(g,o,d,c,r,x,lon,s,j)
            debut+=n
        g.ajouter(cle,o,d,c)
    g.finir(lieu(391.,31.),63.)
