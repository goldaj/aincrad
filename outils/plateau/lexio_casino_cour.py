"""Cour des arrivages et distribution souterraine, au nord de Volupta."""
# ruff: noqa: F403,F405
from lexio_casino_ouvrage import *


def volute(lot,ligne,centre,rayon,largeur,demi):
    """Trémie de trois quarts de tour inscrite dans une réservation carrée.

    Le nez, la marche, le plan de glisse et la joue partagent leurs rayons.
    Inclure les trois coins de la trémie parmi les points de la ligne.
    """
    o,d=lot.o,lot.d
    x,z=centre
    haut,bas=ligne[0][1],ligne[-1][1]
    axe=P(x,haut,z)
    interieur,exterieur=rayon-largeur/2.,rayon+largeur/2.
    lot.fut(P(x,bas,z),axe+Y*.977,interieur,interieur,ARDOISE,ROC,36)
    disque(o,axe+Y*.991,Y,interieur+.079,.14,BRONZE,LAITON,36)
    lot.salle(x-demi,x,z-demi,z,haut,.315,ARDOISE)
    lot.rampe(P(x,haut,z-demi),P(x,haut,z-interieur))
    def coupe(q):
        p=P(*q)
        v=p-axe
        v.y=0.
        v.normalize()
        e=v*exterieur
        return (p-v*(largeur*.5),p+v*(largeur*.5),axe+e,
                axe+v*(demi/max(abs(v.x),abs(v.z))),axe+e-Y*(haut-bas))
    for j,(a,b) in enumerate(zip(ligne,ligne[1:])):
        i,e,t,c,m=coupe(a)
        k,f,u,h,n=coupe(b)
        lot.c.face([i,e,f,k],ARDOISE)
        lot.face([t,c,h,u],ARDOISE)
        lot.face([t,u,n,m],melange(GRANIT,1.+.085*(j%3)),ROC)
        demi_marche=Y*(a[1]-b[1])*.5
        lot.o.face([i-demi_marche,e-demi_marche,f+demi_marche,k+demi_marche],
                   melange("978675",lot.r.uniform(.758,1.142)),ROC)
        lot.o.face([k+demi_marche,f+demi_marche,f-demi_marche,k-demi_marche],GRANIT,ROC)
        o.poutre(k+demi_marche,f+demi_marche,.024,TUF,GRÈS,.042)
        lot.c.face([t,u,u+Y*1.011,t+Y*1.011],BRONZE)
        o.poutre(t+Y*1.048,u+Y*1.048,.095,BRONZE,LAITON)
        o.poutre(t+Y*.208,u+Y*.208,.301,ARDOISE,ROC)
        o.poutre(t,t+Y*1.043,.056,FERRE,FER)
        v=(i-e).normalized()
        w=(k-f).normalized()
        p=e+v*.097+Y*.935
        q=f+w*.097+Y*.935
        o.poutre(p,q,.083,BRONZE,LAITON)
        if j%3==0:
            d.poutre(p,p-v*.139-Y*.164,.047,FERRE,FER)
        if j%9==4:
            lot.applique(e+v*.014+Y*2.477,Y.cross(v),.721)


def grille(lot,p,u,l,h,treillage=False):
    """Les portillons demeurent fermés et se reconnaissent de profil."""
    o,d=lot.o,lot.d
    v=u.cross(Y)
    lot.c.bloc(p+Y*h*.5,(l,h,.141),FERRE,PLEIN,equerre(u))
    cadre(o,p+Y*h*.5,u,l,h,GRIS,FER,.137,.168)
    n=ceil(l/(.146 if treillage else .221))
    for i in range(1,n):
        a=p+u*l*(i/n-.5)
        o.poutre(a,a+Y*h,.023 if treillage else .059,FERRE,FER)
    for y in (.152,h-.193):
        o.bloc(p+Y*y,(l,.106,.133),BRONZE,LAITON,equerre(u))
    if treillage:
        for i in range(18):
            a=p+Y*h*(i+.5)/18+v*.029
            d.poutre(a-u*l*.5,a+u*l*.5,.029,GRIS,FER)
    a=p+Y*1.104+u*l*.35
    o.bloc(a,(.144,.263,.173),BRONZE,LAITON,equerre(u))
    disque(d,a+v*.091,v,.036,.083,OMBRE,FER,6)


