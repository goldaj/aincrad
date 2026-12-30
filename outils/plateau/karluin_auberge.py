"""Blink & Brink. Du seuil entre deux lanternes à la chambre haute.

Les deux étages communiquent réellement. Un escalier intérieur quitte la
salle le long du mur nord. Au rez-de-chaussée, la vue traverse le volume
depuis le dernier palier de la rue jusqu'au garde-corps à l'ouest.
"""
from karluin_rebord import *
from karluin_tasses import chaise
from karluin_ouvrages import baie as ogive, rambarde as balcon

ORIENT=347.
OCCIDENT=321.
CENTRE=334.
COTE=8.84
HALL=4.841
FAITE=ETAGE+4.739
TOMMETTE="884739"
LAINE="a44848"
OCEAN="316976"
PALISSANDRE="543037"
CHATAIGNE="815238"
SAUGE="667256"
VERNIS="64393b"
PAVOT="85344b"
CANARD="264c51"
BRIQUE="753d3e"
ABRICOT="ebaf73"
CITRON="fab879"
MIEL="cf8140"
CARMIN="812e36"
CARRELAGE=("935649","7c4641","8b4541","894847","a0554f")
ENDUIT=("cd9468","c78360","d7a170","dbbc94")
PANNEAUX=("672f2b","774134","763838","8b4a39","76403b","6a3839")
NOYER="67393a"
OUEST=Z
EST=-Z


def corps_bas(g,o,d,c,r):
    p=lieu(CENTRE,BAS)
    h=TABLE-BAS
    bloc(o,c,p+Y*(h*.5-.399),(26.,h+.662,2.*COTE),MURS[2],GRÈS,X,coupe=.123)
    for u,w,e in ((X,26.,COTE),(-X,26.,COTE),(-Z,COTE*2.,13.)):
        v=u.cross(Y)
        t=p+v*e
        for i in range(5):
            n=int((w+.082)/4.3)
            q=t+Y*(3.816*i)
            o.bloc(q+Y*.172,(w+.247,.35,.263),MURS[1],BLOC,equerre(u))
            d.bloc(q+Y*.355,(w+.318,.059,.384),CALADES[5],GRÈS,equerre(u))
            if i==4:
                cintre(o,q+Y*.207,u,v,w*.39,3.349,.088,.166,REFLET,LAITON,24)
            for k in range(n):
                b=q+u*(w*((k+.5)/n-.5))+v*.029
                if i==0 and k%3==0:
                    huis(o,d,b+Y*.059,u,k+1,r)
                elif i>0 or v!=-X:
                    ogive(o,b+Y*.786,u,1.479,2.351,CALADES[(i+k)%7],
                          r.choice(BAIES),VITRE,.071,11)
                    if i%2==1 and k%2==0:
                        rosier(o,d,b+Y*.717+v*.241,u,r,VERNIS,1.719)
                a=b+u*(w/n*.5-.106)
                o.poutre(a,a+Y*3.897,.236,MURS[4],GRÈS)
                if i==0 and k%2: applique(g,o,d,a+Y*3.074+v*.113,u,1.036,LUMIERE,1.118)
        q=t+Y*h
        for h1,w1,c1 in [(.127,.371,LUNE),(.343,.467,MURS[2]),(.677,.238,FUT),(.839,.303,BRONZE)]:
            o.bloc(q-Y*h1,(w+.31,.218,w1),c1,BLOC,equerre(u))
        frise(d,q+v*.243-Y*.281,u,v,w,.19,REFLET,PORPHYRE,37)
    # Le débord bas sous la terrasse appartient à la maçonnerie des piles.
    t=p-X*13.011
    for i in range(3):
        q=t+Z*(i-1)*4.727
        ogive(o,q+Y*.131,Z,3.428,6.033,CRAQUELÉ,ANTHRACITE,GRÈS,.042,17)
        applique(g,o,d,q+Y*3.816,Z,1.314,COUCHER[i],1.783)
        colonne(o,c,q+Y*.016-X*.607,.362,2.229,LUNE,False,14)
        disque(o,q+Y*2.311-X*.611,Y,.514,.194,BRONZE,LAITON,16)
        pot(o,q+Y*2.418-X*.62,.391,.61,CIEL,True,17)
        gerbe(d,q+Y*2.983-X*.62,r,1.619,True,HOUBLON,17)


