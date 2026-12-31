"""E00089 : épicerie de provisions et épices sèches, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00089.py -- RACINE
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
CLE="e00089"; SCENE="EpicerieE00089"
L,D=23.702754777,9.092413774
H0,H=4.285923429,3.481123495
SEUIL=(3480.471902466,1240.872908325)
DEHORS=(.356737995,-.934204476); DOOR_W,DOOR_H=3.219244339,3.069209204
X=L/2-.18; ZF=-.125; ZR=-D+.18
ROUGE="8f493d"; VERT="7f8753"; NOIX="574437"; CREME="e3d8b8"; BOIS_D="7e624a"; MIEL="b59b73"; LIN="d1b695"; OCRE="b79c62"; CUIVRE="a96e50"; PIERRE="b3a58e"
PAV=("c0aa8a","c9b394","b6a48b","d0bfa5")
LAMES=("b09f7c","c1b090","ac9a79","b4a17e")
PALETTE=Palette(BOIS_D,MIEL,ROUGE,OCRE,VERT,CREME)
LOGIS=Palette("725b42","b39b74","818966","b29b6b","b28b75","e1cfad")


def sac(m,mode):
    col=("cdbb92","b8a47a","c9a883")[mode%3];h=(.67,.88,1.05)[mode%3];r=(.31,.38,.43)[mode%3]
    tour(m,(0,0,0),[(0,r*.70),(.13,r*.94),(h*.42,r),(h*.71,r*.82),(h*.91,r*.57),(h,r*.49)],col,ÉTOFFE,20,boucher=True,nuance=.045)
    m.couronne(0,h*.93,0,r*.55,.018,NOIX,ÉTOFFE,20)
    for i in range(3):m.courbe([(r*.3*cos(i),h*.25,r*.86),(r*.34*cos(i),h*.53,r*.85),(r*.25*cos(i),h*.83,r*.65)],.012,MIEL,ÉTOFFE,6)
    m.taille_douce((0,h*.55,r*.97),(.20,.15,.035),CREME,ÉTOFFE,coupe=.015)
    losange(m,0,h*.56,r*1.03,.07,.07,ROUGE,BOIS,.010)

def bac(m,mode):
    # True open wooden bin, sloped front edge and low stylized dry goods heap.
    col=("c4a26a","a86140","c4b270","8b9b66","a18156","ad6f4a")[mode%6]
    m.taille_douce((0,.055,0),(.68,.11,.62),BOIS_D,BOIS,coupe=.025)
    for x in (-.31,.31):m.taille_douce((x,.25,0),(.09,.46,.61),NOIX,BOIS,coupe=.025)
    m.taille_douce((0,.22,-.275),(.61,.43,.09),NOIX,BOIS,coupe=.025)
    m.taille_douce((0,.16,.28),(.61,.30,.08),ROUGE,BOIS,coupe=.023)
    m.boule((0,.24,-.02),(.26,.17,.24),col,GRÈS,18,8)
    for j in range(14):
        a=(j*2.399963+mode*.3);rr=.20*(j/14.)**.5;x,z=rr*cos(a),rr*sin(a);y=.37-.32*rr*rr
        m.boule((x,y,z),(.028+.006*(j%3),.015,.026),col,GRÈS,8,4)
    m.taille_douce((0,.22,.331),(.18,.11,.021),CREME,ÉTOFFE,coupe=.012)

def étal(m,mode):
    for x in (-1.20,1.20):
        for z in (-.36,.36):m.poutre((x,.018,z),(x,.77,z),.14,BOIS_D,BOIS)
    m.taille_douce((0,.76,0),(2.65,.18,1.00),MIEL,BOIS,coupe=.045)
    m.taille_douce((0,.37,0),(2.52,.11,.82),BOIS_D,BOIS,coupe=.025)
    for i in range(3):
        with m.repere((i-1)*.84,.85,0):bac(m,(i+mode)%6)
    for i in (-1,1):
        m.taille_douce((i*.74,.48,0),(.66,.16,.51),LIN,ÉTOFFE,coupe=.055)
    m.taille_douce((0,.68,.49),(2.5,.16,.10),ROUGE,BOIS,coupe=.025)

def bocal(m,mode):
    col=("9c8052","be9b61","ab7153","8b925a")[mode%4]
    h=.40+.06*(mode%3)
    tour(m,(0,0,0),[(0,.13),(.035,.18),(h*.40,.20),(h*.75,.16),(h,.13)],col,GRÈS,18,boucher=True,nuance=.03)
    m.fut((0,h,0),(0,h+.075,0),.145,.135,NOIX,BOIS,14)
    m.taille_douce((0,h*.5,.191),(.16,.12,.021),CREME,ÉTOFFE,coupe=.011)
    losange(m,0,h*.5,.211,.055,.06,ROUGE,BOIS,.01)

def étagère(m,mode):
    for x in (-1.19,1.19):m.taille_douce((x,1.14,0),(.12,2.28,.68),NOIX,BOIS,coupe=.025)
    m.taille_douce((0,1.14,-.29),(2.47,2.28,.10),ROUGE,BOIS,coupe=.035)
    for y in (.16,.86,1.56,2.21):m.taille_douce((0,y,0),(2.49,.085,.70),MIEL,BOIS,coupe=.025)
    for i in range(3):
        for j in range(5):
            with m.repere((j-2)*.455,.21+i*.69,0):bocal(m,(i+j+mode)%4)
    m.taille_douce((0,2.30,0),(2.57,.14,.72),NOIX,BOIS,coupe=.035)

def paniers(m,mode):
    # Open preparation basket carrying dry packets/three shapes of fruit.
    tour(m,(0,0,0),[(0,.24),(.08,.30),(.28,.39),(.34,.38),(.34,.33),(.10,.24)],MIEL,BOIS,20,boucher=False,nuance=.04)
    for q in range(5):m.couronne(0,.06+q*.055,0,.29+.022*q,.016,BOIS_D,BOIS,20)
    m.couronne(0,.34,0,.37,.025,NOIX,BOIS,20)
    for j in range(6):
        a=tau*j/6;x=.21*cos(a);z=.21*sin(a)
        m.boule((x,.29,z),(.10,.09+.015*(j%2),.10),("b99058","975a42","8c955e")[(j+mode)%3],GRÈS,12,6)
    m.courbe([(-.32,.32,0),(-.21,.53,0),(.21,.53,0),(.32,.32,0)],.029,NOIX,BOIS,8)

def table_prep(m,mode):
    for x in (-.92,.92):
        for z in (-.36,.36):m.poutre((x,.018,z),(x,.84,z),.13,BOIS_D,BOIS)
    m.taille_douce((0,.89,0),(2.45,.15,.96),MIEL,BOIS,coupe=.045)
    m.taille_douce((0,.971,0),(1.04,.022,.69),LIN,ÉTOFFE,coupe=.025)
    with m.repere(-.64,.971,0):paniers(m,mode)
    with m.repere(.38,.971,-.06):bocal(m,mode)
    with m.repere(.85,.971,.04):bocal(m,mode+1)
    m.taille_douce((0,.986,.27),(.40,.044,.18),CREME,BOIS,coupe=.022)

def cloison(m,mode):
    # Open partition with a produce garland, neighborhood storage and service zone.
    for x in (-.94,.94):m.taille_douce((x,.74,0),(.13,1.48,.13),NOIX,BOIS,coupe=.025)
    for x in (-.94,.94):m.taille_douce((x,.075,0),(.27,.15,.55),BOIS_D,BOIS,coupe=.025)
    m.taille_douce((0,.37,0),(1.94,.64,.14),ROUGE,BOIS,coupe=.027)
    for i in range(5):
        x=(i-2)*.34
        m.poutre((x,.73,0),(x+.11,1.42,0),.038,BOIS_D,BOIS)
        m.poutre((x+.11,.73,0),(x,1.42,0),.038,MIEL,BOIS)
    m.taille_douce((0,1.44,0),(2.03,.12,.18),NOIX,BOIS,coupe=.025)

def panneau(m,mode):
    m.taille_douce((0,0,-.045),(1.89,1.16,.13),NOIX,BOIS,coupe=.04)
    cadre(m,0,0,.031,1.76,1.05,.045,MIEL,profondeur=.033)
    for j in range(3):
        x=(j-1)*.48;co=("a96d44","b29b52","7f8753")[(j+mode)%3]
        m.taille_douce((x,-.12,.070),(.38,.34,.07),co,BOIS,coupe=.055)
        m.courbe([(x,-.10,.115),(x-.03,.15,.115),(x+.04,.33,.115)],.018,CREME,BOIS,6)
        for k in (-1,1):m.boule((x+k*.105,.14,.115),(.075,.035,.015),CREME,BOIS,10,5)

def construit():
    d=Interieur(100089,"Épicerie des réserves dorées","Porte des réserves dorées",SEUIL,DEHORS,ambiance="boutique",recul=2.65)
    d.plan.update(court="Réserves dorées",superpose=True,largeur_entree=1.05,largeur_sortie=1.05,portee=3.5,accueil=1.85,regard=-.11,orientation_accueil=-1.52,
        eclairage={"fond":"dec7aa","ambiant":"e9d8bd","energie":.34,"brume":"d2bda5","densite":.0022,"lueur":.33},
        axe=[[0,0],[0,-1.85],[0,-3.45],[-10.15,-3.45],[-10.15,-6.50]],
        parcours=[[0,-3.45,0],[-10.15,-3.45,0],[-10.15,-6.50,0],[-8.40,-6.50,0],[-.15,-6.50,H0],[.85,-6.50,H0],[.85,-4.55,H0],
           [0,-4.55,H0],[-7.30,-4.55,H0],[0,-4.55,H0],[.85,-4.55,H0],[.85,-6.50,H0],[-.15,-6.50,H0],[-8.40,-6.50,0],[-10.15,-6.50,0],[-10.15,-3.45,0],[0,-3.45,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.92,.68),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-7.3,2.50,1.55,1.58,"jour","EpiF"+str(niveau)+"A",ROUGE),Baie(7.3,2.50,1.55,1.58,"jour","EpiF"+str(niveau)+"B",ROUGE)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=ROUGE))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","EpiF"+str(niveau)+"C",ROUGE))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("e5d3b6","e2d7bf")[niveau],bois=ROUGE,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("d0c1a8","d5ccb2")[niveau],bois=BOIS_D,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("e5d2b1","e2d5b9")[niveau],bois=ROUGE,lambris=.80)
    hx0,hx1,hz0,hz1=-9.15,-.15,-7.75,-5.25
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(3.1,.42),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=BOIS_D,portee=1.92,aisseliers=False)
    escalier(d,-8.40,hx1,-6.50,1.66,H0,n=27,ouvert=False,retour=None,couleur=ROUGE)
    g=d.lot("GardeEpicerie","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=ROUGE,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=ROUGE,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=BOIS_D,portee=1.8,aisseliers=True)









    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Customer-facing market tables on each side; packing distinct behind right alcove.
    for i,(x,z) in enumerate([(-7.3,-1.55),(-3.96,-1.55),(3.96,-1.55),(7.30,-1.55)]):serie("EtalEpicerie"+str(i%2),étal,3*(i%2),x,z,0,2.68,1.05,1.43,pi)
    for i,(x,z,a) in enumerate([(-10.50,-1.65,-pi/2),(10.50,-1.65,pi/2),(10.5,-4.62,pi/2),(3.95,-8.12,0),(7.12,-8.12,0)]):
        serie("EtagereEpicerie"+str(i%2),étagère,i%2,x,z,0,2.59,.73,2.39,a)
    serie("EtalEpicerie0",étal,0,-5.65,-4.55,0,2.68,1.05,1.43,pi)
    serie("EtalEpicerie1",étal,3,3.8,-4.55,0,2.68,1.05,1.43,pi)
    serie("CloisonEpicerie",cloison,0,7.1,-5.75,0,2.06,.56,1.5)
    serie("TableEpicerie",table_prep,0,6.42,-4.25,0,2.46,.98,1.68)
    serie("TableEpicerie",table_prep,0,9.25,-7.10,0,2.46,.98,1.68)
    for i,(x,z) in enumerate([(-9.1,-1.25),(-2.2,-1.40),(2.2,-1.40),(9.05,-1.25),(-6.2,-8.15),(-4.9,-8.15),(-3.55,-8.15),(.55,-8.05),(1.7,-8.05)]):serie("SacEpicerie"+str(i%3),sac,i%3,x,z,0,.92,.92,1.10,i*.17)
    meuble(Meuble("banc","coffre_siege",1.78,.61,.56,89001,PALETTE),-2.7,-4.58,0)
    # Upper: occupied family areas on left and middle, right half packing and reserve.
    meuble(Meuble("lit","baldaquin",1.70,2.20,2.00,89002,LOGIS),-8.28,-1.64,H0,pi/2)
    meuble(Meuble("rangement","coffre",1.45,.72,.69,89003,LOGIS),-6.25,-1.3,H0)
    meuble(Meuble("rangement","commode",1.76,.70,1.11,89004,LOGIS),-10.48,-1.8,H0,-pi/2)
    meuble(Meuble("lit","montants",1.05,1.92,1.16,89005,LOGIS),-4.45,-1.52,H0,pi/2)
    meuble(Meuble("table","pied_central",1.64,1.18,.88,89006,LOGIS),-1.6,-1.62,H0)
    d.serie("PanierEpicerie",(-1.6,H0+.886,-1.62),0,paniers,0)
    meuble(Meuble("banc","dossier",1.80,.61,1.06,89007,LOGIS),-1.6,-2.80,H0)
    serie("CloisonEpicerie",cloison,0,-3.10,-2.97,H0,2.06,.56,1.50,pi/2)
    meuble(Meuble("rangement","commode",1.75,.65,1.1,89008,LOGIS),2.3,-1.55,H0)
    d.serie("PanierEpicerie",(2.3,H0+1.106,-1.55),0,paniers,1)
    serie("TableEpicerie",table_prep,0,5.75,-1.68,H0,2.46,.98,1.68)
    serie("EtagereEpicerie1",étagère,1,10.48,-2.95,H0,2.59,.73,2.39,pi/2)
    serie("EtagereEpicerie0",étagère,0,8.0,-8.12,H0,2.59,.73,2.39)
    serie("CloisonEpicerie",cloison,0,5.75,-5.85,H0,2.06,.56,1.50)
    for i,(x,z) in enumerate([(-7.5,-8.15),(-6.3,-8.15),(-4.9,-8.15),(4.5,-8.08),(5.7,-8.08),(10.35,-7.85)]):serie("SacEpicerie"+str(i%3),sac,i%3,x,z,H0,.92,.92,1.10,i*.17)
    meuble(Meuble("banc","coffre_siege",1.9,.65,.58,89009,LOGIS),9.35,-4.7,H0,pi/2)
    for y,x,z,a,k,hy in [(0,-.95,-5.46,0,0,1.4),(0,-11.3,-4.02,-pi/2,1,1.63),(0,11.3,-7.08,pi/2,2,1.64),(0,-1.9,-8.58,0,2,1.65),
              (H0,-11.3,-4.30,-pi/2,1,1.61),(H0,-7.0,-8.58,0,2,1.58),(H0,11.3,-5.65,pi/2,1,1.62),(H0,-1.9,-8.58,0,0,1.62),(H0,2.1,-8.58,0,1,1.62)]:
        d.serie("PanneauEpicerie"+str(k),(x,y+hy,z),a,panneau,k)
    t=d.lot("DecorEpicerie","Ornements")
    for j in range(11):
        for e in (-1,1):
            with t.repere(e*.89,.018,-1.28-j*.20,e*pi/4):t.bloc((0,0,0),(.14,.020,.20),ROUGE if j%2 else VERT,GRÈS)
    t.taille_douce((-8.00,H0+.015,-3.25),(1.90,.026,.64),ROUGE,ÉTOFFE,coupe=.015)
    for x in (-8.72,-8.43,-8.14,-7.85,-7.56,-7.27):t.bloc((x,H0+.034,-3.49),(.14,.012,.12),CREME,ÉTOFFE)
    for y,h,locs in [(0,H0,[(-7.3,-1.55),(-3.96,-1.55),(3.96,-1.55),(7.3,-1.55),(-5.65,-4.55),(3.8,-4.55),(6.42,-4.25),(9.25,-7.1),(-3.55,-8.15)]),
             (H0,H,[(-8.28,-1.64),(-4.45,-1.52),(-1.6,-1.62),(5.75,-1.68),(10.48,-2.95),(8.0,-8.12),(-6.0,-8.15)])]:
        for x,z in locs:
            h0=y+h-.66;d.serie("LanterneEpicerieH" if y else "LanterneEpicerieB",(x,h0,z),0,lanterne,.38,.46,teinte="f7e1bf");d.lumiere((x,h0-.239,z),"f7e1bf",5.2,2.4,.16)
    for y in (0,H0):
        for x in (-7.3,7.3):d.lumiere((x,y+2.10,-.62),"f1e4c6",4.0,.95)
    stations=[("Seuil",0,-1.85,0),("Provisions gauche",-7.3,-2.55,0),("Provisions droite",3.96,-2.55,0),("Épices",-5.65,-3.55,0),("Bacs",3.80,-3.55,0),("Paniers",6.42,-3.24,0),("Préparation",9.25,-6.05,0),("Volée",-10.15,-6.50,0),
        ("Palier",.85,-6.5,H0),("Logis",-8.28,-2.98,H0),("Enfant",-4.45,-2.72,H0),("Repas",-.25,-1.62,H0),("Table haute",5.75,-2.78,H0),("Réserve",8.0,-6.05,H0),("Étagère haute",8.35,-3.30,H0),("Coffre",-6.25,-2.12,H0)]
    targets=[(3.96,1.30,-1.55),(-7.3,1.21,-1.55),(3.96,1.21,-1.55),(-5.65,1.21,-4.55),(3.8,1.21,-4.55),(5.78,1.25,-4.25),(8.61,1.25,-7.10),(-3.0,2.2,-6.50),(-1.6,H0+1.04,-1.62),(-8.28,H0+.87,-1.64),(-4.45,H0+.8,-1.52),(-1.6,H0+.98,-1.62),(5.11,H0+1.25,-1.68),(8.0,H0+1.23,-8.12),(10.48,H0+1.22,-2.95),(-6.25,H0+.55,-1.30)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y);d.vue(("arrivee","provisions-g","provisions-d","epices","bacs","paniers","preparation","escalier","palier","logis","enfant","repas","table-haute","reserve","etagere-haute","coffre")[k],(x,y+1.67,z),targets[k],70 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100089 and len(p["volees"])==1 and len(p["vues"])==16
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
