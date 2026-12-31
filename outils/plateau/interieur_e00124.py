"""E00124 : moulin sec et grainetier, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00124.py -- RACINE
"""
from math import cos,sin,pi,tau,exp,sqrt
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
CLE="e00124"; SCENE="MoutureE00124"
L,D=16.806400297,11.008000017
H0,H=4.273225935,3.296882327
SEUIL=(3037.469107361,1264.260200500)
DEHORS=(.610283449,.792183130); DOOR_W,DOOR_H=2.282600040,2.906768919
X=L/2-.18; ZF=-.125; ZR=-D+.18
BLEU="52656a"; VERT="7b8860"; NOIX="513b2c"; CREME="e3d3ad"; BOIS_D="786044"; MIEL="b59b70"; LIN="d1b695"; OCRE="b79c62"; CUIVRE="a96e50"; ROUGE="a87548"; PIERRE="9d9a86"
PAV=("9c8b73","b59b81","b1a089","c1ac89")
LAMES=("a08b69","af9c75","baa47b","b49b72")
PALETTE=Palette(BOIS_D,MIEL,ROUGE,VERT,BLEU,CREME)
LOGIS=Palette("725b42","b39b74","818966","b29b6b","b28b75","e1cfad")


def sac(m,mode):
    col=("c0aa80","b7a591","c9b890")[mode%3];grain=("c4a05f","b88d48","d8c29a")[mode%3]
    if mode==0:
        m.boule((0,.29,0),(.30,.30,.27),col,ÉTOFFE,20,10)
        m.fut((0,.50,0),(0,.64,0),.21,.17,col,ÉTOFFE,18)
        m.couronne(0,.63,0,.171,.025,NOIX,ÉTOFFE,20)
        m.boule((0,.615,0),(.16,.045,.16),grain,ÉTOFFE,18,6)
        for k in range(10):
            a=k*2.399963;x=.115*cos(a);z=.115*sin(a);m.boule((x,.65+.006*sin(k),z),(.025,.013,.012),grain if k%2 else CREME,ÉTOFFE,8,4)
    elif mode==1:
        m.boule((0,.31,0),(.29,.32,.27),col,ÉTOFFE,18,10)
        m.fut((0,.56,0),(0,.76,0),.15,.095,col,ÉTOFFE,18)
        m.couronne(0,.665,0,.108,.015,NOIX,ÉTOFFE,16)
        m.courbe([(-.10,.66,.01),(-.16,.71,.06),(-.19,.67,.08)],.012,LIN,ÉTOFFE,6)
    else:
        m.boule((0,.20,0),(.36,.20,.25),col,ÉTOFFE,18,10)
        m.courbe([(-.28,.26,.12),(0,.37,.11),(.26,.26,.13)],.012,NOIX,ÉTOFFE,8)
    m.taille_douce((0,.29,.238),(.20,.15,.035),ROUGE,ÉTOFFE,coupe=.022)
    for i in range(-1,2):m.poutre((i*.044,.26,.26),(i*.044+.015,.32,.26),.010,CREME,ÉTOFFE)

def grain(m,mode):
    for k in range(11):
        a=k*2.399963;r=.13*sqrt((k+.5)/11);x=r*cos(a);z=r*sin(a)
        m.boule((x,.02+.005*cos(k),z),(.025,.013,.014),(OCRE,MIEL,CREME)[(k+mode)%3],ÉTOFFE,6,4)