def parquet(o,d,c,p,u,l,e,r):
    v=u.cross(Y)
    assiette(o,c,p,u,l,e,.397,VERNIS)
    nb=ceil(e/.354)
    for i in range(nb):
        n=ceil(l/4.617)
        y=e*((i+.5)/nb-.5)
        x=-l*.5
        for j in range(n):
            x1=l*(min(1.,(j+1.+(i%3-1)*.233)/n)-.5) if j+1<n else l*.5
            q=p+u*((x1+x)*.5)+v*y
            o.bloc(q-Y*.016,(x1-x-.006,.064,e/nb-.009),r.choice(PANNEAUX),BOIS,equerre(u))
            for s in (-1,1):
                t=q+u*((x1-x)*.5-.061)*s
                disque(d,t+Y*.019,Y,.016,.009,BRONZE,LAITON,6)
            x=x1


def carrelage(o,d,c,r):
    p=lieu(CENTRE,TABLE)
    assiette(o,c,p,X,26.,2.*COTE,.343,BRIQUE)
    for i in range(28):
        for j in range(19):
            q=p+X*(26.*((i+.5)/28-.5))+Z*((j-9)*COTE*2./19)
            mat=CARRELAGE[(i+j*3)%5] if j%3==0 else r.choice(CARRELAGE)
            o.bloc(q-Y*.026,(.921,.091,.921),mat,GRÈS)
            if (i-1)%4==0 and (j-1)%4==0:
                a=(X+Z).normalized()
                d.bloc(q+Y*.019,(.234,.017,.234),PORPHYRE,GRÈS,equerre(a))
                rosace(d,q+Y*.033,X,Z,.149,REFLET,ÉMAIL,4,BOUTON)
    for s in (-1,1):
        for z in (1.312,1.411,7.919):
            t=p+Z*z*s+Y*.026
            o.bloc(t,(26.,.021,.067),NACRE if z!=1.411 else BLEU_PAON,GRÈS)
        for i in range(32):
            t=p+X*(i-15.5)*.8+Z*1.516*s
            d.bloc(t+Y*.027,(.076,.024,.076),OR_PALE,LAITON,equerre((X-Z).normalized()))
    # Une seule trémie, 329,92 à 344,10 par -8,45 à -5,48. Le palier
    # au-dessus du restaurant reste accessible du côté ouest.
    for a,b,v,w in [(321.,347.,-5.48,COTE),(321.,329.92,-COTE,-5.48),
                    (344.1,347.,-COTE,-5.48),(329.92,344.1,-COTE,-8.45)]:
        parquet(o,d,c,lieu((a+b)*.5,ETAGE,(v+w)*.5),X,b-a,w-v,r)
    for x in (322.799,326.391,330.132,334.416,338.238,342.13,345.731):
        z=-5.31 if x>329. and x<344.1 else -8.67
        t=lieu(x,ETAGE-.547,(z+8.67)*.5)
        o.bloc(t,(.354,.31,8.67-z),PALISSANDRE,BOIS)
        for s in (-1,1):
            o.bloc(t+X*s*.17-Y*.079,(.031,.057,8.67-z),REFLET,BOIS)
            for dz in range(7):
                clou(d,t+X*s*.18+Z*(((dz+.5)/7.-.5)*(8.67-z)),X*s,.052)
    for z in (-5.309,5.309):
        q=lieu(CENTRE,ETAGE-.65,z)
        o.bloc(q,(25.633,.391,.355),VERNIS,BOIS)
        for i in (-1,1): frise(d,q+Z*.181*i,X*i,Z*i,25.439,.183,REFLET,NOYER,51)


