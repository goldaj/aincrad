"""Pavillon de la pluie · arrivée du 006 au-dessus de la tour du 005.

Le tracé 006-v1 donne l'aplomb. L'édicule des chaînes de pluie, sa
charpente et le jardin sont des choix du projet. Les distances locales
comptent en mètres depuis le seuil, vers l'axe du premier chemin.
"""
from math import cos, sin, tau

from fabrique_blender import (
    Fabrique, point, equerre, disque, anneau, pale, radial, feuille, corolle,
    X, Y, Z, melange, PLEIN, BOIS, TRONC, LAMPE, LAITON, FRUIT, GRÈS,
    GRAVURE, CUIVRE, ÉMAIL, ROC, MOUSSE, PETALE,
)

O = point(3150., 7., -3500.)
F = (Z - 2*X).normalized()
U = Y.cross(F)
CLE = "pavillon_pluie"
GRIS = "a6adc0"
PÂLE = "dbd8c6"
BASALTE = "41485d"
ARDOISE = "62697d"
NOYER = "6a3833"
MELEZE = "a25a39"
ROUX = "d88853"
CUIR = "813f2f"
BRONZE = "b56c47"
OR = "e9ad5b"
LAITON_CLAIR = "f4d184"
VERT = "43948c"
PAON = "1b5962"
INDIGO = "253a52"
MIEL = "ffdc8c"
GLACE = "9ef0da"
FEUILLES = ("40603e", "597e42", "7c9f49", "a6b75a", "447452")
FLEURS = ("ab77ce", "d386c8", "d9adef", "9061c3", "efcfe9")


def monde(p):
    return O + U*p.x + Y*p.y + F*p.z


def assembler(g, *lots):
    """Travailler près de l'origine pour les détails millimétriques.

    Le lot de géométrie stocke ses sommets au repère Blender (x, -z, y).
    La même rotation s'applique aux normales, sans la translation.
    """
    for o in lots:
        o.sommets = [(O.x + U.x*x - F.x*z, -O.z - U.z*x + F.z*z, O.y+y)
                     for x,z,y in o.sommets]
        for k,boucle in o.normales.items():
            o.normales[k] = [(U.x*x - F.x*z, -U.z*x + F.z*z, y)
                             for x,z,y in boucle]
    g.ajouter(CLE, *lots)


def taille(o, p, a, h, b, ton, mat=GRÈS, coupe=.034, u=X):
    o.taille_douce(p, (a,h,b), ton, mat, equerre(u), 1, coupe)


def dalle(o, p, u, a, b, h, ton, mat=GRÈS, coupe=.025):
    """Biseau supérieur franc, avec deux lits d'ombre et de lumière.

    p est le niveau fini. Limiter le retrait aux dalles réellement épaisses.
    """
    v = u.cross(Y)
    d = min(coupe, a*.12, b*.12, h*.48)
    o.fibres(p)
    def rang(r, y):
        return [p+u*(i*(a*.5-r))+v*(j*(b*.5-r))+Y*y
                for i,j in ((-1,-1),(-1,1),(1,1),(1,-1))]
    a0, a1, a2 = rang(0,-h), rang(0,-d), rang(d,0.)
    o.face(a2,ton,mat)
    for k in range(4):
        o.face([a0[k-1],a0[k],a1[k],a1[k-1]],melange(ton,.79),mat)
        o.face([a1[k-1],a1[k],a2[k],a2[k-1]],melange(ton,1.14),mat)


def carreaux(o,p,u,v,e,chaud=False):
    """Neuf pastilles d'émail dans une seule sertissure de cuivre."""
    n = u.cross(v)
    pale(o,p,u,v,e,e,BRONZE,LAITON)
    for i in (-1,0,1):
        for j in (-1,0,1):
            t = p + (u*i+v*j)*(.31*e)+n*.003
            ton = (MIEL if chaud else GLACE) if i==j==0 else (VERT if i*j else PAON)
            pale(o,t,u,v,e*.256,e*.256,ton,LAMPE if i==j==0 else ÉMAIL)


def cour(o,c,r):
    # Le contact continu porte chaque joint. L'axe du seuil se prolonge
    # en trois rangs de pierre qui se défont à mesure que le bois se ferme.
    c.bloc(point(0,-.045,1.8),(14.4,.17,10.8),PÂLE)
    o.bloc(point(0,-.071,1.8),(14.4,.21,10.8),ARDOISE,GRÈS)
    for i in range(-8,8):
        for j in range(-4,8):
            x,z = (i+.5)*.9,(j+.5)*.9
            p = point(x,.04,z)
            bord = i in (-8,7) or j in (-4,7)
            ton = ARDOISE if bord else r.choice((GRIS,"bdc1c9","bbc0c4","b3b5bb"))
            if i in (-4,3) and j > -1: ton = "738397"
            dalle(o,p,X,.895,.895,.055,melange(ton,r.uniform(.88,1.09)),coupe=.012)
            if i in (-4,3) and j in (0,3,6):
                carreaux(o,p+Y*.002,Z,X,.38)
    # Une couture centrale de cuivre relie le joint du seuil au chemin.
    pale(o,point(0,.042,3.588),Z,X,7.143,.047,BRONZE,CUIVRE)
    for s in (-1,1):
        for x,t in ((2.624,OR),(2.572,PAON),(2.495,OR)):
            pale(o,point(s*x,.043,3.54),Z,X,7.02,.051 if t==PAON else .019,t,LAITON if t==OR else ÉMAIL)
    # Paliers usés sur la voie, ancrés à 18 mm au-dessus du sol.
    for j in range(11):
        z = 7.2+.67*(j+.5)
        for i in range(-4,5):
            if j>1 and r.random() < .074*j+.051*abs(i): continue
            x = i*.81+(.062*j if j<6 else .31)+r.uniform(-.003,.003)
            p = point(x,.018,z)
            dalle(o,p,X,.78,.642,.09,melange(GRIS,r.uniform(.78,1.12)),coupe=.017)
            c.bloc(p-Y*.045,(.78,.09,.642),GRIS)


