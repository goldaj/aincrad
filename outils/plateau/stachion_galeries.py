"""Galeries de Stachion. Passage continu entre les paliers, sans téléportation."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from galeries_plan import VOIES, BOUCHES, GOSKAI, SALLES, axes, emprise
from voutes_blender import *
from galeries_objets import *
from ensembles_blender import SCENES
from galeries_salles import halte
from galeries_noeuds import intervalles,chambres,col


def lire(racine):
    f=Path(racine)/"jeu/monde/stachion.json"
    if f.exists():
        return json.loads(f.read_text(encoding="utf-8"))["voies"]
    source=ROOT/"docs/cartes/006-v1/donnees/traces.json"
    return [v["trace"] for v in json.loads(source.read_text(encoding="utf-8-sig"))["voies"]]


def portail(g,o,d,c,n,a):
    pierre,sol0,clef,montant,joint,email,lueur=TONS[n]
    u=a.u.normalized()
    v=a.v
    p=a.p
    m=equerre(u)
    # Recouvrir la couture découpée dans le terrain à 2,40 m du bord.
    # Le retour est en pierre jusqu'au-delà du premier rang de triangles.
    for lot in o,c:
        lot.bloc(a.point(0,7.56,2.127),(11.64,1.251,4.264),pierre,BLOC,m)
        for s in (-1,1):
            lot.bloc(a.point(s*5.152,3.407,2.126),(1.331,7.346,4.268),pierre,BLOC,m)
    A=a.voute()
    for i in range(2,len(A)-3):
        t,b=A[i],A[i+1]
        t1=t+Y*(p.y+7.186-t.y)
        b1=b+Y*(p.y+7.186-b.y)
        nappe(o,c,[t,t1,b1,b],pierre,BLOC)
    for s in (-1,1):
        col=a.point(s*4.952,-.593,-.166)
        o.taille_douce(col+Y*4.071,(1.396,8.215,1.249),montant,GRÈS,m,coupe=.231)
        for y,w,h,teinte in ((.236,1.454,.678,joint),(.641,1.621,.19,email),(4.447,1.483,.576,joint),
                              (4.814,1.623,.248,montant),(7.392,1.528,.688,montant)):
            o.taille_douce(a.point(s*4.951,y,-.273),(w,h,1.47),teinte,BLOC,m,coupe=.227)
        for k in (-1,1):
            b=a.point(s*4.951+k*.346,.83,-.831)
            d.fut(b,b+Y*3.366,.091,.053,DORE,LAITON,8)
            for i in range(4):
                disque(d,b+Y*(.393+.768*i),Y,.117,.093,OMBRE,FER,8)
        c.bloc(a.point(s*4.907,3.764,-.434),(1.664,8.128,1.013),pierre,BLOC,m)
        for j in range(5):
            q0=a.point(s*(5.893+.377*j),.474+.538*j,.241+.141*j)
            o.boule(q0,(1.164,1.473+j*.46,1.391),melange(pierre,.828+.117*(j%3)),ROC,6,4)
        g.pose(BANQUE,f"FlammeTalpha{n}",a.point(s*4.944,2.38,-.94),a.angle+pi)
        g.eclairer(a.point(s*4.471,2.412,-1.73),lueur,7.326,1.632)
    # Clefs vues de la vallée. Les angles sont ceux de la section réelle.
    for i,(l,r) in enumerate(pairwise(A[2:-2])):
        v0=(r-l).normalized()
        axe=v0.cross(v)
        o.bloc((l+r)*.5-axe*.164-v*.182,((r-l).length-.012,.585,.96),
               clef if i%2 else montant,BLOC,(v0,axe,-v))
        d.poutre(l-v*.711,r-v*.711,.074,DORE,LAITON)
        if i%2:
            disque(d,(l+r)*.5-v*.751,-v,.111,.072,lueur,LAMPE,8)
    o.bloc(a.point(0,7.963,-.158),(11.672,.617,1.084),joint,BLOC,m)
    for i in range(-5,6):
        o.bloc(a.point(i*.907,7.973,-.736),(.837,.414,.182),montant,GRÈS,m)
        d.bloc(a.point(i*.907,7.973,-.834),(.152,.163,.099),DORE,LAITON,m)
    insigne(d,n,a.point(0,7.03,-.824),-u,.917,lueur)
    g.eclairer(a.point(0,5.3,-1.13),lueur,9.52,2.183)
    if n==1 and a.i==0:
        for i in (-1,1):
            g.pose(BANQUE,"TalphaRacines",a.point(i*3.674,8.084,-.807),
                   a.angle+pi,.893 if i>0 else 1.126,distance=125)


def teinte(n,s):
    if n!=5:
        return n
    for limite,t in ((397,3),(772,16),(1106,17),(1520,5),(2140,16),
                     (3019,5),(3838,3),(4210,17),(4771,1)):
        if s<limite:
            return t
    return 5


def galerie(g,o,d,c,n,a,b,r):
    pierre,sol0,clef,montant,joint,email,lueur=TONS[n]
    tache=teinte(n,a.s)
    if n==5:
        pierre,sol0,clef,_,joint,email,lueur=TONS[tache]
    # Les salles conservent le même chemin. Le sol, la frise basse et
    # les bords de maçonnerie suivent les bissectrices jusqu'aux chambres.
    parois(o,c,a,b,pierre,sol0,clef,r)
    route={1:2.5,3:2.,5:2.5,16:2.5,17:2.}[n]
    fil(o,a,b,0.,0.,.009,route*2.,melange(sol0,1.218),BLOC)
    for s in (-1,1):
        x=route*s
        fil(o,a,b,x,x,.013,.222,joint,BLOC)
        fil(o,a,b,x-s*.186,x-s*.186,.015,.042,DORE if n in (1,5) else EAU,ÉMAIL)
        if n in (1,3):
            bande(o,a,b,s*(a.r-.074),s*(b.r-.074),.205,.249,.402,joint)
            bande(o,a,b,s*(a.r-.089),s*(b.r-.089),.428,.264,.063,DORE,LAITON)
            bande(o,a,b,s*(a.r-.051),s*(b.r-.051),2.971,.149,.061,email,ÉMAIL)
        else:
            fil(o,a,b,s*(a.r-.356),s*(b.r-.356),.014,.436,joint,ROC)
        if n in (3,17):
            t=s*(route+.441)
            fil(o,a,b,t,t,.008,.412,TURQUOISE,ÉMAIL)
            fil(o,a,b,t-s*.193,t-s*.193,.014,.026,"679aa8",LAMPE)
        # Bandes d'usure alternant sur les deux bas-côtés.
        debut=entre(a,b,r.uniform(.153,.317))
        fin=entre(a,b,r.uniform(.587,.847))
        fil(d,debut,fin,x,x,.017,.087,email,ÉMAIL)
    lettre=a.i
    s=1 if lettre%2==0 else -1
    # L'éclairage alterne. Le module lui-même regarde toujours vers le passage.
    lampe=entre(a,b,.239 if s==1 else .672)
    g.pose(BANQUE,f"FlammeTalpha{tache}",lampe.point(s*(lampe.r-.04),2.137),lampe.angle+s*pi/2)
    g.eclairer(lampe.point(s*(lampe.r-1.144),2.119),lueur,12.363,2.426,.041)
    for i in range(2):
        t=entre(a,b,.381+.424*i)
        cote=s*(1 if i else -1)
        if t.r>5.09 or r.random()<.66:
            g.pose(BANQUE,f"TalusTalpha{n}",t.point(cote*(t.r-.256)),t.angle+cote*pi/2,r.uniform(.693,1.091),distance=86)
    if lettre%3==0:
        t=entre(a,b,.471)
        objet="TalphaRacines" if (n==1 and t.s<274.) or (n==5 and t.s<318.) else "TalphaAiguilles"
        g.pose(BANQUE,objet,t.point(-s*(t.r-.032),4.629),t.angle-s*pi/2,r.uniform(.67,1.),distance=95)
    if lettre%3!=0:
        t=entre(a,b,.53)
        g.pose(BANQUE,f"FilonTalpha{tache}",t.point(-s*(t.r-.093),2.205),
               t.angle-s*pi/2,r.uniform(.812,1.139),distance=95)
    if lettre%4==1:
        t=entre(a,b,.592)
        g.pose(BANQUE,"TalphaJarres",t.point(-s*(t.r-.476)),t.angle-s*pi/2,r.uniform(.841,1.018),distance=82)
    # Tuiles de lumière incrustées qui continuent même entre les lanternes.
    for i in range(3):
        t=entre(a,b,(i+.5)/3.)
        for signe in (-1,1):
            coin=t.point(signe*(route-.186),.023)
            d.bloc(coin,(.091,.02,.28),lueur if i==1 else email,LAMPE if i==1 else ÉMAIL,equerre(t.u.normalized()))

def goskai(g,o,d,c,a):
    """Serrer le radier de neuf mètres sur le passage rectangulaire de Goskai."""
    u,v=a.u.normalized(),a.v
    m=equerre(u)
    for lot in o,c:
        lot.bloc(a.point(0.,5.971,-.156),(9.63,1.936,.318),TONS[5][4],BLOC,m)
        for s in (-1,1):
            lot.bloc(a.point(s*4.131,2.447,-.148),(1.256,5.223,.299),TONS[5][3],BLOC,m)
    for s in (-1,1):
        p=a.point(s*3.897,0.,-.398)
        o.taille_douce(p+Y*2.612,(.572,5.357,.361),ACIER,GRÈS,m,coupe=.114)
        for y in (.316,4.619,5.05):
            d.bloc(p+Y*y,(.679,.211,.413),DORE,LAITON,m)
        for x in (-.141,.141):
            d.bloc(p+u*x+Y*2.472-v*.198,(.042,3.737,.06),FEU_DOUX,LAMPE,m)
    insigne(d,5,a.point(0.,5.581,-.481),-u,.463,FEU_DOUX)
    g.eclairer(a.point(0.,3.476,-2.14),FEU_DOUX,8.284,2.676)

def troncons(g,n,coupes0,parties):
    """Lot statique de moins de 182 m d'axe et modules légers par cellule."""
    r=Random(60372+n)
    for debut,fin in parties:
        for i,j in portee(coupes0,debut,fin):
            id0=f"{n:02}_{i:03}"
            cle=f"galerie_talpha_{id0}"
            o=g.lot(cle,"GalerieTalpha"+id0)
            d=g.lot(cle,"ProcheGalerie"+id0)
            c=g.contact(cle,o.nom)
            if i==0 and (n,0) in BOUCHES:
                portail(g,o,d,c,n,coupes0[0])
            if j==len(coupes0)-1 and (n,-1) in BOUCHES:
                portail(g,o,d,c,n,coupes0[-1].vers(-1))
            if n==5 and j==GOSKAI[0]:
                goskai(g,o,d,c,coupes0[j])
            if n==5 and i==GOSKAI[1]:
                goskai(g,o,d,c,coupes0[i].vers(-1))
            for k in range(i,j):
                a,b=coupes0[k:k+2]
                galerie(g,o,d,c,n,a,b,r)
                if k not in (debut,fin-1) and a.r<6.56 and (n in (1,3) or k%3==1):
                    g.pose(BANQUE,f"ArcheTalpha{n}",a.p,a.angle,(a.r/4.5,a.h/6.38,1.))
                for l,(s,_,_,_) in enumerate(SALLES[n]):
                    if a.s<=s<b.s:
                        halte(g,o,d,c,n,l,entre(a,b,(s-a.s)/(b.s-a.s)))
            g.ajouter(cle,o,d,c)


