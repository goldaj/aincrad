"""E00094 : atelier de sculpteur de pierre, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00094.py -- RACINE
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
CLE="e00094"; SCENE="SculptureE00094"
L,D=18.082133157,10.999172125
H0,H=4.396934014,3.571288792
SEUIL=(2967.398594208,1252.152549438)
DEHORS=(-.363901581,.931437405); DOOR_W,DOOR_H=2.455866643,3.148705424
X=L/2-.18; ZF=-.125; ZR=-D+.18
ARDOISE="637279"; GRIS="9daba8"; SABLE="c9b89e"; NOIX="574437"; CREME="e3d8c6"; BOIS_D="7e624a"; MIEL="b59b73"; LIN="d1b695"; OCRE="b79c62"; CUIVRE="a96e50"; PIERRE="b3a58e"
PAV=("a5aca4","b5b6a7","b0ada0","c3beb0")
LAMES=("b09f7c","c1b090","ac9a79","b4a17e")
PALETTE=Palette(BOIS_D,MIEL,ARDOISE,OCRE,GRIS,CREME)
LOGIS=Palette("725b42","b39b74","818966","b29b6b","b28b75","e1cfad")


def sculpture(m,mode):
    # Pedestal followed by three deliberately different abstract stone silhouettes.
    m.taille_douce((0,.10,0),(1.05,.20,.95),ARDOISE,GRÈS,coupe=.055)
    m.taille_douce((0,.34,0),(.88,.31,.79),SABLE,GRÈS,coupe=.065)
    if mode==0:
        # Curling plant relief sculpture supported by central stone column.
        tour(m,(0,.50,0),[(0,.27),(.16,.33),(.48,.25),(.79,.18),(1.03,.22)],GRIS,GRÈS,15,boucher=True,nuance=.025)
        m.courbe([(0,.51,0),(-.10,.86,0),(.20,1.22,0),(.33,1.45,0),(.10,1.68,0),(-.22,1.62,0)],.115,CREME,GRÈS,12)
        for i in range(3):
            x=(-1)**i*(.18+i*.06);y=.93+i*.20
            m.boule((x,y,.04),(.24,.13,.15),GRIS,GRÈS,12,8)
    elif mode==1:
        # Stylized stone bird, no identifiable character or copyrighted design.
        m.boule((0,.91,.0),(.35,.47,.29),SABLE,GRÈS,18,10)
        m.boule((0,1.38,.03),(.24,.24,.21),CREME,GRÈS,16,8)
        for e in (-1,1):
            m.boule((e*.29,.94,.06),(.16,.34,.15),GRIS,GRÈS,12,8)
            m.boule((e*.087,1.42,.214),(.055,.055,.022),ARDOISE,GRÈS,10,6)
        m.fut((0,1.37,.17),(0,1.31,.38),.082,.014,SABLE,GRÈS,9)
        for e in (-1,1):m.taille_douce((e*.10,.53,.13),(.15,.10,.26),ARDOISE,GRÈS,coupe=.03)
    else:
        # Faceted abstract wave rising from a low broad base.
        m.taille_douce((0,.66,0),(.75,.35,.64),GRIS,GRÈS,coupe=.10)
        m.courbe([(-.33,.68,0),(-.25,.95,0),(.05,1.20,0),(.34,1.35,0),(.35,1.62,0),(.14,1.70,0)],.18,SABLE,GRÈS,14)
        m.courbe([(-.30,.72,.15),(-.17,.92,.17),(.05,1.11,.16),(.24,1.18,.15),(.37,1.31,.08)],.065,CREME,GRÈS,10)

def relief(m,mode):
    # Wall panel relief shapes cast actual shadows. No texture-only sculpture.
    m.taille_douce((0,0,-.045),(1.75,1.10,.16),ARDOISE,GRÈS,coupe=.065)
    m.taille_douce((0,0,.055),(1.59,.94,.07),SABLE,GRÈS,coupe=.04)
    if mode==0:
        for i in range(6):
            a=i*tau/6.;m.boule((.25*cos(a),.25*sin(a),.105),(.16,.105,.065),CREME,GRÈS,12,6)
        m.boule((0,0,.145),(.14,.14,.075),GRIS,GRÈS,12,6)
    elif mode==1:
        for j in range(3):m.courbe([(-.65,-.27+j*.20,.104),(-.25,-.17+j*.20,.132),(.15,-.31+j*.20,.136),(.55,-.20+j*.20,.105)],.042,CREME,GRÈS,8)
    else:
        for i in range(3):
            x=(i-1)*.43;m.boule((x,0,.12),(.16,.27,.09),CREME,GRÈS,12,8);m.boule((x,.25,.13),(.10,.10,.055),GRIS,GRÈS,10,6)

def bloc(m,mode):
    # Unfinished blocks at different stages, carved outlines + chips.
    w=.92+.13*(mode%3);h=.72+.18*(mode%3)
    m.taille_douce((0,h*.5,0),(w,h,.85),(GRIS,SABLE,CREME)[mode%3],GRÈS,coupe=.07)
    if mode==1:
        m.taille_douce((0,h+.25,0),(.53,.46,.54),CREME,GRÈS,coupe=.08)
        for x in (-.22,.22):m.boule((x,h+.29,.20),(.10,.16,.08),GRIS,GRÈS,10,6)
    elif mode==2:
        m.courbe([(-.27,h+.08,0),(-.16,h+.23,0),(.13,h+.35,0),(.28,h+.50,0)],.10,SABLE,GRÈS,8)
    else:
        for i in range(3):m.bloc((-.22+i*.22,h+.016,.05),(.12,.03,.18),ARDOISE,GRÈS)

def établi(m,mode):
    for x in (-.90,.90):
        for z in (-.37,.37):m.poutre((x,.018,z),(x,.82,z),.14,BOIS_D,BOIS)
    m.taille_douce((0,.86,0),(2.43,.17,.98),MIEL,BOIS,coupe=.055)
    m.taille_douce((-.45,1.15,0),(.87,.41,.69),SABLE,GRÈS,coupe=.095)
    m.taille_douce((-.35,1.38,0),(.55,.14,.50),CREME,GRÈS,coupe=.065)
    for i in range(6):
        x=.26+(i%3)*.22;z=-.25+(i//3)*.24
        m.boule((x,.97,z),(.078,.045,.06),(SABLE,GRIS,CREME)[i%3],GRÈS,8,4)
    for i in range(2):
        x=.30+i*.43
        m.taille_douce((x,.971,.26),(.18,.045,.065),NOIX,BOIS,coupe=.014)
        m.fut((x+.08,.984,.26),(x+.29,.984,.24),.023,.015,ARDOISE,FER,8)
    m.taille_douce((.60,1.0,-.26),(.18,.13,.17),NOIX,BOIS,coupe=.035)
    m.fut((.60,.99,-.27),(.82,.99,-.05),.035,.035,BOIS_D,BOIS,10)

def rayonnage(m,mode):
    for x in (-1.10,1.10):m.taille_douce((x,1.06,0),(.12,2.1,.69),NOIX,BOIS,coupe=.026)
    m.taille_douce((0,1.06,-.30),(2.28,2.1,.10),ARDOISE,BOIS,coupe=.026)
    for y in (.16,.84,1.52,2.08):m.taille_douce((0,y,0),(2.28,.085,.73),MIEL,BOIS,coupe=.025)
    for j in range(3):
        for i in range(3):
            x=(i-1)*.69;y=.22+j*.68
            with m.repere(x,y,0):
                tour(m,(0,0,0),[(0,.18),(.05,.21),(.25,.14),(.35,.19)],(SABLE,CREME,GRIS)[(i+j+mode)%3],GRÈS,14,boucher=True,nuance=.025)
                if (i+j)%2:m.boule((0,.39,0),(.12,.15,.12),CREME,GRÈS,10,6)
    m.taille_douce((0,2.17,0),(2.36,.14,.75),NOIX,BOIS,coupe=.035)

def dessin(m,mode):
    m.taille_douce((0,.08,0),(.62,.16,.52),NOIX,BOIS,coupe=.045)
    for x in (-.31,.31):m.poutre((x,.15,0),(x*.8,1.43,-.14),.09,BOIS_D,BOIS)
    m.taille_douce((0,1.05,-.08),(1.04,.74,.08),MIEL,BOIS,coupe=.035)
    m.taille_douce((0,1.05,-.028),(.92,.62,.03),CREME,ÉTOFFE,coupe=.012)
    for j in range(3):m.courbe([(-.28,.87+j*.14,0),(-.08,.94+j*.14,0),(.14,.86+j*.14,0),(.30,.9+j*.14,0)],.012,ARDOISE,BOIS,6)
    m.taille_douce((0,.68,.07),(1.03,.07,.17),NOIX,BOIS,coupe=.025)

def repas(m,mode):
    for x in (-.21,.21):
        with m.repere(x,0,0):tour(m,(0,0,0),[(0,.095),(.03,.13),(.13,.15),(.14,.125),(.035,.06)],CREME,ÉMAIL,18,boucher=False,nuance=.025)
    m.taille_douce((0,.03,.20),(.34,.055,.20),LIN,ÉTOFFE,coupe=.028)
    with m.repere(0,0,-.20):tour(m,(0,0,0),[(0,.08),(.03,.11),(.17,.085),(.18,.064),(.05,.05)],ARDOISE,ÉMAIL,16,boucher=False,nuance=.02)

def construit():
    d=Interieur(100094,"Atelier des pierres sculptées","Porte des pierres sculptées",SEUIL,DEHORS,ambiance="boutique",recul=2.40)
    d.plan.update(court="Pierres sculptées",superpose=True,largeur_entree=.95,largeur_sortie=.95,portee=3.5,accueil=1.80,regard=-.11,orientation_accueil=-1.52,
        eclairage={"fond":"c8d6cf","ambiant":"e1e9d8","energie":.34,"brume":"d0d9ce","densite":.0022,"lueur":.33},
        axe=[[0,0],[0,-1.80],[0,-3.15],[-7.96,-3.15],[-7.96,-7.40]],
        parcours=[[0,-3.15,0],[-7.96,-3.15,0],[-7.96,-7.40,0],[-6.45,-7.40,0],[1.45,-7.40,H0],[2.45,-7.40,H0],[2.45,-4.95,H0],
           [0,-4.95,H0],[-5.7,-4.95,H0],[0,-4.95,H0],[2.45,-4.95,H0],[2.45,-7.40,H0],[1.45,-7.40,H0],[-6.45,-7.40,0],[-7.96,-7.40,0],[-7.96,-3.15,0],[0,-3.15,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.85,.64),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-5.4,2.0,1.55,1.58,"jour","SculF"+str(niveau)+"A",ARDOISE),Baie(5.4,2.0,1.55,1.58,"jour","SculF"+str(niveau)+"B",ARDOISE)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=ARDOISE))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","SculF"+str(niveau)+"C",ARDOISE))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("d6d9cd","dfd8c7")[niveau],bois=ARDOISE,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("cdd0c6","d5cdbb")[niveau],bois=BOIS_D,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("d7dbc8","e2d5b9")[niveau],bois=ARDOISE,lambris=.80)
    hx0,hx1,hz0,hz1=-7.15,1.45,-8.65,-6.15
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(3.05,.37),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=BOIS_D,portee=1.92,aisseliers=False)
    escalier(d,-6.45,hx1,-7.40,1.66,H0,n=28,ouvert=False,retour=None,couleur=ARDOISE)
    g=d.lot("GardeSculpture","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=ARDOISE,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=ARDOISE,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=BOIS_D,portee=1.8,aisseliers=True)










    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Display gallery of statues, unfinished blocks, carving station on right.
    for i,(x,z) in enumerate([(-6.3,-1.6),(-4.65,-1.6),(-2.95,-1.6),(3.1,-1.6),(4.85,-1.6),(6.6,-1.6)]):serie("SculpturePierre"+str(i%3),sculpture,i%3,x,z,0,1.15,1.05,1.88,i*.14)
    serie("EtabliSculpture",établi,0,4.4,-5.1,0,2.46,1.00,1.48)
    serie("EtabliSculpture",établi,0,-4.3,-5.1,0,2.46,1.00,1.48)
    for i,(x,z) in enumerate([(-6.3,-5.35),(-2.2,-5.1),(6.75,-4.65),(6.75,-7.2),(3.75,-9.6),(-5.3,-9.6)]):serie("BlocSculpture"+str(i%3),bloc,i%3,x,z,0,1.22,1.0,1.65,i*.17)
    serie("RayonnageSculpture0",rayonnage,0,7.85,-9.42,0,2.4,.77,2.24,pi/2)
    serie("RayonnageSculpture1",rayonnage,1,-1.45,-9.90,0,2.4,.77,2.24)
    serie("DessinSculpture",dessin,0,2.35,-5.0,0,1.10,.62,1.55)
    meuble(Meuble("banc","coffre_siege",1.85,.61,.56,94001,PALETTE),1.0,-9.70,0)
    # Upper studio of sketches, family room and collection of small samples.
    meuble(Meuble("lit","baldaquin",1.70,2.18,2.0,94002,LOGIS),-6.15,-1.68,H0,pi/2)
    meuble(Meuble("rangement","coffre",1.35,.67,.67,94003,LOGIS),-4.07,-1.30,H0)
    meuble(Meuble("rangement","commode",1.63,.66,1.10,94004,LOGIS),-7.85,-3.65,H0,-pi/2)
    meuble(Meuble("lit","montants",1.05,1.92,1.16,94005,LOGIS),-2.27,-1.56,H0,pi/2)
    meuble(Meuble("table","pied_central",1.60,1.13,.89,94006,LOGIS),.70,-1.68,H0)
    d.serie("RepasSculpture",(.70,H0+.896,-1.68),0,repas,0)
    meuble(Meuble("banc","coffre_siege",1.68,.60,.56,94007,LOGIS),.70,-2.87,H0)
    serie("DessinSculpture",dessin,0,4.50,-2.45,H0,1.10,.62,1.55)
    serie("EtabliSculpture",établi,0,5.1,-1.25,H0,2.46,1.0,1.48)
    serie("RayonnageSculpture0",rayonnage,0,7.85,-4.60,H0,2.4,.77,2.24,pi/2)
    serie("RayonnageSculpture1",rayonnage,1,6.1,-9.9,H0,2.4,.77,2.24)
    meuble(Meuble("banc","dossier",1.84,.62,1.04,94008,LOGIS),6.2,-5.35,H0)
    for i,(x,z) in enumerate([(-5.3,-9.7),(-3.8,-9.7),(3.4,-9.7),(7.85,-8.70)]):serie("SculpturePierre"+str(i%3),sculpture,i%3,x,z,H0,1.15,1.05,1.88,i*.14)
    for y,x,z,a,k,hy in [(0,-.24,-6.34,0,0,1.4),(0,-8.60,-1.85,-pi/2,1,1.63),(0,8.60,-2.95,pi/2,2,1.64),(0,-3.45,-10.52,0,2,1.65),
              (H0,-8.60,-1.55,-pi/2,1,1.61),(H0,-8.60,-5.30,-pi/2,2,1.58),(H0,8.60,-2.00,pi/2,1,1.62),(H0,-.45,-10.52,0,0,1.62)]:
        d.serie("ReliefSculpture"+str(k),(x,y+hy,z),a,relief,k)
    t=d.lot("DecorSculpture","Ornements")
    for j in range(10):
        for e in (-1,1):
            with t.repere(e*.83,.018,-1.28-j*.20,e*pi/4):t.bloc((0,0,0),(.12,.020,.20),ARDOISE if j%2 else GRIS,GRÈS)
    t.taille_douce((-6.15,H0+.015,-3.18),(1.65,.026,.64),ARDOISE,ÉTOFFE,coupe=.015)
    for x in (-6.81,-6.54,-6.27,-6.00,-5.73,-5.46):t.bloc((x,H0+.034,-3.42),(.14,.012,.12),CREME,ÉTOFFE)
    for y,h,locs in [(0,H0,[(-6.3,-1.6),(-2.95,-1.6),(3.1,-1.6),(6.6,-1.6),(-4.3,-5.1),(4.4,-5.1),(7.85,-9.42),(-1.45,-9.9)]),
             (H0,H,[(-6.15,-1.68),(-2.27,-1.56),(.7,-1.68),(5.1,-1.25),(7.85,-4.6),(6.1,-9.9)])]:
        for x,z in locs:
            h0=y+h-.66;d.serie("LanterneSculptureH" if y else "LanterneSculptureB",(x,h0,z),0,lanterne,.38,.46,teinte="f7e1bf");d.lumiere((x,h0-.239,z),"f7e1bf",5.2,2.4,.16)
    for y in (0,H0):
        for x in (-5.4,5.4):d.lumiere((x,y+2.10,-.62),"f1e4c6",4.0,.95)
    stations=[("Seuil",0,-1.80,0),("Statues gauche",-4.65,-2.78,0),("Statues droite",4.85,-2.78,0),("Taille",-4.3,-4.08,0),("Atelier",4.4,-4.08,0),("Bloc",6.75,-5.85,0),("Échantillons",5.80,-8.84,0),("Volée",-7.96,-7.4,0),
        ("Palier",2.45,-7.4,H0),("Logis",-6.15,-3.04,H0),("Enfant",-2.27,-2.70,H0),("Repas",.7,-3.67,H0),("Dessin",4.5,-3.50,H0),("Établi haut",6.50,-2.75,H0),("Réserve",5.70,-8.05,H0),("Coffre",-4.07,-2.18,H0)]
    targets=[(3.1,1.18,-1.60),(-4.65,1.18,-1.60),(4.85,1.18,-1.60),(-4.3,1.13,-5.1),(4.4,1.13,-5.1),(6.75,.54,-7.2),(7.85,1.25,-9.42),(-2.0,2.2,-7.40),(.7,H0+1.04,-1.68),(-6.15,H0+.87,-1.68),(-2.27,H0+.8,-1.56),(.7,H0+.98,-1.68),(4.5,H0+1.13,-2.45),(4.65,H0+1.25,-1.25),(6.1,H0+1.2,-9.9),(-4.07,H0+.55,-1.30)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y);d.vue(("arrivee","statues-g","statues-d","taille","atelier","bloc","echantillons","escalier","palier","logis","enfant","repas","dessin","etabli-haut","reserve","coffre")[k],(x,y+1.67,z),targets[k],70 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100094 and len(p["volees"])==1 and len(p["vues"])==16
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