def vantaux(o,c):
    # Le volume derrière le portail coiffe la cage d'escalier. On peut en
    # faire le tour. Seul le côté du chemin porte des heurtoirs.
    c.bloc(point(0,2.1,-1.29),(5.63,4.4,2.95),GRIS)
    o.bloc(point(0,2.14,-1.35),(5.52,4.35,2.68),BASALTE,GRÈS)
    for s in (-1,1):
        for k in range(7):
            x = s*(k+.5)*.272
            o.bloc(point(x,1.782,.065),(.268,3.498,.159),melange("955037",1.+.171*cos(2.94*k+s)),BOIS)
        for x in (.094,1.782):
            taille(o,point(x*s,1.757,.148),.168,3.434,.094,ROUX,GRAVURE,.017)
        for h in (.245,1.039,2.043,3.344):
            o.bloc(point(s*.948,h,.169),(1.857,.121,.083),BRONZE,CUIVRE)
            for x in (.094,.429,1.443,1.787):
                disque(o,point(x*s,h,.221),Z,.035,.02,OR,LAITON,8)
        # Deux cadres usés et les paumelles gravées se lisent à hauteur de main.
        for h in (.639,1.539):
            q=point(1.054*s,h,.15)
            w=.597 if h<1. else .371
            if h>1.: q.x+=s*.181
            for t in (-1,1):
                o.bloc(q+Y*(t*.248),(2*w,.042,.049),ROUX,GRAVURE)
                o.bloc(q+X*(t*w),(.045,.543,.049),ROUX,GRAVURE)
            for k in (-1,0,1):
                t=q+X*(k*.417 if h<1. else k*.239)+Z*.012
                d=.116 if not k else .064
                o.face([t-X*d,t+Y*(1.34*d),t+X*d,t-Y*(1.34*d)],BRONZE,CUIVRE)
                disque(o,t+Z*.012,Z,d*.53,.027,VERT if not k else LAITON_CLAIR,ÉMAIL,8)
        for h in (.418,2.964):
            p=point(1.839*s,h,.231)
            disque(o,p,Y,.053,.29,BRONZE,CUIVRE,8)
            for t in (-1,1): disque(o,p+Y*t*.131,Y,.066,.044,OR,LAITON,8)
            o.face([p-Y*.075,p+Y*.075,p-X*s*.508],OR,LAITON)
        # Feuillage de cuivre battu, anneaux de tirage et petite plaque polie.
        p = point(.434*s,1.649,.198)
        for t in (-1,1):
            a=p+Y*t*.286
            o.face([p-X*.132,p+X*.132,a],BRONZE,CUIVRE)
        for d,e,ton in ((.167,.053,OR),(.119,.086,PAON),(.054,.165,LAITON_CLAIR)):
            disque(o,p+Z*(e*.47),Z,d,e,ton,LAITON if ton!=PAON else ÉMAIL,12)
        anneau(o,p-Y*.153+Z*.137,X,Y,.163,.023,OR,LAITON,18)
        # La demi-rose franchit le bâti mais laisse les deux battants distincts.
        q=point(0,2.668,.205)
        for j in range(16):
            u,v=[(k/16-.5)*2.979 for k in (j,j+1)]
            a,b=[X*(s*cos(t))+Y*sin(t) for t in (u,v)]
            o.face([q+a*.593-Z*.005,q+b*.593-Z*.005,q-Z*.005],PAON,ÉMAIL)
        for j in range(9):
            b=(j-4)*.337
            d=X*(s*cos(b))+Y*sin(b)
            t=Y*cos(b)-X*(s*sin(b))
            o.face([q+d*.108,q+d*.367-t*.048,q+d*.521,q+d*.367+t*.048],
                   LAITON_CLAIR if j%2 else VERT,ÉMAIL)
        for a,b,ton in ((.548,.024,OR),(.612,.015,LAITON_CLAIR)):
            anneau(o,q,X*s,Y,a,b,ton,LAITON,20,-1.493,1.493)
        # Appareil de la baie et joints décalés des retours latéraux.
        x = s*2.365
        c.bloc(point(s*2.463,1.892,.246),(.987,3.795,.797),GRIS)
        c.bloc(point(s*.434,1.523,.265),(.366,.435,.194),GRIS)
        for k in range(9):
            p = point(x,k*.418+.228,.112)
            taille(o,p,.936,.408,.704,melange(PÂLE,1+.11*sin(k*7.42+s)),coupe=.047)
            if k in (0,1,7,8):
                taille(o,p+X*(s*.136),1.033,.126,.793,ARDOISE,coupe=.066)
            q=point(2.718*s,.25+.446*k,-1.45)
            for t in (-1,1):
                taille(o,q+Z*.61*t,.329,.437,1.209,melange(GRIS,.91+.102*sin(3*k+t)),coupe=.031)
        for t in (-1,1):
            taille(o,point(s*2.37,1.934,t*.352+.206),.316,3.778,.21,GRIS,coupe=.046)
        for y in (.22,.42,3.239,3.448):
            taille(o,point(s*2.37,y,.562),.394,.129,.277,BRONZE,CUIVRE,coupe=.032)
        taille(o,point(s*2.334,3.663,.175),1.284,.372,.928,PÂLE,coupe=.055)
    for k in range(7):
        taille(o,point(0,3.621+k*.143,.12),4.038+.36*k,.144,.664+.076*k,
               (ARDOISE,GRIS,PÂLE,BRONZE,PAON,PÂLE,GRIS)[k],CUIVRE if k==3 else GRÈS)
    carreaux(o,point(0,4.039,.738),X,Y,.681,True)
    # Sur la face arrière, une grille laisse deviner la lanterne de la cage.
    for s in (-1,1):
        for k in range(8):
            taille(o,point(s*1.89,k*.51+.267,-2.671),1.88,.499,.292,
                   melange(GRIS,.93+.09*cos(s*3.43+k)))
    for y,h in ((.56,1.127),(3.48,1.366)):
        taille(o,point(0,y,-2.693),2.024,h,.313,ARDOISE)
    pale(o,point(0,1.963,-2.715),-X,Y,1.934,1.738,"df863d",LAMPE)
    for i in range(-4,5):
        taille(o,point(i*.217,1.966,-2.787),.064,1.775,.104,PAON,CUIVRE,.011)
        taille(o,point(0,1.964+i*.224,-2.809),2.081,.059,.11,BRONZE,CUIVRE,.013)
    dalle(o,point(0,1.15,-2.778),X,2.206,.634,.186,PÂLE)
    dalle(o,point(0,2.987,-2.778),X,2.349,.723,.177,PÂLE)


