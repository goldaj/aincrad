"""Combles du village du sud, coques en bordés et couronnements en ardoise.

Le front des logis est orienté vers v. Les trois types de toit ont des
portées différentes, mais l'enveloppe de contact suit le même profil
que le revêtement, y compris au pied de la quille.
"""
from fabrique_blender import *
from rovia_voiles_plan import TOITS_RONDS,GUET,VOILERIE,RELAIS,FOURNIL,cheminee
from rovia_sylvain import drapeau

BITUME=("385261","383d4b","44434c","543a37")
COUVERTURE=("416675","9c443b","57666b","33586a","496f70","bd6d46")
MELEZE="a56a45"
NOIX="5e3931"
CARMIN="ad3533"
ETAIN="8aa4a9"
CREME="f0d9b1"


def coiffe(i,w,l):
    """Coupe d'une charpente suivant l'axe du pignon."""
    demi=w*.5+.414
    if i in TOITS_RONDS:
        # Au bassin, le bordé rejoint une quille saillante. Les virures
        # remontent d'abord presque verticalement depuis le plat-bord.
        h=min(4.683,demi*.533)
        table=((1.,.0),(.988,.144),(.948,.289),(.899,.412),(.822,.525),
               (.737,.626),(.625,.711),(.511,.788),(.386,.845),(.254,.892),
               (.135,.929),(.068,.955),(.024,1.001),(.0,1.064))
    elif i in GUET:
        h=min(6.145,demi*.93)
        table=((1.,.0),(.739,.157),(.491,.439),(.0,1.))
    else:
        h=min(5.694,demi*.687)
        table=((1.,.0),(.788,.14),(.0,1.))
    return [(x*demi,y*h) for x,y in table]


