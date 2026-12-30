"""Murs percés en maçonnerie, fenêtres traversantes et vantaux sur leurs gonds."""
from rovia_ogives import *

NOYER="613638"
TOILE_ROUGE="9e2f38"
ACAJOU_CHAUD="995444"


def mur_perce(o,c,p,u,largeur,haut,epaisseur,baies=(),ton=ALBATRE,mat=CHAUX):
    """Trancher au droit des tableaux. Les retours des ouvertures ont de l'épaisseur.

    p est le milieu du mur au pied. Par ouverture, donner l'abscisse le
    long de u, la largeur libre, l'allège puis la cote haute dans le mur.
    """
    axes=equerre(u)
    l,r=-largeur*.5,largeur*.5
    trous=[(x-w*.5,x+w*.5,max(.0,b),min(haut,h)) for x,w,b,h in baies
           if b<haut and h>0 and w>.0 and x-w*.5<r and x+w*.5>l]
    coupes=sorted(set([l,r]+[a for rect in trous for a in rect[:2] if l<a<r]))

    def pan(a,b,h0,h1):
        if h1-h0<.0005 or b-a<.0005:return
        q=p+u*((a+b)*.5)+Y*((h0+h1)*.5)
        taille=(b-a,h1-h0,epaisseur)
        o.bloc(q,taille,ton,mat,axes)
        if c is not None:c.bloc(q,taille,NACRE,PLEIN,axes)

    for a,b in zip(coupes,coupes[1:]):
        z=.0
        for bas,sommet in sorted((h0,h1) for x1,x2,h0,h1 in trous if x1<(a+b)*.5<x2):
            pan(a,b,z,bas)
            z=max(z,sommet)
        pan(a,b,z,haut)


def battant(o,c,p,gauche,largeur,h,degre,ep=.178,teinte=ACAJOU_CHAUD):
    """Charnière en p. gauche est l'axe du vantail vers la serrure à l'arrêt."""
    v0=gauche.cross(Y)
    u=cos(degre)*gauche+sin(degre)*v0
    v=u.cross(Y)
    axes=equerre(u)
    q=p+u*largeur*.5
    l=largeur
    o.taille_douce(q+Y*(h*.5),(l-.013,h,ep),NOYER,BOIS,axes,coupe=.047)
    c.bloc(q+Y*(h*.5),(l-.013,h,ep+.139),NOYER,PLEIN,axes)
    for k in range(3):
        t=p+Y*h*(.107+.391*k)
        o.fut(t-Y*.286,t+Y*.286,ep*.811,ep*.811,FER_NOIR,FER,10)
        for j in (-1,1):
            disque(o,t+Y*.234*j,Y,ep*.895,.046,OR,LAITON,10)
    for s in (-1.,1.):
        n=v*s
        a=q+n*ep*.5
        for k in range(2):
            b=a+Y*h*(.252+.497*k)
            o.taille_douce(b+n*.029,(l*.817,h*.419,.112),teinte,BOIS,axes,coupe=.045)
            o.taille_douce(b+n*.08,(l*.675,h*.367,.063),NOYER,BOIS,axes,coupe=.023)
            for i in (-1.,1.):
                o.bloc(b+u*i*l*.347+n*.113,(.043,h*.396,.039),OR,LAITON,axes)
                o.bloc(b+Y*i*h*.19+n*.12,(l*.711,.039,.037),OR,LAITON,axes)
                for j in (-1.,1.):
                    disque(o,b+u*l*.309*i+Y*h*.164*j+n*.113,n,.047,.048,FER_DORE,LAITON,9)
            rosace(o,b+n*.124,u,Y,l*.201,FER_DORE,LAITON,9)
        t=a+u*(l*.392)+Y*min(1.483,h*.361)+n*.116
        disque(o,t,n,.161,.118,FER_NOIR,FER,12)
        disque(o,t+n*.069,n,.069,.076,OR,LAITON,12)
        anneau(o,t+n*.111-Y*.118,u,Y,.138,.027,OR,LAITON,14)
        for k in range(4):
            t=a+u*l*(k-1.5)*.24+n*.036+Y*(h-.109)
            disque(o,t,n,.038,.071,OR,LAITON,8)