def feu(g,o,p,u,e=1.,ton=MIEL,portee=6.):
    """Lanterne en papier plissé, sur une courte monture de cuivre."""
    v=u.cross(Y)
    for h,rayon,h1,rayon1,col,mat in (
        (-.456,.09,-.336,.23,BRONZE,CUIVRE),
        (-.336,.23,-.183,.296,ton,LAMPE),
        (-.183,.296,.183,.296,ton,LAMPE),
        (.183,.296,.336,.23,ton,LAMPE),
        (.336,.305,.455,.061,PAON,CUIVRE),
    ):
        o.fut(p+Y*h*e,p+Y*h1*e,rayon*e,rayon1*e,col,mat,8,cap=mat==CUIVRE)
    for h,r in ((-.341,.246),(-.198,.297),(.198,.297),(.337,.305)):
        disque(o,p+Y*h*e,Y,r*e,.025*e,OR,LAITON,8)
    for i in range(8):
        d=radial(i*tau/8)
        o.courbe([p+(d*r+Y*y)*e for r,y in ((.231,-.336),(.295,-.183),(.295,.183),(.231,.336))],
                 .014*e,NOYER,GRAVURE,4)
    for s in (-1,1):
        disque(o,p+v*(.285*e*s),v,.083*e,.035*e,BRONZE,LAITON,8)
    if portee: g.eclairer(monde(p),ton,portee,e*1.1,.014)


def poteau(o,c,p):
    c.bloc(p+Y*2.235,(.664,4.633,.664),GRIS)
    c.bloc(p+Y*.321,(.981,.673,.981),PÂLE)
    taille(o,p+Y*.237,.951,.478,.951,ARDOISE,coupe=.117)
    for h,l,b,t,m in (
        (.156,1.012,.143,GRIS,GRÈS),(.506,1.041,.17,PÂLE,GRÈS),
        (.637,.876,.082,PAON,ÉMAIL),(.714,.943,.111,PÂLE,GRÈS),
        (.857,.822,.168,GRIS,GRÈS),(.967,.715,.092,BRONZE,CUIVRE),
        (2.426,.666,2.88,MELEZE,GRAVURE),(3.779,.695,.176,BRONZE,CUIVRE),
        (3.912,.756,.124,PAON,ÉMAIL),(4.044,.865,.141,ROUX,GRAVURE),
        (4.205,1.064,.179,NOYER,BOIS),(4.397,1.261,.209,MELEZE,BOIS),
    ):
        taille(o,p+Y*h,l,b,l,t,m,min(l*.158,b*.256))
    for k in range(4):
        u=radial(k*tau/4)
        n=u.cross(Y)
        t=p+n*.334
        for s in (-1,1):
            o.bloc(t+u*(s*.181)+Y*2.365,(.036,2.666,.018),BRONZE,CUIVRE,equerre(u))
        carreaux(o,t+Y*1.505+n*.002,u,Y,.243)
        a=p+Y*3.411+n*.271
        b=p+Y*4.452+n*1.348
        o.poutre(a,b,.197,NOYER,BOIS,.255)
        o.poutre(a+Y*.099,b+Y*.099,.057,OR,LAITON,.267)
        disque(o,p+Y*3.521+n*.43,n,.08,.063,OR,LAITON,10)


