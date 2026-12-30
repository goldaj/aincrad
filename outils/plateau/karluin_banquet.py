"""Les repas du Blink & Brink et la chambre du dessus.

Accorder la priorité au soleil qui traverse les trois baies. Les meubles
longent la salle en laissant à vue les ferronneries de la terrasse.
"""
from karluin_auberge import *
from karluin_tasses import poterie, une_tarte, POTERIE, BEURRE, POMME, LAQUE
from karluin_sculpture import profil

COUVERTS="couverts"
PLATS="faiences"
MÛRES=("732240","a53948","8c2f59","472150","33355e")
FRUITS=("ab3b21","d7391f","eda427","e48926","b94327","d23724","ef8d45","beb446")
FLACONS=("374d47","346460","245169","3f393b","812d46","664837","4a572c")
THE="983b20"
SAPHIR="2f586f"
VERT="386554"
ARGILE="a9593b"
PAPIER="efdbb2"
ÉTAIN="d9c29f"
MARRON="603831"
CENDRE="40303b"
SUIE="271b29"
ACAJOU="693230"
ORGANDI="e5d3b1"
ARGENTERIE="cec6c0"
BROCHE="a78053"
BROCARD="883248"


def bouteille(o,p,r,e=1.,ton=None):
    if ton is None: ton=r.choice(FLACONS)
    forme=[(.0,.072),(.034,.079),(.197,.077),(.271,.061),(.314,.028),(.419,.027)]
    poterie(o,p,[(h*e,w*e) for h,w in forme],ton,ÉMAIL,10)
    disque(o,p+Y*.413*e,Y,.031*e,.041*e,BROCHE,LAITON,10)
    disque(o,p+Y*.446*e,Y,.024*e,.037*e,CHENE,BOIS,9)
    disque(o,p+Y*.146*e,Y,.081*e,.114*e,r.choice((ÉTAIN,PAPIER,NACRE)),GRÈS,10)
    disque(o,p+Y*.119*e,Y,.082*e,.012*e,ton,ÉMAIL,10)


def verre(o,p,t):
    disque(o,p+Y*.009,Y,.065,.016,ARGENTERIE,FER,13)
    disque(o,p+Y*.061,Y,.012,.104,ARGENTERIE,FER,9)
    poterie(o,p,[(.092,.014),(.12,.052),(.158,.068),(.224,.077),(.224,.071),(.174,.062)],t,ÉMAIL,14)
    disque(o,p+Y*.201,Y,.072,.005,PAVOT,ÉMAIL,14)
    anneau(o,p+Y*.221,X,Z,.075,.006,REFLET,LAITON,13)


def repas(o,d,c,p,u,l,e,r,haut=.792,ton=ACAJOU):
    v=u.cross(Y)
    q=p+Y*haut
    bloc(o,c,q-Y*.072,(l,.139,e),ton,BOIS,u,.037)
    for i in range(5):
        d.bloc(q+Y*.003+v*(i-2)*e/5.,(l-.039,.026,e/5.-.006),melange(ton,r.uniform(.894,1.173)),BOIS,equerre(u))
    for k in (-1,1):
        a=p+u*k*(l*.5-.169)
        t=a+Y*.268
        o.bloc(t,(.103,.116,e-.197),MARRON,BOIS,equerre(u))
        for s in (-1,1):
            t=a+v*(e*.5-.163)*s
            o.bloc(t+Y*haut*.5,(.126,haut-.074,.128),ton,BOIS,equerre(u))
            disque(d,t+Y*.068,Y,.101,.102,BROCHE,LAITON,8)
            d.poutre(t+Y*(haut-.411),t+Y*(haut-.126)-u*k*.282,.073,CHENE,BOIS)
        d.bloc(q-Y*.097+v*k*(e*.5-.015),(l-.048,.033,.031),BOUTON,LAITON,equerre(u))
        c.bloc(a+Y*.371,(.142,.741,e-.19),PIERRE,PLEIN,equerre(u))
    o.bloc(p+Y*.268,(l-.218,.11,.092),ton,BOIS,equerre(u))
    return q+Y*.017