def escalier(g,o,d,c,r):
    a=lieu(343.511,TABLE,-6.965)
    b=lieu(331.24,ETAGE,-6.965)
    u=Z
    volée(o,c,a,b,2.685,28,CHATAIGNE,.094)
    # Sous-face et côté plein, sans tranche de plafond au-dessus de la marche.
    q=lieu(331.24,TABLE,-6.965)
    for obj in (o,c):
        for s in (-1,1):
            t=Z*1.387*s
            obj.face([a+t,b+t,q+t][::-s],PALISSANDRE,BOIS)
        obj.face([b-Z*1.387,b+Z*1.387,q+Z*1.387,q-Z*1.387],NOYER,BOIS)
    assiette(o,c,lieu(330.58,ETAGE,-6.965),X,1.323,2.967,.363,CHATAIGNE)
    for s in (-1,1):
        v=Z*s*1.296
        g0=a+v
        h0=b+v
        o.poutre(g0,h0,.177,NOYER,BOIS,.137)
        for obj in (o,c): obj.poutre(g0+Y*.981,h0+Y*.981,.091,VERNIS,BOIS,.12)
        o.poutre(g0+Y*1.037,h0+Y*1.037,.032,BRONZE,LAITON,.03)
        for j in range(29):
            t=g0.lerp(h0,j/28.)
            w=.067 if j%7 else .146
            o.bloc(t+Y*.461,(w,1.069,w),NOYER,BOIS)
            for y in (.264,.779):
                disque(d,t+Y*y,Y,w*.723,.067,BRONZE,LAITON,8)
            if j%7==0:
                d.boule(t+Y*1.112,(.103,.108,.103),BRONZE,LAITON,8,5)
                c.bloc(t+Y*.482,(.16,1.17,.16),PIERRE)
        for j in range(28):
            q0=a.lerp(b,(j+.5)/28.)
            o.bloc(q0+Y*.094+Z*1.122*s,(.427,.039,.096),NACRE,GRÈS)
    for j in range(28):
        t=a.lerp(b,(j+.5)/28.)
        d.bloc(t+Y*.095,(.438,.021,1.457),GRENAT,BLOC)
        d.bloc(t+Y*.026+X*.226,(.027,.179,1.457),CARMIN,BLOC)
        for s in (-1,1):
            d.bloc(t+Y*.111+Z*s*.679,(.439,.019,.069),REFLET,ÉMAIL)
    balcon(o,c,lieu(337.484,ETAGE,-5.398),X,13.164,1.078,.044,FONTE,FER,LUNE)
    balcon(o,c,lieu(344.201,ETAGE,-6.889),Z,2.997,1.078,.044,FONTE,FER,LUNE)
    for j in range(3):
        q=a.lerp(b,(j+.51)/3.)+Y*2.821
        t=lieu(q.x,q.y,-8.367)
        applique(g,o,d,t,X,1.017,COUCHER[j],1.266)
    t=lieu(329.114,ETAGE,-7.974)
    pot(o,t,.293,.534,GRENAT,True,12)
    gerbe(d,t+Y*.487,r,1.019,True,NIDS,17)


def battant(o,d,c,p,u,l,h,s):
    # Le vantail reste ouvert mais son épaisseur et les charnières existent.
    # L'axe est à une extrémité de la porte, côté jambage.
    v=u.cross(Y)
    t=p+u*l*.5
    bloc(o,c,t+Y*h*.5,(l,h,.156),VERNIS,BOIS,u,.031)
    for k in (-1,1):
        q=t+v*(.094*k)
        for j in range(9):
            b=q+Y*(h*.5)+u*((j-4)*l/9.)
            d.bloc(b,(l/9.-.009,h-.061,.044),PANNEAUX[(j+s)%6],BOIS,equerre(u))
        for y in (.253,1.162,h-.288):
            a=q+Y*y+v*.051*k
            o.bloc(a,(l-.074,.154,.064),MÉTAL,FER,equerre(u))
            for j in (-2,-1,0,1,2): clou(d,a+u*l*j*.196+v*.044*k,v*k,.039)
        b=q+Y*1.415+u*(l*.397)+v*.076*k
        disque(d,b,v,.139,.085,BRONZE,LAITON,14)
        anneau(d,b+v*.065*k-Y*.097,u,Y,.112,.026,REFLET,LAITON,15)
        t0=q+Y*2.044+v*.051*k
        disque(d,t0,v,.318,.083,BRONZE,LAITON,12)
        rosace(d,t0+v*.053*k,u*k,Y,.276,PORPHYRE,ÉMAIL,7,OR_PALE)
        for y in (.433,1.822,2.66):
            disque(o,p+Y*y,Y,.137,.226,MÉTAL,FER,10)