def toiture(o,c,p,u,w,l,i,teinte,ton,r):
    v=u.cross(Y)
    axes=(u,Y,v)
    coque=i in TOITS_RONDS
    profil=coiffe(i,w,l)
    sommet=profil[-1][1]
    d=l*.5+.516
    couleur=BITUME[i%4] if coque else COUVERTURE[(i*5+i//3)%6]
    mat=BOIS if coque else ARDOISE
    # Parements du pignon, poteaux et extrémités de la panne sablière.
    for s in (-1,1):
        a=p+v*s*(d-.517)
        n=v*s
        e=u*s
        for lot in o,c:
            for j in (-1,1):
                for (x0,y0),(x1,y1) in zip(profil,profil[1:]):
                    a0=a+e*j*x0+Y*y0
                    a1=a+e*j*x1+Y*y1
                    face=[a,a0,a1]
                    if j<0:face.reverse()
                    lot.face(face,teinte,CHAUX)
                    if lot is o and i in (VOILERIE,FOURNIL,RELAIS):
                        o.face([x-n*.069 for x in face[::-1]],CREME,CHAUX)
        if i in (VOILERIE,FOURNIL,RELAIS):
            q=a-n*.154
            o.bloc(q+Y*(sommet*.469),(.158,.941*sommet,.142),ton,BOIS,axes)
            h=sommet*.548
            for j in (-1,1):
                o.poutre(q+u*j*w*.308,q+Y*h,.154,ton,BOIS,.166)
                o.poutre(q+u*j*w*.167,q+Y*sommet*.268,.123,NOIX,BOIS,.148)
            a0=q+Y*sommet*.284-n*.111
            disque(o,a0,n,.418,.113,NOIX,BOIS,20)
            anneau(o,a0-n*.061,u,Y,.373,.027,OR,LAITON,21)
            for k in range(8):
                direct=u*sin(k*pi*.25)+Y*cos(k*pi*.25)
                disque(o,a0-n*.072+direct*.24,n,.051,.035,OR,LAITON,9)
        for j in (-1,1):
            o.bloc(p+u*j*(w*.5-.122)-Y*.04+n*(l*.5+.345),(.225,.247,.892),ton,BOIS,axes)
            # Enrayure radiale des pignons des remises. L'autre famille
            # porte un poinçon et deux décharges.
            b=a+n*.039+e*j*.61
            if coque:
                for k in (3,6,9):
                    x,y=profil[k]
                    o.poutre(b,a+e*(x*j)+Y*y+n*.039,.139,NOIX,BOIS,.164)
            else:
                x,y=profil[-2]
                o.poutre(a+n*.05+e*j*w*.227,a+n*.05+Y*sommet*.706,.168,ton,BOIS,.18)
            o.poutre(a+e*j*(w*.5+.077)+n*.06,a+n*.06+e*j*.265,.226,ton,BOIS,.247)
        o.bloc(a+n*.06+Y*sommet*.495,(.24,sommet,.152),ton,BOIS,axes)
        h=max(1.134,sommet*.447)
        # Oculus cerclé, rayons et éclats de verre teinté.
        q=a+Y*h+n*.186
        rad=min(.816,w*.037)
        for profondeur,taille,col,m in ((0.,1.24,ton,BOIS),(.033,1.08,CREME,BLOC),(.073,1.,"315268",VITRE)):
            disque(o,q+n*profondeur,n,rad*taille,.089,col,m,18)
        for k in range(4):
            main=(e*cos(k*pi/4.)+Y*sin(k*pi/4.))*rad
            o.poutre(q-main+n*.133,q+main+n*.133,.043,ETAIN,FER)
        disque(o,q+n*.156,n,rad*.169,.073,OR,LAITON,10)
    # Le contact suit chaque changement de pente, quelle que soit la
    # quantité de petites lattes ou d'ardoises visible en premier plan.
    for s in (-1,1):
        e=u*s
        b=v*s
        for j,((x0,y0),(x1,y1)) in enumerate(zip(profil,profil[1:])):
            q0=p+e*x0+Y*y0
            q1=p+e*x1+Y*y1
            face=[q0-b*d,q1-b*d,q1+b*d,q0+b*d]
            c.face(face,IVOIRE,PLEIN)
            # Doublage intérieur pour les pièces réellement ouvertes.
            o.face(face[::-1],MELEZE,BOIS)
            nb=1 if coque else max(2,round((q1-q0).length/.438))
            for k in range(nb):
                bas=q0.lerp(q1,k/nb)
                haut=q0.lerp(q1,(k+1)/nb)
                t=(haut-bas).normalized()
                norm=t.cross(b)
                bas+=norm*(.046 if coque else .067)
                haut+=norm*.016
                o.face([bas-b*d,haut-b*d,haut+b*d,bas+b*d],melange(couleur,r.uniform(.812,1.16)),mat)
                o.face([bas-b*d-norm*.061,bas-b*d,bas+b*d,bas+b*d-norm*.061],NOIX,BOIS)
            for k in (-1,1):
                a=b*(k*(d-.047))
                o.poutre(q0+a,q1+a,.197,ton if coque else NOIX,BOIS,.19)
            if coque:
                for k in (-1,1):
                    a=b*(k*d*.654)+norm*.054
                    o.poutre(q0+a,q1+a,.097,ETAIN,FER,.08)
            if i in (VOILERIE,RELAIS,FOURNIL):
                for k in range(-2,3):
                    a=b*(k*l*.194)-norm*.127
                    o.poutre(q0+a,q1+a,.181,NOIX,BOIS,.242)
        o.bloc(p+e*(w*.5+.326)-Y*.014,(.206,.268,d*2+.05),ton,BOIS,axes)
        o.bloc(p+e*(w*.5+.419)+Y*.042,(.079,.083,d*2+.09),OR,LAITON,axes)
    quille=p+Y*sommet
    o.bloc(quille,(.379,.399 if coque else .241,d*2+.531),NOIX,BOIS,axes)
    o.bloc(quille+Y*.172,(.288,.081,d*2+.514),OR if coque else ETAIN,LAITON,axes)
    c.bloc(quille,(.381,.425 if coque else .294,d*2+.531),NOIX,PLEIN,axes)
    for s in (-1,1):
        q=quille+v*s*(d+.099)
        o.fut(q-Y*.192,q+Y*.481,.173,.127,ton,BOIS,8)
        o.boule(q+Y*.51,(.144,.219,.144),OR,LAITON,8)
    if i in GUET or i==VOILERIE:
        q=quille+v*(d-.773)
        o.fut(q,q+Y*2.612,.091,.054,NOIX,BOIS,8)
        drapeau(o,q+Y*2.549,(X+Z*.38).normalized(),(Z-X*.38).normalized(),2.139,.834,CARMIN,.276)
        o.boule(q+Y*2.677,(.124,.142,.124),OR,LAITON,7)
    if not coque:
        # Souche étagée en grès, poteries coiffées et chaperon.
        x,z=cheminee(w,l)
        q=p+u*x+v*z+Y*sommet*.384
        h=sommet*.489+.978
        o.bloc(q+Y*h*.5,(1.128,h,.924),"927365",BLOC,axes)
        c.bloc(q+Y*h*.5,(1.128,h,.924),NOIX,PLEIN,axes)
        for y in (h-.314,h):
            o.bloc(q+Y*y,(1.316,.15,1.131),teinte,BLOC,axes)
        for s in (-1,1):
            a=q+Y*h+u*s*.267
            o.fut(a,a+Y*.534,.219,.151,"ae5b3f",TUILE,10)
            disque(o,a+Y*.532,Y,.209,.154,"7e4933",TUILE,10)
            disque(o,a+Y*.613,Y,.119,.017,"342b2c",PLEIN,10)