def dessous(g):
    lot=Lot(g,"grilles","Galerie")
    o=lot.o
    lot.salle(805.55,822.981,3509.04,3519.94,BAS,.492,GRANIT)
    lot.mur(805.712,3509.213,822.793,3509.213,BAS,4.413,col=ARDOISE)
    lot.mur(805.712,3519.724,822.793,3519.724,BAS,4.413,col=ARDOISE)
    lot.mur(822.717,3509.212,822.717,3519.762,BAS,4.413,col=ARDOISE)
    lot.mur(805.727,3509.211,805.727,3519.762,BAS,4.413,col=ARDOISE)
    lot.mur(805.779,3513.846,816.381,3513.846,BAS,4.413,col=GRANIT)
    lot.mur(806.894,3509.324,806.894,3513.829,BAS,4.415,
            ((.915,1.334,0.,2.183),),col=GRANIT)
    lot.mur(815.757,3509.348,815.757,3514.018,BAS,4.417,
            ((.785,2.411,0.,3.026),),col=ARDOISE)
    cintre(o,P(815.886,BAS+2.059,3512.47),Z,-X,1.199,.961,.214,.511,
           TUF,GRÈS,14,claveaux=True,cle=.075)
    for i in range(3):
        x=814.244-2.883*i
        q=P(x,BAS,3511.885)
        grille(lot,q,X,2.576,2.633,i==1)
        lot.bloc(q+Y*3.337,(2.931,1.48,.326),GRANIT)
        lot.mur(x-1.446,3509.23,x-1.446,3511.917,BAS,4.417,col=GRANIT)
        lot.applique(P(x,BAS+2.294,3513.615),-X,.819)
        if i==2:
            for j in range(86):
                a=q+X*lot.r.uniform(-1.129,1.096)-Z*lot.r.uniform(.266,2.247)+Y*lot.r.uniform(.026,.091)
                lot.d.poutre(a,a+radial(lot.r.random()*tau)*.212,.031,lot.r.choice((MIEL,TUF,BRONZE)),BOIS)
        for k in range(8):
            a=P(x-1.278+.382*k,BAS+.012,3512.819)
            pale(o,a,X,-Z,.354,1.653,melange(ARDOISE,lot.r.uniform(.795,1.279)),ROC)
    # Pierres en déliaison, usure et seuils des grilles.
    for j in range(8):
        for i in range(9):
            x=807.683+i*.914+.424*(j%2)
            a=P(x,BAS+.258+j*.523,3513.676)
            o.bloc(a,(.894,.504,.116),melange(GRANIT,lot.r.uniform(.774,1.235)),ROC)
    for x in (807.166,810.021,812.896,815.465):
        lot.bloc(P(x,BAS+1.543,3511.897),(.153,3.124,.197),TUF)
    lot.g.eclairer(P(808.49,BAS+1.893,3510.71),"9dc2ff",4.66,1.481,.018)
    # Fond étroit et revers fermé. La carte ne donne pas de suite à la galerie.
    lot.mur(805.573,3513.817,806.975,3513.817,BAS,4.43,col=GRANIT)
    lot.ajouter()


def dragon(o,p,u,ton):
    """Sceau original de la réserve, une vouivre faite de laiton et d'émail."""
    v=u.cross(Y)
    disque(o,p,v,.637,.071,BRONZE,LAITON,24)
    disque(o,p+v*.039,v,.561,.074,OMBRE,FER,24)
    for motif in (((-.34,-.03),(-.49,.184),(-.164,.106),(.011,.394),(.181,.273),
                   (.431,.134),(.213,.051),(.126,.094),(-.061,-.027),(-.144,-.149),
                   (.148,-.298),(.337,-.193),(.198,-.416),(-.236,-.319),(-.339,-.146)),
                  ((-.163,.113),(-.23,.457),(-.077,.281)),((.153,.219),(.203,.429),(.058,.271))):
        points=[p+v*.097+u*a+Y*b for a,b in motif]
        for a,b in zip(points,points[1:]+points[:1]):
            o.poutre(a,b,.055,ton,ÉMAIL)
    disque(o,p+v*.113+Y*.213+u*.124,v,.046,.023,OR,LAITON,7)


