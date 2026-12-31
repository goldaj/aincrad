"""E00059 : salon de thé de quartier, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00059.py -- RACINE
"""
from math import cos,sin,pi,tau,exp
from pathlib import Path
import json,sys,bpy
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
from interieurs_001_blender import Interieur, cercle, cadre, losange, exemplaires
from ensembles_blender import preparer,livrer,SCENES,exporter
from charpente_logis import sol,mur,huis,Baie,poutres,escalier,garde,lanterne
from profils import tour
from surfaces import verifier_surfaces
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,PLEIN,ÉMAIL,melange
from mobilier_variantes import Meuble,Palette,placer
CLE="e00059"; SCENE="InfusionsE00059"
L,D=14.504533479,8.006620859
H0,H=4.239702149,3.443581531
SEUIL=(2562.686790771,1225.658290710)
DEHORS=(.348899181,-.937160265); DOOR_W,DOOR_H=1.969966686,3.036109504
X=L/2-.18; ZF=-.125; ZR=-D+.18
ROUGE="854d4b"; OCRE="b68752"; VERT="73896a"; CREME="efe4cc"; PIN="a88a64"; BRUN="654b3e"; LIN="d6b49b"; PIERRE="bcb29f"
PAV=("c8b3a2","d4beaa","bca694","cbb9aa")
LAMES=("a79069","b4a07c","a9906d","b8a580")
PALETTE=Palette(BRUN,PIN,ROUGE,OCRE,VERT,CREME)
LOGIS=Palette("725b42","b39b74","818966","b29b6b","b28b75","e1cfad")


def tasse(m,mode):
    col=("ced4a8","cf9c88","e9dfbc")[mode%3]
    tour(m,(0,0,0),[(0,.075),(.025,.092),(.105,.105),(.115,.101),(.115,.086),(.035,.062)],col,ÉMAIL,16,boucher=False,nuance=.025)
    m.courbe([(.092,.077,0),(.137,.099,0),(.162,.069,0),(.142,.036,0),(.091,.039,0)],.017,col,ÉMAIL,7)

def theiere(m,mode):
    col=("b7c8a7","b47863","e3d3ab")[mode%3]
    tour(m,(0,0,0),[(0,.12),(.04,.18),(.15,.23),(.25,.20),(.29,.13),(.31,.12)],col,ÉMAIL,24,boucher=True,nuance=.02)
    m.fut((0,.30,0),(0,.335,0),.14,.11,col,ÉMAIL,16)
    m.boule((0,.356,0),(.043,.029,.043),BRUN,BOIS,10,5)
    m.courbe([(.17,.13,0),(.27,.16,0),(.31,.24,0),(.39,.30,0)],.042,col,ÉMAIL,10)
    m.courbe([(-.16,.22,0),(-.30,.26,0),(-.36,.18,0),(-.30,.10,0),(-.19,.10,0)],.035,col,ÉMAIL,10)
    m.couronne(0,.091,0,.205,.012,CREME,ÉMAIL,24)

def service(m,mode):
    m.taille_douce((0,.018,0),(.90,.036,.65),PIN,BOIS,coupe=.035)
    with m.repere(-.08,.039,-.05,pi/8):theiere(m,mode)
    for i,x in enumerate((-.25,.25)):
        with m.repere(x,.038,.21,pi*i):tasse(m,(mode+i)%3)
    m.taille_douce((.33,.06,-.10),(.19,.035,.16),CREME,ÉTOFFE,coupe=.012)

def service_tea(m,mode):
    # Low octagonal table, table setting remains part of original mesh.
    for i in range(4):
        a=(i+.5)*pi/2;x,z=.55*cos(a),.40*sin(a)
        m.poutre((x,.035,z),(x*.88,.72,z*.88),.12,BRUN,BOIS)
    m.taille_douce((0,.75,0),(1.54,.12,1.14),PIN,BOIS,coupe=.10)
    m.taille_douce((0,.824,0),(1.42,.022,.91),LIN,ÉTOFFE,coupe=.04)
    with m.repere(0,.84,0):service(m,mode)

def tabouret(m,mode):
    for i in range(4):
        a=(i+.5)*pi/2;x,z=.23*cos(a),.22*sin(a)
        m.poutre((x,.015,z),(x*.84,.50,z*.84),.07,BRUN,BOIS)
    m.taille_douce((0,.52,0),(.59,.105,.57),PIN,BOIS,coupe=.065)
    m.taille_douce((0,.587,0),(.51,.065,.49),(VERT,ROUGE,LIN)[mode%3],ÉTOFFE,coupe=.045)

