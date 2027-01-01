"""Stachion · les îlots, échoppes, portes et paliers du damier hors place.

Dessin 006-v1, en mètres est/haut/sud. L001, L002, L005, L019, L020,
L028 et L041 motivent les couleurs et les grandes formes. Les travées,
métiers, couronnements et détails sont propres au projet.
"""
from math import atan2, cos, sin, pi, ceil
from random import Random

from fabrique_blender import (
    Fabrique, X, Y, Z, point, radial, equerre, pale, disque, melange, anneau,
    PLEIN, BOIS, VITRE, LAMPE, GRÈS, ÉTOFFE, GRAVURE, CUIVRE, TERRE, ÉMAIL,
    LAITON, FER, OR, ROOT,
)
from karluin_rue import banne, pot, jardiniere, gerbe
import stachion_parcelles as plan

COQUE = "stachion_ilots"
DETAIL = "stachion_menuiseries"
MUR = "stachion_remparts"
PORTE = "stachion_boutiques"
ZERO = point(0., 0., 0.)
GRIS = "6a737c"
CENDRE = "525458"
SOMBRE = "323442"
TECK = "754832"
BOIS_BRUN = "493439"
CUIR = "965039"
CLAIR = "dfd4b8"
SABLE = "c9ae85"
ROUGE = "a74239"
VERT = "326c65"
BLEU = "38597b"
OR_FONCE = "a47140"
IVOIRE = "f1e2bb"
LAC = "559e9c"
SAUGE = "728c62"
CHAUD = ("ffcf83", "ffbc69", "ffdda4", "ffc48d")
LAQUES = (VERT, ROUGE, BLEU, "896137", "4d7382", "994f5d", "8a632a", "456149", LAC, "554977")


def modele(g, banque, nom, groupe):
    return g.lot(banque, nom, groupe, modele=True)


def socle(o, c, p, taille, ton, mat=GRÈS, u=X):
    o.bloc(p, taille, ton, mat, equerre(u))
    if c is not None:
        c.bloc(p, taille, GRIS, PLEIN, equerre(u))


def cadre(o, p, u, w, h, bois, mat, ep=.067, prof=.118):
    """Cadre rectiligne aux assemblages non superposés."""
    for s in (-1, 1):
        o.bloc(p+u*(s*(w-ep)/2), (ep,h,prof), bois, mat, equerre(u))
        o.bloc(p+Y*(s*(h-ep)/2), (w-2*ep,ep,prof), bois, mat, equerre(u))


def damier(d, p, u, cote, teinte, cle=0):
    """Petit jeu de seize touches émaillées, tel un carreau décalé dans le cadre."""
    v = u.cross(Y)
    d.bloc(p, (cote+.055,cote+.055,.072), OR_FONCE, LAITON, equerre(u))
    for j in range(4):
        for i in range(4):
            q = p+u*((i-1.5)*cote/4)+Y*((j-1.5)*cote/4)
            ton = OR if (i+j*4+cle)%7==0 else (teinte if (i*j+i+j+cle)%3 else CLAIR)
            d.bloc(q+v*.049, (cote*.216,cote*.216,.036), ton, ÉMAIL, equerre(u))


def lumignon(d, p, u, couleur):
    """Carrés de verre sur console en bronze. p à mi-lanterne contre le mur."""
    v = u.cross(Y)
    t = p+v*.495
    d.bloc(p+Y*.212, (.142,.592,.121), OR_FONCE, LAITON, equerre(u))
    d.poutre(p+Y*.406, t+v*.079+Y*.406, .067, SOMBRE, FER)
    d.poutre(p+Y*.069, p+v*.288+Y*.414, .048, OR, LAITON)
    d.bloc(t, (.337,.457,.337), couleur, LAMPE, equerre(u))
    for j in (-1,1):
        for k in (-1,1):
            d.bloc(t+u*.166*j+v*.166*k, (.029,.456,.029), SOMBRE, FER, equerre(u))
        d.bloc(t+Y*.225*j, (.392,.053,.392), OR, LAITON, equerre(u))
        d.bloc(t+Y*.278*j, (.287,.068,.287), SOMBRE, FER, equerre(u))
    d.bloc(t+Y*.357, (.042,.104,.042), OR, LAITON)
    d.boule(t-Y*.333, (.052,.077,.052), OR, LAITON, 6, 3)


def vitre(o, fiches, p, u, l, h, forme, vitrage):
    """La croisée et le linteau projettent une ombre, y compris au retour d'angle."""
    v = u.cross(Y)
    p = p+Y*(h/2)
    pale(o, p+v*.026, u,Y,l+.193,h+.188,SOMBRE,GRÈS)
    pale(o, p+v*.046, u,Y,l-.026,h-.05,vitrage,LAMPE if vitrage in CHAUD else VITRE)
    pale(o, p+v*.061, u,Y,.091,h+.047,BOIS_BRUN,BOIS)
    pale(o, p+v*.064+Y*h*.194, u,Y,l,.076,BOIS_BRUN,BOIS)
    ton = (CLAIR if forme%3 else SABLE)
    o.bloc(p-Y*(h*.5+.047)+v*.117,(l+.38,.145,.336),ton,GRÈS,equerre(u))
    fiches.append((p,u,l,h,forme%4))


def lame(d,p,l,h,e,ton,mat,verticale):
    """Face et deux chants. Les aboutages sont pris dans le châssis."""
    pale(d,p+Z*(e/2),X,Y,l,h,ton,mat)
    for s in (-1,1):
        if verticale:
            pale(d,p+X*(l/2*s),-Z*s,Y,e,h,ton,mat)
        else:
            pale(d,p+Y*(h/2*s),X,-Z*s,l,e,ton,mat)