def brioches(o,p,r,nb):
    for i in range(nb):
        a=radial(tau*(i+.1)/nb)
        q=p+Y*.043+a*.119
        o.boule(q,(.092,.073,.089),r.choice(("cb7633","cb8944","d87327","e89738")),ÉMAIL,8,4)
        for k in (-1,1):
            o.poutre(q-X*.039+Y*.069+Z*k*.02,q+X*.043+Y*.064+Z*k*.02,.008,"f9d27f",GRÈS)


def pommes(o,p,r):
    plat(o,p,.276,BLEU_PAON,OR,18)
    for h,n in enumerate((7,4,1)):
        for i in range(n):
            t=p+radial(tau*i/n+h*.511)*(.174-.081*h)+Y*(.109+.116*h)
            o.boule(t,(.084,.078,.073),r.choice(FRUITS),ÉMAIL,7,5)
            o.poutre(t+Y*.057,t+Y*.12+Z*.018,.011,MARRON,BOIS)
            if i%2: o.boule(t+Y*.086+X*.018,(.053,.009,.021),SAUGE,BLOC,5,3)


def tabler(g,i):
    r=Random(550981+i)
    n="Repas%d"%i
    o=motif(g,COUVERTS,n)
    c=g.contact(COUVERTS,n)
    d=motif(g,PLATS,"Plat%d"%i)
    u,v=X,Z
    nb=2 if i in (0,1) else 3
    l=nb*1.013
    e=1.479
    q=repas(o,d,c,ZERO,u,l,e,r)
    ton=(GRENAT,BLEU_PAON,SAPHIR,VERT)[i]
    o.bloc(q,(l+.039,.017,.441),ton,BLOC)
    for k in (-1,1):
        t=q+u*k*(l*.5+.013)
        d.bloc(t-Y*.182,(.024,.391,.44),ton,BLOC)
        d.bloc(t-Y*.327,(.027,.023,.451),REFLET,GRÈS)
        d.bloc(q+Y*.008+v*k*.171,(l,.011,.036),REFLET,GRÈS)
        for j in range(nb):
            a=u*(j-(nb-1)*.5)*1.01
            t=q+v*(.456*k)+a
            z=(v*k+u*r.uniform(-.082,.082)).normalized()
            chaise(o,d,c,a+v*k*r.uniform(.989,1.102),Y.cross(z),NOYER,ton,False)
            d.bloc(t-Y*.009,(.677,.026,.434),ORGANDI,BLOC)
            plat(d,t+Y*.007,.182,ORGANDI,ton,18)
            if not (j==1 and k==1):
                d.boule(t+Y*.043,(.123,.042,.105),BEURRE,ÉMAIL,8,4)
                for f in range(7):
                    q0=t+radial(tau*f/7.)*.082+Y*.076
                    d.boule(q0,(.046,.031,.033),r.choice(FRUITS),ÉMAIL,6,3)
            for s in (-1,1):
                t0=t+u*s*.241+Y*.017
                d.bloc(t0,(.021,.014,.268),ARGENTERIE,FER)
                d.bloc(t0+v*k*.09,(.032,.017,.112),CENDRE,BOIS)
                if s==1: d.boule(t0-v*k*.114,(.041,.012,.062),ARGENTERIE,FER,9,3)
            verre(d,t+u*.36-v*k*.156,ton)
    t=q+Y*.012
    if i==0: pommes(d,t,r)
    elif i==1:
        plat(d,t,.228,PAPIER,OR,16)
        brioches(d,t+Y*.021,r,4)
    else:
        plat(d,t,.244,ORGANDI,OR,18)
        une_tarte(d,t+Y*.022,r,.218,r.choice(MÛRES))
    for s in (-1,1):
        t=q+X*s*(l*.5-.189)+Y*.011
        if s>0: bougie(d,t,1.171,ORGANDI)
        else: bouteille(d,t,r)
    g.ajouter(COUVERTS,o,c)
    g.ajouter(PLATS,d)