def charpente(g,o,c):
    for s in (-1,1):
        for z in (-2.19,1.51,5.21):
            poteau(o,c,point(s*5.944,0,z))
        o.bloc(point(s*5.944,4.557,1.51),(.397,.362,9.12),NOYER,BOIS)
        for z in (-2.19,5.21):
            q=point(0,4.545,z)
            o.bloc(q+X*s*3.418,(6.832,.347,.382),MELEZE,GRAVURE)
        # Chevrons en éventail aux angles, sous la couverture.
        for z,t in ((-2.19,-1),(5.21,1)):
            a=point(s*5.944,4.692,z)
            for i in range(4):
                d=(X*s*cos(i*tau/12)+Z*t*sin(i*tau/12))
                b=a+d*(1.404+.341*sin(i*tau/6))-Y*.206
                o.poutre(a,b,.141,MELEZE,BOIS)
                o.poutre(b-d*.143,b+d*.014,.164,BRONZE,CUIVRE)
        for i in range(2):
            x=s*(2.984+i*1.584)
            o.bloc(point(x,4.675,1.51),(.142,.232,8.118),ROUX,GRAVURE)
        # Un portique concave borne la vue en entrant dans la forêt.
        arc=[point(s*(2.148+3.82*(k/11)),4.585-.946*(k/11)**3,5.228) for k in range(12)]
        o.courbe(arc,.154,NOYER,BOIS,8)
        o.courbe([q+Y*.05+Z*.141 for q in arc],.022,OR,LAITON,5)
        for j in (5,7,9):
            o.poutre(arc[j],point(arc[j].x,4.454,5.228),.097,ROUX,BOIS)
        for z in (5.23,.511):
            x=s*(4.161 if z>1 else 2.367)
            p=point(x,3.124,z)
            if z<1:
                p.z=.979
                o.poutre(p+Y*.71,p+Y*.71-Z*.837,.055,BRONZE,CUIVRE)
            o.fut(p+Y*.456,p+Y*(1.318 if z>1 else .741),.022,.022,OR,LAITON,6)
            feu(g,o,p,X,1.,MIEL,6.6 if z>1 else 4.7)
    for z in (-2.19,5.21):
        # Les agrafes et le linteau soulignent les trois travées.
        o.bloc(point(0,4.372,z),(6.13,.139,.436),INDIGO,BOIS)
        for j in range(-4,5):
            p=point(j*.622,4.542,z+(.205 if z>1 else -.205))
            colle=X if z>1 else -X
            carreaux(o,p,colle,Y,.233)
    for x in (-2.08,2.08):
        for z in (-.475,3.51):
            p=point(x,4.664,z)
            o.poutre(p,point(5.967*x/abs(x),4.664,5.28 if z>1 else -2.241),.205,NOYER,BOIS)


def pans(o,c,p,a,b,h,ouverture,petit=False):
    """Quatre pans à pente brisée. Membrures et sous-face restent lisibles.

    Entre deux joints debout, la couleur de la tôle varie au même rythme
    que son ourlet. Les sommets voisins partagent exactement le même toit.
    """
    def coin(i,t):
        x,z=((-1,-1),(-1,1),(1,1),(1,-1))[i%4]
        hauteur=h*(.41*t+.59*t*t)
        return p+X*x*(a*(1-t)+ouverture*t)+Z*z*(b*(1-t)+ouverture*t)+Y*hauteur
    ep=.128 if petit else .195
    n=3 if petit else 5
    for i in range(4):
        def pos(t,j):
            return coin(i,t).lerp(coin(i+1,t),j)
        m=5 if petit else (15 if i%2 else 11)
        # Sous-face en douves de mélèze. Le plan porteur suit chaque pente.
        for k in range(n):
            t,t1=k/n,(k+1)/n
            a0,b0,a1,b1=pos(t,0),pos(t,1),pos(t1,0),pos(t1,1)
            c.face([a0,b0,b1,a1],PÂLE)
            o.face([a0-Y*ep,a1-Y*ep,b1-Y*ep,b0-Y*ep],melange(NOYER,.82+.078*k),BOIS)
            for j in range(m):
                x,y=j/m,(j+1)/m
                q=[pos(t,x),pos(t,y),pos(t1,y),pos(t1,x)]
                col=melange(("328880","347b77","488e82","4e9687")[(j*7+k*3+i)%4],
                            1.15-.175*cos(1.43*j+.74*i))
                o.face(q,col,CUIVRE)
            o.poutre(a1+Y*.002,b1+Y*.002,.024,PAON,CUIVRE)
        for j in range(m):
            pts=[pos(k/n,j/m) for k in range(n+1)]
            o.courbe([q+Y*.019 for q in pts],.052 if not j else .023,
                     OR if not j else "76b3a0",LAITON if not j else CUIVRE,5)
            if j%2==0:
                o.courbe([q-Y*ep for q in pts],.083 if not j else .053,MELEZE,BOIS,6)
        for t in (0.,1.):
            a0,b0=pos(t,0),pos(t,1)
            o.face([a0-Y*ep,b0-Y*ep,b0,a0],PAON,CUIVRE)
            o.poutre(a0-Y*.042,b0-Y*.042,.09,OR,LAITON)
            o.poutre(a0-Y*(ep-.01),b0-Y*(ep-.01),.119,INDIGO,GRAVURE)
        # Aisseliers sous le débord, lisibles même en contre-plongée.
        for j in range(m):
            q=pos(0,(j+.5)/m)
            d=(pos(.5,(j+.5)/m)-q).normalized()
            o.poutre(q-Y*ep+d*.018,q-Y*ep+d*(.686 if petit else 1.487),
                     .089 if petit else .133,BRONZE if j%3==1 else ROUX,BOIS)