def jour_franc(o,c,p,u,w,h,fond,rayons=3,ouvert=False,appui=True):
    """Embrasure à deux faces, frise découpée et meneaux, sans image à plat."""
    v=u.cross(Y)
    axes=equerre(u)
    a=p+Y*h
    if appui:
        o.bloc(p-Y*.091,(w+.39,.181,fond+.421),IVOIRIN,GRÈS,axes)
    if not ouvert and c is not None:
        c.bloc(p+Y*h*.5,(w,h,.106),NACRE,PLEIN,axes)
    for i in range(rayons):
        m=w/rayons
        q=p+u*((i-(rayons-1)*.5)*m)
        r=m*.5
        t=min(r*1.83,h*.59)
        b=q+Y*(h-t)
        pts=ogive(b,u,r,t,12)
        # Avec la pointe comme origine des deux éventails, les écoinçons
        # épousent la vraie ogive des deux côtés de la fenêtre.
        for j,(f,g) in enumerate(zip(pts,pts[1:])):
            sommet=q+Y*h+u*(r if j>=12 else -r)
            for s in (-1,1):
                z=v*(fond*.5*s)
                o.face([f+z,g+z,sommet+z],NACRE,GRÈS)
            o.face([f+v*fond*.5,g+v*fond*.5,g-v*fond*.5,f-v*fond*.5],IVOIRIN,GRÈS)
        for s in (-1,1):
            z=v*(fond*.5+.024)*s
            arc(o,b+z,u,v,r*.907,t*.935,.122,.192,IVOIRIN,11)
            arc(o,b+z+v*.036*s,u,v,r*.846,t*.863,.036,.172,OR,11,LAITON)
        if not ouvert:
            if hasattr(o,"vitres"):
                verriere(o.vitres,q,u,r*.974,t,h-t,"abdbe9",VITRE,12)
            for j in (-1,1):
                t0=q+u*(r*.899*j)
                o.fut(t0,t0+Y*(h-t+.141),.082,.071,ALBATRE,GRÈS,9)
                disque(o,t0+Y*(h-t),Y,.117,.17,FER_DORE,LAITON,9)
            # Une branche qui rejoint le point haut laisse voir le paysage.
            for j in (-1,1):
                o.courbe([b-u*(j*r*.847),b+Y*t*.218-u*(j*r*.661),b+Y*t*.333],
                         .026,FER_DORE,LAITON,6)
            anneau(o,b+Y*t*.54,u,Y,r*.279,.038,LEAD,FER,16)
    for j in range(rayons+1):
        a=p+u*(j-rayons*.5)*w/rayons
        o.bloc(a+Y*h*.5,(.126,h,fond+.138),NACRE,GRÈS,axes)
        if j in (0,rayons):continue
        for s in (-1,1):
            q=a+v*(fond*.5+.054)*s
            o.fut(q,q+Y*h,.119,.074,IVOIRIN,GRÈS,9)
            disque(o,q+Y*.168,Y,.182,.332,FER_DORE,LAITON,10)


# Seuil du porche et cotes communes aux trois façades.
HAUTE_GALERIE=15.26
FENETRE_COUR=(0.,4.221,HAUTE_GALERIE+.649,19.768)
PORTAIL=(.0,6.678,-.12,6.786)
# Les baies donnent sur le jardin, bien au sud du volume de retour.
FENETRE_OUEST=(6.566,4.234,HAUTE_GALERIE+.621,20.641)
FENETRE_BUREAU=(.0,4.417,HAUTE_GALERIE+.826,20.641)
PASSAGE_HAUT=(13.132,2.489,HAUTE_GALERIE-.012,18.733)


def vides(v):
    if v.x==0.:return (PORTAIL,FENETRE_COUR) if v.z>0 else ()
    if v.x<0.:return (FENETRE_OUEST,PASSAGE_HAUT)
    # L'abscisse longitudinale suit l'orientation de chaque façade.
    return (FENETRE_BUREAU,)


def cadre_du_logis(o,c,q):
    ep=.976
    for u in (X,-X,Z,-Z):
        v=u.cross(Y)
        w,d=(35.819,62.219) if abs(v.z)>.1 else (62.219-ep*2.,35.819)
        a=q+v*((d-ep)*.5)
        trous=vides(v)
        mur_perce(o,c,a-Y*.054,u,w,35.833,ep,
                  [(x,l,bas+.054,fin+.054) for x,l,bas,fin in trous])
        for x,l,bas,fin in trous:
            if bas<.0:continue
            seuil=bas<HAUTE_GALERIE
            jour_franc(o,c,a+u*x+Y*bas,u,l,fin-bas,ep,1 if seuil else 3,seuil,not seuil)
        for y,h,saillie,col in [(.768,1.535,.621,NACRE),(1.78,.41,.731,IVOIRIN),(12.817,.752,.669,NACRE),
                                (13.339,.297,1.163,ALBATRE),(30.43,.471,.643,NACRE),(33.918,.844,.77,NACRE),
                                (34.671,.519,1.273,IVOIRIN),(35.523,1.,1.41,JOINT)]:
            # La corniche s'arrête aux jambages et ne traverse pas le salon.
            bas=y-h*.5
            l=62.244+saillie if abs(v.x)>.1 else w+.012+saillie
            mur_perce(o,None,a+v*(ep*.5+saillie*.25)+Y*bas,u,l,h,saillie*.5+.013,
                      [(x,w0,b-bas,f-bas) for x,w0,b,f in trous],col,GRÈS)
    for lot in o,c:
        lot.bloc(q+Y*35.35,(35.141,.713,61.991),NACRE,BLOC)


