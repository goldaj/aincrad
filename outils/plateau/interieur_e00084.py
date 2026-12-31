"""E00084 : atelier de matériel de pêche, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00084.py -- RACINE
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
CLE="e00084"; SCENE="PecheE00084"
L,D=13.838933127,11.952552046
H0,H=4.061194582,3.298593667
SEUIL=(2690.751124878,1236.502819214)
DEHORS=(.354943802,-.934887639); DOOR_W,DOOR_H=1.879566639,2.908277760
X=L/2-.18; ZF=-.125; ZR=-D+.18
BLEU="526e79"; VERT="71876b"; NOIX="574437"; CREME="e3d8b8"; BOIS_D="7e624a"; MIEL="b59b73"; LIN="d1b695"; OCRE="b79c62"; CUIVRE="a96e50"; PIERRE="b3a58e"
PAV=("a5aca4","b5b6a7","b0ada0","c3beb0")
LAMES=("b09f7c","c1b090","ac9a79","b4a17e")
PALETTE=Palette(BOIS_D,MIEL,BLEU,OCRE,VERT,CREME)
LOGIS=Palette("725b42","b39b74","818966","b29b6b","b28b75","e1cfad")


def flotteur(m,mode):
    col=(CUIVRE,BLEU,VERT)[mode%3]
    h=.22+.045*(mode%3)
    tour(m,(0,0,0),[(0,.018),(.04,.04),(h*.44,.065),(h*.72,.055),(h,.022)],col,BOIS,14,boucher=True,nuance=.025)
    m.fut((0,h,0),(0,h+.075,0),.018,.012,CREME,BOIS,10)
    m.couronne(0,h*.5,0,.063,.008,CREME,BOIS,14)

def canne(m,mode):
    # Static tapered cane and decorative binding, varied actual silhouettes.
    a=(mode-1)*.055
    m.courbe([(0,.0,0),(a*.30,.52,0),(a*.6,1.08,-.035),(a,1.70,-.06),(a*1.3,2.13,-.11),(a*2.0,2.32,-.17)],.025,MIEL,BOIS,8)
    m.fut((0,0,0),(a*.1,.38,0),.054,.046,NOIX,BOIS,12)
    for i in range(3):m.couronne(a*.1,.07+i*.09,0,.052,.009,BLEU,ÉTOFFE,12)
    for j in range(3):
        y=.72+j*.54;x=a*y/2.13
        m.courbe([(x,y,-.022),(x+.028,y,.044),(x+.055,y,.025),(x+.02,y,-.02)],.008,OCRE,BOIS,6)
    m.courbe([(a*2.0,2.32,-.17),(a*2.0+.06,1.9,-.10),(a*2+.09,1.5,.04)],.005,LIN,ÉTOFFE,5)
    with m.repere(a*2+.09,1.22,.04):flotteur(m,mode)

def rack_cannes(m,mode):
    m.taille_douce((0,.10,0),(2.03,.20,.63),NOIX,BOIS,coupe=.045)
    for x in (-.94,.94):m.taille_douce((x,1.16,-.22),(.115,2.24,.16),BOIS_D,BOIS,coupe=.025)
    m.taille_douce((0,1.83,-.17),(2.00,.15,.25),BLEU,BOIS,coupe=.035)
    m.taille_douce((0,.39,-.07),(1.96,.14,.42),MIEL,BOIS,coupe=.035)
    for i in range(6):
        with m.repere((i-2.5)*.295,.18,.085,(i-2.5)*.05):canne(m,(i+mode)%3)

def filet(m,mode):
    # Knotted looking diamond net in wooden frame; sag and side ties are 3D.
    for x in (-1.10,1.10):m.poutre((x,.035,0),(x,2.35,0),.12,BOIS_D,BOIS)
    for y in (.16,2.29):m.taille_douce((0,y,0),(2.29,.115,.15),NOIX,BOIS,coupe=.025)
    for x in (-1.1,1.1):m.taille_douce((x,.055,0),(.30,.11,.61),BOIS_D,BOIS,coupe=.025)
    # Alternating diamond strands from opposite edge; no planar image.
    for j in range(9):
        pts=[]
        for k in range(12):
            v=k/11.;x=-1.05+j*.255+(.12 if k%2 else 0);y=.27+v*1.94;z=.085*sin(v*pi)*sin((j+1)*pi/10)
            if x>1.06:x=1.06
            pts.append((x,y,z))
        m.courbe(pts,.012,LIN if mode==0 else MIEL,ÉTOFFE,5)
    for k in range(11):
        pts=[]
        for j in range(9):
            u=j/8.;x=-1.05+u*2.1;y=.31+k*.181+(.075 if j%2 else 0);z=.07*sin(u*pi)
            pts.append((x,y,z))
        m.courbe(pts,.010,LIN if mode==0 else MIEL,ÉTOFFE,5)
    for j in range(5):
        with m.repere((j-2)*.40,2.12,.025):flotteur(m,j%3)

def bobine(m,mode):
    r=.18+.035*(mode%3);w=.20+.035*(mode%3)
    m.fut((0,0,0),(0,w,0),r*.62,r*.62,NOIX,BOIS,16)
    for y in (.008,w-.027):m.fut((0,y,0),(0,y+.045,0),r,r,BOIS_D,BOIS,20)
    for j in range(7):m.couronne(0,.045+j*(w-.08)/7,0,r*.78,.014,LIN if mode%2==0 else BLEU,ÉTOFFE,20)

def table_pêche(m,mode):
    for x in (-.84,.84):
        for z in (-.33,.33):m.poutre((x,-.001,z),(x,.83,z),.12,BOIS_D,BOIS)
    m.taille_douce((0,.87,0),(2.23,.15,.91),MIEL,BOIS,coupe=.045)
    m.taille_douce((-.37,.959,0),(.84,.018,.69),LIN,ÉTOFFE,coupe=.025)
    for j in range(4):
        with m.repere(-.65+j*.20,.956,(-1)**j*.10):flotteur(m,j%3)
    for j in range(2):
        with m.repere(.43+j*.40,.944,-.06):bobine(m,j)
    m.courbe([(-.9,.966,.25),(-.7,.966,.31),(-.52,.966,.27),(-.39,.966,.34),(-.15,.966,.27)],.008,CREME,ÉTOFFE,6)

def paniers(m,mode):
    # Storage creel, lid and diagonal weave geometry, not a reskin of a game box.
    tour(m,(0,0,0),[(0,.30),(.06,.36),(.44,.41),(.56,.36),(.58,.34)],MIEL,BOIS,20,boucher=True,nuance=.035)
    for q in range(7):m.couronne(0,.06+q*.067,0,.35+.008*q,.016,BOIS_D,BOIS,20)
    m.fut((0,.58,0),(0,.64,0),.39,.34,MIEL,BOIS,20)
    m.courbe([(-.20,.63,0),(-.12,.74,0),(.12,.74,0),(.20,.63,0)],.034,NOIX,BOIS,8)
    m.taille_douce((0,.33,.41),(.12,.30,.055),BLEU,ÉTOFFE,coupe=.017)

def étagère(m,mode):
    for x in (-.98,.98):m.taille_douce((x,1.05,0),(.115,2.1,.65),NOIX,BOIS,coupe=.025)
    m.taille_douce((0,1.05,-.28),(2.05,2.10,.10),BLEU,BOIS,coupe=.025)
    for y in (.16,.81,1.45,2.06):m.taille_douce((0,y,0),(2.08,.085,.68),MIEL,BOIS,coupe=.025)
    for i in range(3):
        for j in range(4):
            with m.repere((j-1.5)*.43,.2015 if i==0 else .21+i*.64,.025):bobine(m,(i+j+mode)%3)
    m.taille_douce((0,2.12,0),(2.15,.13,.69),NOIX,BOIS,coupe=.035)

def panneau(m,mode):
    m.taille_douce((0,0,-.045),(1.73,.95,.12),NOIX,BOIS,coupe=.04)
    cadre(m,0,0,.031,1.64,.86,.045,MIEL,profondeur=.033)
    # Three carved float silhouettes mounted on a wall panel.
    for j in range(3):
        with m.repere((j-1)*.43,-.23,.092):flotteur(m,(j+mode)%3)
    for j in range(2):m.courbe([(-.65,.18+j*.14,.072),(-.15,.24+j*.14,.072),(.22,.17+j*.14,.072),(.65,.22+j*.14,.072)],.018,CREME,BOIS,6)

def repas(m,mode):
    for x in (-.21,.21):
        with m.repere(x,0,0):tour(m,(0,0,0),[(0,.095),(.03,.13),(.13,.15),(.14,.125),(.035,.06)],CREME,ÉMAIL,18,boucher=False,nuance=.025)
    m.taille_douce((0,.03,.20),(.34,.055,.20),LIN,ÉTOFFE,coupe=.028)
    with m.repere(0,0,-.20):tour(m,(0,0,0),[(0,.08),(.03,.11),(.17,.085),(.18,.064),(.05,.05)],BLEU,ÉMAIL,16,boucher=False,nuance=.02)

def construit():
    d=Interieur(100084,"Atelier des flotteurs du lac","Porte des flotteurs du lac",SEUIL,DEHORS,ambiance="boutique",recul=2.40)
    d.plan.update(court="Flotteurs du lac",superpose=True,largeur_entree=.74,largeur_sortie=.74,portee=3.5,accueil=1.71,regard=-.11,orientation_accueil=-1.52,
        eclairage={"fond":"c8d6cf","ambiant":"e1e9d8","energie":.34,"brume":"d0d9ce","densite":.0022,"lueur":.33},
        axe=[[0,0],[0,-1.71],[0,-3.35],[-6.17,-3.35],[-6.17,-7.90]],
        parcours=[[0,-3.35,0],[-6.17,-3.35,0],[-6.17,-7.90,0],[-5.10,-7.90,0],[2.8,-7.90,H0],[3.75,-7.90,H0],[3.75,-4.65,H0],
           [0,-4.65,H0],[-3.4,-4.65,H0],[0,-4.65,H0],[3.75,-4.65,H0],[3.75,-7.90,H0],[2.8,-7.90,H0],[-5.10,-7.90,0],[-6.17,-7.90,0],[-6.17,-3.35,0],[0,-3.35,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.83,.56),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-4.3,1.80,1.55,1.58,"jour","PecheF"+str(niveau)+"A",BLEU),Baie(4.3,1.80,1.55,1.58,"jour","PecheF"+str(niveau)+"B",BLEU)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=BLEU))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","PecheF"+str(niveau)+"C",BLEU))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("d2dcd4","ded7c3")[niveau],bois=BLEU,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("c5d0c3","d5ccb2")[niveau],bois=BOIS_D,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("d7dbc8","e2d5b9")[niveau],bois=BLEU,lambris=.80)
    hx0,hx1,hz0,hz1=-5.8,2.8,-9.15,-6.65
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(3.1,.36),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=BOIS_D,portee=1.92,aisseliers=False)
    escalier(d,-5.10,hx1,-7.90,1.56,H0,n=26,ouvert=False,retour=None,couleur=BLEU)
    g=d.lot("GardePeche","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=BLEU,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=BLEU,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=BOIS_D,portee=1.8,aisseliers=True)








    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Display on both sides, net frame and work table at the back/right.
    serie("RackCannes0",rack_cannes,0,-3.72,-1.39,0,2.08,.73,2.55,pi)
    serie("RackCannes1",rack_cannes,1,3.8,-1.45,0,2.08,.73,2.55,pi)
    serie("FiletPeche0",filet,0,-4.15,-4.75,0,2.30,.65,2.43)
    serie("TablePeche",table_pêche,0,4.35,-4.70,0,2.24,.92,1.32)
    serie("EtagerePeche1",étagère,1,5.75,-8.36,0,2.16,.71,2.20,pi/2)
    serie("EtagerePeche0",étagère,0,3.75,-10.78,0,2.16,.71,2.20)
    for i,(x,z) in enumerate([(-2.70,-2.36),(-4.75,-2.36),(2.7,-2.30),(4.9,-2.30),(5.65,-10.76),(-6.0,-10.70)]):
        serie("PanierPeche"+str(i%2),paniers,i%2,x,z,0,.87,.87,.76,i*.29)
    meuble(Meuble("banc","coffre_siege",1.74,.60,.56,84001,PALETTE),1.0,-4.45,0)
    serie("FiletPeche1",filet,1,-1.85,-10.80,0,2.30,.65,2.43)
    meuble(Meuble("table","treteaux",1.90,.83,.94,84002,PALETTE),-4.45,-10.65,0)
    d.serie("BobinePeche0",(-4.45,.939,-10.65),0,bobine,0)
    # Family and keeper's own tackle, reserve dry nets behind landing.
    meuble(Meuble("lit","alcove",1.62,2.12,1.47,84003,LOGIS),-4.65,-1.52,H0,pi/2)
    # Deck between frame and mattress; +/-1 mm overlap at measured interfaces.
    d.lots["SerieMVa65609c6f95292e80bc3"].bloc((0,.5012025,0),(1.48,.019595,1.98),LOGIS.ossature,BOIS)
    meuble(Meuble("rangement","coffre",1.35,.67,.67,84004,LOGIS),-2.55,-1.22,H0)
    meuble(Meuble("lit","montants",1.0,1.87,1.08,84005,LOGIS),-1.10,-2.5,H0,pi/2)
    d.lots["SerieMV4aa4550dd224b046c9a5"].bloc((0,.4139343,0),(.90,.0165314,1.76),LOGIS.ossature,BOIS)
    meuble(Meuble("rangement","commode",1.55,.65,1.10,84006,LOGIS),-5.73,-3.95,H0,-pi/2)
    meuble(Meuble("table","pied_central",1.49,1.13,.89,84007,LOGIS),2.20,-1.68,H0)
    d.serie("RepasPeche",(2.20,H0+.889,-1.68),0,repas,0)
    meuble(Meuble("banc","coffre_siege",1.55,.60,.56,84008,LOGIS),2.20,-2.87,H0)
    serie("TablePeche",table_pêche,0,5.05,-4.65,H0,2.24,.92,1.32,pi/2)
    serie("RackCannes0",rack_cannes,0,5.60,-8.74,H0,2.08,.73,2.55,pi/2)
    serie("FiletPeche1",filet,1,3.68,-10.78,H0,2.30,.65,2.43)
    serie("EtagerePeche0",étagère,0,-3.80,-10.72,H0,2.16,.71,2.20)
    meuble(Meuble("rangement","coffre",1.90,.67,.69,84009,LOGIS),5.40,-1.60,H0,pi/2)
    for y,x,z,a,k,hy in [(0,-.24,-6.94,0,0,1.4),(0,-6.51546656,-1.65,-pi/2,1,1.63),(0,6.51546656,-2.95,pi/2,2,1.64),(0,-.25,-11.548552046,0,2,1.65),
              (H0,-6.51546656,-1.55,-pi/2,1,1.61),(H0,-6.51546656,-5.30,-pi/2,2,1.58),(H0,6.51546656,-3.05,pi/2,1,1.62),(H0,-.3,-11.548552046,0,0,1.62)]:
        d.serie("PanneauPeche"+str(k),(x,y+hy,z),a,panneau,k)
    # Two distinct small timber standoffs join the stair-side ornament to the stringer.
    for px in (-.84,.36):
        d.lot("MontagePanneauPeche","Ornements").bloc((px,1.4,-7.10),(.12,.16,.112),NOIX,BOIS)
    t=d.lot("DecorPeche","Ornements")
    for j in range(10):
        for e in (-1,1):
            with t.repere(e*.69,.018,-1.28-j*.20,e*pi/4):t.bloc((0,0,0),(.12,.020,.20),BLEU if j%2 else VERT,GRÈS)
    t.taille_douce((-4.55,H0+.015,-3.15),(1.65,.026,.64),BLEU,ÉTOFFE,coupe=.015)
    for x in (-5.21,-4.94,-4.67,-4.40,-4.13,-3.86):t.bloc((x,H0+.034,-3.39),(.14,.012,.12),CREME,ÉTOFFE)
    for y,h,locs in [(0,H0,[(-3.72,-1.39),(3.8,-1.45),(-4.15,-4.75),(4.35,-4.70),(5.75,-8.36),(-3.5,-10.7)]),
             (H0,H,[(-4.65,-1.52),(2.2,-1.68),(5.15,-4.65),(5.60,-8.54),(-3.8,-11.02)])]:
        for x,z in locs:
            h0=y+h-.66;d.serie("LanternePecheH" if y else "LanternePecheB",(x,h0,z),0,lanterne,.38,.47 if y else .354,teinte="f7e1bf");d.lumiere((x,h0-.239,z),"f7e1bf",5.2,2.4,.16)
    for y in (0,H0):
        for x in (-4.3,4.3):d.lumiere((x,y+2.10,-.62),"f1e4c6",4.0,.95)
    stations=[("Seuil",0,-1.71,0),("Cannes gauche",-3.72,-2.75,0),("Cannes droite",3.8,-2.75,0),("Filet",-3.25,-3.70,0),("Assemblage",4.35,-3.68,0),("Bobines",3.85,-7.72,0),("Réserve",3.60,-9.12,0),("Volée",-6.17,-7.90,0),
        ("Palier",3.75,-7.90,H0),("Logis",-4.65,-3.08,H0),("Repas",2.20,-3.70,H0),("Atelier haut",3.96,-4.65,H0),("Cannes privées",3.95,-8.74,H0),("Coffre",-2.55,-2.17,H0)]
    targets=[(3.8,1.30,-1.45),(-3.72,1.83,-1.39),(3.65,1.36,-1.45),(-5.20,1.36,-4.75),(4.35,.96,-4.70),(5.75,1.20,-8.36),(3.75,1.2,-10.78),(-2.0,2.2,-7.90),(2.20,H0+1.04,-1.68),(-4.65,H0+.87,-1.52),(2.20,H0+.98,-1.68),(5.05,H0+1.16,-4.65),(5.6,H0+1.83,-8.74),(-2.55,H0+.55,-1.22)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y);d.vue(("arrivee","cannes-g","cannes-d","filet","assemblage","bobines","reserve","escalier","palier","logis","repas","atelier-haut","cannes-privees","coffre")[k],(x,y+1.67,z),targets[k],70 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100084 and len(p["volees"])==1 and len(p["vues"])==14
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
