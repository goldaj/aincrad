"""Potences et corbeilles de faïence du pont des Jardins, vers le parc est."""

from math import cos, sin, tau
import random

from maillage import X, Y, Z, ÉMAIL, LAITON, FER, PLEIN, BOIS, melange
from placette_blender import corolle, feuille

BRONZE, NUIT, BLEU, TERRE = "cb994f", "454552", "38858b", "51412d"
FEUILLES = ("527243", "80a147", "52793d", "649841", "67956a", "aac648")
CLAIR = ("f4e3c9", "eed38b", "fff0da", "f9be70")
FRAIS = ("685aca", "786bd1", "968fe6", "454cab", "b997d6")
ROSE = ("b0375d", "dc5676", "d75269", "f8999a", "eb7278")


def panier(o,p,vers,fin):
    # La console est scellée dans le dé du lampadaire. Son arc rejoint
    # la rosace sous le pied de la coupe, au-delà de la balustrade.
    centre = p+Y*1.471+vers*.687
    o.fut(p+Y*1.419,centre-Y*.052+vers*.134,.061,.052,NUIT,FER,6)
    if fin:
        arc = [(1.072,.226),(1.205,.342),(1.315,.443),(1.382,.584),(1.401,.698)]
        o.courbe([p+Y*h+vers*x for h,x in arc],.035,BRONZE,LAITON,6)
        o.fut(p+Y*1.384,p+Y*1.464,.215,.204,BRONZE,LAITON,10)
        o.fut(centre-Y*.145,centre,.079,.159,BRONZE,LAITON,10)
        profil = ((-.023,.16,BRONZE),(.041,.183,BLEU),(.114,.334,BLEU),(.24,.406,BLEU),
                  (.277,.408,BRONZE),(.294,.39,BLEU),(.363,.423,BLEU),(.378,.427,BRONZE),
                  (.394,.405,BRONZE),(.394,.37,BLEU),(.325,.348,"38625d"))
    else:
        profil = ((-.066,.16,BRONZE),(.196,.383,BLEU),(.394,.42,BLEU),(.326,.329,BRONZE))
    n = 14 if fin else 7
    cercle = [X*cos(i*tau/n)+Z*sin(i*tau/n) for i in range(n)]
    base = []
    for h,rayon,ton in profil:
        rang = [centre+Y*h+u*rayon for u in cercle]
        if base:
            for j in range(n):
                o.face([base[j-1],rang[j-1],rang[j],base[j]],ton,LAITON if ton==BRONZE else ÉMAIL)
        else:
            o.face(rang,BRONZE,LAITON)
        base = rang
    o.face(base[::-1],TERRE,PLEIN)
    if fin:
        for i in range(0,n,2):
            u,v = cercle[i],cercle[i].cross(Y)
            q = centre+u*.384+Y*.181
            sommet = q+u*.027
            losange = [q+Y*.061+u*.02,q-v*.044,q-Y*.056-u*.053,q+v*.044]
            for j in range(4):
                o.face([losange[j],losange[j-1],sommet],BRONZE,LAITON)
    return centre+Y*.325


def ramilles(o,q,vers,fin,g,teinte):
    """La base sort de terre, franchit la lèvre, puis ploie vers l'eau."""
    a = g.uniform(-.234,.234)
    for i in range(5):
        phase = a+(.786*i)+g.uniform(-.132,.132)
        u = X*cos(phase)+vers*sin(phase)
        v = u.cross(Y)
        longueur = g.uniform(.281,.632) if i%2==0 else g.uniform(.73,1.416)
        racine = q+u*.234-Y*.015
        points = [racine,q+u*.32+Y*.114,q+u*.451+Y*.157]
        for j in range(10):
            t = j/9
            ondulation = .048*sin(i*1.41+t*6.)+.076*t*cos(phase*4.)
            points.append(q+u*(.539+.073*sin(phase+t*4.)+.086*t)+v*ondulation+Y*(.103-longueur*t))
        if not fin:
            o.courbe([points[j] for j in (0,2,4,8,12)],[.081,.11,.123,.089,.028],FEUILLES[i],PLEIN,4)
            continue
        o.courbe(points,[.013-j*.0007 for j in range(len(points))],"70833c",BOIS,5,lisser=True)
        for j in range(2,12):
            t = (j-2)/9.
            # Attacher les feuilles de part et d'autre de la tangente locale.
            tangente = (points[j+1]-points[j-1]).normalized()
            direction = tangente.cross(u).normalized()*(-1 if j%2 else 1)
            direction = (direction+u*.772+tangente*(.392+t*.616)).normalized()
            taille = g.uniform(.144,.227)*(1.-.484*t)
            feuille(o,points[j],direction*taille,taille*1.283,taille*.394,g.choice(FEUILLES))
        if i%2:
            corolle(o,points[6],u,.075,teinte,5,g)


def corbeille(o,p,cote,indice,fin):
    vers = Z*cote
    q = panier(o,p,vers,fin)
    g = random.Random(52997+651*indice+157*cote)
    gamme = ROSE if (indice+3*cote)%5<2 else FRAIS
    dominante = g.choice(gamme)
    ramilles(o,q,vers,fin,g,dominante)
    if not fin:
        o.boule(q+Y*.169,(.501,.237,.485),FEUILLES[1],PLEIN,6,3)
        o.boule(q+Y*.318,(.39,.159,.328),dominante,PLEIN,6,3)
        return
    depart = g.uniform(.0,tau)
    for i in range(18):
        a = depart+2.403*i
        u = X*cos(a)+vers*sin(a)
        racine = q+u*g.uniform(.097,.257)-Y*.011
        biais = g.uniform(.131,.296)
        h = g.uniform(.197,.353)
        feuille(o,racine,u*biais+Y*h,h*1.513,g.uniform(.073,.139),g.choice(FEUILLES))
    for j in range(9):
        a = depart+2.407*j
        u,v = X*cos(a)+vers*sin(a),Z*cos(a)-cote*X*sin(a)
        pied = q+u*(.053 if j<3 else .202)-Y*.011
        haut = g.uniform(.359,.511) if j<3 else g.uniform(.197,.384)
        bout = pied+Y*haut+u*g.uniform(.065,.19)
        coude = pied.lerp(bout,.57)+v*g.uniform(-.043,.036)
        o.courbe([pied,coude,bout],[.013,.011,.008],"6e9148",BOIS,5)
        ton = g.choice(CLAIR if (j+indice)%4==0 else gamme)
        corolle(o,bout,u,g.uniform(.084,.137),melange(ton,g.uniform(.865,1.095)),5 if j%3 else 8,g)