def poutres(lot,p,u,l,n):
    v=u.cross(Y)
    o=lot.o
    for i in range(-n,n+1):
        a=p+v*i*1.846
        o.bloc(a,(l,.293,.276),CHENE,BOIS,equerre(u))
        for s in (-1,1):
            q=a+u*(l*.5-.103)*s
            o.poutre(q-Y*.921,q-u*1.032*s,.163,MIEL,BOIS)
            o.bloc(q-u*1.126*s,(.092,.379,.327),FERRE,FER,equerre(u))


def caisse(lot,p,u=X,e=1.):
    o,d=lot.o,lot.d
    q=p+Y*e*.418
    v=u.cross(Y)
    lot.bloc(q,(1.162*e,.836*e,.984*e),MIEL,BOIS,u)
    for s in (-1,1):
        a=q+v*e*.504*s
        cadre(o,a,u,1.108*e,.776*e,CHENE,BOIS,e*.091,e*.091)
        m=(u*.48+Y*.31)*e
        d.poutre(a-m,a+m,.079*e,TUF,BOIS)
        for t in (-1,1):
            o.bloc(q+u*s*.535*e+Y*t*.356*e,(.097*e,.093*e,1.069*e),FERRE,FER,equerre(u))


def magasin(g):
    lot=Lot(g,"remise","Magasin")
    o=lot.o
    x,z=CENTRE
    lot.salle(*DEPOT,SOL,.315,GRANIT,((x-3.8,x+3.8,z-3.8,z+3.8),))
    volute(lot,chemins()["vis"],CENTRE,2.61,1.986,3.8)
    lot.salle(*DEPOT,ETAGE,.331,ARDOISE)
    for a,l in ((789.214,2.316),(807.624,2.558)):
        lot.mur(a,3507.241,a,3520.972,SOL,4.933,((-3.2065,l,0.,2.549),),col=GRANIT)
        u=Z if a<800. else -Z
        q=P(a,SOL,3510.9)
        lot.porte(q,u,l,2.592,GRIS,a>800.)
        if a>800.:
            dragon(o,q+Y*3.58-X*.211,Z,"f23f32")
            for s in (-1,1):
                dragon(o,q+Y*1.382+X*.938+Z*1.193*s,-X*s,"ef392e")
        else:
            applique_diamant(o,q+Y*3.58+X*.228,-Z,.508,CIEL)
        for i in (-1,1):
            lot.applique(q+Y*2.013+Z*1.917*i-u.cross(Y)*.204,-u)
    lot.mur(807.624,3509.185,813.746,3509.185,SOL,4.891,col=GRANIT)
    lot.mur(813.731,3509.185,813.731,3520.963,SOL,4.898,((-1.964,2.753,0.,3.316),),col=GRANIT)
    for z in (3514.642,3518.891):
        lot.porte(P(807.925,SOL,z),-Z,2.253,2.641,MIEL,False)
        lot.applique(P(813.554,SOL+2.357,z+.667),Z)
    lot.applique(P(810.841,SOL+2.443,3509.36),X)
    lot.applique(P(810.314,SOL+2.449,3520.89),-X)
    lot.applique(P(817.756,SOL+2.445,3507.384),X,1.33)
    lot.applique(P(824.591,SOL+2.783,3516.04),Z,1.22)
    poutres(lot,P(798.387,SOL+4.613,3514.061),X,18.251,3)
    for x,z,n in ((790.372,3514.925,3),(804.869,3518.683,2),(794.124,3519.834,1),
                  (805.678,3513.724,2),(822.474,3508.473,3),(816.726,3508.828,2)):
        p=P(x,SOL,z)
        for i in range(n):
            caisse(lot,p+Y*i*.836,radial(.091*i+.039))
        caisse(lot,p+X*1.347,radial(-.076),.942)
    for x,z in ((795.,3517.236),(804.,3514.232),(821.,3512.831)):
        a=P(x,SOL+4.821,z)
        o.poutre(a,a-Y*1.731,.058,FERRE,FER)
        disque(o,a-Y*1.662,Y,.263,.479,AMB,LAMPE,8)
        for y in (1.358,1.957):
            disque(o,a-Y*y,Y,.377,.142,BRONZE,LAITON,8)
        lot.g.eclairer(a-Y*2.14,"ffb65c",7.91,2.133,.02)
    lot.ajouter()


