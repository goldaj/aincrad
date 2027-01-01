"""Emprises de Tripla et tracés de visite réservés à l'atelier."""
from math import hypot
from lexio_bourgs import Bourg

VILLE=(-2330.,-2640.)
NEF=(-2360.,-2690.)
VITRINE=(-2304.,-2590.)
ÉTANG=(-1760.,-2930.)
SOL=12.
SEUIL=.044
TOIT=18.432
MARCHES=(-13.621,-9.831)
VOLÉE=7.476
PALIER=9.054
REGARD=(6.673,TOIT+1.66,9.118)
CIBLE=(0.,7.174,6.426)
PLANCHER=4.876
CONTRECHAMP=(3.856,PLANCHER+1.66,5.975)
FAÇADE=(.673,17.,3.)


def lire(racine):
    b=Bourg(racine,"tripla",SOL,182.)
    if b.inventaire!=dict(toit=88,kiosque=4,arbre=11,chapelle=1,boutique=1,portail=1):
        raise ValueError("Revoir les emprises de Tripla")
    for nom,point,taille in (("chapelle",NEF,(32.,21.76)),("boutique",VITRINE,(20.,13.6)),("portail",VILLE,(6.,2.))):
        t=b.parcelle(nom)
        if t.decalage(0.,0.)!=point or (t.largeur,t.epaisseur)!=taille:
            raise ValueError(f"Emprise de Tripla à revoir · {nom}")
    if [i for typ,i,_,_ in b.voies] != [4]+list(range(16,27)):
        raise ValueError("Voiries de Tripla à reprendre")
    return b


def cote(i):
    return SEUIL+(TOIT-SEUIL)*i/4


def montée():
    a,b=MARCHES
    p,v=PALIER,VOLÉE
    trace=[(a,SEUIL,10.18)]
    for k in range(4):
        t,x=(-1,b) if k%2 else (1,a)
        trace.extend(((x,cote(k),v*t),(x,cote(k+1),-v*t),(x,cote(k+1),-p*t)))
        if k<3:trace.append((a if k%2 else b,cote(k+1),-p*t))
    return trace+[(6.673,TOIT,p),(13.551,TOIT,p),(13.551,TOIT,-8.738)]


NEF_BASSE=((1.866,SEUIL,10.),(1.866,SEUIL,-6.961))
CLOÎTRE=((13.54,SEUIL,10.),(13.54,SEUIL,-9.96))
ÉTAL=((0.,SEUIL,6.413),(0.,SEUIL,.551),(-3.541,SEUIL,.551))
ESCALIER=((7.552,SEUIL,5.341),(7.552,SEUIL,3.913),(7.552,(SEUIL+PLANCHER)*.5,-3.431),
           (7.552,(SEUIL+PLANCHER)*.5,-4.966),(4.413,(SEUIL+PLANCHER)*.5,-4.966),
           (4.413,(SEUIL+PLANCHER)*.5,-3.431),(4.413,PLANCHER,3.913),
           (4.413,PLANCHER,5.342),(-7.277,PLANCHER,5.342))


def église(x,y,z):
    return NEF[0]+x,SOL+y,NEF[1]+z


def boutique(x,y,z):
    return VITRINE[0]-x,SOL+y,VITRINE[1]-z


def accès():
    """De la mosaïque aux deux repères de lieu et aux pieds des deux escaliers."""
    m=VILLE
    n=(-2346.46,-2674.25)
    f=(-2358.134,-2674.25)
    return (
        (m,n,(-2346.46,-2680.)),
        (n,f,(-2358.134,-2690.),NEF),
        (f,(-2373.621,-2674.25),(-2373.621,-2679.82)),
        (m,(-2304.,-2596.28),VITRINE),
        (m,(-2311.552,-2595.341)),
    )


def rive(sol):
    a=sol.plan["voies"][4][704]
    b=ÉTANG
    x,z=b[0]-a[0],b[1]-a[1]
    longueur=hypot(x,z)
    if not 331.<longueur<333.:raise ValueError("Revoir l'accès à l'étang")
    u,v=x/longueur,z/longueur
    def p(i,h,s):
        x,z=a[0]+v*i+u*s,a[1]-u*i+v*s
        return x,sol.hauteur(x,z) if h is None else h,z
    return p,longueur



PONT=1.392
LARGEUR=4.36
RIVE_2=10.62


def pierres(sol):
    p,l=rive(sol)
    départ=5.211
    chemin=[(départ,p(0.,None,départ)[1]-.041)]
    for s in (8.942,16.76,24.113,31.29,37.31,46.24,56.296,65.881,73.121,82.353,91.717,99.584):
        y=max(p(i,None,s+j)[1] for i in (-2.22,0.,2.22) for j in (-1.453,0.,1.453))
        chemin.append((s,y+.187))
    chemin.append((l-200.,PONT))
    return chemin


def étang(sol):
    p,l=rive(sol)
    return [p(0.,h,s) for s,h in pierres(sol)]+[p(0.,PONT,l-8.),p(0.,PONT,l+.023)]


def boucle(sol):
    p,l=rive(sol)
    return [p(x,PONT,l+d) for x,d in ((0.,-140.),(RIVE_2,-140.),(RIVE_2,-92.),(0.,-92.))]