def croisee(g, variante):
    """Les petits bois, jalousies et agrafes sont partagés entre les parcelles."""
    d = modele(g,DETAIL,"Jalousie"+str(variante),"Fenêtres")
    r = Random(2471+variante)
    couleur = (VERT,BLEU,ROUGE,TECK)[variante//4]
    forme = variante%4
    ton = CLAIR if forme%3 else SABLE
    p, u, v, l, h = ZERO, X, Z, 1.57, 1.68
    for s in (-1,1):
        lame(d,p+v*.095+u*s*(l+.035)*.5,.097,h+.12,.128,couleur,BOIS,True)
        lame(d,p+v*.095+Y*s*(h+.023)*.5,l-.062,.097,.128,couleur,BOIS,False)
        lame(d,p+u*(s*l*.25)+v*.092,.038,h,.048,BOIS_BRUN,BOIS,True)
    d.bloc(p+v*.089+Y*(h*.5+.134),(l+.49,.142,.252),ton,GRÈS,equerre(u))
    if forme%4 in (0,1):
        for s in (-1,1):
            q = p+u*((l*.5+.31)*s)+v*.089
            d.bloc(q, (.419,h+.053,.084),couleur,BOIS,equerre(u))
            for t in (-1,1):
                lame(d,q+u*(t*.189)+v*.057,.039,h+.053,.061,BOIS_BRUN,BOIS,True)
            for j in range(4):
                t = q+v*.051+Y*((j-1.5)*h*.233)
                lame(d,t,.345,.115,.045,melange(couleur,r.uniform(.79,1.22)),GRAVURE,False)
    elif forme%4 == 2:
        for j in range(3):
            t = p+u*(j-1)*l*.314+v*.221+Y*(h*.5+.102)
            d.bloc(t, (.115,.209,.081),OR_FONCE,LAITON,equerre(u))
    else:
        d.bloc(p+v*.187+Y*(h*.5+.236),(l*.56,.117,.18),couleur,ÉMAIL,equerre(u))
    g.ajouter(DETAIL,d)


def menuiseries(g, fiches, p, angle, sx, sz, teinte):
    """Replacer les baies après la rotation et l'étirement du corps de logis."""
    axe = radial(angle)
    face = axe.cross(Y)
    for t, u, l, h, forme in fiches:
        q = p+axe*(sx*t.x)+Y*t.y+face*(sz*t.z)
        a = angle+atan2(u.z,u.x)
        largeur, profondeur = (sx,sz) if abs(u.x)>.5 else (sz,sx)
        taille = (largeur*l/1.57,h/1.68,profondeur)
        g.pose(DETAIL,"Jalousie"+str(teinte*4+forme),q,a,taille,85)


def joints(g, bois, n, haut):
    """Panneaux de 12 modules, à l'échelle 1 indépendamment de la parcelle.

    L'entraxe des joints de 20 cm reste le même sur tous les îlots. Les
    battants en retrait disposent d'une version dégagée au rez-de-chaussée.
    """
    cle = ("Fibres" if bois else "Joints")+str(n)+("Etage" if haut else "Sol")
    d = modele(g, DETAIL, cle, "Assises")
    a, b = (3.4 if haut else .4), 4.+(n-1)*3.2-.2
    teinte = "624331" if bois else "727477"
    mat = BOIS if bois else GRÈS
    for i in range(12):
        pale(d, X*(i*.2-1.2)+Y*((a+b)/2)+Z*.008, X,Y,.008,b-a,teinte,mat)
    for j in range(round((b-a)*5)):
        pale(d, Y*(a+j*.2)+Z*.011,X,Y,2.4,.009,teinte,mat)
    g.ajouter(DETAIL,d)


def parois(g, p, angle, l, e, n, bois):
    for i in range(4):
        a = angle+i*pi/2
        u = radial(a)
        v = u.cross(Y)
        w, ep = (l,e) if i%2 == 0 else (e,l)
        count = int((w-.22)/2.4)
        for j in range(count):
            x = (j-(count-1)*.5)*2.4
            haut = i == 0 and abs(x)-1.2 < 1.45*l/plan.LARGEUR
            cle = ("Fibres" if bois else "Joints")+str(n)+("Etage" if haut else "Sol")
            g.pose(DETAIL, cle, p+v*(ep*.5)+u*x, a, distance=37)


def balcon(o, d, c, p, u, l, couleur):
    v = u.cross(Y)
    socle(o,c,p+v*.51-Y*.08,(l,.168,1.127),CLAIR,GRÈS,u)
    for s in (-1,1):
        q = p+u*((l/2-.117)*s)
        d.poutre(q-Y*.754,q+v*.917-Y*.132,.142,TECK)
        o.bloc(q+v*.519+Y*.476,(.181,.937,1.047),couleur,BOIS,equerre(u))
        c.bloc(q+v*.519+Y*.476,(.181,.937,1.047),GRIS,PLEIN,equerre(u))
    q = p+v*1.012
    o.bloc(q+Y*.944,(l+.15,.126,.184),couleur,BOIS,equerre(u))
    o.bloc(q+Y*.155,(l-.16,.117,.131),BOIS_BRUN,BOIS,equerre(u))
    c.bloc(q+Y*.491,(l,.978,.145),GRIS,PLEIN,equerre(u))
    for j in range(1,13):
        t = q+u*(j/13-.5)*(l-.098)
        d.bloc(t+Y*.552,(.065,.822,.078),SOMBRE,FER,equerre(u))
        if j%3==2:
            d.bloc(t+Y*.493,(.161,.161,.131),OR,LAITON,equerre(u))


def maison(g, cle, profil, l, e, bois=False):
    """Porte au sud du modèle, avec feuillure et porche de 44 cm de profondeur."""
    niveaux, pierre, angle, couleur, k = profil
    p = ZERO
    o = modele(g, COQUE, cle, "Îlots")
    c = g.contact(COQUE,cle)
    d = modele(g, DETAIL,"Fentes"+cle,"Croisées")
    fiches = []
    r = Random(19719+sum((i+1)*ord(v) for i,v in enumerate(cle)))
    m = BOIS if bois else GRÈS
    blanche = cle=="BlancheNord"
    moyenne = cle=="ChambresEst"
    base = 5.6 if blanche else 4.
    h = base+3.2*(niveaux-1)
    # Quatre parties dont les arêtes d'entrée restent libres sous le linteau.
    socle(o,c,p-Y*1.79,(l,3.58,e),GRIS)
    socle(o,c,p+Y*((h+3.)/2),(l,h-3.,e),pierre,m)
    socle(o,c,p+Y*1.5-Z*.22,(l,3.,e-.44),pierre,m)
    for s in (-1,1):
        q = p+X*(s*(l+2.4)*.25)+Z*(e/2-.22)+Y*1.5
        socle(o,c,q,((l-2.4)/2,3.,.44),pierre,m)
    # Le seuil principal, la niche et son appui sont propres à la coque.
    f = p+Z*(e/2)
    socle(o,c,f-Z*.181+Y*.035,(2.396,.072,.584),SABLE)
    o.bloc(f-Z*.387+Y*1.47,(2.386,2.891,.093),BOIS_BRUN,BOIS)
    # Le bandeau plonge dans les soubassements du côté bas.
    for y, debord, ep, ton in [(.219,.085,.357,GRIS),(base-.226,.109,.198,angle),
                              (h-.169,.171,.23,couleur),(h+.015,.302,.147,angle)]:
        if y < 1:
            for t in (-1,1):
                q = p+X*t*(l/2-.075)+Y*y
                o.bloc(q,(.241,ep,e+debord),ton,GRÈS)
            o.bloc(p-Z*(e/2)+Y*y,(l+.071,ep,.094),ton,GRÈS)
        else:
            o.bloc(p+Y*y,(l+debord,ep,e+debord),ton,GRÈS)
    socle(o,c,p+Y*(h+.139),(l+.228,.129,e+.228),melange(pierre,.85))
    for i,v in enumerate((Z,-X,-Z,X)):
        u = Y.cross(v)
        w, ep = (l,e) if i%2==0 else (e,l)
        a = p+v*(ep/2)
        pilier = a-u*(w/2-.19)
        o.bloc(pilier+Y*(h/2-.72),(.415,h+1.293,.159),angle,m,equerre(u))
        for j in range(8):
            b = pilier+Y*(.3+j*.398)+v*.081
            d.bloc(b,(.41 if j%2 else .53,.371,.095),
                   melange(angle,.75+.33*r.random()),m,equerre(u))
        for et in range(niveaux):
            y = base+3.2*(et-1) if et else 0.
            count = max(3,round(w/(3.75 if et else 4.22)))
            if blanche and i==0:
                count = 9
            if not et and i==0 and count%2==0:
                count -= 1
            if (not et and i==0) or (et and i==0 and (moyenne or k in (3,6))):
                count = max(3,count|1)
            for j in range(count):
                x = (j-(count-1)*.5)*(w-1.04)/count
                if i==0 and not et and abs(x)<2.78:
                    continue
                principale = i==0 and (k in (0,2,5,7) or moyenne)
                laterale = i==1+k%3 and (bois or k in (1,3,7))
                loggia = (principale or laterale) and et==1 and j==count//2
                hh = 2.54 if loggia else (1.84 if not et else 1.68)
                ww = min((w-1.04)/count-1.21, 1.57 if et else 2.053)
                if moyenne and i in (0,1) and j>=count-2 and et:
                    ww, hh = min((w-1.04)/count-.763, 2.46), 2.26
                hauteur = .266 if loggia else (.67 if et else .958)
                if blanche and not et:
                    hauteur += (0 if i==0 else 2.356 if i==2 else (1.-x*(1 if i==1 else -1)/w*2)*1.12)
                q = a+u*x+Y*(y+hauteur)
                vitrage = r.choice(CHAUD) if r.random()<.19 else ("68959b" if et else "487077")
                # Baies jumelles de l'auberge, le grand format laisse la place aux agrafes.
                forme = 2 if ww>2.3 else k+et+i
                vitre(o,fiches,q,u,ww,hh,forme,vitrage)
                if loggia:
                    balcon(o,d,c,a+u*x+Y*(y+.157),u,3.37,couleur)
                elif i and not et and j==(count-1 if k%2 else 0) and (k+i)%3==1:
                    # Un auvent de service sur une seule travée, à l'écart de la porte.
                    banne(d,q+Y*(hh+.419),u,ww+1.076,.889,.239,couleur,5,False,CLAIR)
                    jardiniere(d,q+Y*.077+v*.035,u,r)
                elif j==0 and et==1 and i==(1 if k%2 else 0):
                    jardiniere(d,q-v*.018+Y*.064,u,r)
            if et and et<niveaux-1 and (k+i)%2==0:
                o.bloc(a+Y*(y+3.175)+v*.071,(w+.192,.105,.198),angle,GRÈS,equerre(u))
        if i and i!=(1+k%3):
            # Descente d'eau pluviale et colliers, à l'abri du retour d'angle.
            q = a+u*(w/2-.543)+v*.117
            d.bloc(q+Y*(h/2-.733),(.108,h+1.308,.119),OR_FONCE,CUIVRE,equerre(u))
            for j in range(1,round(h/1.76)+1):
                d.bloc(q+Y*(j*1.745-.86),(.168,.067,.219),SOMBRE,FER,equerre(u))
            d.bloc(q+Y*(h-.358),(.353,.31,.217),OR,CUIVRE,equerre(u))
        if bois and i:
            # Traverse, deux jambes de force et abouts des solives sous la coursive.
            q = a+Y*(base-.39)+v*.118
            o.bloc(q,(w,.22,.186),BOIS_BRUN,BOIS,equerre(u))
            for s in (-1,1):
                b = q+u*(s*(w*.5-.279))
                d.poutre(b-Y*1.067,b-s*u*.992,.151,TECK)
            for j in range(1,round(w/1.167)):
                d.bloc(q+u*(j/round(w/1.167)-.5)*w+v*.146,
                       (.183,.19,.243),CUIR,BOIS,equerre(u))
        # Un relevé de maçonnerie protège les toits plats où l'on peut atterrir.
        b = a-v*.125+Y*(h+.201)
        hauteur = .613 if k%3 else .823
        socle(o,c,b+Y*(hauteur/2),(w-.213,hauteur,.257),pierre,m,u)
        o.bloc(b+Y*hauteur,(w-.124,.119,.349),angle,GRÈS,equerre(u))
        for j in (-1,1):
            d.bloc(b+u*j*(w*.5-.271)+Y*(hauteur+.055),(.521,.243,.478),couleur,ÉMAIL,equerre(u))
        # Rosaces orthogonales filantes sous la rive.
        if k%3==1:
            for j in range(1,round(w/.74)):
                q = a+u*(j/round(w/.74)-.5)*w+Y*(h-.189)+v*.125
                d.bloc(q,(.154,.152,.073),OR_FONCE,LAITON,equerre(u))
    # Les deux auberges conservent leurs propres modèles et leur orientation.
    if blanche:
        for i in range(8):
            q = f+X*(i-3.5)*((l-1.04)/9)
            o.bloc(q+Y*(h*.5),(.529,h,.36),CLAIR,GRÈS)
            o.bloc(q+Y*.251,(.827,.513,.596),GRIS,GRÈS)
            o.bloc(q+Y*(h-.431),(.841,.451,.599),SABLE,GRÈS)
        for i in (-1,1):
            d.bloc(f+X*1.733*i+Y*4.673,(.76,.876,.31),couleur,ÉMAIL)
            damier(d,f+X*1.733*i+Y*4.673+Z*.16,X,.585,OR)
    g.ajouter(COQUE,o,c)
    g.ajouter(DETAIL,d)
    return fiches



def etal(o, d, c, q, k, couleur):
    """Étals sous les toiles. Les récipients sont de vrais volumes."""
    socle(o,c,q+Y*.322,(3.296,1.31,.895),TECK,BOIS)
    socle(o,c,q+Y*.971,(3.457,.114,.988),SABLE,BOIS)
    for i in range(-4,5):
        d.bloc(q+X*i*.354+Y*.48+Z*.462,(.327,.744,.039),melange(couleur,1+.12*cos(i*3.759)),BOIS)
    for s in (-1,1):
        a = q+X*1.581*s
        o.bloc(a+Y*1.539+Z*.286,(.097,3.55,.091),BOIS_BRUN,BOIS)
        d.bloc(a+Y*1.364+Z*.282,(.11,.104,.112),OR,LAITON)
    if k==4:  # bols de la terre à feu
        for i in range(7):
            t = q+Y*1.032+X*(i-3)*.417+Z*(.106 if i%2 else -.095)
            pot(d,t,.194,.28+.26*abs(sin(i*2.311)),(CUIR,VERT,CLAIR)[i%3],True,8)
    elif k==5:  # livres aux reliures teintes
        for i in range(4):
            for j in range((2,4,3,5)[i]):
                a = q+X*(i-1.5)*.696+Y*(1.105+j*.129)+Z*(.071*cos(i*3.59+j*1.7))
                b = (VERT,BLEU,ROUGE,OR_FONCE)[(2*i+j)%4]
                d.bloc(a,(.623,.121,.516),b,BOIS)
                d.bloc(a+Z*.259,(.541,.072,.016),IVOIRE,PLEIN)
                d.bloc(a+Z*.275+X*.191,(.053,.111,.022),OR_FONCE,LAITON)
    elif k==6:  # bobines de fil
        for i in range(8):
            t = q+Y*1.032+X*(i-3.5)*.387
            h = .232+.15*(i%3)
            d.fut(t,t+Y*h,.154,.154,LAQUES[i],ÉTOFFE,10)
            for y in (0.,h):
                disque(d,t+Y*y,Y,.176,.039,SABLE,BOIS,10)
            d.fut(t+Y*h,t+Y*(h+.074),.06,.06,TECK,BOIS,7)
    else:  # mosaïste
        for i in range(4):
            t = q+X*(i-1.5)*.731+Y*1.342
            d.bloc(t,(.68,.632,.17),CUIR,TERRE)
            damier(d,t+Z*.101,X,.504,LAQUES[i],i)


def enseigne(d, p, k, couleur):
    """Carré suspendu en laiton, percé d'un signe différent selon le comptoir."""
    d.bloc(p+Y*.079,(.121,.459,.139),BOIS_BRUN,FER)
    d.poutre(p,p+Z*1.391,.074,OR_FONCE,LAITON)
    d.poutre(p-Y*.342,p+Z*.568,.061,SOMBRE,FER)
    q = p+Z*.856-Y*.582
    d.bloc(q,(.117,.701,.714),couleur,BOIS)
    for s in (-1,1):
        t = q+X*.073*s
        u = -Z*s
        cadre(d,t,u,.734,.724,OR,LAITON,.061,.041)
        for i in (-1,0,1):
            # Quatre marques à partir de la mosaïque des rues, lisibles de profil.
            w = .136 if k%2 else .104
            a = t+u*(i*.164)+X*.038*s+Y*(i*.125 if k in (4,7) else .0)
            d.bloc(a,(.055,.111+(.187 if (k+i)%3==0 else .024),w),IVOIRE,ÉMAIL)
        d.poutre(p+Z*(.856+s*.234),q+Z*.234*s+Y*.342,.026,SOMBRE,FER)


def devanture(g, k):
    cle = "Porche"+str(k)
    o = modele(g,PORTE,cle,"Seuils")
    d = modele(g,DETAIL,"Marqueterie"+str(k),"Ferrements")
    c = g.contact(PORTE,cle)
    couleur = LAQUES[k]
    bois = (TECK,"784437","815540","67403a","835743")[k%5]
    r = Random(621512+k)
    # La menuiserie est solidaire de la niche. Le contact suit le vantail.
    c.bloc(-Z*.337+Y*1.46,(2.394,2.92,.133),GRIS,PLEIN)
    for i in range(10):
        p = X*(i-4.5)*.213+Y*1.32-Z*.302
        o.bloc(p,(.206,2.486,.083),melange(bois,.81+.32*r.random()),BOIS)
    o.bloc(Y*2.718-Z*.311,(2.196,.358,.094),CHAUD[k%4],LAMPE)
    for s in (-1,1):
        q = X*1.127*s
        o.bloc(q+Y*1.51-Z*.198,(.151,2.961,.353),couleur,BOIS)
        for j in range(15):
            t = X*s*1.307+Y*(.109+j*.2)+Z*.055
            d.bloc(t,(.207,.193,.196),melange(CLAIR,.79+.23*r.random()),GRÈS)
            if (j+k)%3==0:
                d.bloc(t+X*s*.212,(.198,.193,.151),SABLE if k%2 else GRIS,GRÈS)
        for y in (.491,2.111):
            t = X*s*.564+Y*y-Z*.231
            d.bloc(t,(.94,.127,.072),SOMBRE,FER)
            for j in range(4):
                disque(d,t+X*(j-1.5)*.237+Z*.041,Z,.027,.023,OR,LAITON,6)
        o.bloc(X*s*.052+Y*1.326-Z*.228,(.087,2.486,.074),BOIS_BRUN,BOIS)
        a = X*s*.243+Y*1.318-Z*.183
        disque(d,a,Z,.106,.067,OR_FONCE,LAITON,8)
        disque(d,a+Z*.047,Z,.039,.096,OR,LAITON,8)
        anneau(d,a+Z*.09-Y*.081,X,Y,.083,.012,OR,LAITON,12)
        if k%3==0 or k>=8:
            lumignon(d, X*s*1.793+Y*2.362, X, CHAUD[k%4])
        elif s==1:
            lumignon(d, X*s*1.743+Y*2.176, X, CHAUD[k%4])
    for y in (2.527,2.931):
        o.bloc(Y*y-Z*.184,(2.257,.097,.241),couleur,BOIS)
    for i in range(1,8):
        d.bloc(X*(i-4)*.26+Y*2.754-Z*.236,(.028,.393,.042),BOIS_BRUN,FER)
    for j in range(3):
        o.bloc(Z*(.038+j*.038)+Y*(3.073+.124*j),
               (2.968+.37*j,.133,.178+.146*j), (CLAIR,couleur,SABLE)[j],GRÈS)
    damier(d,Y*1.681+X*.639-Z*.212,X,.391,couleur,k)
    if 4<=k<8:
        s = 1 if k%2 else -1
        q = X*s*4.143+Z*.719
        etal(o,d,c,q,k,couleur)
        banne(o,X*s*4.143+Y*3.432,X,4.632,1.847,.516,couleur,7,True,IVOIRE)
        enseigne(d,-X*s*2.577+Y*3.561,k,couleur)
        jardiniere(d,-X*s*4.187+Y*1.027+Z*.038,X,r)
    elif k in (1,3,8):
        # Une marquise peu profonde sur des consoles carrées.
        o.bloc(Y*3.385+Z*.724,(4.563,.142,1.552),couleur,CUIVRE)
        for s in (-1,1):
            d.poutre(X*s*2.072+Y*2.79,X*s*2.072+Y*3.332+Z*1.261,.119,BOIS_BRUN)
            d.bloc(X*s*2.074+Y*3.271+Z*.67,(.146,.146,1.33),TECK,BOIS)
        if k==8:
            damier(d,Y*3.654+Z*.196,X,.473,VERT,5)
    elif k==9:
        banne(o,Y*4.205,X,6.372,1.61,.639,couleur,9,False,CLAIR)
    else:
        jardiniere(d,X*(4.145 if k else -4.145)+Y*1.033+Z*.033,X,r)
    g.ajouter(PORTE,o,c)
    g.ajouter(DETAIL,d)


def terrasse(g, k):
    cle = "Terrasse"+str(k)
    o = modele(g,COQUE,cle,"Couvertures")
    d = modele(g,DETAIL,"Finition"+str(k),"Lignes de ciel")
    c = g.contact(COQUE,cle)
    col = LAQUES[(k+3)%len(LAQUES)]
    r = Random(6904+k*77)
    if k in (0,1,2):
        # Claustras au soleil, traverses de deux longueurs et toiles décalées.
        p = X*(k-1)*1.13
        for i in (-1,1):
            for s in (-1,1):
                q = p+X*2.862*i+Z*1.84*s
                socle(o,c,q+Y*1.311,(.188,2.622,.184),TECK,BOIS)
                d.bloc(q+Y*.177,(.347,.375,.344),SABLE,GRÈS)
                d.bloc(q+Y*2.432,(.264,.129,.256),OR_FONCE,LAITON)
            o.bloc(p+Z*(i*1.842)+Y*2.583,(6.429,.204,.188),BOIS_BRUN,BOIS)
        for j in range(9):
            y = p+X*(j-4)*.739+Y*2.717
            o.bloc(y,(.142,.166,4.52),TECK,BOIS)
            if j < 8 and (k==0 or (j+k)%3):
                pale(o,y+X*.372+Y*.072,X,-Z,.744,4.227,col if j%2 else CLAIR,ÉTOFFE)
        c.bloc(p+Y*2.712,(6.11,.14,4.15),GRIS,PLEIN)
        for j in range(3):
            q = p-X*2.164+Z*(j-1)*.84
            pot(d,q,.304,.532,LAQUES[2*j],False,7)
            gerbe(d,q+Y*.51,r,1.16,n=7)
    elif k in (3,4):
        # Un minuscule séchoir à claire-voie et une rangée de pots vernissés.
        p = X*1.738-Z*.528
        socle(o,c,p+Y*1.202,(3.363,2.404,3.617),SABLE if k==3 else GRIS)
        socle(o,c,p+Y*2.499,(3.66,.196,3.862),col,CUIVRE)
        for side in (X,-X,Z,-Z):
            u = Y.cross(side)
            q = p+side*(1.817 if side.z else 1.691)+Y*1.748
            pale(o,q,u,Y,2.65,.719,SOMBRE,GRÈS)
            for j in range(4):
                d.bloc(q+side*.073+Y*(j-1.5)*.187,(2.684,.106,.133),TECK,BOIS,equerre(u))
        for i in range(4):
            q = p-X*2.26+Z*(i-1.5)*.722
            pot(d,q,.323,.493,CUIR if i%2 else VERT)
            gerbe(d,q+Y*.48,r,.943,n=9)
    else:
        # Deux souches et une glacière carrée au toit de cuivre.
        for j in range(2):
            q = X*(j*2-1)*2.481+Z*(j-1.222)
            h = .93+j*.75+(k-5)*.21
            socle(o,c,q+Y*h*.5,(.846,h,.897),GRIS)
            socle(o,c,q+Y*(h+.073),(1.068,.15,1.098),CLAIR)
            for s in (-1,1):
                d.bloc(q+X*.328*s+Y*(h+.292),(.105,.314,.773),BOIS_BRUN,FER)
            o.bloc(q+Y*(h+.522),(.985,.157,.946),col,CUIVRE)
            c.bloc(q+Y*(h+.333),(.764,.479,.776),GRIS,PLEIN)
        if k!=5:
            socle(o,c,Z*2.498+Y*.277,(3.963,.559,1.987),col,CUIVRE)
            for j in range(5):
                d.bloc(Z*2.498+Y*.572+X*(j-2)*.768,(.719,.05,1.942),LAC,VITRE)
    g.ajouter(COQUE,o,c)
    g.ajouter(DETAIL,d)


def estrade(g):
    """Appui continu des étals des quatre halles en pente. Accès par le nord."""
    o = modele(g,COQUE,"Estrade","Marchés")
    c = g.contact(COQUE,o.nom)
    socle(o,c,-Y*.946,(8.129,1.818,8.129),CENDRE)
    socle(o,c,-Y*.093,(8.216,.186,8.216),SABLE)
    o.bloc(-Y*.216,(8.162,.109,8.162),TECK,BOIS)
    g.ajouter(COQUE,o,c)


def halle(g, k):
    cle = "Halle"+str(k)
    o = modele(g,COQUE,cle,"Marchés")
    c = g.contact(COQUE,cle)
    d = modele(g,DETAIL,"Dessous"+str(k),"Étalages")
    couleur = (VERT,ROUGE,BLEU)[k]
    for i in (-1,1):
        for j in (-1,1):
            t = X*(i*3.638)+Z*(j*3.638)
            socle(o,c,t+Y*1.382,(.418,5.434,.42),TECK,BOIS)
            socle(o,c,t-Y*.141,(.77,1.71,.766),GRIS)
            o.bloc(t+Y*3.852,(.74,.351,.748),SABLE,GRÈS)
            for u in (-X*i,-Z*j):
                d.poutre(t+Y*2.83,t+u*1.171+Y*3.986,.167,TECK)
            lumignon(d,t+X*i*.231+Y*2.29,Z*(-i),CHAUD[k])
    for v in (X,-X,Z,-Z):
        u = Y.cross(v)
        q = v*3.667+Y*4.066
        o.bloc(q,(8.578,.292,.332),couleur,BOIS,equerre(u))
        d.bloc(q+v*.188-Y*.074,(8.55,.069,.066),OR_FONCE,LAITON,equerre(u))
        for j in range(9):
            b = v*4.342+Y*4.342+u*(j-4)*.917
            o.bloc(b,(.903,.423,.172),couleur if j%2 else CLAIR,ÉTOFFE,equerre(u))
            d.bloc(b-Y*.223,(.894,.052,.171),OR,LAITON,equerre(u))
    socle(o,c,Y*4.36,(8.836,.216,8.836),couleur,CUIVRE)
    socle(o,c,Y*4.838,(4.681,.803,4.681),SOMBRE,BOIS)
    socle(o,c,Y*5.312,(5.063,.219,5.063),couleur,CUIVRE)
    for v in (X,-X,Z,-Z):
        u = Y.cross(v)
        for j in range(5):
            pale(o,Y*4.811+v*2.357+u*(j-2)*.879,u,Y,.71,.478,CHAUD[k],LAMPE)
    if k==1:
        etal(o,d,c,-Z*1.09,4,couleur)
    elif k==2:
        etal(o,d,c,-Z*1.3,5,couleur)
        etal(o,d,c,-Z*.04,7,couleur)
    else:
        for i in (-1,1):
            a = Z*i*2.506
            socle(o,c,a+Y*.453,(3.83,.148,.666),TECK,BOIS)
            for j in (-1,1):
                q = a+X*j*1.271
                socle(o,c,q-Y*.169,(.346,1.134,.486),GRIS)
    g.ajouter(COQUE,o,c)
    g.ajouter(DETAIL,d)


# Jour, largeur des piles, hauteur, hauteur libre, dominante.
SECTIONS = {
    "Rue": (7.6,3.8,10.4,5.3,GRIS),
    "Avenue": (16.,6.2,15.2,7.8,VERT),
    "Levant": (30.,6.2,17.4,9.,BLEU),
    "Angle": (0.,8.4,20.,0.,ROUGE),
}


def rempart(g):
    o = modele(g,MUR,"Courtine","Enceinte")
    c = g.contact(MUR,o.nom)
    d = modele(g,DETAIL,"Gouttes","Enceinte fine")
    socle(o,c,Y*2.19,(10.,10.82,3.41),"878d96")
    for h, ep, t, couleur in ((.67,3.674,1.18,GRIS),(1.314,3.752,.142,SABLE),
                                (6.62,3.614,.372,CENDRE),(7.193,3.793,.714,"a8a5a1")):
        o.bloc(Y*h,(10.,t,ep),couleur,GRÈS)
    for s in (-1,1):
        socle(o,c,Z*s*1.493+Y*8.01,(10.,.828,.45),"979895")
        o.bloc(Z*s*1.488+Y*8.462,(10.,.138,.583),CLAIR,GRÈS)
        for j in range(5):
            q = X*(j-2)*2.+Z*1.75*s
            o.bloc(q+Y*6.66,(.531,1.03,.282),CENDRE,GRÈS)
            d.bloc(q+Y*6.34+Z*.153*s,(.286,.331,.074),OR_FONCE,LAITON)
        for j in range(14):
            pale(d,Z*1.713*s+Y*(1.598+j*.358),X*s,Y,9.997,.013,CENDRE,GRÈS)
        for j in range(12):
            pale(d,Z*1.717*s+Y*3.91+X*(j-5.5)*.81,X*s,Y,.016,4.957,CENDRE,GRÈS)
    g.ajouter(MUR,o,c)
    g.ajouter(DETAIL,d)


def pile(g, genre):
    _, l, h, seuil, teinte = SECTIONS[genre]
    e = l+1.12
    cle = "Pile"+genre
    o = modele(g,MUR,cle,"Enceinte")
    c = g.contact(MUR,cle)
    d = modele(g,DETAIL,"Lanternons"+genre,"Enceinte fine")
    socle(o,c,Y*((h-3.1)/2),(l,h+3.1,e),"949ba2")
    for y, t, saillie, couleur in ((.27,1.946,.474,GRIS),(1.32,.231,.523,SABLE),
                                     (h-3.141,.435,.346,GRIS),(h-2.782,.251,.512,CLAIR),
                                     (h-2.07,1.183,.273,teinte),(h-1.511,.116,.344,OR_FONCE),
                                     (h-1.246,.44,.735,CENDRE),(h-.529,1.033,.894,"b0aeac")):
        o.bloc(Y*y,(l+saillie,t,e+saillie),couleur,GRÈS)
    socle(o,c,Y*(h+.077),(l+1.04,.157,e+1.04),CLAIR)
    for v in (Z,-Z,X,-X):
        u = Y.cross(v)
        w, ep = (l,e) if v.z else (e,l)
        q = v*(ep/2)
        for s in (-1,1):
            t = q+u*(s*(w*.5-.338))
            o.bloc(t+Y*h*.416,(.441,h*.819,.339),CLAIR,GRÈS,equerre(u))
            for j in range(3):
                d.bloc(t+Y*(2.958+j*1.32)+v*.18,(.481,.183,.137),teinte,ÉMAIL,equerre(u))
        m = 3 if genre=="Rue" else 5
        for j in range(m):
            t = q+u*((j-(m-1)*.5)*(w-.51)/m)
            o.bloc(t+Y*(h-2.115)+v*.189,(.368,.761,.167),SOMBRE,GRÈS,equerre(u))
            pale(o,t+Y*(h-2.123)+v*.286,u,Y,.213,.537,CHAUD[(j+m)%4],LAMPE)
            d.bloc(t+Y*(h-2.47)+v*.294,(.421,.131,.127),SABLE,GRÈS,equerre(u))
            if j%2==0:
                t0 = t+v*.206+Y*(h+.596)
                o.bloc(t0,((w+.143)/m*.878,.891,.465),teinte,GRÈS,equerre(u))
        if v.z:
            lumignon(d,q+Y*3.76,u,CHAUD[2])
            damier(d,q+Y*(h-4.51)+v*.021,u,1.021,teinte,0 if genre=="Rue" else 4)
        elif genre!="Angle":
            # Chaque piédroit reçoit une frise lisible à travers l'embrasure.
            milieu = q+v*.054+Y*(seuil*.366+1.164)
            hauteur = seuil*.49
            largeur = min(3.13,w-.847)
            pale(o,milieu,u,Y,largeur,hauteur,teinte,ÉMAIL)
            cadre(d,milieu+v*.049,u,largeur+.107,hauteur+.124,SABLE,GRÈS,.126,.159)
            damier(d,milieu+v*.047,u,1.213,BLEU,3)
            for j in (-1,1):
                t = milieu+u*j*(largeur/2-.309)
                d.bloc(t+v*.063,(.079,hauteur-.287,.135),CLAIR,GRÈS,equerre(u))
                d.bloc(t+v*.149,(.247,.247,.067),OR,LAITON,equerre(u))
            for j in (-1,1):
                t = milieu+Y*j*(hauteur/2-.289)
                d.bloc(t+v*.042,(largeur-.762,.063,.133),OR_FONCE,LAITON,equerre(u))
    if genre in ("Avenue","Levant","Angle"):
        y = h+.157
        socle(o,c,Y*(y+.985),(l*.68,1.97,e*.669),GRIS)
        for v in (Z,-Z,X,-X):
            u = Y.cross(v)
            t = v*((e*.669 if v.z else l*.68)*.5+.013)+Y*(y+1.)
            for j in (-1,0,1):
                pale(o,t+u*j*1.138,u,Y,.866,1.28,CHAUD[1],LAMPE)
                cadre(d,t+u*j*1.138+v*.046,u,.943,1.351,TECK,BOIS)
        socle(o,c,Y*(y+2.133),(l*.831,.327,e*.837),teinte,CUIVRE)
        for i in range(3):
            o.bloc(Y*(y+2.448+i*.294),(2.77-i*.635,.308,2.77-i*.635),teinte,CUIVRE)
        o.fut(Y*(y+2.762),Y*(y+4.566),.143,.047,OR,LAITON,8)
        o.boule(Y*(y+4.376),(.232,.275,.232),OR,LAITON,8,4)
        c.bloc(Y*(y+2.803),(2.761,1.052,2.761),GRIS,PLEIN)
    g.ajouter(MUR,o,c)
    g.ajouter(DETAIL,d)


def porche(g, genre):
    """Le linteau étagé laisse l'axe du passage entièrement ouvert jusqu'au sol."""
    l, _, _, seuil, teinte = SECTIONS[genre]
    o = modele(g,MUR,"Passage"+genre,"Enceinte")
    c = g.contact(MUR,o.nom)
    d = modele(g,DETAIL,"Attique"+genre,"Enceinte fine")
    socle(o,c,Y*(seuil+1.223),(l+1.,2.446,3.641),"a09d97")
    socle(o,c,Y*(seuil+2.551),(l+1.,.232,3.92),CLAIR)
    for i in range(3):
        for s in (-1,1):
            w = (3-i)*min(l*.049,.872)
            q = X*(s*(l*.5-w*.5))+Y*(seuil-.169-i*.332)
            socle(o,c,q,(w+.247,.338,3.709),teinte if i==1 else GRIS)
    for s in (-1,1):
        u, v = X*s, Z*s
        p = v*1.86+Y*(seuil+1.244)
        o.bloc(p,(l,.986,.233),teinte,ÉMAIL)
        for t in (-1,1):
            o.bloc(p+Y*t*.54,(l,.118,.296),OR_FONCE,LAITON)
        nb = round(l/1.26)
        for i in range(1,nb):
            q = p+u*(i/nb-.5)*l+v*.147
            if abs((i/nb-.5)*l)<.781:
                continue
            cadre(d,q,u,.524,.511,CLAIR,GRÈS,.081,.094)
            d.bloc(q+v*.036,(.191,.191,.144),OR,LAITON)
        o.bloc(p+v*.114,(1.636,1.708,.402),SABLE,GRÈS)
        damier(d,p+v*.325,u,1.195,teinte,nb)
        for x in (-1,1):
            t = p+u*(x*(l*.5-1.12))
            lumignon(d,t+v*.184-Y*.819,u,CHAUD[1])
    g.ajouter(MUR,o,c)
    g.ajouter(DETAIL,d)


def enceinte(g):
    rempart(g)
    for nom in SECTIONS:
        pile(g,nom)
        if nom!="Angle":
            porche(g,nom)
    for s in (-1,1):
        for t in (-1,1):
            z = plan.Z0+t*plan.RAYON
            q = point(plan.X0+s*plan.RAYON, plan.sol(z), z)
            g.pose(MUR,"PileAngle",q)
            g.pose(DETAIL,"LanternonsAngle",q,distance=165)
    for cote,angle in (("nord",pi),("sud",0.),("est",-pi/2),("ouest",pi/2)):
        horizontal = cote in ("nord","sud")
        centre = plan.X0 if horizontal else plan.Z0

        def position(c):
            x = c if horizontal else plan.X0+(plan.RAYON if cote=="est" else -plan.RAYON)
            z = c if not horizontal else plan.Z0+(plan.RAYON if cote=="sud" else -plan.RAYON)
            return point(x,plan.sol(z),z)

        def mur(a,b):
            # Le terrain est porté par l'autre scène. Par tronçons courts,
            # les terrasses de la muraille suivent sa pente sans porte-à-faux.
            nombre = max(1,ceil((b-a)/13.6))
            largeur = (b-a)/nombre
            if largeur<=0:
                raise ValueError(f"Courtine inversée · {cote} · {a} ↔ {b}")
            for j in range(nombre):
                p = position(a+(j+.5)*largeur)
                e = (largeur*.1,1.,1.)
                g.pose(MUR,"Courtine",p,angle,e)
                g.pose(DETAIL,"Gouttes",p,angle,e,80)

        debut = centre-plan.RAYON+3.697
        for c,jour,genre in plan.portes(cote):
            standard,l,_,_,_ = SECTIONS[genre]
            mur(debut,c-jour/2-l+.369)
            debut = c+jour/2+l-.369
            p = position(c)
            e = (jour/standard,1.,1.)
            g.pose(MUR,"Passage"+genre,p,angle,e)
            g.pose(DETAIL,"Attique"+genre,p,angle,e,160)
            for s in (-1,1):
                q = position(c+s*(jour+l)/2)
                g.pose(MUR,"Pile"+genre,q,angle)
                g.pose(DETAIL,"Lanternons"+genre,q,angle,distance=143)
                if genre!="Rue":
                    g.eclairer(q+Y*3.72+radial(angle+pi/2)*(l/2+1.094),CHAUD[2],6.21,.87)
        mur(debut,centre+plan.RAYON-3.697)


def construire(racine, nom):
    g = Fabrique(nom,"stachion",racine)
    baies = {}
    for k in range(16):
        croisee(g,k)
    for bois, profils, suffixe in ((False,plan.PIERRE,"Gres"),(True,plan.BOIS,"Cedre")):
        for k,profil in enumerate(profils):
            cle = suffixe+str(k)
            baies[cle] = maison(g,cle,profil,plan.LARGEUR,plan.LARGEUR,bois)
        for niveaux in (2,3,4):
            for haut in (False,True):
                joints(g,bois,niveaux,haut)
    for k in range(10):
        devanture(g,k)
    estrade(g)
    for k in range(3):
        halle(g,k)
    for k in range(8):
        terrasse(g,k)
    parcelles = list(plan.parcelles(ROOT))
    if len(parcelles)!=330:
        raise ValueError("Le dessin de Stachion a changé. Vérifier les emprises avant de reposer les îlots.")
    for parcelle in parcelles:
        i, typ, x, z, l, e = parcelle
        # La façade et ses appuis appartiennent à la scène traversable.
        if typ == "auberge":
            continue
        cle, q, angle, sx, sz, profil, porte = plan.implantation(parcelle)
        p = point(*q)
        taille = (sx,1.,sz)
        if typ == "kiosque":
            if p.y>plan.sol(z)+.014:
                g.pose(COQUE,"Estrade",p,angle,taille)
            g.pose(COQUE,cle,p,angle,taille)
            g.pose(DETAIL,"Dessous"+cle[-1],p,angle,taille,112)
            continue
        if typ in plan.AUBERGES:
            if angle:
                l,e = e,l
            baies[cle] = maison(g,cle,profil,l,e)
        else:
            l, e = sx*plan.LARGEUR, sz*plan.LARGEUR
        g.pose(COQUE,cle,p,angle,taille)
        g.pose(DETAIL,"Fentes"+cle,p,angle,taille,114)
        parois(g,p,angle,l,e,profil[0],cle.startswith("Cedre"))
        teinte = {"ChambresEst":0,"BlancheNord":1}.get(cle,(i+2*profil[4])%4)
        menuiseries(g,baies[cle],p,angle,sx,sz,teinte)
        face = p+radial(angle+pi/2)*(e/2)
        g.pose(PORTE,"Porche"+str(porte),face,angle,taille,167)
        g.pose(DETAIL,"Marqueterie"+str(porte),face,angle,taille,73)
        r = Random(621995+i*6221)
        if porte>=4 or r.random()<.232:
            g.eclairer(face+radial(angle)*1.739*sx+radial(angle+pi/2)*.566*sz+Y*2.208,
                       CHAUD[porte%4],4.79,.587,.014)
        k = r.randrange(8)
        sommet = (5.6 if typ=="hotel" else 4.)+3.2*(profil[0]-1)+.203
        t = p+Y*sommet
        a = angle+r.randrange(4)*pi/2
        g.pose(COQUE,"Terrasse"+str(k),t,a)
        g.pose(DETAIL,"Finition"+str(k),t,a,distance=124)
    enceinte(g)
    # L'atelier ouvre les maillages et leurs contacts côte à côte par famille.
    # L'exporteur remet l'origine de chaque prototype à zéro pour le jeu.
    for ligne,(banque,objets) in enumerate(g.lots.items()):
        index = 0
        for objet in objets:
            if not objet.name.startswith("Appuis"):
                index += 1
            objet.location = (44*(index%9), -47*(index//9+ligne*12), 0)
    g.finir(point(140.,0.,38.),141.,appuis=[COQUE,PORTE,MUR])