def comptoir(m,mode):
    for x in (-1.34,1.34):
        m.taille_douce((x,.48,0),(.18,.95,.90),BRUN,BOIS,coupe=.025)
    m.taille_douce((0,.47,.35),(2.65,.91,.16),ROUGE,BOIS,coupe=.045)
    for i in range(4):
        x=(i-1.5)*.62
        cadre(m,x,.49,.45,.54,.66,.05,PIN,profondeur=.033)
    m.taille_douce((0,.98,0),(2.91,.16,1.04),PIN,BOIS,coupe=.05)
    with m.repere(-.73,1.064,0):service(m,2)
    for k in range(3):
        with m.repere(.38+k*.33,1.064,.16):tasse(m,k)

def vaisselier(m,mode):
    for x in (-1.04,1.04):
        m.taille_douce((x,1.02,0),(.12,2.04,.57),BRUN,BOIS,coupe=.025)
    m.taille_douce((0,1.02,-.26),(2.16,2.04,.08),ROUGE,BOIS,coupe=.023)
    for y in (.16,.75,1.34,1.96):
        m.taille_douce((0,y,0),(2.17,.085,.58),PIN,BOIS,coupe=.025)
    for j,y in enumerate((.21,.80,1.39)):
        for k in range(4):
            with m.repere((k-1.5)*.49,y,.01,pi/8*k):
                if j==2 and k%2==0:tasse(m,k)
                else:
                    tour(m,(0,0,0),[(0,.11),(.035,.15),(.20,.17),(.29,.12),(.32,.13)],(CREME,VERT,LIN)[(k+j)%3],ÉMAIL,16,boucher=True,nuance=.025)
                    m.fut((0,.32,0),(0,.35,0),.135,.12,PIN,BOIS,16)

def enseigne(m,mode):
    col=(ROUGE,VERT,BRUN)[mode%3]
    m.taille_douce((0,0,-.045),(1.62,.90,.12),col,BOIS,coupe=.045)
    cadre(m,0,0,.030,1.48,.76,.045,PIN,profondeur=.035)
    # Stylized cup with wisp motifs, no fake text.
    m.taille_douce((0,-.14,.05),(.58,.14,.05),CREME,BOIS,coupe=.04)
    m.taille_douce((0,.02,.055),(.40,.20,.06),CREME,BOIS,coupe=.06)
    m.courbe([(.19,.08,.08),(.30,.11,.08),(.34,.02,.08),(.21,-.05,.08)],.025,CREME,BOIS,6)
    for i in (-1,1):m.courbe([(i*.11,.14,.07),(i*.16,.23,.07),(i*.10,.33,.07)],.018,PIN,BOIS,6)

def linge(m,mode):
    for i in range(3):m.taille_douce((0,.03+i*.05,0),(.43-i*.035,.05,.33-i*.02),(LIN,CREME,VERT)[i],ÉTOFFE,coupe=.025)
    m.taille_douce((.34,.08,0),(.20,.16,.28),ROUGE,BOIS,coupe=.025)

