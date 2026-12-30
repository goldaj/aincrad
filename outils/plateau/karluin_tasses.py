"""Objets à portée de main du café et des terrasses du 005.

Le plan de table est la référence pour les pieds des récipients. Les profils
sont décrits du pied au buvant puis, au besoin, dans le sens du retour.
"""
from karluin_corons import *

MOKA="4e2c29"
CAFE="301d23"
PORCELAINE="ffedcd"
LAQUE="308083"
CRÈME="ffe2ac"
CANNELLE="b3582c"
CROÛTE="d27a3c"
BEURRE="fbc173"
CONFITURE="b92d3c"
POMME="a71823"
POTERIE=("538d86","f2e3bf","9c352f","e19e46","b56735","51769b")


def poterie(o,p,niveaux,teinte,mat=ÉMAIL,n=16):
    for (h,r),(y,l) in zip(niveaux,niveaux[1:]):
        if abs(h-y)>.0005:
            o.fut(p+Y*h,p+Y*y,r,l,teinte,mat,n,cap=False)
        else:
            for j in range(n):
                u=radial(j*tau/n)
                v=radial((j+1)*tau/n)
                o.face([p+u*r+Y*h,p+v*r+Y*h,p+v*l+Y*y,p+u*l+Y*y],teinte,mat)


def plat(o,p,ray,teinte=PORCELAINE,filet=OR,n=22):
    # L'assiette garde son fond lorsque l'on en retire les produits.
    disque(o,p+Y*.006,Y,ray*.596,.012,teinte,ÉMAIL,n)
    poterie(o,p,[(.004,ray*.53),(.02,ray*.94),(.028,ray),(.037,ray*.98),
                 (.031,ray*.86),(.014,ray*.58)],teinte,ÉMAIL,n)
    disque(o,p+Y*.012,Y,ray*.595,.006,teinte,ÉMAIL,n)
    anneau(o,p+Y*.034,X,Z,ray*.927,.0039,filet,LAITON,n)


def tasse(o,p,u=X,teinte=PORCELAINE,creme=False):
    v=u.cross(Y)
    plat(o,p,.149,teinte,n=16)
    q=p+Y*.015
    disque(o,q+Y*.009,Y,.044,.019,teinte,ÉMAIL,16)
    poterie(o,q,[(.011,.039),(.026,.062),(.048,.074),(.108,.083),(.129,.085),
                 (.131,.078),(.117,.075)],teinte)
    anneau(o,q+Y*.129,X,Z,.083,.005,OR,LAITON,18)
    anneau(o,q+Y*.107,X,Z,.082,.004,NICKEL,ÉMAIL,18)
    anneau(o,q+u*.083+Y*.078,u,Y,.042,.0085,teinte,ÉMAIL,13,-pi*.642,pi*.595,.034)
    disque(o,q+Y*.114,Y,.078,.01,CANNELLE if creme else CAFE,ÉMAIL,22)
    if creme:
        for i in range(-2,3):
            o.boule(q+Y*.12+v*i*.018,(.013,.0024,.031-.003*abs(i)),CRÈME,ÉMAIL,8,2)
    else:
        anneau(o,q+Y*.1185,X,Z,.072,.0023,CANNELLE,ÉMAIL,16)
    a=p-u*.066+Y*.032+v*.097
    o.poutre(a,a+u*.195+Y*.016,.006,BRONZE,LAITON,.011)
    o.boule(a,(.027,.007,.018),CHANT,LAITON,9,3)


