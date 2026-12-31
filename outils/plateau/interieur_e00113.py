"""E00113 : atelier de jouets et peluches, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00113.py -- RACINE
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
CLE="e00113"; SCENE="JouetsE00113"
L,D=12.452266898,12.226207214
H0,H=4.386916596,3.384597026
SEUIL=(2210.296742859,1250.312526550)
DEHORS=(.585099214,-.810961719); DOOR_W,DOOR_H=1.691233365,2.984104516
X=L/2-.18; ZF=-.125; ZR=-D+.18
BLEU="526e79"; VERT="71876b"; NOIX="574437"; CREME="e3d8b8"; BOIS_D="7e624a"; MIEL="b59b73"; LIN="d1b695"; OCRE="b79c62"; CUIVRE="a96e50"; ROUGE="a66355"; PIERRE="b3a58e"
PAV=("b1a58d","c6b7a0","b6a48b","cbbba5")
LAMES=("b09f7c","c1b090","ac9a79","b4a17e")
PALETTE=Palette(BOIS_D,MIEL,ROUGE,OCRE,BLEU,CREME)
LOGIS=Palette("725b42","b39b74","818966","b29b6b","b28b75","e1cfad")


def peluche(m,mode):
    # Three generic cloth animals with different silhouettes; no named characters.
    col=("c3b397","a7bab1","cfa89d")[mode%3];dark=NOIX
    if mode==0:
        m.boule((0,.17,0),(.16,.18,.13),col,ÉTOFFE,16,10)
        m.boule((0,.37,.025),(.145,.13,.12),col,ÉTOFFE,16,8)
        for e in (-1,1):
            m.boule((e*.072,.51,.015),(.052,.105,.04),col,ÉTOFFE,12,8)
            m.boule((e*.073,.52,.050),(.028,.065,.015),ROUGE,ÉTOFFE,10,6)
            m.boule((e*.065,.39,.133),(.022,.025,.013),dark,ÉTOFFE,10,6)
            m.boule((e*.083,.065,.09),(.085,.060,.10),col,ÉTOFFE,12,6)
        m.boule((0,.345,.141),(.034,.024,.016),ROUGE,ÉTOFFE,10,5)
    elif mode==1:
        m.boule((0,.19,0),(.20,.20,.14),col,ÉTOFFE,16,10)
        m.boule((0,.36,.065),(.14,.125,.12),col,ÉTOFFE,16,8)
        for e in (-1,1):
            m.boule((e*.19,.22,.02),(.075,.12,.08),BLEU,ÉTOFFE,12,6)
            m.boule((e*.056,.38,.177),(.020,.025,.011),dark,ÉTOFFE,10,6)
        m.fut((0,.33,.15),(0,.31,.23),.045,.012,OCRE,ÉTOFFE,8)
        m.boule((0,.055,-.05),(.12,.06,.12),LIN,ÉTOFFE,12,6)
    else:
        m.boule((0,.18,0),(.16,.19,.14),col,ÉTOFFE,16,10)
        m.boule((0,.38,.03),(.155,.14,.12),col,ÉTOFFE,16,8)
        for e in (-1,1):
            m.fut((e*.11,.45,.03),(e*.15,.57,.03),.078,.013,col,ÉTOFFE,8)
            m.boule((e*.068,.395,.14),(.023,.023,.013),dark,ÉTOFFE,10,6)
            m.boule((e*.11,.06,.07),(.08,.06,.095),col,ÉTOFFE,12,6)
        m.courbe([(.08,.12,-.09),(.18,.16,-.15),(.22,.28,-.16)],.035,col,ÉTOFFE,8)
        m.boule((0,.345,.146),(.027,.020,.013),ROUGE,ÉTOFFE,10,5)
    m.courbe([(-.09,.15,.117),(0,.18,.135),(.09,.15,.117)],.007,CREME,ÉTOFFE,6)

def jouet_bois(m,mode):
    if mode==0:
        # Small cart on four wooden wheels with handle loop.
        m.taille_douce((0,.16,0),(.50,.18,.36),ROUGE,BOIS,coupe=.035)
        for x in (-.18,.18):
            for z in (-.23,.23):m.fut((x,.10,z-.025),(x,.10,z+.025),.10,.10,NOIX,BOIS,14)
        m.taille_douce((0,.27,0),(.42,.12,.28),MIEL,BOIS,coupe=.028)
        m.courbe([(.23,.18,0),(.39,.20,0),(.43,.29,0),(.32,.33,0)],.022,BOIS_D,BOIS,6)
    elif mode==1:
        # Abstract little rocking horse, carved from blocks, no mechanism.
        for z in (-.11,.11):m.courbe([(-.30,.065,z),(-.15,.016,z),(.15,.016,z),(.30,.065,z)],.032,BOIS_D,BOIS,8)
        for x in (-.15,.15):m.poutre((x,.05,0),(x,.24,0),.09,NOIX,BOIS)
        m.taille_douce((0,.28,0),(.42,.18,.20),MIEL,BOIS,coupe=.055)
        m.poutre((.13,.32,0),(.23,.55,0),.10,MIEL,BOIS)
        m.taille_douce((.27,.53,0),(.20,.13,.15),MIEL,BOIS,coupe=.04)
        m.courbe([(-.19,.28,0),(-.30,.37,0),(-.34,.44,0)],.025,NOIX,BOIS,6)
        m.taille_douce((0,.39,0),(.20,.045,.19),BLEU,BOIS,coupe=.02)
    else:
        # Stack of colored smooth blocks in a small cradle, noninteractive.
        m.taille_douce((0,.05,0),(.50,.10,.41),NOIX,BOIS,coupe=.035)
        for j in range(3):
            for i in range(2 if j==0 else 1):
                x=(i-.5)*.24 if j==0 else 0
                with m.repere(x,.16+j*.115,0,pi*.07*j):m.taille_douce((0,0,0),(.215,.12,.215),(BLEU,ROUGE,VERT)[j],BOIS,coupe=.025)

def présentoir(m,mode):
    for x in (-1.05,1.05):
        for z in (-.34,.34):m.poutre((x,.02,z),(x,.84,z),.13,BOIS_D,BOIS)
    m.taille_douce((0,.89,0),(2.38,.15,.94),MIEL,BOIS,coupe=.045)
    m.taille_douce((0,.43,0),(2.32,.11,.80),ROUGE,BOIS,coupe=.03)
    for i in range(3):
        with m.repere((i-1)*.70,.97,0):
            if mode==0:peluche(m,i)
            else:jouet_bois(m,i)
    for i in range(2):
        with m.repere((i-.5)*1.0,.49,.02):m.taille_douce((0,.10,0),(.75,.20,.55),LIN if i==0 else CREME,ÉTOFFE,coupe=.05)
    m.taille_douce((0,.72,.48),(2.2,.17,.10),BLEU,BOIS,coupe=.03)

def rayonnage(m,mode):
    for x in (-1.10,1.10):m.taille_douce((x,1.12,0),(.12,2.24,.67),NOIX,BOIS,coupe=.025)
    m.taille_douce((0,1.12,-.30),(2.28,2.24,.10),BLEU if mode==0 else ROUGE,BOIS,coupe=.025)
    for y in (.16,.88,1.60,2.24):m.taille_douce((0,y,0),(2.29,.085,.73),MIEL,BOIS,coupe=.025)
    for j in range(3):
        for i in range(3):
            x=(i-1)*.70;y=.22+j*.72
            if j==2:
                m.taille_douce((x,y+.17,0),(.59,.34,.57),(BLEU,ROUGE,LIN)[(i+j+mode)%3],BOIS,coupe=.035)
                m.taille_douce((x,y+.36,0),(.63,.08,.59),MIEL,BOIS,coupe=.024)
            else:
                with m.repere(x,y,0):
                    if (i+j+mode)%2==0:peluche(m,i+j)
                    else:jouet_bois(m,i+j)
    m.taille_douce((0,2.30,0),(2.36,.14,.74),NOIX,BOIS,coupe=.035)

def atelier(m,mode):
    for x in (-.87,.87):
        for z in (-.35,.35):m.poutre((x,.02,z),(x,.84,z),.12,BOIS_D,BOIS)
    m.taille_douce((0,.90,0),(2.18,.15,.94),MIEL,BOIS,coupe=.045)
    m.taille_douce((-.37,.987,0),(.88,.02,.69),LIN,ÉTOFFE,coupe=.03)
    with m.repere(-.44,1.005,-.05):peluche(m,mode)
    for j in range(3):
        x=.39+j*.24
        m.taille_douce((x,.988,.15),(.15,.04,.39),(ROUGE,BLEU,VERT)[j],ÉTOFFE,coupe=.015)
        m.couronne(x,1.014,-.15,.06,.013,CREME,ÉTOFFE,16)
    m.taille_douce((.45,.99,-.26),(.42,.10,.28),NOIX,BOIS,coupe=.025)
    m.taille_douce((.46,1.045,-.26),(.37,.018,.24),CREME,ÉTOFFE,coupe=.02)

def panneau(m,mode):
    m.taille_douce((0,0,-.045),(1.72,.94,.12),NOIX,BOIS,coupe=.04)
    cadre(m,0,0,.031,1.62,.84,.045,MIEL,profondeur=.033)
    for j in range(3):
        x=(j-1)*.43;y=-.06
        m.boule((x,y,.086),(.15,.14,.045),(BLEU,ROUGE,VERT)[(j+mode)%3],BOIS,12,8)
        m.boule((x,y+.14,.105),(.09,.08,.035),CREME,BOIS,12,6)
        for e in (-1,1):m.boule((x+e*.058,y+.22,.105),(.035,.045,.021),LIN,BOIS,8,4)

def repas(m,mode):
    for x in (-.21,.21):
        with m.repere(x,0,0):tour(m,(0,0,0),[(0,.095),(.03,.13),(.13,.15),(.14,.125),(.035,.06)],CREME,ÉMAIL,18,boucher=False,nuance=.025)
    m.taille_douce((0,.03,.20),(.34,.055,.20),LIN,ÉTOFFE,coupe=.028)

def construit():
    d=Interieur(100113,"Atelier des petits compagnons","Porte des petits compagnons",SEUIL,DEHORS,ambiance="boutique",recul=2.40)
    d.plan.update(court="Petits compagnons",superpose=True,largeur_entree=.65,largeur_sortie=.65,portee=3.5,accueil=1.71,regard=-.19,orientation_accueil=-1.52,
        eclairage={"fond":"dec7aa","ambiant":"e9d8bd","energie":.34,"brume":"d2bda5","densite":.0022,"lueur":.33},
        axe=[[0,0],[0,-1.71],[0,-3.15],[-5.48,-3.15],[-5.48,-8.35]],
        parcours=[[0,-3.15,0],[-5.48,-3.15,0],[-5.48,-8.35,0],[-4.30,-8.35,0],[2.85,-8.35,H0],[3.52,-8.35,H0],[3.52,-5.20,H0],
           [0,-5.20,H0],[-3.4,-5.20,H0],[0,-5.20,H0],[3.52,-5.20,H0],[3.52,-8.35,H0],[2.85,-8.35,H0],[-4.30,-8.35,0],[-5.48,-8.35,0],[-5.48,-3.15,0],[0,-3.15,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.64,.52),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-3.9,1.80,1.55,1.58,"jour","JouetsF"+str(niveau)+"A",BLEU),Baie(3.9,1.80,1.55,1.58,"jour","JouetsF"+str(niveau)+"B",BLEU)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=BLEU))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","JouetsF"+str(niveau)+"C",BLEU))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("e5d7b6","e2d6c1")[niveau],bois=BLEU,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("d8c8a9","d3cab8")[niveau],bois=BOIS_D,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("ddccb1","e2d5b9")[niveau],bois=BLEU,lambris=.80)
    hx0,hx1,hz0,hz1=-5.0,2.85,-9.60,-7.10
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(2.8,.33),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=BOIS_D,portee=1.92,aisseliers=False)
    escalier(d,-4.30,hx1,-8.35,1.66,H0,n=27,ouvert=False,retour=None,couleur=BLEU)
    g=d.lot("GardeJouets","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=BLEU,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=BLEU,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=BOIS_D,portee=1.8,aisseliers=True)













    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Customer sees two kinds of finished toys from doorway, workbenches beyond.
    serie("PresentoirJouets0",présentoir,0,-3.48,-1.48,0,2.40,.96,1.67,pi)
    serie("PresentoirJouets1",présentoir,1,3.55,-1.48,0,2.40,.96,1.67,pi)
    serie("RayonJouets0",rayonnage,0,-3.55,-5.06,0,2.39,.76,2.40,0)
    serie("AtelierJouets",atelier,0,3.70,-5.12,0,2.20,.96,1.72)
    serie("RayonJouets1",rayonnage,1,5.25,-8.84,0,2.39,.76,2.40,pi/2)
    serie("RayonJouets0",rayonnage,0,3.35,-11.25,0,2.39,.76,2.40)
    meuble(Meuble("banc","coffre_siege",1.74,.61,.56,113001,PALETTE),1.25,-4.07,0)
    serie("AtelierJouets",atelier,0,-2.75,-11.25,0,2.20,.96,1.72)
    meuble(Meuble("rangement","coffre",1.54,.70,.69,113002,PALETTE),-4.85,-10.65,0,-pi/2)
    d.serie("JouetBois1",(-4.85,.708,-10.65),0,jouet_bois,1)
    # Family upstairs with child-sized bed and toys in a domestic corner.
    meuble(Meuble("lit","alcove",1.52,2.10,1.44,113003,LOGIS),-3.85,-1.60,H0,pi/2)
    meuble(Meuble("rangement","coffre",1.30,.68,.67,113004,LOGIS),-1.85,-1.15,H0)
    d.serie("Peluche1",(-1.85,H0+.682,-1.15),0,peluche,1)
    meuble(Meuble("lit","montants",1.04,1.90,1.14,113005,LOGIS),-1.65,-3.04,H0,pi/2)
    meuble(Meuble("rangement","commode",1.66,.64,1.10,113006,LOGIS),-5.22,-3.68,H0,-pi/2)
    d.serie("Peluche0",(-5.22,H0+1.112,-3.68),-pi/2,peluche,0)
    meuble(Meuble("table","pied_central",1.60,1.13,.89,113007,LOGIS),1.65,-1.72,H0)
    d.serie("RepasJouets",(1.65,H0+.896,-1.72),0,repas,0)
    meuble(Meuble("banc","coffre_siege",1.68,.60,.56,113008,LOGIS),1.65,-2.90,H0)
    serie("AtelierJouets",atelier,0,4.55,-4.4,H0,2.20,.96,1.72,pi/2)
    serie("RayonJouets1",rayonnage,1,5.25,-8.84,H0,2.39,.76,2.40,pi/2)
    serie("RayonJouets0",rayonnage,0,-3.35,-11.25,H0,2.39,.76,2.40)
    meuble(Meuble("rangement","commode",1.60,.65,1.09,113009,LOGIS),4.6,-1.4,H0,pi/2)
    d.serie("JouetBois0",(4.6,H0+1.096,-1.4),pi/2,jouet_bois,0)
    for y,x,z,a,k,hy in [(0,-.24,-7.30,0,0,1.4),(0,-5.70,-1.65,-pi/2,1,1.63),(0,5.70,-2.95,pi/2,2,1.64),(0,-.25,-11.74,0,2,1.65),
              (H0,-5.70,-1.55,-pi/2,1,1.61),(H0,-5.70,-5.50,-pi/2,2,1.58),(H0,5.70,-3.05,pi/2,1,1.62),(H0,-.3,-11.74,0,0,1.62)]:
        d.serie("PanneauJouets"+str(k),(x,y+hy,z),a,panneau,k)
    t=d.lot("DecorJouets","Ornements")
    for j in range(10):
        for e in (-1,1):
            with t.repere(e*.66,.018,-1.28-j*.20,e*pi/4):t.bloc((0,0,0),(.12,.020,.20),BLEU if j%2 else ROUGE,GRÈS)
    t.taille_douce((-3.75,H0+.015,-3.15),(1.65,.026,.64),BLEU,ÉTOFFE,coupe=.015)
    for x in (-4.41,-4.14,-3.87,-3.60,-3.33,-3.06):t.bloc((x,H0+.034,-3.39),(.14,.012,.12),CREME,ÉTOFFE)
    for y,h,locs in [(0,H0,[(-3.48,-1.48),(3.55,-1.48),(-3.55,-5.06),(3.70,-5.12),(5.25,-8.84),(-2.75,-11.25)]),
             (H0,H,[(-3.85,-1.60),(-1.65,-3.04),(1.65,-1.72),(4.55,-4.4),(5.25,-8.84),(-3.35,-11.25)])]:
        for x,z in locs:
            h0=y+h-.66;d.serie("LanterneJouetsH" if y else "LanterneJouetsB",(x,h0,z),0,lanterne,.38,.46,teinte="f7e1bf");d.lumiere((x,h0-.239,z),"f7e1bf",5.2,2.4,.16)
    for y in (0,H0):
        for x in (-3.9,3.9):d.lumiere((x,y+2.10,-.62),"f1e4c6",4.0,.95)
    stations=[("Seuil",0,-1.71,0),("Peluches",-3.48,-2.60,0),("Jouets bois",3.55,-2.60,0),("Rayon",-3.55,-3.98,0),("Couture",3.70,-4.07,0),("Réserve",4.08,-8.84,0),("Atelier arrière",-2.75,-10.18,0),("Volée",-5.48,-8.35,0),
        ("Palier",3.52,-8.35,H0),("Logis",-3.85,-2.88,H0),("Enfant",-1.65,-4.13,H0),("Repas",1.65,-3.87,H0),("Table haute",3.44,-4.40,H0),("Réserve haute",4.08,-8.84,H0),("Rayon arrière",-3.35,-10.18,H0),("Coffre",-1.85,-2.12,H0)]
    targets=[(3.55,1.25,-1.48),(-3.48,1.12,-1.48),(3.55,1.12,-1.48),(-3.55,1.26,-5.06),(3.70,1.02,-5.12),(5.25,1.20,-8.84),(-2.75,1.02,-11.25),(-1.0,2.2,-8.35),(1.65,H0+1.04,-1.72),(-3.85,H0+.87,-1.60),(-1.65,H0+.8,-3.04),(1.65,H0+.98,-1.72),(4.55,H0+1.02,-4.40),(5.25,H0+1.22,-8.84),(-3.35,H0+1.2,-11.25),(-1.85,H0+.75,-1.15)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y);d.vue(("arrivee","peluches","bois","rayon","couture","reserve","atelier-arriere","escalier","palier","logis","enfant","repas","table-haute","reserve-haute","rayon-arriere","coffre")[k],(x,y+1.67,z),targets[k],70 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100113 and len(p["volees"])==1 and len(p["vues"])==16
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