def couverture(o,c):
    centre = point(0,4.714,1.51)
    pans(o,c,centre,7.425,5.222,1.438,1.967)
    # Trois vides par face. Le ciel s'aperçoit entre les châssis suspendus.
    q=centre+Y*1.438
    for i in range(4):
        u=radial(tau*i/4)
        v=u.cross(Y)
        a=q+v*1.946
        o.bloc(a,(4.307,.275,.285),MELEZE,GRAVURE,equerre(u))
        o.bloc(a+Y*.174,(4.245,.087,.206),PÂLE,GRÈS,equerre(u))
        for j in (-1,0,1):
            b=a+u*(j*1.296)+Y*.663
            o.bloc(b,(.061,.942,.063),OR,LAITON,equerre(u))
            disque(o,b,v,.182,.087,OR,LAITON,8)
            disque(o,b,v,.134,.116,"99dfc6",ÉMAIL,8)
            for s in (-1,1):
                o.poutre(b+v*.025+Y*.375*s,b+v*.025+u*.36,.034,PAON,CUIVRE)
                o.poutre(b+v*.025+Y*.375*s,b+v*.025-u*.36,.034,PAON,CUIVRE)
        for j in range(-1,2):
            t=a+u*((j+.5)*1.296)+Y*.614
            taille(o,t,.18,1.176,.18,NOYER,BOIS,.029,u)
            taille(o,t+Y*.429,.311,.152,.311,MELEZE,BOIS,.029,u)
            c.bloc(t,(.18,1.176,.18),GRIS,axes=equerre(u))
        o.bloc(a+Y*1.217,(4.731,.233,.296),ROUX,GRAVURE,equerre(u))
    pans(o,c,q+Y*1.389,2.616,2.616,.924,.323,True)
    p=q+Y*2.312
    dalle(o,p+Y*.092,X,.797,.797,.211,BRONZE,CUIVRE)
    c.bloc(p,(.791,.217,.791),GRIS)
    disque(o,p+Y*.126,Y,.291,.116,OR,LAITON,8)
    o.boule(p+Y*.334,(.184,.233,.184),VERT,ÉMAIL,12,6)
    o.fut(p+Y*.486,p+Y*.85,.112,.012,OR,LAITON,8)


def bassin(o,c,s):
    """Chaîne de neuf coupes évasées. Les bords sont ourlés des deux côtés."""
    p=point(5.894*s,0.,6.991)
    # Une goulotte au bord du toit conduit les pluies à la première coupe.
    o.poutre(p+Y*4.701-Z*.524,p+Y*4.591+Z*.102,.159,BRONZE,CUIVRE)
    o.fut(p+Y*.512,p+Y*4.579,.015,.015,OR,LAITON,6)
    for i in range(9):
        q=p+Y*(.765+i*.428)
        o.fut(q,q+Y*.196,.042,.153,BRONZE,CUIVRE,9,cap=False)
        o.fut(q+Y*.021,q+Y*.197,.04,.14,PAON,ÉMAIL,9,cap=False)
        anneau(o,q+Y*.196,X,Z,.145,.013,LAITON_CLAIR,LAITON,9)
        disque(o,q+Y*.012,Y,.052,.054,OR,LAITON,8)
        anneau(o,q-Y*.087,X if i%2 else Z,Y,.032,.009,BRONZE,CUIVRE,8,rayon_v=.083)
    p+=Z*.593
    c.bloc(p+Y*.376,(1.693,.718,2.246),GRIS)
    dalle(o,p+Y*.206,X,1.926,2.424,.225,ARDOISE)
    taille(o,p+Y*.394,1.676,.457,2.139,GRIS,coupe=.098)
    taille(o,p+Y*.522,1.735,.024,2.19,PAON,ÉMAIL,.054)
    # De petites plaques d'émail donnent sa couleur au fond du bassin.
    for a in range(-2,3):
        for b in range(-3,4):
            q=p+X*(a*.289)+Z*(b*.292)+Y*.634
            pale(o,q,Z,X,.29,.287,melange("51afa5",.87+.179*cos(7.739*a+5.643*b)),ÉMAIL)
    for t in (-1,1):
        for i in (-1,0,1):
            dalle(o,p+X*(t*.791)+Z*(i*.609)+Y*.744,X,.218,.603,.176,PÂLE,coupe=.018)
        dalle(o,p+Z*(t*1.028)+Y*.744,X,1.809,.226,.176,PÂLE,coupe=.018)
    for i in range(3):
        q=p+Y*(.638+.001*i)-Z*.593
        anneau(o,q,X,Z,.091+.107*i,.005,GLACE,ÉMAIL,19)
    for a,b in ((-.38,.123),(.053,.452),(.392,.295),(-.088,.276),(.428,.694)):
        q=p+Y*(.646+.009*a)+X*a+Z*b
        disque(o,q,Y,.125,.01,FEUILLES[1],FRUIT,10)
        if b>.4: corolle(o,q+Y*.017,X,Z,.115,"ffddd8",nb=7,relief=True)
    # Les rivets des angles prolongent le sertissage des fleurs.
    for t in (-1,1):
        carreaux(o,p+Y*.357+X*(.842*t),-Z*t,Y,.21)