def verseuse(o,p,u=X,e=1.,ton=LAQUE):
    poterie(o,p,[(y*e,r*e) for y,r in ((.0,.084),(.042,.126),(.091,.141),
                (.154,.132),(.223,.096),(.248,.085),(.272,.096),(.28,.071))],ton)
    for h,l in [(.063,.134),(.201,.112),(.269,.094),(.286,.082)]:
        anneau(o,p+Y*h*e,X,Z,l*e,.0061*e,CHANT,LAITON,18)
    o.boule(p+Y*.278*e,(.094*e,.035*e,.094*e),ton,ÉMAIL,14,4)
    o.boule(p+Y*.323*e,(.023*e,.023*e,.023*e),BRONZE,LAITON,9,4)
    anneau(o,p+u*.132*e+Y*.15*e,u,Y,.079*e,.0165*e,BRONZE,LAITON,
           14,-.663*pi,.641*pi,.093*e)
    ps=[p+(Y*h-u*l)*e for l,h in [(.113,.091),(.162,.11),(.181,.157),(.213,.231),(.253,.254)]]
    o.courbe(ps,[n*e for n in (.05,.044,.03,.021,.027)],ton,ÉMAIL,9)
    disque(o,ps[-1],(ps[-1]-ps[-2]).normalized(),.025*e,.005*e,BRONZE,LAITON,10)
    disque(o,ps[-1]+(ps[-1]-ps[-2]).normalized()*.004*e,
           (ps[-1]-ps[-2]).normalized(),.019*e,.003*e,MOKA,TERRE,10)


def une_tarte(o,p,r,t=.19,fruit=CONFITURE):
    disque(o,p+Y*.036,Y,t,.065,CROÛTE,TERRE,19)
    disque(o,p+Y*.069,Y,t*.913,.009,fruit,ÉMAIL,21)
    anneau(o,p+Y*.056,X,Z,t*.929,t*.096,BEURRE,TERRE,19)
    for j in range(12):
        a=tau*j/12.
        q=p+Y*.077+radial(a)*t*.681
        o.boule(q,(t*.164,t*.151,t*.166),r.choice([POMME,fruit,fruit]),FRUIT,7,3)
        if j%2==0:
            b=p+Y*.083+radial(a)*t*.374
            o.boule(b,(.03,.026,.03),PORCELAINE,TERRE,7,3)
    o.boule(p+Y*.106,(.046,.043,.046),fruit,FRUIT,9,4)
    for k in (-1,1):
        feuille(o,p+Y*.142,X*k*.074+Y*.038,Z*.046,"68a047",14.)


def croissant(o,p,u,r,e=1.):
    v=u.cross(Y)
    for k in range(-4,5):
        h=.027+.04*cos(k*.328)
        q=p+(u*(.038*k)+v*(.008*k*k-.081)+Y*h)*e
        a=(u+v*k*.378).normalized()
        o.fut(q-a*.036*e,q+a*.033*e,h*e*.926,h*e,
              melange(CROÛTE,r.uniform(.81,1.161)),TERRE,9)
        o.fut(q-a*.027*e,q-a*.018*e,h*e*.994,h*e*1.013,BEURRE,TERRE,9)


def bougie(o,p,e=1.,couleur=PORCELAINE):
    disque(o,p+Y*.019*e,Y,.124*e,.037*e,BRONZE,LAITON,13)
    disque(o,p+Y*.122*e,Y,.068*e,.203*e,couleur,TERRE,11)
    disque(o,p+Y*.241*e,Y,.006*e,.044*e,CHOCOLAT,BOIS,6)
    o.fut(p+Y*.254*e,p+Y*.38*e,.033*e,.003*e,"ffbc48",FEU,7)