def buffet(o,d,c,r,p,u,l,h,nb=3):
    v=u.cross(Y)
    bloc(o,c,p+Y*.472,(l,.893,.636),NOYER,BOIS,u,.031)
    o.bloc(p+Y*.943,(l+.094,.102,.727),CHATAIGNE,BOIS,equerre(u))
    c.bloc(p+Y*(h+.918)*.5,(l,h-.889,.573),PIERRE,PLEIN,equerre(u))
    o.bloc(p+Y*h*.5-v*.268,(l,h,.097),CENDRE,BOIS,equerre(u))
    for k in range(nb+1):
        a=u*l*(k/nb-.5)
        o.bloc(p+a+Y*h*.5,(.113,h,.628),ACAJOU,BOIS,equerre(u))
        for y in (.129,.861,h-.186):
            d.bloc(p+a+v*.328+Y*y,(.136,.069,.04),BROCHE,LAITON,equerre(u))
        if k==nb: continue
        q=p+a+u*(l/nb*.5)+Y*.479+v*.327
        assise(o,q,(l/nb-.162,.713,.067),PANNEAUX[k%5],BOIS,u,.034)
        d.bloc(q+v*.046,(l/nb-.287,.598,.033),VERNIS,BOIS,equerre(u))
        disque(d,q+v*.091,v,.086,.073,BRONZE,LAITON,10)
        anneau(d,q+v*.127-Y*.046,u,Y,.071,.016,BOUTON,LAITON,13)
    n=max(1,int((h-.996)/.471))
    pas=(h-.978)/n
    for j in range(n):
        q=p+Y*(.994+j*pas)
        if j: o.bloc(q-Y*.043,(l,.086,.576),SOUTIEN_BAS,BOIS,equerre(u))
        d.bloc(q-Y*.023+v*.313,(l,.029,.039),REFLET,FER,equerre(u))
        for k in range(nb):
            w=l/nb
            t=q+u*l*((k+.5)/nb-.5)
            if j==0 and k%3==0:
                verseuse(d,t+u*w*.191+v*.076,u,.947,r.choice(POTERIE))
                tasse(d,t-u*w*.237,v,ORGANDI)
            elif (j+k)%3==1:
                for s in (-1,1):
                    t0=t+u*s*w*.207
                    for i in range(5):
                        disque(d,t0+Y*(.026+i*.049),Y,min(.161,w*.173),.048,ORGANDI,ÉMAIL,16)
                        anneau(d,t0+Y*(.041+i*.049),X,Z,min(.161,w*.173),.006,BRONZE,LAITON,13)
            else:
                m=max(1,int((w-.167)/.183))
                for i in range(m):
                    if r.random()<.196: continue
                    a=t+u*(w-.144)*((i+.5)/m-.5)+v*r.uniform(-.041,.173)
                    bouteille(d,a,r,min((pas-.13)/.463,r.uniform(.79,1.121)))
    assise(o,p+Y*h,(l+.171,.141,.724),NOYER,BOIS,u,.037)
    frise(d,p+Y*(h-.086)+v*.369,u,v,l+.146,.149,REFLET,CANARD,11)


SOUTIEN_BAS="815039"


def cave(g,o,d,c,r):
    # La sous-face descend de 4,84 m en 12,27 m. Les casiers sont plus
    # courts de palier en palier et la grappe des clefs marque le départ.
    for i,(x,l,h) in enumerate(((332.686,2.528,3.396),(335.417,2.527,2.358),(337.711,1.81,1.587))):
        q=lieu(x,TABLE+.028,-5.216)
        buffet(o,d,c,r,q,X,l,h,2 if i==2 else 3)
        if i==0:
            pot(d,q+Y*(h+.083),.199,.263,GRENAT,True,10)
            gerbe(d,q+Y*(h+.299),r,.694,True,NIDS,9)
        t=q+Z*.436+Y*(h-.123)
        lanterne(d,t+Z*.112-Y*.237,X,.817,COUCHER[i])
        g.eclairer(t+Z*.459-Y*.213,COUCHER[i],4.416,1.537,.036)
    t0=lieu(339.648,TABLE+.04,-5.001)
    caisse(o,t0,(1.533,.741,.966),X,True,NOYER)
    c.bloc(t0+Y*.374,(1.521,.783,.949),PIERRE)
    for k in range(3):
        q=lieu(340.772+.517*k,TABLE+.026,-5.196)
        pot(o,q,.219,.364,FLACONS[k],True)
        gerbe(d,q+Y*.317,r,.86,True,HOUBLON)
        c.bloc(q+Y*.147,(.414,.387,.437),PIERRE)
    q=lieu(343.783,TABLE+.026,-5.141)
    colonne(o,c,q,.289,1.023,MURS[2],False,10,True)
    assise(o,q+Y*1.024,(.898,.123,.827),NOYER,BOIS)
    lanterne(d,q+Y*1.312,X,1.163,LUMIERE)
    g.eclairer(q+Y*1.391+Z*.141,LUMIERE,5.279,1.879)
    t=lieu(331.213,TABLE+.021,-6.844)
    plaque(o,d,t,Z,-X,1.842,2.417,1)