def lanterne_entree(g,o,d,c,r):
    # L'enseigne se lit comme une étoile et une demi-lune repoussées.
    p=lieu(ORIENT,TABLE)
    for s in (-1,1):
        mur(o,c,p-X*.251+Z*s*5.339,Z,7.004,HALL,.502,MURS[2],8,.037,r)
        t=p+Z*s*1.893
        colonne(o,c,t,.261,2.839,REFLET,False,16,True)
        q=t+Z*s*.832
        applique(g,o,d,q+Y*2.865,EST,1.579,LUMIERE,2.583)
        t=lieu(346.977,TABLE,s*1.579)
        u=(X*.857+Z*.515*s).normalized()
        battant(o,d,c,t,u,1.677,2.683,s)
        a=p+Y*3.556+Z*s*2.71
        o.poutre(a,a+X*1.883+Y*.159,.116,CHATAIGNE,BOIS)
        d.poutre(a-Y*.456,a+X*1.146,.083,FER_NOIR,FER)
        lanterne0=lieu(349.472,TABLE,4.379*s)
        balcon(o,c,lanterne0,X,4.997,1.142,.044,FONTE,FER,LUNE)
        p0=lanterne0-Z*s*.421+X*.593
        pot(o,p0,.479,.827,PETROLE,True,14)
        gerbe(d,p0+Y*.716,r,2.674,True,HOUBLON,22)
        c.bloc(p0+Y*.391,(.893,.838,.876),PIERRE)
        for k in (-1,1):
            t0=p+Z*s*(5.893+1.231*k)
            ogive(o,t0+Y*.891,EST,1.589,2.884,MURS[3],COUCHER[0],LAMPE)
            rosier(o,d,t0+X*.184+Y*.796,EST,r,NOYER,1.789)
    voute(o,c,p-X*.251,Z,3.682,2.731,1.416,.509,HALL,MURS[3],16,.253)
    frise(d,p+Y*4.211+X*.132,EST,X,17.74,.317,REFLET,PORPHYRE,24)
    # La marquise porte l'enseigne au-dessus des battants. Les joints de
    # cuivre et le bord en laiton suivent le cintre, jusque sous le faîte.
    def marquise(i,k):
        x=i/5.
        z=k/10.
        return p+X*(2.013*x-.017)+Z*(2.917*z)+Y*(3.624+.173*x+.591*(1.-z*z))
    for k in range(-10,11):
        for i in range(5):
            t=marquise(i,k)
            a=marquise(i+1,k)
            if k<10:
                v=[t,marquise(i,k+1),marquise(i+1,k+1),a]
                o.face(v,"38625f" if k%2 else "39696c",CUIVRE)
                o.face([x-Y*.061 for x in v[::-1]],"53352c",BOIS)
                if i==4:
                    o.face([a,a-Y*.061,v[2]-Y*.061,v[2]],BRONZE,LAITON)
                    d.poutre(a,v[2],.058,BOUTON,LAITON)
                    d.poutre(a-Y*.066,v[2]-Y*.066,.048,BRONZE,LAITON)
            if not k%2: d.poutre(t,a,.053,BRONZE,LAITON)
            if abs(k)==10: o.poutre(t-Y*.043,a-Y*.043,.191,NOYER,BOIS)
    a=p+X*1.867+Y*4.149
    disque(o,a+X*.266,X,.657,.264,PORPHYRE,BOIS,24)
    q=a+X*.451
    anneau(o,q,Z,Y,.633,.038,BOUTON,LAITON,35)
    rosace(d,q+Z*.134,Z,Y,.351,REFLET,ÉMAIL,7,OR_PALE)
    d.courbe([q+Y*.487,q-Z*.379+Y*.264,q-Z*.44,q-Z*.31-Y*.268,q+Z*.008-Y*.441],
             (.021,.097,.14,.101,.017),BOUTON,LAITON,8)
    for s in (-1,1):
        o.poutre(p+X*.316+Y*3.537+Z*s*2.751,p+X*1.876+Y*3.537+Z*s*2.751,.102,BRONZE,LAITON)
    frise(d,p+X*1.871+Y*3.687,EST,X,5.651,.137,BRONZE,PORPHYRE,15)


def persienne(o,d,p,u,k,r):
    v=u.cross(Y)
    t=p+v*.063
    baie(o,d,t,u,1.951,2.483,ENTREES[k%5],r.choice(CHAUDS),1,False,r)
    rosier(o,d,t+v*.253-Y*.16,u,r,PANNEAUX[k%6],2.026)
    for s in (-1,1):
        a=t+u*.763*s-Y*.11
        d.poutre(a-Y*.372,a+v*.518,.069,FER_BRUNI,FER)