def chaise(o,d,c,p,u,ton=CHATAIGNE,tissu=PETROLE,fer=False):
    """Le dossier est du côté +v, les pieds sont légèrement ouverts."""
    v=u.cross(Y)
    mat=FER if fer else BOIS
    w=.032 if fer else .057
    assise(o,p+Y*.446,(.483,.075,.446),ton,mat,u,.024)
    assise(o,p+Y*.501,(.455,.058,.427),tissu,ÉTOFFE,u,.021)
    for i in (-1,1):
        for j in (-1,1):
            t=p+u*i*.181+v*j*.169
            o.poutre(t+u*i*.023+v*j*.035,t+Y*.473,w,ton,mat)
            disque(d,t+u*i*.023+v*j*.035+Y*.028,Y,w*.828,.059,BRONZE,LAITON,8)
        q=p+u*i*.203+v*.195
        o.poutre(q+Y*.39,q+Y*.972+v*.062,w,ton,mat)
        o.boule(q+Y*.995+v*.064,(w*.689,w*.833,w*.689),OR,LAITON,8,3)
        q2=p+u*i*.195+Y*.172
        o.poutre(q2+v*.196,q2-v*.196,w*.68,ton,mat)
    for y in (.844,.931):
        o.bloc(p+Y*y+v*(.195+.055*(y-.39)/.56),(.424,.082,.042),ton,mat,equerre(u))
    t=p+Y*.711+v*.231
    if fer:
        anneau(d,t,u,Y,.103,.015,BRONZE,LAITON,12)
        for k in (-1,0,1):
            d.poutre(t+u*.101*k-Y*.223,t+u*.101*k+Y*.128,.016,ton,mat)
    else:
        for k in (-1,0,1):
            d.poutre(t+u*.097*k-Y*.225-v*.037,t+u*.097*k+Y*.129+v*.014,.031,ton,mat,.056)
    rosace(d,p+Y*.875+v*.281,u,Y,.069,OR,ÉMAIL,5)
    if c:
        c.bloc(p+Y*.251,(.477,.508,.47),PIERRE,PLEIN,equerre(u))
        c.bloc(p+Y*.718+v*.229,(.464,.498,.102),PIERRE,PLEIN,equerre(u))


def gueridon(o,d,c,p,u,r,ton=MOKA,tissu=LAQUE,fer=False,
             chaises=(-X,X),gourmand=True):
    """Plateau de noyer ou de fonte sur un pied à quatre volutes."""
    v=u.cross(Y)
    q=p+Y*.788
    mat=FER if fer else BOIS
    disque(o,q-Y*.034,Y,.566,.069,ton,mat,28)
    disque(o,q-Y*.011,Y,.579,.014,OR,LAITON,28)
    disque(o,q,Y,.535,.01,melange(ton,1.496),mat,28)
    anneau(d,q+Y*.007,X,Z,.471,.005,tissu,ÉMAIL,28)
    for l,h,ry in [(.027,.051,.262),(.347,.629,.054),(.627,.083,.108),(.685,.09,.156)]:
        disque(o,p+Y*l,Y,ry,h,ton,mat,12)
    for l,ry in [(.031,.28),(.162,.067),(.573,.074),(.674,.143)]:
        disque(d,p+Y*l,Y,ry,.031,CHANT,LAITON,12)
    for a in (u,v,-u,-v):
        d.courbe([p+Y*h+a*s for h,s in ((.303,.039),(.219,.062),(.135,.167),(.102,.294),(.009,.347))],
                 .03,ton,mat,7)
        o.poutre(p+Y*.518,p+Y*.728+a*.321,.044,ton,mat)
    if c:
        disque(c,p+Y*.376,Y,.163,.742,PIERRE,PLEIN,8)
        disque(c,q-Y*.041,Y,.569,.103,PIERRE,PLEIN,12)
    for w in chaises:
        chaise(o,d,c,p+w*r.uniform(.795,.916),Y.cross(w),ton,tissu,fer)
    if not gourmand: return
    q+=Y*.009
    tasse(d,q+u*.334,v,tissu,True)
    tasse(d,q-u*.334,-v,PORCELAINE,False)
    if r.random()<.54: verseuse(d,q+v*.268,v,1.03,tissu)
    else:
        pot(d,q+v*.361,.101,.184,tissu,True)
        gerbe(d,q+v*.361+Y*.17,r,.515,True,HOUBLON,8)
    a=q-v*.179
    plat(d,a,.213,PORCELAINE)
    if r.random()<.56: une_tarte(d,a+Y*.016,r,.173)
    else: croissant(d,a+Y*.017,u,r,1.043)