def aile(g):
    lot=Lot(g,"aile","FaçadeNord")
    o=lot.o
    a,b,c,e=DEPOT
    x,z=(a+b)*.5,(c+e)*.5
    def ouvertures(t):
        return [(m-x,w,.0,h) for m,w,h in t]
    portes=((793.359,2.526,2.947),(800.,7.963,4.533),(805.738,2.486,2.942))
    lot.paroi(P(x,SOL,3507.172),X,b-a,5.076,.441,ouvertures(portes),SEL)
    lot.paroi(P(x,SOL,3521.057),X,b-a,5.097,.41,
              ouvertures(((791.632,4.586,4.586),(800.,4.914,4.914))),ARDOISE)
    for s in (-1,1):
        lot.mur(x+19.075*s,c,x+19.075*s,e,SOL,5.116,col=SEL,ep=.442)
    seuil(lot,P(800.,SOL,e),X,4.822)
    seuil(lot,P(791.632,SOL,e),X,4.454)
    for m,w,h in portes:
        seuil(lot,P(m,SOL,c),-X,w-.074)
        t=P(m,SOL,3506.926)
        if w<3.:
            lot.porte(t,X,w,h,CHENE)
            coquille(o,t-Z*.218+Y*3.264,-X,1.151,INDIGO)
        else:
            for s in (-1,1):
                q=t+X*s*(w*.5+.14)
                pilier(lot,q,4.779,.367)
                lot.applique(q+Y*2.881-Z*.253,-X)
            o.bloc(t+Y*4.564,(8.62,.419,.642),TUF,GRÈS)
            o.bloc(t+Y*4.846,(8.834,.192,.726),BRONZE,LAITON)
    for t in (789.343,810.441,816.126,821.432):
        baie(lot,P(t,SOL+2.344,3506.941),-X,CHENE,2.173,INDIGO,True)
        dalles(lot,P(t,SOL+.81,3506.931),-X,3.124,PETROLE)
    for t in (788.02,795.854,804.019,811.513,819.417,824.036):
        lot.applique(P(t,SOL+2.557,3521.319),X)
    for t in (809.887,815.718,821.443):
        baie(lot,P(t,SOL+2.063,3521.302),X,LAGON,2.239,INDIGO,True)
    lot.salle(a,b,c,e,TOIT,.419,SEL)
    for p,u,l,n in ((P(x,ETAGE,3507.174),-X,b-a,9),(P(x,ETAGE,3521.018),X,b-a,9),
                    (P(786.666,ETAGE,z),Z,e-c,3),(P(824.794,ETAGE,z),-Z,e-c,3)):
        v=u.cross(Y)
        lot.paroi(p,u,l,TOIT-ETAGE,.422,ton=SEL)
        for i in range(3):
            q=p+Y*i*5.2+v*.214
            o.bloc(q+Y*.165,(l+.242,.371,.431),TUF,GRÈS,equerre(u))
            o.bloc(q+Y*.438+v*.09,(l+.247,.138,.187),PETROLE,GRÈS,equerre(u))
            for k in range(n):
                t=q+u*l*((k+.5)/n-.5)
                baie(lot,t+Y*2.311,u,CHENE if i==0 else PETROLE,2.149,
                     lot.r.choice((INDIGO,CIEL,PEAU)),i==1)
                if i==2:
                    coquille(o,t+Y*3.381+v*.214,u,1.127,LAGON)
                if i==0 and k%3==0:
                    banne(o,t+Y*3.982,u,3.167,.981,.563,PRUNE,7)
        o.bloc(p+Y*15.344,(l+.469,.374,.898),BRONZE,LAITON,equerre(u))
        o.bloc(p+Y*15.693,(l+.714,.473,1.136),PETROLE,TUILE,equerre(u))
    # Couverture longitudinale et sheds de ventilation.
    for s in (-1,1):
        o.face([P(x+dx,TOIT+y,z+dz*s) for dx,y,dz in ((-19.873,.164,7.833),
                (19.873,.164,7.833),(19.873,4.454,0.),(-19.873,4.454,0.))],PETROLE,TUILE)
        q=P(x+s*19.873,TOIT+.164,z)
        o.face([q-Z*7.833,q+Z*7.833,q+Y*4.29],SEL,GRÈS)
        for j in range(36):
            a=P(x-19.862+39.724*j/35,TOIT+.181,z+7.833*s)
            o.poutre(a,P(a.x,TOIT+4.477,z),.083,CIEL,TUILE)
    o.bloc(P(x,TOIT+4.518,z),(40.082,.229,.368),BRONZE,LAITON)
    for s in (-1,1):
        a=P(x+s*15.691,TOIT+3.611,z)
        o.bloc(a,(2.374,4.253,2.267),CREME,GRÈS)
        o.bloc(a+Y*2.044,(2.795,.369,2.691),TUF,GRÈS)
        o.bloc(a+Y*2.328,(2.574,.208,2.461),PETROLE,TUILE)
    lot.ajouter()