def rideau(o,d,p,u,s,k,h,ton):
    v=u.cross(Y)
    n,m=13,15
    def pli(i,j):
        a=i/n
        b=j/m
        largeur=.474+.672*(1.-sin(pi*b*.874))
        x=s*((a-.364)*largeur+.209*sin(pi*b*1.52))
        y=h*(1.-b)+.043*sin(19.*a+.31)*b**4
        z=.083+.097*cos(a*5.*tau+b*.617)+.086*b+.124*sin(2.*pi*b)
        return p+u*x+v*z+Y*y
    for i in range(n):
        for j in range(m):
            points=[pli(i,j),pli(i+1,j),pli(i+1,j+1),pli(i,j+1)]
            mat=REFLET if (i==1 or j==m-2) else melange(ton,.773+.184*cos((i+.5)*5.*tau/n))
            o.face(points,mat,BLOC)
            o.face(points[::-1],mat,BLOC)
    for j in (8,9):
        d.courbe([pli(i,j)+v*.089 for i in range(n+1)],.024,BOUTON,LAITON,6)
    q=pli(4,8)+v*.216
    disque(d,q,v,.144,.186,BRONZE,LAITON,12)
    rosace(d,q+v*.114,u,Y,.116,NACRE,ÉMAIL,7,BRONZE)
    d.poutre(q,q-Y*.482,.027,OR_PALE,LAITON)
    d.fut(q-Y*.414,q-Y*.671,.047,.094,REFLET,BOIS,10)


def loggia(g,o,d,c,r,etage):
    haut=etage==1
    y=ETAGE if haut else TABLE
    h=FAITE-y if haut else HALL
    p=lieu(OCCIDENT+.235,y)
    # Trois arches ouvertes. Au-dessus du restaurant l'allège est surmontée
    # d'un garde-corps. La chambre ouvre sur la vue entre les deux bases.
    for i,s in enumerate((-1,0,1)):
        largeur=4.282 if s else 4.739
        delta=5.414*s
        q=p+Z*delta
        voute(o,c,q,Z,largeur,2.585,1.392,.471,h,MURS[2],16,.284)
        if haut:
            balustre(o,d,c,q-X*.233,Z,largeur,r)
            bloc(o,c,q-Y*.014,(largeur,.213,.871),MURS[2],GRÈS,Z)
        for k in (-1,1):
            t=q+Z*largeur*.5*k
            o.poutre(t+X*.396+Y*3.959-Z*k*.714,t+X*.396+Y*3.959+Z*k*.64,.049,BRONZE,LAITON)
            rideau(o,d,t+X*.459,-Z,-k,i,3.951,CARMIN if haut else PAVOT)
    for z,w in [(.5*(2.3695+3.273),.904),(.5*(7.555+COTE),COTE-7.555)]:
        for s in (-1,1):
            t=p+Z*s*z
            mur(o,c,t,Z,w+.019,h,.496,SOCLE,0,.022,r)
            colonne(o,c,t-X*.307,.274,2.719,CALADES[6],False,16,True)
            colonne(o,c,t+X*.276,.264,2.719,CALADES[5],False,16,True)
            if z<5.:
                applique(g,o,d,t-X*.322+Y*2.886,Z,1.253,COUCHER[0],1.247)
                applique(g,o,d,t+X*.312+Y*2.839,-Z,1.161,LUMIERE,1.184)
            elif not haut:
                q=t-X*.717
                pot(o,q,.397,.758,BLEU_PAON,True,16)
                gerbe(d,q+Y*.671,r,2.218,True,NIDS,21)
    a=p-X*.427+Y*(h-.237)
    frise(d,a,Z,-X,17.521,.259,NACRE,PORPHYRE,31)
    o.bloc(a+X*.247,(.573,.353,17.772),CHATAIGNE,BOIS)
    o.bloc(p+X*.473+Y*3.961,(.079,.091,16.387),BRONZE,LAITON)