def plaque(o,d,p,u,v,l,h,k):
    t=p+v*.087+Y*2.087
    o.bloc(t,(l,h,.128),PANNEAUX[k%6],BOIS,equerre(u))
    o.bloc(t+v*.068,(l-.223,h-.261,.052),CANARD if k else GRENAT,BLOC,equerre(u))
    for s in (-1,1):
        d.bloc(t+v*.118+Y*s*(h*.5-.116),(l-.111,.063,.071),BRONZE,LAITON,equerre(u))
        d.bloc(t+v*.118+u*s*(l*.5-.103),(.067,h-.121,.071),BRONZE,LAITON,equerre(u))
    q=t+v*.144+Y*.16
    e=min(l,h)*.279
    for i in range(16):
        a=tau*i/16.
        radial0=u*cos(a)+Y*sin(a)
        d.poutre(q+radial0*.139,q+radial0*e*(.89 if i%2 else 1.142),.041,REFLET,LAITON)
    anneau(o,q,u,Y,e*.811,.031,OR_PALE,LAITON,32)
    rosace(d,q+v*.037,u,Y,e*.461,PAPIER,ÉMAIL,7,BRONZE)
    frise(d,t+v*.141-Y*(h*.5-.346),u,v,l-.303,.212,REFLET,NOYER,9)


def cheminee_basse(g,o,d,c,r,p,u):
    v=u.cross(Y)
    t=p+v*.154
    mur(o,c,t,u,3.719,4.647,1.112,BASALTE,11,.184,r)
    q=t+v*.694
    o.bloc(q+Y*.856,(2.461,1.664,.369),SUIE,BLOC,equerre(u))
    disque(o,q+Y*1.173+v*.131,v,1.183,.108,"180e16",BLOC,24)
    cintre(o,q+Y*1.147+v*.428,u,v,1.196,1.103,.326,.577,CALADES[6],GRÈS,17,claveaux=True,cle=.128)
    assise(o,q+Y*.123+v*.482,(3.968,.277,1.714),SOCLE,GRÈS,u,.066)
    c.bloc(q+Y*.183+v*.492,(3.953,.423,1.687),PIERRE,PLEIN,equerre(u))
    for s in (-1,1):
        a=q+u*s*1.376+v*.457
        bloc(o,c,a+Y*.661,(.397,1.182,.581),LUNE,BLOC,u,.049)
        colonne(o,c,a+u*s*.271+v*.302,.164,2.799,CALADES[4],False,12,True)
        a=q+u*s*.846+v*.962
        d.poutre(a+Y*.287,a+Y*.81,.067,MÉTAL,FER)
        d.boule(a+Y*.833,(.077,.072,.077),BOUTON,LAITON,10,5)
    c.bloc(q+Y*1.067+v*.436,(2.874,2.111,.773),PIERRE,PLEIN,equerre(u))
    assise(o,q+Y*2.813+v*.243,(4.189,.23,1.474),CALADES[5],GRÈS,u,.073)
    frise(d,q+Y*2.786+v*.984,u,v,4.064,.174,REFLET,CARMIN,19)
    for k in (-1,1):
        t=q+Y*2.943+u*1.493*k+v*.69
        pot(d,t,.189,.37,PÉTROLE_FONCÉ,True,13)
        gerbe(d,t+Y*.331,r,1.07,True,NIDS)
        for i in range(3): bougie(d,q+u*(.779+.21*i)*k+Y*2.963+v*.63,.917+.213*sin(i*1.7),PAPIER)
    a=q+Y*3.443+v*.146
    disque(o,a,v,.721,.137,BRONZE,LAITON,19)
    disque(o,a+v*.092,v,.66,.097,PORPHYRE,BOIS,24)
    rosace(d,a+v*.151,u,Y,.587,REFLET,ÉMAIL,9,ORGANDI)
    # Le feu reste dans l'âtre en dehors du gabarit de marche.
    t=q+v*.547+Y*.343
    for i in range(8):
        a=t+Y*(i*.024)+v*.228*cos(i*2.47)+u*.234*sin(i*3.)
        b=(u+v*(.69*cos(i*2.33))+Y*(.174*sin(i))).normalized()
        disque(o,a,b,.084,1.289,melange(SUIE,.933+.314*r.random()),BOIS,9)
        disque(d,a+b*.646,b,.077,.029,"fa7934",FEU,9)
    for i in range(18):
        x=r.uniform(-.761,.761)
        t0=t+Y*.054+u*x+v*r.uniform(-.192,.243)
        h=r.uniform(.58,1.137)*(1.-.556*abs(x))
        points=[t0,t0+Y*h*.312+u*.077,t0+Y*h*.751-u*.063,t0+Y*h+u*.132]
        d.courbe(points,(.064,.111,.057,.003),r.choice(("f54d15","ff8929","ffce53","ef3a14")),FEU,6)
    for i in range(3):
        q0=q+v*.961+Y*(.373+i*.127)
        d.poutre(q0-u*.854,q0+u*.854,.036,FER_NOIR,FER)
    g.eclairer(t+v*.694+Y*.83,"ff8628",7.133,3.189,.133)