def construire(racine,nom="GaleriesStachion"):
    SCENES[nom]="stachion"
    g=Fabrique(nom,"stachion",racine)
    source=lire(racine)
    lignes=axes(source)
    banque(g,VOIES)
    coupes_={}
    for n in VOIES:
        def section(s):
            r,h=emprise(n,s)
            return (4.5,6.38) if col(n,s) else (r-1.,h-.62)
        # Utiliser les normales réelles des deux seuils construits par Goskai.
        normales={GOSKAI[0]:GOSKAI[0]+1,GOSKAI[1]:GOSKAI[1]-1} if n==5 else {}
        a=coupes(lignes[n],section,FORMES[n],axes=normales)
        coupes_[n]=a
        troncons(g,n,a,intervalles(n,len(a)-1))
    chambres(g,coupes_)
    # Dans la source les contacts des motifs restent avec le modèle éditable.
    visibles=[o.name for o in g.lots[BANQUE] if not o.name.startswith("Appuis")]
    for objet in g.lots[BANQUE]:
        i=visibles.index(objet.name.removeprefix("Appuis"))
        objet.location=(18*(i%5),18*(i//5),0.)
    g.finir(point(-390.,0.,-3300.),84.,appuis=[BANQUE])


if __name__=="__main__":
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    (sortie/"jeu/monde").mkdir(parents=True,exist_ok=True)
    construire(sortie)
