"""Toile entre quatre attaches, en mètres, pour un séchoir ou une marquise.

Les bords cousus partagent leurs sommets et les poids de vent. Un bord
tenu par une ralingue reste immobile. Les coordonnées UV parcourent la
pièce entière et ne repartent pas à zéro à chaque lé.
"""
from fabrique_blender import *


def toile_tendue(o,a,b,c,d,ton,lisere,creux,vent=.176,les=6,hauteur=10,ralingue=.022,motif=0,*,bord_haut=True):
    """a et b longent le bord haut, c et d le bas dans l'ordre inverse.

    creux est un vecteur, de sorte que la même coupe peut pendre contre
    une façade ou s'incurver entre les piliers d'une galerie.
    """
    if les<2 or hauteur<4 or vent<0.: raise ValueError("Découpage de toile")
    cols=les*3
    if min((p-q).length for p,q in ((a,b),(b,c),(c,d),(d,a)))<.02:
        raise ValueError("Attaches de toile confondues")
    grille=[]
    for j in range(hauteur+1):
        ligne=j/hauteur
        rang=[]
        for i in range(cols+1):
            x=i/cols
            y=ligne
            if motif==3:
                # Dévier la trame elle-même pour former un V continu,
                # en conservant les quatre coutures et les deux ourlets.
                y+=(.25-abs(.5-x))*.561*min(1.,ligne/.284,(1.-ligne)/.284)
            gauche=a.lerp(d,y)
            droite=b.lerp(c,y)
            libre=0. if i in (0,cols) or j in (0,hauteur) else sin(pi*x)*sin(pi*y)
            plis=.113*sin(5.*pi*x+y)+.061*sin((x*les*2.+.27*y)*pi)
            p=gauche.lerp(droite,x)+creux*((1.+plis)*libre)
            rang.append((p,(x,y),libre*vent))
        grille.append(rang)
    for j in range(hauteur):
        for i in range(cols):
            quads=(grille[j][i],grille[j][i+1],grille[j+1][i+1],grille[j+1][i])
            ligne,uv,poids=zip(*quads)
            galon=i in (0,cols-1) or j in (0,hauteur-1)
            if motif==1:
                # Deux chevrons tissés, symétriques de part et d'autre du pli.
                diagonale=abs(i+.5-cols*.5)*.695
                galon|=int(diagonale+j) in (hauteur//2,hauteur//2+2)
            elif motif==2:
                galon|=i//3 in (1,les-2)
            elif motif==3:
                galon|=j in (hauteur//3,hauteur*7//12)
            couleur=lisere if galon else melange(ton,1.+.059*sin(4.79*(i//3))-.018*(i%3==0))
            o.face(ligne,couleur,ÉTOFFE,uv=uv,vent=poids)
    if ralingue:
        bords=((a,b),(b,c),(c,d),(d,a))
        for p,q in (bords if bord_haut else bords[1:]):
            o.fut(p,q,ralingue,ralingue,CORDAGE,BOIS,6)