BASALTE="675468"
PÉTROLE_FONCÉ="296675"


def cuisine(g,o,d,c,r):
    a=lieu(337.989,TABLE+.034,7.468)
    cheminee_basse(g,o,d,c,r,a,-X)
    buffet(o,d,c,r,lieu(330.863,TABLE+.028,7.853),-X,7.148,3.791,6)
    b=lieu(331.331,TABLE+.039,4.114)
    bloc(o,c,b+Y*.519,(7.151,1.061,.984),NOYER,BOIS)
    assise(o,b+Y*1.139,(7.492,.193,1.262),CHATAIGNE,BOIS,X,.053)
    c.bloc(b+Y*1.127,(7.477,.199,1.247),PIERRE)
    for k in range(8):
        q=b+X*(k-3.5)*.873-Z*.526+Y*.572
        o.bloc(q,(.791,.769,.084),CANARD if k%2 else BLEU_PAON,BOIS)
        for s in (-1,1):
            t=q+Z*(-.048)+X*.393*s
            d.bloc(t,(.043,.796,.064),BOUTON,LAITON)
        rosace(d,q-Z*.061,-X,Y,.22,NACRE,ÉMAIL,7,BRONZE)
    for y in (.199,1.159): frise(d,b+Y*y-Z*(.643 if y>1. else .576),-X,-Z,7.117,.116,REFLET,GRENAT,33)
    for x in (-2.174,-.91,.598,1.763,2.971):
        p=b+X*x-Z*1.011
        disque(o,p+Y*.363,Y,.063,.723,MARRON,BOIS,12)
        disque(o,p+Y*.047,Y,.271,.093,BRONZE,LAITON,11)
        disque(o,p+Y*.726,Y,.278,.092,SUIE,BOIS,15)
        disque(o,p+Y*.794,Y,.276,.071,BROCARD,GRÈS,18)
        anneau(d,p+Y*.328,X,Z,.241,.021,BRONZE,LAITON,17)
        disque(c,p+Y*.399,Y,.271,.849,PIERRE,PLEIN,10)
    q=b+Y*1.241
    for i in (-3,-2,-1,0,1,2,3):
        t=q+X*i*1.003
        if i==3 or i==-1: pommes(d,t,r)
        if i==-2:
            plat(d,t,.253,ORGANDI)
            brioches(d,t+Y*.026,r,5)
        if i==0:
            pot(o,t,.147,.297,SAPHIR,True,10)
            gerbe(d,t+Y*.281,r,1.214,True,NIDS,18)
        if i==2:
            verseuse(d,t,X,1.237,LAQUE)
            for s in (-1,1): tasse(d,t+X*s*.293,X*s,LUNE)
        if i==1 or i==-3:
            bouteille(d,t,r,1.174)
            for k in range(3): verre(d,t+X*(k-1)*.201-Z*.246,ORGANDI)
        if i%2: bougie(d,t+X*.42+Z*.298,1.31)
    for k in range(-2,3):
        t=q+X*k*1.487+Y*2.157
        baladeuse(g,o,d,t,Z,1.129,LUMIERE,1.189,4.469,1.019)
    for j in range(3):
        t=lieu(342.483+j*1.293,TABLE+.021,7.439)
        baril(o,t,1.679,.56,16,False,PANNEAUX[j])
        c.bloc(t+Y*.831,(1.133,1.687,1.141),PIERRE)
        for i in range(4): bouteille(d,t+Y*1.684+radial(i*2.388)*.31,r,.924)
    t=lieu(344.093,TABLE+.038,5.677)
    haut=repas(o,d,c,t,X,2.978,1.124,r,1.043)
    for i in range(3):
        q=haut+X*(i-1)*.932
        plat(d,q,.279,ORGANDI,GRENAT)
        if i==1: brioches(d,q+Y*.019,r,7)
        else: une_tarte(d,q+Y*.023,r,.224,r.choice(MÛRES))
        if i==0: bouteille(d,q-X*.391,r,1.186)
        if i>0: bougie(d,q+X*.426,1.26)