def banc(o,c,p,u):
    v=u.cross(Y)
    for t in (-1,1):
        q=p+u*(1.021*t)
        taille(o,q+Y*.251,.277,.522,.703,ARDOISE,coupe=.059,u=u)
        taille(o,q+Y*.414,.366,.113,.756,PÂLE,coupe=.022,u=u)
        o.poutre(q-v*.225+Y*.224,q-v*.328+Y*1.165,.117,NOYER,GRAVURE)
        o.poutre(q+v*.211+Y*.381,q+v*.231+Y*.784,.083,BRONZE,CUIVRE)
        taille(o,q+Y*.803,.133,.067,.741,ROUX,GRAVURE,coupe=.022,u=u)
        disque(o,q+Y*.807+v*.378,v,.037,.023,OR,LAITON,8)
    for j in range(4):
        o.bloc(p+Y*.526+v*(j-1.5)*.167,(2.769,.077,.156),MELEZE,BOIS,equerre(u))
    for j in range(2):
        q=p+Y*(.813+.198*j)-v*(.248+.021*j)
        o.bloc(q,(2.586,.174,.064),MELEZE,BOIS,equerre(u))
        for t in (-1,1):
            disque(o,q+u*(1.021*t)+v*.049,v,.026,.022,OR,LAITON,8)
    c.bloc(p+Y*.28,(2.736,.565,.658),GRIS,axes=equerre(u))
    c.bloc(p+Y*.827-v*.292,(2.586,.59,.147),GRIS,axes=equerre(u))


def plante(o,p,r,fleur=False):
    a0=r.random()*tau
    d=r.uniform(.31,.67)
    for j in range(8):
        u=radial(j*2.39+a0)
        t=u.cross(Y)
        h=r.uniform(.2,.8) if j>2 else r.uniform(.63,.99)
        feuille(o,p+u*.026,(u*(1.14-h*.87)+Y*h)*d,t*d*.135,r.choice(FEUILLES))
    if fleur:
        a=p+Y*d*.434
        b=p+radial(a0)*.112+Y*d*1.32
        o.courbe([p,a,b],[.014,.011,.008],"6c8849",FRUIT,4)
        corolle(o,b,X,Y*.4+Z,r.uniform(.055,.107),r.choice(("ffe7a7","ffd667","f5e1ed")),nb=6,relief=True)


def grappes(o,p,r,ampleur):
    """Fleurs en cloche qui retombent en torsade. Pointe et pédicelle distincts."""
    d=radial(r.random()*tau)
    n=r.randint(7,11)
    def t(k):
        return p+d*(.136*ampleur*sin(k*3.1/n))-Y*(ampleur*k/n)
    o.courbe([t(k) for k in range(n+1)],.014,"5a6434",TRONC,4)
    for j in range(n):
        a=j*2.399
        u=radial(a)
        q=t(j)
        e=.093*ampleur*(1.-j/(2*n))
        col=r.choice(FLEURS)
        bout=q+u*e-Y*(1.61*e)
        o.fut(q,bout,.32*e,e,col,PETALE,5,cap=False)
        o.fut(bout,bout+Y*e*.16,e,.69*e,melange(col,.63),PETALE,5,cap=False)
        if not j%2:
            o.boule(bout+Y*e*.04,(.318*e,.372*e,.318*e),MIEL,FRUIT,4,2)


def lianes(o,r):
    for s,z,largeur in ((1,5.21,3.98),(-1,-2.19,2.787),(-1,5.21,1.28)):
        p=point(s*5.944,0,z)
        def racine(k):
            a=k*.417+s*1.761
            d=.452+.162*max(0.,1-k/6)
            return p+radial(a)*d+Y*(.691+.188*k)
        def tige(k):
            return p-X*s*largeur*k/16+Z*(.312+.131*sin(.373*k))+Y*(4.486+.116*sin(k*.846))
        o.courbe([racine(k) for k in range(21)]+[tige(k) for k in range(17)],
                 [.059-.0012*j for j in range(38)],"64503a",TRONC,5)
        for k in range(20):
            q=racine(k)
            u=radial(k*.417+s*1.761)
            for t in (-1,1):
                feuille(o,q,(u*.213+u.cross(Y)*(.151*t))-Y*r.uniform(-.041,.16),
                        Y*.114+u.cross(Y)*(.055*t),r.choice(FEUILLES),vent=13.)
        for k in range(17):
            q=tige(k)
            for j in range(4):
                t=radial(j*1.657+r.uniform(-.41,.4))
                feuille(o,q,t*r.uniform(.213,.426)+Y*r.uniform(-.294,.213),t.cross(Y)*.131,
                        r.choice(FEUILLES),vent=13.)
            if k%2==1 and k < largeur*4.1:
                grappes(o,q,r,r.uniform(.534,1.071))

