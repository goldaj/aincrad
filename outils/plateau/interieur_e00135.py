"""E00135 : ferronnerie décorative de porte, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00135.py -- RACINE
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
CLE="e00135"; SCENE="FerruresE00135"
L,D=11.786666561,9.542620730
H0,H=4.350403716,3.533495836
SEUIL=(3190.710394440,1262.071430969)
DEHORS=(.377355972,-.926068286); DOOR_W,DOOR_H=1.600833319,3.115384432
X=L/2-.18; ZF=-.125; ZR=-D+.18
BLEU="526e62"; VERT="71876b"; NOIX="353632"; CREME="d9d4c2"; BOIS_D="52483c"; MIEL="b3a17a"; LIN="d1c4ab"; OCRE="b79c62"; CUIVRE="ad7b52"; ROUGE="9b5b43"; PIERRE="8e9390"
PAV=("777b78","8a8c82","949590","8e8d80")
LAMES=("a79a7f","baaa92","b09b7e","b7a990")
PALETTE=Palette(BOIS_D,MIEL,ROUGE,VERT,BLEU,CREME)
LOGIS=Palette("4f5142","a9a28d","81916c","b48b71","8e786c","d7cdb5")


def heurtoir(m,mode):
    # Flat, ornamental door furniture, not a working lock or mechanism.
    metal=NOIX if mode%2==0 else CUIVRE
    if mode==0:
        m.taille_douce((0,0,-.025),(.30,.38,.07),metal,FER,coupe=.045)
        for k in range(4):
            x=(-.10,.10)[k%2];y=(-.13,.13)[k//2];m.boule((x,y,.025),(.022,.022,.015),OCRE,FER,10,6)
        m.courbe([(0,.12,.07),(.10,.10,.10),(.16,.01,.115),(.11,-.10,.095),(0,-.14,.085),(-.11,-.10,.095),(-.16,.01,.115),(-.10,.10,.10),(0,.12,.07)],.026,CUIVRE,FER,9)
    elif mode==1:
        m.boule((0,0,-.025),(.19,.21,.045),metal,FER,18,8)
        m.courbe([(-.15,.10,.05),(-.24,.19,.075),(-.28,.05,.08),(-.18,-.06,.08),(-.03,-.12,.11),(.16,-.05,.08),(.20,.10,.075),(.11,.18,.06),(0,.11,.08)],.025,NOIX,FER,8)
        m.boule((0,.075,.09),(.056,.067,.028),CUIVRE,FER,12,8)
    else:
        m.taille_douce((0,0,-.022),(.17,.48,.07),NOIX,FER,coupe=.03)
        m.courbe([(0,.19,.07),(.07,.10,.12),(.08,-.10,.12),(0,-.19,.07)],.025,OCRE,FER,8)
        for y in (-.18,.18):m.boule((0,y,.07),(.061,.045,.025),CUIVRE,FER,11,6)


def applique(m,mode):
    # Distinct large decorative corner strap profiles, no functional latch/lock.
    for k in range(3):
        x=(k-1)*.49
        m.taille_douce((x,0,-.04),(.43,.64,.06),BOIS_D,BOIS,coupe=.025)
        if k==0:
            m.courbe([(x-.14,.22,.025),(x+.12,.22,.025),(x+.16,.12,.035),(x+.09,.02,.025),(x-.08,-.10,.025),(x-.14,-.24,.025)],.034,NOIX,FER,8)
        elif k==1:
            m.courbe([(x-.16,.24,.035),(x+.14,.12,.035),(x-.12,-.02,.04),(x+.16,-.24,.035)],.028,CUIVRE,FER,8)
            m.boule((x,0,.065),(.08,.07,.028),OCRE,LAITON,14,8)
        else:
            for e in (-1,1):m.courbe([(x,.22,.035),(x+e*.12,.10,.045),(x+e*.15,-.06,.035),(x,-.24,.035)],.027,NOIX,FER,8)
        for y in (-.23,.23):m.boule((x,y,.06),(.022,.022,.020),CUIVRE,FER,10,6)


def presentoir(m,mode):
    for x in (-1.10,1.10):m.taille_douce((x,.96,0),(.13,1.92,.65),NOIX,BOIS,coupe=.022)
    m.taille_douce((0,.12,0),(2.28,.12,.67),BOIS_D,BOIS,coupe=.025)
    m.taille_douce((0,1.04,-.26),(2.23,1.74,.10),BLEU if mode%2 else ROUGE,BOIS,coupe=.025)
    for j in range(2):
        for i in range(3):
            x=(i-1)*.68;y=.65+j*.67
            if mode==0:
                with m.repere(x,y,-.19):heurtoir(m,(i+j)%3)
            else:
                with m.repere(x,y,-.19):heurtoir(m,(2*i+j)%3)
    m.taille_douce((0,1.98,-.10),(2.35,.14,.67),NOIX,BOIS,coupe=.035)
    for i in range(2):
        x=(i-.5)*.8
        m.taille_douce((x,.24,.05),(.58,.10,.39),MIEL,BOIS,coupe=.025)
        m.taille_douce((x,.30,.05),(.49,.04,.32),OCRE,ÉTOFFE,coupe=.02)


def etabli(m,mode):
    for x in (-1.03,1.03):
        for z in (-.34,.34):m.poutre((x,.02,z),(x,.87,z),.14,NOIX,BOIS)
    m.taille_douce((0,.92,0),(2.40,.17,.91),MIEL,BOIS,coupe=.041)
    # Three loose, finished door samples lying on wood, and a polishing cloth.
    for i in range(3):
        x=(i-1)*.66
        m.taille_douce((x,1.02,0),(.52,.045,.65),BOIS_D,BOIS,coupe=.035)
        # Mesh native XY plate is placed upright on a sample foot; no mechanism.
        with m.repere(x,1.22,-.13):heurtoir(m,i)
        m.taille_douce((x,1.08,-.13),(.44,.16,.13),NOIX,BOIS,coupe=.023)
    m.taille_douce((0,1.038,.30),(.48,.025,.17),LIN,ÉTOFFE,coupe=.018)


def foyer(m,mode):
    # Small charcoal brazier for ornamental metal shop, static fire appearance.
    for x in (-.57,.57):
        for z in (-.45,.45):m.poutre((x,.02,z),(x,.58,z),.14,NOIX,BOIS)
    m.taille_douce((0,.62,0),(1.43,.18,1.12),PIERRE,GRÈS,coupe=.05)
    m.taille_douce((0,.79,0),(1.36,.18,1.05),NOIX,FER,coupe=.04)
    for k in range(12):
        x=(k%4-1.5)*.23;z=(k//4-1)*.25
        m.boule((x,.91+.02*cos(k),z),(.18,.10,.15),NOIX if k%3 else ROUGE,GRÈS,11,6)
        if k%3==0:m.boule((x+.05,.96,z+.04),(.06,.018,.04),"c17042",ÉMAIL,9,5)
    for s in (-1,1):m.poutre((s*.58,.90,-.43),(s*.58,1.12,-.43),.055,NOIX,FER)
    m.poutre((-.58,1.12,-.43),(.58,1.12,-.43),.055,NOIX,FER)


def table_metal(m,mode):
    # Low, broad common work block with folded display strips, no arms.
    m.taille_douce((0,.34,0),(.82,.68,.67),BOIS_D,BOIS,coupe=.06)
    for k in range(4):m.couronne(0,.15+k*.12,0,.32,.022,NOIX,FER,20)
    m.taille_douce((0,.73,0),(.91,.18,.72),NOIX,FER,coupe=.06)
    m.taille_douce((.10,.855,.08),(.56,.06,.36),PIERRE,FER,coupe=.03)
    m.courbe([(-.20,.85,-.13),(-.16,.89,-.21),(.03,.91,-.20),(.15,.87,-.08)],.025,CUIVRE,FER,7)


def panneau(m,mode):
    m.taille_douce((0,0,-.045),(1.73,.95,.12),BOIS_D,BOIS,coupe=.036);cadre(m,0,0,.031,1.62,.83,.045,MIEL,profondeur=.033)
    with m.repere(0,0,.04):applique(m,mode)


def repas(m,mode):
    for x in (-.23,.23):
        with m.repere(x,0,0):tour(m,(0,0,0),[(0,.095),(.03,.13),(.13,.15),(.14,.125),(.035,.06)],CREME,ÉMAIL,18,boucher=False,nuance=.025)
    m.taille_douce((0,.03,.20),(.34,.055,.20),LIN,ÉTOFFE,coupe=.028)


def construit():
    d=Interieur(100135,"Ferronnerie des portes feuilles","Porte des portes feuilles",SEUIL,DEHORS,ambiance="boutique",recul=2.40)
    d.plan.update(court="Portes feuilles",superpose=True,largeur_entree=.65,largeur_sortie=.65,portee=3.5,accueil=1.71,regard=-.10,orientation_accueil=-1.52,
        eclairage={"fond":"bdc5bb","ambiant":"c6d1c5","energie":.34,"brume":"bcc5b8","densite":.0022,"lueur":.34},
        axe=[[0,0],[0,-1.71],[0,-3.15],[-5.12,-3.15],[-5.12,-6.70]],
        parcours=[[0,-3.15,0],[-5.12,-3.15,0],[-5.12,-6.70,0],[-4.30,-6.70,0],[2.85,-6.70,H0],[3.58,-6.70,H0],[3.58,-4.35,H0],
           [0,-4.35,H0],[-3.4,-4.35,H0],[0,-4.35,H0],[3.58,-4.35,H0],[3.58,-6.70,H0],[2.85,-6.70,H0],[-4.30,-6.70,0],[-5.12,-6.70,0],[-5.12,-3.15,0],[0,-3.15,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.60,.60),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-3.65,1.55,1.55,1.58,"jour","FerruresF"+str(niveau)+"A",BLEU),Baie(3.65,1.55,1.55,1.58,"jour","FerruresF"+str(niveau)+"B",BLEU)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=BLEU))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","FerruresF"+str(niveau)+"C",BLEU))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("c5c6b6","d9d5c1")[niveau],bois=BLEU,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("adb6a6","c8c8b3")[niveau],bois=BOIS_D,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("ddccb1","e2d5b9")[niveau],bois=BLEU,lambris=.80)
    hx0,hx1,hz0,hz1=-4.95,2.85,-7.95,-5.45
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(2.42,.34),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=BOIS_D,portee=1.92,aisseliers=False)
    escalier(d,-4.30,hx1,-6.70,1.66,H0,n=27,ouvert=False,retour=None,couleur=BLEU)
    g=d.lot("GardeFerrures","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=BLEU,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=BLEU,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=BOIS_D,portee=1.8,aisseliers=True)














    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Distinct display boards and workshop with static brazier, polishing and sample shaping.
    serie("PresentoirFerrures0",presentoir,0,-3.24,-1.33,0,2.35,.67,2.05,pi)
    serie("PresentoirFerrures1",presentoir,1,3.35,-1.33,0,2.35,.67,2.05,pi)
    serie("EtabliFerrures",etabli,0,3.55,-4.0,0,2.40,.91,1.52)
    serie("FoyerFerrures",foyer,0,4.52,-6.65,0,1.43,1.12,1.14)
    serie("BlocFerrures",table_metal,0,2.65,-8.48,0,.91,.72,.92)
    meuble(Meuble("rangement","coffre",1.50,.65,.68,135001,PALETTE),-3.98,-8.62,0)
    meuble(Meuble("banc","coffre_siege",1.55,.56,.52,135002,PALETTE),-2.95,-4.35,0)
    # A quiet upper domestic area for a pair of craftspeople, second workbench and cases.
    meuble(Meuble("lit","alcove",1.50,2.10,1.38,135003,LOGIS),-3.65,-1.72,H0,pi/2)
    meuble(Meuble("rangement","coffre",1.30,.65,.68,135004,LOGIS),-.80,-1.18,H0)
    meuble(Meuble("table","pied_central",1.60,1.06,.87,135005,LOGIS),1.48,-1.65,H0)
    d.serie("RepasFerrures",(1.48,H0+.876,-1.65),0,repas,0)
    meuble(Meuble("banc","coffre_siege",1.60,.55,.52,135006,LOGIS),1.48,-2.80,H0)
    serie("PresentoirFerrures0",presentoir,0,4.85,-2.27,H0,2.35,.67,2.05,pi/2)
    serie("EtabliFerrures",etabli,0,4.68,-7.12,H0,2.40,.91,1.52,pi/2)
    meuble(Meuble("rangement","commode",1.55,.62,1.03,135007,LOGIS),-2.75,-8.79,H0)
    meuble(Meuble("banc","coffre_siege",1.40,.52,.52,135008,LOGIS),-4.45,-8.79,H0)
    for y,x,z,a,k,hy in [(0,-.8,-9.12,0,0,1.75),(0,-5.487,-2.05,-pi/2,1,1.68),(0,5.487,-4.82,pi/2,2,1.68),(0,-.42,-5.704,0,2,1.45),
              (H0,-5.487,-1.55,-pi/2,1,1.40),(H0,-5.487,-4.12,-pi/2,2,1.42),(H0,5.487,-4.78,pi/2,1,1.42),(H0,-.3,-9.12,0,0,1.42)]:
        d.serie("PanneauFerrures"+str(k),(x,y+hy,z),a,panneau,k)
    t=d.lot("DecorFerrures","Ornements")
    for j in range(9):
        for i in range(-2,2):
            x=i*.28;z=-1.65-j*.16
            t.taille_douce((x,H0+.018,z),(.23,.015,.13),ROUGE if (i+j)%3==0 else VERT,ÉTOFFE,coupe=.012)
    for y,h,centres in [(0,H0,[(-3.24,-1.8),(3.35,-1.8),(3.55,-4.0),(-2.95,-4.35),(4.52,-6.65),(2.65,-8.48)]),(H0,H,[(-3.65,-1.72),(-.8,-1.18),(1.48,-1.65),(4.85,-2.27),(4.68,-7.12),(-2.75,-8.79)])]:
        for k,(x,z) in enumerate(centres):
            h0=y+h-.66;d.serie("LanterneFerruresH" if y else "LanterneFerruresB",(x,h0,z),0,lanterne,.38,.45,teinte="f7e4c4");d.lumiere((x,h0-.239,z),"f7e4c4",5.2,2.4,.16)
    d.lumiere((4.52,1.15,-6.65),"f19a62",2.45,.65,.18)
    stations=[("Seuil",0,-1.71,0),("Heurtoirs",-3.24,-3.05,0),("Poignées",3.35,-3.02,0),("Polissage",3.55,-2.95,0),("Braises",3.32,-6.65,0),("Bloc",3.65,-8.40,0),("Volée",-5.12,-6.70,0),
        ("Palier",3.58,-6.70,H0),("Logis",-3.65,-3.32,H0),("Coffre",-.8,-2.20,H0),("Repas",1.48,-3.82,H0),("Étal haut",3.22,-2.27,H0),("Atelier haut",3.55,-7.12,H0),("Commode",-1.55,-8.60,H0)]
    targets=[(3.35,1.25,-1.33),(-3.24,1.25,-1.33),(3.35,1.25,-1.33),(3.55,1.20,-4.0),(4.52,.94,-6.65),(2.65,.85,-8.48),(-1.0,2.1,-6.70),(1.48,H0+1.0,-1.65),(-3.65,H0+.82,-1.72),(-.8,H0+.74,-1.18),(1.48,H0+.94,-1.65),(4.85,H0+1.25,-2.27),(4.68,H0+1.20,-7.12),(-2.75,H0+1.03,-8.79)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y);d.vue(("arrivee","heurtoirs","poignees","polissage","braises","bloc","escalier","palier","logis","coffre","repas","etal-haut","atelier-haut","commode")[k],(x,y+1.67,z),targets[k],72 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100135 and len(p["volees"])==1 and len(p["vues"])==14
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