def chandelier(g,o,d,p,h,k):
    # La suspension arrive sur la solive. Les petites bouches de lumière
    # suivent le cercle au lieu de s'allumer au niveau du plancher.
    t=p+Y*h
    w=.636 if k else .831
    n=7 if k else 9
    anneau(o,t,X,Z,w,.066,BRONZE,LAITON,34)
    anneau(o,t-Y*.151,X,Z,w,.031,MÉTAL,FER,34)
    disque(o,t,Y,.151,.687,NOYER,BOIS,10)
    disque(o,t-Y*.417,Y,.136,.172,REFLET,LAITON,14)
    b=p+Y*(4.472 if k else 4.197)
    o.poutre(b,t,.057,FER_BRUNI,FER)
    for i in range(n):
        u=radial(tau*i/n)
        q=t+u*w
        if i%2==0:
            o.poutre(q,b,.028,BRONZE,LAITON)
        disque(d,q,Y,.033,.39,BRONZE,LAITON,8)
        bougie(d,q+Y*.151,.773,ORGANDI)
        d.boule(q-Y*.229,(.066,.084,.067),GRENAT,ÉMAIL,7,5)
    g.eclairer(t-Y*.091,"ffbc69",7.539,2.273,.041)


def salle(g,o,d,c,r):
    cave(g,o,d,c,r)
    cuisine(g,o,d,c,r)
    for i,x,z,a in [(0,324.546,3.682,.108),(2,338.686,3.121,-.099),
                    (3,342.729,-3.143,.079),(1,328.411,-3.317,-.137),
                    (2,333.414,-3.107,.018),(1,324.241,-3.447,.054),
                    (0,343.891,2.869,-.056),(1,324.277,7.004,-.196)]:
        t=lieu(x,TABLE+.026,z)
        g.pose(COUVERTS,"Repas%d"%i,t,a)
        g.pose(PLATS,"Plat%d"%i,t,a,1.,78)
    for i,(x,z) in enumerate(((326.391,-2.131),(334.416,-2.318),(342.13,-2.279),
                              (326.391,2.384),(338.238,1.479),(345.731,3.971))):
        chandelier(g,o,d,lieu(x,TABLE,z),3.161+i*.026,0)
    for k in (-1,1):
        plaque(o,d,lieu(346.499,TABLE,4.611*k),Z,-X,1.778,2.271,int(k>0))
        if k<0: continue
        q=lieu(345.79,TABLE+.021,2.214*k)
        pot(o,q,.417,.828,LAQUE,True,16)
        gerbe(d,q+Y*.733,r,2.461,True,NIDS,29)
        c.bloc(q+Y*.382,(.772,.881,.767),PIERRE)
    for x,z in [(329.261,-7.856),(322.291,7.68),(323.41,-7.733)]:
        q=lieu(x,TABLE+.017,z)
        pot(o,q,.454,.779,FLACONS[2],True,17)
        gerbe(d,q+Y*.727,r,3.243,True,HOUBLON,26)
        c.bloc(q+Y*.391,(.861,.787,.817),PIERRE)


def construire(racine,nom):
    g=Fabrique(nom,"karluin",racine)
    r=Random(550431)
    for i in range(4): tabler(g,i)
    cle="banquet"
    o,c=paire(g,cle,"Banquet")
    d=g.lot(cle,"ProcheBanquet")
    salle(g,o,d,c,r)
    g.ajouter(cle,o,d,c)
    g.finir(lieu(CENTRE,TABLE+1.567),21.,appuis=[COUVERTS])