def erable(o,c,p,r,taille_arbre,ocre):
    """Tronc coudé, racines saillantes et petits éventails aux rameaux."""
    e=taille_arbre
    a0=r.random()*tau
    d=radial(a0)
    racines=[p+(Y*h+d*f)*e for h,f in ((-.09,0),(.375,.014),(1.428,-.308),
                                        (2.152,-.231),(3.10,.238),(4.33,.435))]
    rayons=[e*t for t in (.519,.343,.215,.173,.125,.043)]
    o.courbe(racines,rayons,NOYER,TRONC,9)
    c.courbe(racines,rayons,GRIS,PLEIN,7)
    for i in range(7):
        a=radial(a0+i*.971)
        q=p+(a*r.uniform(1.047,1.479)-Y*.043)*e
        o.courbe([racines[1],p+(Y*.145+a*.421)*e,q],[.179*e,.153*e,.043*e],NOYER,TRONC,5)
        plante(o,q+Y*.051*e,r,not i%5)
    couleurs=(("be462a","db622b","f68d39","e9ad49","c43a25") if ocre else FEUILLES)
    for i in range(9):
        a=radial(a0+i*2.39)
        b=a.cross(Y)
        haut=2.927+i*.287+r.random()*.338
        l=e*(2.741-i*.141)*r.uniform(.82,1.263)
        debut=racines[2+i//3]
        coude=debut.lerp(p+a*l+Y*(e*haut),.474)-Y*.129
        bout=p+a*l+Y*(e*haut)
        o.courbe([debut,coude,bout],[.162*e,.099*e,.025*e],MELEZE,TRONC,7)
        for t in (-1,0,1):
            q=bout+(b*.866*t+Y*r.uniform(-.35,.512)-a*(abs(t)*.55))*e
            o.courbe([coude,q-Y*.287*e,q],[.065*e,.044*e,.014*e],CUIR,TRONC,5)
            # Une ombelle de feuilles ajourée, avec des extrémités plus claires.
            for j in range(11):
                u=radial(j*2.384+i)
                m=q+u*e*r.uniform(.213,.91)+Y*e*r.uniform(-.13,.418)
                v=u.cross(Y)
                o.fut(q,m,.019*e,.007*e,NOYER,TRONC,4,cap=False)
                for k in (-1,0,1):
                    w=(u+v*k*.891).normalized()
                    teinte=r.choice(couleurs)
                    feuille(o,m,(w*r.uniform(.264,.51)+Y*r.uniform(-.227,.247))*e,
                            w.cross(Y)*(.151*e),teinte,vent=13.)


def jardin(g,o,c):
    r=g.r
    lianes(o,r)
    for s in (-1,1):
        bassin(o,c,s)
        # Balises basses disposées en quinconce à la sortie du pavillon.
        for j in (0,1):
            z=(10.45 if not j else 19.93)+1.146*s
            x=s*(5.72+j*1.41)
            p=point(x,0,z)
            c.bloc(p+Y*.749,(.603,1.594,.603),GRIS)
            taille(o,p+Y*.116,.742,.323,.742,ARDOISE,coupe=.054)
            taille(o,p+Y*.526,.447,.604,.447,GRIS,coupe=.062)
            dalle(o,p+Y*.926,X,.691,.701,.154,PÂLE)
            for i in range(4):
                u=radial(tau*i/4)
                carreaux(o,p+Y*.546+u.cross(Y)*.226,u,Y,.196)
            feu(g,o,p+Y*1.264,X,.93,MIEL,4.64 if j==0 else .0)
            for i in range(8):
                plante(o,p+radial(i*.876)*r.uniform(.494,.821),r,i%3==0)
    banc(o,c,point(10.438,0,5.324),Z)
    banc(o,c,point(-10.011,0,2.38),-Z)
    # Le retour se fait de part et d'autre du pavillon, par des pas de pierre.
    for s in (-1,1):
        for i in range(15):
            z=-3.7+.936*i
            x=s*(8.524+.743*sin(i*.238))
            p=point(x,.032,z)
            d=radial(r.uniform(-.161,.161))
            dalle(o,p,d,r.uniform(.894,1.53),r.uniform(.628,.726),.081,
                  melange(GRIS,r.uniform(.771,1.03)),coupe=.032)
            c.bloc(p-Y*.042,(.97,.081,.693),GRIS,axes=equerre(d))
    # Les deux couronnes ne répètent ni l'essence ni la direction du tronc.
    erable(o,c,point(11.714,0,8.981),r,1.172,True)
    erable(o,c,point(-11.932,0,.172),r,1.436,False)
    for x,z,d in ((13.2,1.82,1.45),(9.287,-6.8,1.021),(-11.19,7.982,1.146),
                  (-6.284,14.515,.824),(6.331,17.442,1.074),(12.817,16.963,1.601),
                  (-15.77,-8.351,2.273),(-11.018,19.812,1.314),(7.941,-14.625,1.959),
                  (-4.084,-12.842,1.444),(-7.117,-7.263,.791),(2.191,-8.317,.568)):
        p=point(x,0,z)
        for k in range(3):
            a=radial(r.uniform(0,tau))
            q=p+a*(k*d*.428)
            e=d*r.uniform(.347,.521)*(1.-.171*k)
            h=e*r.uniform(.77,1.458)
            q.y=h*.224
            ton=r.choice((GRIS,ARDOISE,"817b75","647077"))
            o.boule(q,(e,h,e*.877),ton,ROC,7,4,.2)
            c.boule(q,(e*.96,h*.997,e*.861),GRIS,PLEIN,6,4)
            if k!=1:
                o.boule(q+Y*(h*.759),(e*.648,h*.29,e*.588),r.choice(FEUILLES),MOUSSE,6,3)
        for j in range(14):
            plante(o,p+radial(j*2.417)*r.uniform(.631,1.314)*d,r,not j%4)


def frondaison(o,c,r,s):
    """Deux branches ploient au-dessus du sentier sans fermer la perspective."""
    p=point(7.21,0,13.286) if s>0 else point(-8.04,0,16.894)
    u=-s*X
    v=s*Z
    e=1. if s>0 else 1.154
    def q(x,y,z):
        return p+e*(x*u+y*Y+z*v)
    tronc=[q(.0,-.116,0),q(.179,.518,.032),q(-.168,1.203,-.179),
           q(-.322,2.088,-.138),q(-.116,2.716,.072),q(.512,3.349,.312),
           q(1.671,4.118,.683),q(2.612,4.312,1.543),q(3.887,4.627,1.256),
           q(4.923,5.13,1.107),q(6.104,5.196,.663),q(7.245,5.197,.242)]
    rayons=[e*a for a in (.681,.472,.438,.364,.326,.298,.243,.192,.172,.103,.071,.016)]
    o.courbe(tronc,rayons,NOYER,TRONC,11)
    c.courbe(tronc,rayons,GRIS,PLEIN,7)
    for i in range(8):
        d=radial(i*2.39)
        a=p+d*r.uniform(1.408,1.811)
        o.courbe([tronc[1],p+d*.601+Y*.172,a-Y*.054],[.239,.142,.069],NOYER,TRONC,5)
        plante(o,a,r,True)
    # Une seconde fourche se redresse à l'écart de la voie.
    for j in range(8):
        a=tronc[4+j//6]
        d=radial(j*2.4)
        l=r.uniform(2.52,4.517)
        k=p+d*l+Y*(e*(6.4+.848*cos(j*1.472)))
        b=a.lerp(k,.41)+d*.713
        o.courbe([a,b,b.lerp(k,.628)-Y*.372,k],[.217,.153,.106,.017],NOYER,TRONC,6)
        for t in (-1,1):
            arc=k+d.cross(Y)*t*1.276-d*.759
            o.courbe([b,b.lerp(arc,.665)+Y*.321,arc],[.121,.063,.023],NOYER,TRONC,5)
            for i in range(17):
                f=radial(i*2.395)
                w=arc+f*r.uniform(.398,1.288)+Y*r.uniform(-.216,.68)
                o.fut(arc,w,.028,.007,MELEZE,TRONC,3,cap=False)
                for k0 in (-1,0,1):
                    d0=(f+f.cross(Y)*k0).normalized()
                    feuille(o,w,d0*r.uniform(.361,.702)+Y*r.uniform(-.133,.352),
                            d0.cross(Y)*r.uniform(.134,.279),r.choice(FEUILLES),vent=13.)
    for j in range(5,12):
        a=tronc[j]
        for t in (-1,1):
            b=a+v*t*r.uniform(.917,1.556)+u*r.uniform(-.461,.752)+Y*r.uniform(.057,.617)
            o.courbe([a,b.lerp(a,.638)-Y*.198,b],[.093,.071,.014],NOYER,TRONC,5)
            for i in range(13):
                d=radial(i*2.391+j)
                tige=b+d*r.uniform(.219,.994)+Y*r.uniform(-.224,.3)
                o.fut(b,tige,.017,.007,MELEZE,TRONC,4,cap=False)
                for k in (-1,0,1):
                    f=(d+d.cross(Y)*k*.943).normalized()
                    feuille(o,tige,f*r.uniform(.406,.622)+Y*r.uniform(-.215,.281),
                            f.cross(Y)*r.uniform(.145,.228),r.choice(FEUILLES),vent=13.)
                if i%7==1:
                    grappes(o,tige,r,r.uniform(.824,1.831) if s>0 else r.uniform(.451,1.177))
    for j in range(11):
        t=p+radial(j*1.436)*r.uniform(1.05,2.091)
        plante(o,t,r,True)
    # Touffes et aigrettes rejoignent les lanternes sans traverser le chemin.
    for i in range(41):
        a=point(s*r.uniform(4.813,6.293),0,r.uniform(8.97,22.731))
        plante(o,a,r,i%6==0)
        for j in range(9):
            b=a+radial(j*.831)*r.uniform(.105,.273)
            d=radial(j*2.399)
            h=r.uniform(.112,.318)
            o.face([b-d*.021,b+d*.021,b+Y*h+d.cross(Y)*.131],
                   r.choice(FEUILLES),FRUIT)


def construire(racine,nom):
    g=Fabrique(nom,"stachion",racine)
    contact=g.contact(CLE,"PavillonPluie")
    sol=g.lot(CLE,"PierresDuParvis")
    cour(sol,contact,g.r)
    porte=g.lot(CLE,"PorteDesNeuf")
    vantaux(porte,contact)
    charp=g.lot(CLE,"CharpenteDesAverses")
    charpente(g,charp,contact)
    toit=g.lot(CLE,"LanternonDePluie")
    couverture(toit,contact)
    abords=g.lot(CLE,"JardinDesCoupes")
    jardin(g,abords,contact)
    sous_bois=g.lot(CLE,"ArbresDeLaSortie")
    for s in (-1,1): frondaison(sous_bois,contact,g.r,s)
    assembler(g,sol,porte,charp,toit,abords,sous_bois,contact)
    g.finir(O+Y*2.7,22.)