def cour(g,sol):
    lot=Lot(g,"cour","Pavage")
    o=lot.o
    def solde(x,z):
        return P(x,sol.hauteur(x,z)+.034,z)
    for j in range(24):
        z=3487.391+j*.804
        x=786.653
        for i in range(27):
            b=min(x+(1.45 if i or j%2==0 else .725),824.814)
            if b-x<.041:
                break
            col=lot.r.choice(("958170","af9479","9f8971","b39e89"))
            if j in (0,1,22,23) or i in (0,25):
                col="6c7269"
            o.face([solde(c,d) for c,d in ((x,z),(x,z+.785),(b-.019,z+.785),(b-.019,z))],col,GRÈS)
            x=b
    # Haut mur du couloir étroit. La voie de la carte passe deux mètres au nord.
    lot.bloc(P(818.671,13.787,3503.083),(12.462,3.966,.433),SEL)
    o.bloc(P(818.671,15.791,3503.083),(12.681,.277,.694),TUF,GRÈS)
    for x in (812.626,818.676,824.574):
        lot.bloc(P(x,13.963,3503.09),(.628,4.114,.69),CREME)
        lot.applique(P(x,14.585,3503.46),X)
        o.bloc(P(x,16.055,3503.09),(.856,.207,.939),BRONZE,GRÈS)
    grille(lot,P(823.53,12.021,3505.078),Z,3.798,3.261)
    for s in (-1,1):
        a=solde(800.+s*11.252,3492.88)
        b=solde(800.+s*11.252,3495.471)
        for t in (a,b):
            lot.fut(t-Y*.122,t+Y*1.012,.471,.417,MIEL,BOIS,10)
            for y in (.129,.419,.906):
                disque(o,t+Y*y,Y,.48-.044*y,.085,FERRE,FER,10)
        t=solde(800.+s*12.723,3493.623)
        caisse(lot,t-Y*.133,radial(.34),1.205)
        t=solde(800.+s*8.766,3490.231)
        palme(lot,t-Y*.097,1.522,PETROLE)
        q=solde(800.+s*8.371,3496.822)
        palme(lot,q-Y*.04,1.043,BLEU)
    lot.ajouter()