def lateraux(g,o,d,c,r):
    for s in (-1,1):
        u=X*s
        v=Z*s
        a=lieu(CENTRE,TABLE,(COTE-.236)*s)
        mur(o,c,a,u,25.977,FAITE-TABLE,.472,ENDUIT[0],0,.019,r)
        # Au dehors deux bandeaux et les pignons latéraux.
        for y in (TABLE+.103,ETAGE,FAITE):
            t=lieu(CENTRE,y,COTE*s)
            o.bloc(t,(26.088,.326,.427),VERNIS,BOIS)
            frise(d,t+v*.241,u,v,26.,.193,REFLET,GRENAT,39)
        for k in range(7):
            t=lieu(321.311+k*4.227,TABLE,COTE*s)
            o.bloc(t+Y*4.797,(.293,9.663,.311),NOYER,BOIS)
            if k<6:
                q=t+X*2.112
                persienne(o,d,q+Y*1.06,u,k,r)
                persienne(o,d,q+Y*5.982,u,k+1,r)
        # Dans la salle comme dans la chambre, la plinthe et les montants
        # servent de repères à l'emplacement des meubles et de la baie.
        for y in (TABLE,ETAGE):
            t=lieu(CENTRE,y,(COTE-.483)*s)
            for h in (.172,1.283,4.211):
                if s<0 and y==TABLE:
                    # La volée nord passe devant une paroi lisse.
                    t0=t-X*9.161
                    l=7.726
                else:
                    t0=t
                    l=25.817
                o.bloc(t0+Y*h,(l,.19,.139),NOYER,BOIS)
            for k in range(6):
                q=t+X*(k-2.5)*4.184
                if s<0 and y==TABLE and k>1: continue
                o.bloc(q+Y*2.181,(.21,4.433,.197),PALISSANDRE,BOIS)
                if k%2!=1: applique(g,o,d,q+Y*3.171-v*.101,-u,1.06,COUCHER[k%4],1.443)
    # Une travée de chaque côté de la salle. Les consoles portent l'étage.
    for x in (326.391,334.416,342.13):
        for z in (-5.309,5.309):
            if z<0. and x>330.: continue
            t=lieu(x,TABLE,z)
            colonne(o,c,t,.183,HALL-.614,MURS[2],False,12,True)
            for u in (-X,X):
                a=t+Y*(HALL-1.773)
                o.poutre(a,a+Y*1.196+u*1.078,.153,VERNIS,BOIS)
    loggia(g,o,d,c,r,0)
    loggia(g,o,d,c,r,1)
    t=lieu(346.768,ETAGE)
    mur(o,c,t,Z,COTE*2.,FAITE-ETAGE,.464,ENDUIT[1],0,.027,r)
    for j in (-1,0,1):
        persienne(o,d,t+Z*j*4.417+Y*.971+X*.243,-Z,j+1,r)
    for k in range(5):
        a=t+Z*(k-2)*4.362+X*.293
        o.bloc(a+Y*2.263,(.233,4.774,.231),NOYER,BOIS)
        for s in (-1,1):
            o.poutre(a+Y*3.016,a+Z*s*1.384+Y*4.649,.146,VERNIS,BOIS)
    frise(d,lieu(347.213,ETAGE+.162),-Z,X,17.447,.269,NACRE,GRENAT,23)


def charpente(o,d,c,r):
    a=lieu(CENTRE,FAITE)
    bloc(o,c,a,(26.237,.323,17.989),VERNIS,BOIS)
    for x in (322.799,326.391,330.132,334.416,338.238,342.13,345.731):
        t=lieu(x,FAITE-.287)
        o.bloc(t,(.277,.311,17.677),PALISSANDRE,BOIS)
        for s in (-1,1):
            t0=t+Z*s*8.179
            o.poutre(t0-Y*1.617,t0-Z*s*1.661,.177,PALISSANDRE,BOIS)
    toit(o,d,a,X,26.469,17.918,5.683,"316278",r,True)
    cheminee(o,d,lieu(337.98,FAITE,7.847),X,r,6.91)
    cheminee(o,d,lieu(325.161,FAITE,-5.916),X,r,5.734)
    for s in (-1,1):
        t=a+X*s*13.143
        c.face([t-Z*8.98,t+Y*5.673,t+Z*8.98][::s],PIERRE)
        q=t+X*s*.367+Y*2.293
        disque(o,q,X,1.446,.362,NOYER,BOIS,24)
        disque(o,q+X*s*.199,X,1.254,.147,GRENAT,BOIS,24)
        anneau(o,q+X*s*.291,Z,Y,1.278,.091,BRONZE,LAITON,41)
        rosace(d,q+X*s*.323,-Z*s,Y,1.163,NACRE,ÉMAIL,11,BOUTON)
        for k in (-1,1):
            a0=t+Z*k*6.858+X*s*.338
            flamme(o,a0,-Z*s,X*s,1.081,3.717,SOIE,REFLET,.196)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    r=Random(550467)
    cle="auberge"
    o,c=paire(g,cle,"Auberge")
    d=g.lot(cle,"ProcheAuberge")
    corps_bas(g,o,d,c,r)
    carrelage(o,d,c,r)
    escalier(g,o,d,c,r)
    g.ajouter(cle,o,d,c)
    cle="hotellerie"
    o,c=paire(g,cle,"Hotellerie")
    d=g.lot(cle,"ProcheHotellerie")
    lanterne_entree(g,o,d,c,r)
    lateraux(g,o,d,c,r)
    charpente(o,d,c,r)
    g.ajouter(cle,o,d,c)
    g.finir(lieu(CENTRE,TABLE),21.)