def bac(m,mode):
    # Three sloped wooden bins with visible cereals and scoops, independent morphology.
    for x in (-1.20,1.20):m.taille_douce((x,.56,0),(.13,1.12,.91),NOIX,BOIS,coupe=.026)
    m.taille_douce((0,.32,0),(2.43,.13,.90),BOIS_D,BOIS,coupe=.025)
    for i in range(3):
        x=(i-1)*.79
        m.taille_douce((x,.82,0),(.75,.11,.80),MIEL,BOIS,coupe=.025)
        for side in (-1,1):m.taille_douce((x+side*.36,1.04,0),(.075,.34,.82),BOIS_D,BOIS,coupe=.020)
        m.taille_douce((x,1.02,-.40),(.76,.38,.085),BOIS_D,BOIS,coupe=.022)
        m.taille_douce((x,.92,.40),(.76,.19,.09),ROUGE,BOIS,coupe=.022)
        m.taille_douce((x,.91,0),(.67,.14,.67),(OCRE,MIEL,CREME)[(i+mode)%3],ÉTOFFE,coupe=.045)
        for j in range(6):
            with m.repere(x+(j%3-1)*.18,1.01,(j//3-.5)*.24):grain(m,(i+mode)%3)
        with m.repere(x,1.065,.13):
            tour(m,(0,0,0),[(0,.04),(.03,.095),(.10,.12),(.115,.115),(.055,.055)],NOIX,BOIS,14,boucher=False,nuance=.025)
            m.poutre((0,.065,-.10),(0,.10,-.27),.045,MIEL,BOIS)

def meule(m,mode):
    # Nonanimated stone milling table: visible stone discs, grain inlet, collector.
    for x in (-.77,.77):
        for z in (-.61,.61):m.poutre((x,.02,z),(x,.81,z),.16,NOIX,BOIS)
    m.taille_douce((0,.85,0),(1.90,.19,1.55),BOIS_D,BOIS,coupe=.04)
    m.fut((0,.95,0),(0,1.13,0),.69,.69,PIERRE,GRÈS,32)
    m.fut((0,1.13,0),(0,1.43,0),.66,.61,"b4ad97",GRÈS,32)
    m.couronne(0,1.28,0,.638,.019,NOIX,FER,32)
    # Shallow concentric cut marks; small flour catch and wooden handle stay readable.
    for k in range(12):
        a=tau*k/12;m.poutre((.19*cos(a),1.435,.19*sin(a)),(.51*cos(a+.11),1.435,.51*sin(a+.11)),.017,NOIX,GRÈS)
    m.fut((0,1.43,0),(0,1.53,0),.14,.11,NOIX,BOIS,18)
    m.fut((.44,1.43,0),(.44,1.66,0),.042,.035,BOIS_D,BOIS,12)
    with m.repere(0,.965,.63):
        tour(m,(0,0,0),[(0,.09),(.03,.14),(.16,.21),(.18,.20),(.08,.11)],CREME,ÉMAIL,18,boucher=False,nuance=.025)
        m.boule((0,.15,0),(.17,.032,.17),CREME,ÉTOFFE,16,6)
    if mode==1:
        for x in (-.55,.55):m.poutre((x,.95,-.53),(x,2.08,-.53),.08,BOIS_D,BOIS)
        for z in (-.81,-.25):m.poutre((-.55,1.87,z),(.55,1.87,z),.075,BOIS_D,BOIS)
        for x in (-.55,.55):m.poutre((x,1.87,-.81),(x,1.87,-.25),.075,BOIS_D,BOIS)
        # Hopper shell made in tapered ring (visual only, no functioning mechanism).
        with m.repere(0,1.55,-.53):tour(m,(0,0,0),[(0,.12),(.38,.34),(.44,.34),(.44,.29),(.34,.28),(.05,.10)],MIEL,BOIS,16,boucher=False,nuance=.035)


def pesee(m,mode):
    for x in (-1.05,1.05):
        for z in (-.35,.35):m.poutre((x,.02,z),(x,.88,z),.12,NOIX,BOIS)
    m.taille_douce((0,.95,0),(2.40,.15,.90),BOIS_D,BOIS,coupe=.04)
    m.fut((-.50,1.03,0),(-.50,1.85,0),.052,.041,NOIX,BOIS,14)
    m.poutre((-1.02,1.71,0),(.02,1.71,0),.048,NOIX,BOIS)
    for x in (-.94,-.06):
        for a in range(3):
            theta=tau*a/3;m.courbe([(x,1.71,0),(x+.15*cos(theta),1.25,.15*sin(theta))],.011,CUIVRE,FER,6)
        m.fut((x,1.24,0),(x,1.26,0),.17,.17,CUIVRE,FER,22)
    for i in range(3):
        t=.30+i*.23;m.fut((t,1.035,-.10),(t,1.10+i*.025,-.10),.061,.048,NOIX,FER,14)
    with m.repere(.63,1.027,.19):sac(m,2)

def rations(m,mode):
    for x in (-.22,.22):
        with m.repere(x,0,0):tour(m,(0,0,0),[(0,.09),(.035,.13),(.13,.15),(.14,.125),(.035,.06)],CREME,ÉMAIL,17,boucher=False,nuance=.025)
    m.taille_douce((0,.03,.20),(.36,.055,.23),LIN,ÉTOFFE,coupe=.025)

def panneau(m,mode):
    m.taille_douce((0,0,-.045),(1.84,.93,.12),NOIX,BOIS,coupe=.035);cadre(m,0,0,.031,1.72,.83,.04,MIEL,profondeur=.033)
    for j in range(3):
        x=(j-1)*.50;m.courbe([(x,-.27,.09),(x+.06,.10,.10),(x,.26,.10)],.015,OCRE,BOIS,7)
        for i in range(4):
            yy=-.11+i*.09
            for e in (-1,1):m.boule((x+e*.046,yy,.12),(.046,.032,.023),(MIEL,OCRE,CREME)[(j+mode)%3],ÉTOFFE,9,6)


def construit():
    d=Interieur(100124,"Moulin sec des grains dorés","Porte du moulin sec",SEUIL,DEHORS,ambiance="boutique",recul=2.40)
    d.plan.update(court="Moulin sec",superpose=True,largeur_entree=.80,largeur_sortie=.80,portee=3.5,accueil=1.71,regard=-.15,orientation_accueil=-1.24,
        eclairage={"fond":"dfcba6","ambiant":"e4d7b6","energie":.34,"brume":"d7bc99","densite":.0022,"lueur":.34},
        axe=[[0,0],[0,-1.71],[0,-3.45],[-7.66,-3.45],[-7.66,-7.45]],
        parcours=[[0,-3.45,0],[-7.66,-3.45,0],[-7.66,-7.45,0],[-6.60,-7.45,0],[1.10,-7.45,H0],[2.20,-7.45,H0],[2.20,-5.15,H0],
           [0,-5.15,H0],[-5.6,-5.15,H0],[0,-5.15,H0],[2.20,-5.15,H0],[2.20,-7.45,H0],[1.10,-7.45,H0],[-6.60,-7.45,0],[-7.66,-7.45,0],[-7.66,-3.45,0],[0,-3.45,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.93,.56),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-5.1,2.10,1.55,1.58,"jour","MoutureF"+str(niveau)+"A",BLEU),Baie(5.1,2.10,1.55,1.58,"jour","MoutureF"+str(niveau)+"B",BLEU)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=BLEU))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","MoutureF"+str(niveau)+"C",BLEU))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("e5d8b8","dfd3b6")[niveau],bois=BLEU,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("c9b58e","d9c6a3")[niveau],bois=BOIS_D,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("c6b79c","d3c7b1")[niveau],bois=BLEU,lambris=.80)
    hx0,hx1,hz0,hz1=-7.35,1.10,-8.70,-6.20
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(2.6,.38),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=BOIS_D,portee=1.92,aisseliers=False)
    escalier(d,-6.60,hx1,-7.45,1.66,H0,n=27,ouvert=False,retour=None,couleur=BLEU)
    g=d.lot("GardeMouture","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=BLEU,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=BLEU,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=BOIS_D,portee=1.8,aisseliers=True)














    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Customer route starts at front bins, then follows milling, weighing and bagging.
    serie("BacGrains0",bac,0,-5.05,-1.39,0,2.52,.98,1.30,pi)
    serie("BacGrains1",bac,1,5.25,-1.39,0,2.52,.98,1.30,pi)
    serie("MeuleSec0",meule,0,4.30,-3.82,0,1.90,1.56,1.70)
    serie("MeuleSec1",meule,1,5.15,-7.55,0,1.90,1.56,2.10)
    serie("BacGrains2",bac,2,-3.30,-4.85,0,2.52,.98,1.30)
    serie("PeseeGrains",pesee,0,1.88,-9.55,0,2.42,.90,1.86)
    meuble(Meuble("rangement","coffre",1.62,.65,.69,124001,PALETTE),-5.8,-9.80,0)
    d.serie("SacGrains2",(-5.8,.696,-9.80),0,sac,2)
    # Groups are wall-adjacent, not inside the circulation route or stair.
    for i,(x,z) in enumerate([(7.19,-3.10),(7.22,-3.88),(7.18,-4.61),(6.98,-8.60),(6.95,-9.40),(-.38,-9.90),(-1.26,-9.90),(-2.20,-9.90),(-4.3,-9.90)]):
        serie("SacGrains"+str(i%3),sac,i%3,x,z,0,.76,.58,.80)
    # Two occupants live above the working mill; grain sacks awaiting bagging occupy the rear/right.
    meuble(Meuble("lit","montants",1.48,2.10,1.38,124002,LOGIS),-5.48,-1.65,H0,pi/2)
    meuble(Meuble("lit","alcove",1.18,1.96,1.06,124003,LOGIS),-2.25,-1.64,H0,pi/2)
    meuble(Meuble("rangement","coffre",1.36,.62,.68,124004,LOGIS),-4.1,-3.48,H0)
    meuble(Meuble("table","pied_central",1.68,1.17,.88,124005,LOGIS),1.68,-1.87,H0)
    d.serie("RationsGrains",(1.68,H0+.886,-1.87),0,rations,0)
    meuble(Meuble("banc","coffre_siege",1.64,.52,.52,124006,LOGIS),1.68,-3.05,H0)
    meuble(Meuble("rangement","commode",1.62,.66,1.10,124007,LOGIS),5.87,-1.43,H0,pi/2)
    d.serie("SacGrains2",(5.87,H0+1.106,-1.43),pi/2,sac,2)
    serie("BacGrains1",bac,1,6.70,-4.28,H0,2.52,.98,1.30,pi/2)
    serie("PeseeGrains",pesee,0,5.75,-9.55,H0,2.42,.90,1.86)
    for i,(x,z) in enumerate([(7.20,-6.8),(7.15,-7.58),(7.18,-8.36),(-5.2,-9.91),(-4.35,-9.91),(-3.48,-9.91),(-2.65,-9.91)]):
        serie("SacGrains"+str(i%3),sac,i%3,x,z,H0,.76,.58,.80)
    for y,x,z,a,k,hy in [(0,-.8,-10.60,0,0,1.75),(0,-7.98,-2.05,-pi/2,1,1.70),(0,7.98,-5.4,pi/2,2,1.70),(0,-.24,-6.50,0,2,1.4),
              (H0,-7.98,-2.05,-pi/2,1,1.40),(H0,-7.98,-4.65,-pi/2,2,1.40),(H0,7.98,-2.55,pi/2,1,1.40),(H0,-.3,-10.60,0,0,1.42)]:
        d.serie("PanneauGrains"+str(k),(x,y+hy,z),a,panneau,k)
    t=d.lot("DecorMouture","Ornements")
    for j in range(10):
        for i in range(-2,3):
            x=i*.28;z=-1.55-j*.18
            t.taille_douce((x,H0+.018,z),(.23,.015,.15),ROUGE if (i+j)%3==0 else VERT,ÉTOFFE,coupe=.012)
    for y,h,centres in [(0,H0,[(-5.05,-1.8),(5.25,-1.8),(4.30,-3.82),(-3.30,-4.80),(5.15,-7.55),(1.88,-9.55)]),(H0,H,[(-5.45,-1.65),(-2.25,-1.65),(1.68,-1.87),(6.70,-4.28),(5.75,-9.55),(-4.35,-9.60)])]:
        for k,(x,z) in enumerate(centres):
            h0=y+h-.66;d.serie("LanterneMoutureH" if y else "LanterneMoutureB",(x,h0,z),0,lanterne,.40,.45,teinte="f7e4c4");d.lumiere((x,h0-.239,z),"f7e4c4",5.2,2.4,.16)
    for y in (0,H0):
        for x in (-5.1,5.1):d.lumiere((x,y+2.10,-.62),"f1e4c6",4.0,.95)
    stations=[("Seuil",0,-1.71,0),("Grains gauche",-5.05,-2.45,0),("Grains droite",5.25,-2.45,0),("Meule",2.80,-3.82,0),("Moulin",3.78,-7.55,0),("Tri",-3.3,-3.72,0),("Pesée",1.88,-8.48,0),("Volée",-7.66,-7.45,0),
        ("Palier",2.20,-7.45,H0),("Logis",-5.48,-3.24,H0),("Second lit",-2.25,-3.24,H0),("Repas",1.68,-4.15,H0),("Commode",4.80,-1.43,H0),("Sacs hauts",5.45,-4.28,H0),("Pesée haute",5.75,-8.42,H0),("Réserve",-4.35,-9.17,H0)]
    targets=[(4.30,1.35,-3.82),(-5.05,1.06,-1.39),(5.25,1.06,-1.39),(4.30,1.35,-3.82),(5.15,1.48,-7.55),(-3.3,1.06,-4.85),(1.38,1.48,-9.55),(-1.0,2.1,-7.45),(1.68,H0+1.0,-1.87),(-5.48,H0+.81,-1.65),(-2.25,H0+.72,-1.64),(1.68,H0+.94,-1.87),(5.87,H0+1.05,-1.43),(6.7,H0+1.06,-4.28),(5.25,H0+1.48,-9.55),(-4.35,H0+.64,-9.91)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y);d.vue(("arrivee","grains-gauche","grains-droite","meule","moulin","tri","pesee","escalier","palier","logis","lit2","repas","commode","sacs-hauts","pesee-haute","reserve")[k],(x,y+1.67,z),targets[k],72 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100124 and len(p["volees"])==1 and len(p["vues"])==16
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
