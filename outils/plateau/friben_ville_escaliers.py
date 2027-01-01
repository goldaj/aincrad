"""Une rue annulaire, une montée par le noyau et deux passages entre niveaux éloignés."""
# ruff: noqa: F403,F405
from friben_ville_atelier import *


def tronc(g):
    m=Lot(g,"noyau","Noyau")
    o=m.o
    centre=V(0.,10.693,0.)
    m.fut(centre,V(0.,56.821,0.),3.728,3.719,SCHISTE,ROC,32)
    for j in range(2,13):
        y=niveau(j)
        disque(o,V(0.,y+.129,0.),Y,3.796,.496,SILEX,ROC,32)
        disque(o,V(0.,y+.424,0.),Y,3.833,.104,BRONZE,LAITON,32)
        a=0. if j%2 else 180.
        ruban_sol(m,3.714,6.179,a,a+30.,y)
        # La coursive 9 rejoint le marché 7 par une autre cage.
        vide=() if j in (9,11) else ((a-(76. if j==2 else .067),a+30.067),)
        for b,c in creux(0.,360.,vide):
            cloison(m,6.287,b,c,y,y+3.965,SCHISTE,.173,7.5)
        m.feu(rayon(3.809,a+15.,y+2.189),Y.cross(direction(a+15.)),1.039,1.279)
        for i in range(3):
            t=a+55.+52.*i
            p=rayon(3.794,t,y+2.147+.978*i)
            if j<12:
                m.feu(p,Y.cross(direction(t)),.849,.935 if i!=1 else 0.)
    m.ajouter()
    for cle,nom,pred in (("rampe","Passages",lambda n:n.startswith("noyau") or n=="accès"),
                          ("echelles","Échelles",lambda n:n in ("haute","basse")),
                          ("palier","Détour",lambda n:n in ("gauche","retour")),
                          ("entrees","Descentes",lambda n:n.startswith("terrasse"))):
        m=Lot(g,cle,nom)
        for n,ligne,l in helices():
            if not pred(n): continue
            courbe(m,ligne,l,cle in ("palier","entrees"))
            if cle in ("echelles","palier"):
                for i in range(7,len(ligne),14):
                    p=P(*ligne[i])
                    v=p-V(0.,p.y,0.)
                    v.normalize()
                    m.feu(p+v*1.338+Y*1.932,-Y.cross(v),.912,1.417)
        m.ajouter()


def sols(g):
    for j in range(2,13):
        m=Lot(g,"palier%02d"%j,"Rue%02d"%j)
        h=niveau(j)
        r=9.213
        debut=6.179
        ruban_sol(m,r,14.693,0.,360.,h,PIERRE)
        # Seuls les arcs calés sur le même pas de 4° partagent la rive à 9,213 m.
        if j==2:
            ruban_sol(m,debut,r,180.,360.,h,rive_externe=False)
            ruban_sol(m,debut,r,0.,67.873,h)
        elif j in (3,4,5,6,7,11):
            ruban_sol(m,debut,r,0.,360.,h,rive_externe=False)
        elif j==8:
            ruban_sol(m,debut,r,183.,207.,h)
        elif j==10:
            ruban_sol(m,debut,r,132.,155.,h)
            ruban_sol(m,debut,r,181.,208.,h)
        elif j==9:
            ruban_sol(m,debut,r,210.,232.,h)
        else:
            ruban_sol(m,debut,r,77.,248.,h)
            ruban_sol(m,debut,r,336.,349.,h)
        # Achever les étroits retours de trémie qui ne s'ouvrent pas sur une rue.
        if j in (8,9,10):
            a=0. if j%2 else 180.
            for t in ((183.,207.) if j==8 else (211.,232.) if j==9 else (132.,155.,181.,208.)):
                if (j,t) not in ((9,211.),(10,132.)):
                    mur_droit(m,t,6.301,9.279,h,h+2.721,SCHISTE)
        if j in (2,3,4,5,6,7,12):
            a=0. if j%2 else 180.
            for t in (a+2.053,a+27.947):
                if (j==2 and t<185.) or (j==7 and t>26.): continue
                mur_droit(m,t,6.286,9.227,h,h+3.809,SCHISTE)
        if j==12:
            mur_droit(m,336.,6.291,6.489,h,h+3.611)
            mur_droit(m,349.,6.292,9.293,h,h+3.584)
            mur_droit(m,99.,9.193,14.658,h,HAUT-.09)
            mur_droit(m,159.,8.926,14.662,h,HAUT-.09)
        if j==7:
            # L'issue vers le 10 se prend depuis le côté sud de la bifurcation.
            mur_droit(m,202.,6.246,9.241,h,h+3.806)
        for a,b in galerie(j):
            m.o.bloc(rayon(9.189,(a+b)*.5,h+3.386),
                     (radians(b-a)*9.286+.229,.741,.534),SILEX,ROC,equerre(Y.cross(direction((a+b)*.5))))
        m.ajouter()