# Les deux ailes partagent la trame des baies. À l'ouest, le couvert
# s'étend sur deux hauteurs. À l'est, le salon précède les deux chambres.
OUVERTURE=28.8015
PAS_AILE=4.432
REZ_AILE=10.14
MARBRE="e9dfd4"


def jour_aile(i):
    return -2.84+5.753*(i-8.5)


def baies_aile(s,interieur):
    # Coordonnées des tableaux dans le sens positif de l'axe du lac.
    if interieur:
        return [(OUVERTURE,3.719,-.07,3.841)] + (
                [(jour_aile(4),3.774,13.924,17.402)] if s>0 else [])
    js=(4,7,8,9,10)
    if s<0:return [(jour_aile(k),3.844,5.041,12.754) for k in js]
    return [(jour_aile(k),4.381,13.746,17.545) for k in js]


def passage_lateral(o,c,p,u):
    v=u.cross(Y)
    axes=equerre(u)
    for s in (-1,1):
        q=p+u*s*2.013+v*.551
        colonne(o,q,3.682,.264,NACRE,True)
        c.fut(q,q+Y*3.59,.281,.23,NACRE,PLEIN,9)
        battant(o,c,p+u*s*1.771-v*.117,-u*s,1.729,3.611,s*1.463,.151)
        a=p+u*s*2.612+v*1.907
        colonne(o,a,3.867,.196,IVOIRIN,False)
        c.fut(a,a+Y*3.846,.211,.201,NACRE,PLEIN,9)
        o.bloc(a+Y*4.167-v*.739,(.428,.666,2.117),IVOIRIN,GRÈS,axes)
    o.bloc(p+Y*3.786,(4.473,.282,1.679),FER_DORE,LAITON,axes)
    o.bloc(p+Y*4.217+v*1.326,(5.677,.322,2.451),NACRE,GRÈS,axes)
    o.bloc(p+Y*4.397+v*1.336,(5.853,.078,2.448),OR,LAITON,axes)
    a=p+Y*4.341+v*2.54
    o.face([a-u*2.951,a+u*2.951,a+Y*.923],IVOIRIN,GRÈS)
    for s in (-1,1):
        q=a+u*(s*3.113)
        f=a+Y*.973
        o.poutre(q,f,.167,NACRE,GRÈS,.281)
        o.face([q,f,f-v*2.131,q-v*2.131],LEAD,ARDOISE)
    rosace(o,a+Y*.378+v*.051,u,Y,.371,FER_DORE,LAITON,9)


def murs_aile(o,c,p,s):
    # p au pied de la cour, sous l'axe longitudinal.
    ep=.831
    for m in (-1,1):
        u=-Z*m*s
        v=u.cross(Y)
        a=p+v*((21.083-ep)*.5)
        trous=baies_aile(s,m<0)
        vides=[((z+2.84)*u.z,w,t,h) for z,w,t,h in trous]
        mur_perce(o,c,a,u,123.511,22.161,ep,vides)
        for i in range(6):
            w=1.328 if i in (0,5) else .42
            h=i*PAS_AILE-.182
            q=a+Y*h+v*(ep*.5+w*.25)
            mur_perce(o,None,q,u,123.518+w,.364,.5*w+.032,
                      [(x,l,t-h,b-h) for x,l,t,b in vides],NACRE,GRÈS)
        for x,w,t,h in vides:
            q=a+u*x
            if t<.0:
                passage_lateral(o,c,q+Y*.141,u)
            else:
                jour_franc(o,c,q+Y*t,u,w,h-t,ep,3)
                for k in (-1,1):
                    f=q+Y*t+v*(ep*.5+.14)+u*(w*.5+.076)*k
                    colonne(o,f,h-t,.122,IVOIRIN,False)
                if h-t>5.:
                    o.bloc(q+Y*(t+2.942),(w+.178,.076,ep+.14),FER_DORE,LAITON,equerre(u))
    # Les tours aux angles restent pleines. Leurs bases et les couloirs
    # à l'arrière s'arrêtent aux deux murs de refend.
    for z,fin in [(-61.755,-34.96),(37.061,61.755)]:
        for lot in o,c:lot.bloc(p+Z*((z+fin)*.5)+Y*11.024,(19.456,22.095,fin-z),ALBATRE,CHAUX)
    for lot in o,c:lot.bloc(p+Y*21.893,(20.695,.537,123.245),ALBATRE,CHAUX)