def ecurie(g,sol):
    """Les stalles sur pente sous une seule nef de charpente ouverte."""
    lot=Lot(g,"ecurie","Écurie")
    o=lot.o
    lot.bloc(P(800.,18.178,3466.982),(29.976,4.822,.331),CHENE,BOIS)
    for s in (-1,1):
        x=800.+s*14.823
        lot.bloc(P(x,16.79,3477.),(.341,7.597,20.341),CHENE,BOIS)
        for z in range(3467,3488,4):
            q=P(x,20.428,z)
            h=sol.hauteur(x,z)-.266
            o.bloc(P(x,(h+20.428)*.5,z),(.46,20.428-h,.471),MIEL,BOIS)
            o.poutre(q,q+X*2.174*s+Y*.681,.24,MIEL,BOIS)
        x=800.+s*8.859
        lot.bloc(P(x,15.219,3487.013),(12.272,4.747,.332),CHENE,BOIS)
        for i in range(-10,11):
            a=x+i*.567
            o.bloc(P(a,15.279,3487.213),(.518,4.692,.122),melange(MIEL,lot.r.uniform(.699,1.067)),BOIS)
            o.bloc(P(a,18.994,3487.036),(.333,2.822,.248),CHENE,BOIS)
        for t in (-1,1):
            o.poutre(P(x+5.584*t,13.663,3487.332),P(x,17.386,3487.332),.238,CHENE,BOIS)
            lot.applique(P(x+t*5.13,16.371,3487.32),X)
        for y in (13.724,17.346):
            o.bloc(P(x,y,3487.312),(12.277,.237,.274),CHENE,BOIS)
        for z in (3470.741,3474.826,3478.862,3482.884,3486.):
            t=x+s*.864
            h=sol.hauteur(t,z)
            for dx in (-4.65,4.65):
                lot.bloc(P(t+dx,(h+20.078)*.5,z),(.261,20.778-h,.286),MIEL,BOIS)
            lot.bloc(P(t,h+.776,z),(9.312,1.878,.157),MIEL,BOIS)
            o.bloc(P(t,h+1.691,z),(9.639,.127,.201),CHENE,BOIS)
            if z<3486.:
                caisse(lot,P(t,h-.499,z+1.89),X,1.172)
        x=800.+s*3.169
        o.bloc(P(x,16.728,3487.24),(.473,7.571,.444),CHENE,BOIS)
        a=P(x,18.716,3487.243)
        o.poutre(a,a+Y*1.418-X*s*2.054,.261,CHENE,BOIS)
        for z in (3472.113,3479.144,3485.014):
            p=P(800.+s*5.012,18.039,z)
            o.poutre(p,p+Y*2.444,.141,CHENE,BOIS)
            lot.applique(p,Z*s)
        a,b=P(800.,24.749,3466.271),P(800.,24.749,3487.964)
        u=X*s*15.348-Y*4.172
        lot.face([a,b,b+u,a+u],PRUNE,TUILE)
        for i in range(25):
            p=a.lerp(b,i/24)
            o.poutre(p,p+u,.107,BRAISE,TUILE)
        o.poutre(a+u,b+u,.312,CHENE,BOIS)
        o.poutre(b,b+u,.282,MIEL,BOIS)
    o.poutre(a,b,.297,BRONZE,LAITON)
    for z in (3466.871,3472.04,3477.,3482.047,3487.124):
        t=P(800.,20.428,z)
        poutres(lot,t,X,29.692,0)
        o.poutre(t,t+Y*4.186,.398,MIEL,BOIS)
        for s in (-1,1):
            o.poutre(t+X*14.849*s,t+Y*4.137,.36,CHENE,BOIS)
        if z in (3466.871,3487.124):
            o.face([t-X*15.,t+Y*4.17,t+X*15.],CHENE,BOIS)
            for s in (-1,1):
                o.poutre(t+Y*3.794+Z*.224,t+Z*.224+X*6.264*s,.197,MIEL,BOIS)
            anneau(o,t+Y*1.656+Z*.256,X,Y,1.058,.113,BRONZE,LAITON,16)
    lot.ajouter()