def construit():
    d=Interieur(100059,"Salon des tasses de sauge","Porte du salon des tasses",SEUIL,DEHORS,ambiance="auberge",recul=2.40)
    d.plan.update(court="Tasses de sauge",superpose=True,largeur_entree=.75,largeur_sortie=.75,portee=3.5,accueil=1.71,regard=-0.1923064,orientation_accueil=-1.5865845,
        eclairage={"fond":"dfc6a2","ambiant":"f3d9b2","energie":.34,"brume":"dcd0b6","densite":.0022,"lueur":.33},
        axe=[[0,0],[0,-1.71],[0,-3.15],[-6.34,-3.15],[-6.34,-5.20]],
        parcours=[[0,-3.15,0],[-6.34,-3.15,0],[-6.34,-5.20,0],[-5.1,-5.20,0],[2.85,-5.20,H0],[3.72,-5.20,H0],
          [3.72,-3.35,H0],[0,-3.35,H0],[-4.50,-3.35,H0],[0,-3.35,H0],[3.72,-3.35,H0],[3.72,-5.20,H0],[2.85,-5.20,H0],[-5.1,-5.20,0],[-6.34,-5.20,0],[-6.34,-3.15,0],[0,-3.15,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.47,.47),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-4.5,1.48,2.25,1.58,"jour","TeaF"+str(niveau)+"A",ROUGE),Baie(4.5,1.48,2.25,1.58,"jour","TeaF"+str(niveau)+"B",ROUGE)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=ROUGE))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","TeaF"+str(niveau)+"C",ROUGE))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("e5d6b5","e8ddbf")[niveau],bois=ROUGE,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("ddcda9","d7dfc8")[niveau],bois=PIN,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("e4d3b1","e5d4bd")[niveau],bois=ROUGE,lambris=.80)
    hx0,hx1,hz0,hz1=-5.8,2.85,-6.45,-3.95
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(2.75,.28),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=PIN,portee=1.92,aisseliers=False)
    escalier(d,-5.1,hx1,-5.20,1.66,H0,n=27,ouvert=False,retour=None,couleur=ROUGE)
    g=d.lot("GardeInfusions","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=ROUGE,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=ROUGE,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=PIN,portee=1.8,aisseliers=True)



    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode)
        c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Tables à gauche devant fenêtres, et deux points de service côté droit.
    for mode,x,z in [(0,-4.30,-1.65),(1,3.8,-1.65)]:
        serie("TableInfusion"+str(mode),service_tea,mode,x,z,0,1.55,1.15,1.30)
        for i,dx in enumerate((-1.15,1.15)):
            serie("TabouretInfusion"+str((mode+i)%3),tabouret,(mode+i)%3,x+dx,z,0,.61,.59,.63,0)
    serie("ComptoirInfusion",comptoir,0,4.90,-4.18,0,2.92,1.07,1.49)
    serie("VaisselierInfusion",vaisselier,0,5.62,-7.12,0,2.20,.60,2.06,0)
    meuble(Meuble("table","treteaux",1.90,.82,.92,59001,PALETTE),4.4,-6.00,0)
    d.serie("PlateauInfusion2",(4.4,.926,-6.00),pi*.1,service,2)
    # Logis de famille avec linge, alcôve, lit enfant, table basse et réserve.
    meuble(Meuble("lit","alcove",1.62,2.15,1.52,59002,LOGIS),-4.9,-1.55,H0,pi/2)
    meuble(Meuble("rangement","coffre",1.12,.63,.64,59003,LOGIS),-3.1,-1.30,H0)
    meuble(Meuble("lit","montants",.94,1.85,1.12,59004,LOGIS),-1.25,-1.35,H0,pi/2)
    meuble(Meuble("rangement","commode",1.45,.64,1.10,59005,LOGIS),-6.25,-3.40,H0,-pi/2)
    d.serie("LingeInfusion",(-6.25,H0+1.106,-3.40),-pi/2,linge,0)
    serie("TableInfusion2",service_tea,2,2.7,-1.55,H0,1.55,1.15,1.30)
    serie("TabouretInfusion1",tabouret,1,1.50,-1.55,H0,.61,.59,.63)
    serie("TabouretInfusion2",tabouret,2,3.90,-1.55,H0,.61,.59,.63)
    meuble(Meuble("rangement","commode",1.80,.69,1.08,59006,LOGIS),5.98,-1.40,H0,pi/2)
    d.serie("LingeInfusion",(5.98,H0+1.086,-1.40),pi/2,linge,0)
    serie("VaisselierInfusion",vaisselier,0,5.65,-7.12,H0,2.20,.60,2.06)
    meuble(Meuble("banc","coffre_siege",1.5,.58,.55,59007,LOGIS),5.80,-4.80,H0,pi/2)
    d.serie("EnseigneInfusion2",(-4.72,H0+1.55,-7.58),0,enseigne,2)
    for y,x,z,a,k,hy in [(0,-.12,-4.19,0,0,1.35),(0,-6.76,-1.75,-pi/2,1,1.68),(0,6.76,-2.15,pi/2,2,1.62),
              (0,-3.25,-7.58,0,2,1.73),(H0,-6.76,-1.5,-pi/2,1,1.65),(H0,-6.76,-3.40,-pi/2,2,1.53),
              (H0,6.76,-3.55,pi/2,1,1.65),(H0,-1.7,-7.58,0,0,1.53)]:
        d.serie("EnseigneInfusion"+str(k),(x,y+hy,z),a,enseigne,k)
    t=d.lot("DecorInfusions","Ornements")
    # Central mosaic border along two sides of the entry aisle; the hall stays open.
    for j in range(9):
        for side in (-1,1):
            with t.repere(side*.73,.018,-1.3-j*.17,side*pi/4):t.bloc((0,0,0),(.12,.020,.20),VERT if j%2 else ROUGE,GRÈS)
    t.taille_douce((-4.55,H0+.015,-3.15),(1.65,.026,.64),VERT,ÉTOFFE,coupe=.015)
    for x in (-5.18,-4.92,-4.66,-4.40,-4.14,-3.88):t.bloc((x,H0+.034,-3.40),(.14,.012,.12),CREME,ÉTOFFE)
    for y,h,locs in [(0,H0,[(-4.3,-1.65),(3.8,-1.65),(4.9,-4.18),(4.4,-6.00),(-4,-6.8),(0,-3.1)]),
             (H0,H,[(-4.9,-1.55),(-1.25,-1.35),(2.7,-1.55),(5.65,-7.12),(-4.72,-7.20)])]:
        for x,z in locs:
            haut=y+h-.66;d.serie("LanterneInfusionH" if y else "LanterneInfusionB",(x,haut,z),0,lanterne,.38,.46,teinte="f2deb9")
            d.lumiere((x,haut-.239,z),"f2deb9",5.1,2.4,.16)
    for y in (0,H0):
        for x in (-4.5,4.5):d.lumiere((x,y+2.10,-.62),"f4e3c6",4.0,.95)
    stations=[("Seuil",0,-1.71,0),("Tasse gauche",-4.3,-2.85,0),("Tasse droite",3.8,-2.85,0),("Comptoir",4.9,-3.10,0),("Preparation",4.4,-5.17,0),("Vaisselier",6.40,-6.23,0),("Volée",-6.34,-5.20,0),
              ("Palier",3.72,-5.20,H0),("Alcôve",-4.9,-2.79,H0),("Enfant",-1.25,-2.55,H0),("Repas",2.7,-2.85,H0),("Linge",4.95,-1.40,H0),("Réserve",5.65,-6.10,H0),("Coffre",-3.10,-2.14,H0)]
    targets=[(3.8,.93,-1.65),(-4.3,.96,-1.65),(3.8,.96,-1.65),(4.9,1.25,-4.18),(4.4,1.25,-5.86),(5.62,1.26,-7.12),(-1.0,2.3,-5.20),(2.7,H0+1.02,-1.55),(-4.9,H0+.9,-1.55),(-1.25,H0+.72,-1.35),(2.7,H0+1.04,-1.55),(5.98,H0+1.2,-1.4),(5.65,H0+1.22,-7.12),(-3.10,H0+.55,-1.30)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y);d.vue(("arrivee","tasse-gauche","tasse-droite","comptoir","preparation","vaisselle","escalier","palier","alcove","enfant","repas","linge","reserve","coffre")[k],(x,y+1.67,z),targets[k],70 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100059 and len(p["volees"])==1 and len(p["vues"])==14
    assert abs(sum(v*v for v in p["dehors"])-1)<1e-4
    for nom,lot in d.lots.items():assert lot.faces and len(lot.uv2)==len(lot.sommets),nom
    assert max(x+w/2 for x,z,w,dep,y in p["pieces"]) <= L/2
    assert min(z-dep/2 for x,z,w,dep,y in p["pieces"]) >= -D
    assert max(y for x,z,w,dep,y in p["pieces"])==H0

def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    SCENES[SCENE]="interieurs_001"
    if "--reexport" in sys.argv[sys.argv.index("--")+2:]:
        bpy.ops.wm.open_mainfile(filepath=str((sortie/"sources/plateau"/f"{SCENE}.blend").resolve()),load_ui=False,use_scripts=False)
        exporter(sortie)
        verifier_surfaces(sortie/"jeu/art/interieurs_001"/f"{CLE}.glb")
        return
    mats=preparer();d=construit();verifier(d)
    objets=[o.finir(mats) for o in d.lots.values()]
    exemplaires(objets,d.plan)
    from tremies import verifier as degagement
    print(CLE,degagement(d.plan["volees"]),"sondes sur volée")
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,D/2,4.2),20,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/f"{CLE}.glb")
    fichier=sortie/"jeu/monde/interieurs_001_additions"/f"{CLE}.json"
    fichier.parent.mkdir(parents=True,exist_ok=True)
    fichier.write_text(json.dumps(d.plan,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
    print(CLE,len(objets),"lots",sum(len(l.faces) for l in d.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
