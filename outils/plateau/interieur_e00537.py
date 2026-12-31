"""E00537 : atelier de linge de voyage, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00537.py -- RACINE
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
CLE="e00537"; SCENE="LingeVoyageE00537"
L,D=21.484088700,9.198344658
H0,H=4.032303201,3.281125839
SEUIL=(2796.837602844,1408.736350708)
DEHORS=(.471319757,.881962406); DOOR_W,DOOR_H=2.398884423,2.815860085
X=L/2-.18; ZF=-.125; ZR=-D+.18
BLEU="526e79"; VERT="71876b"; NOIX="574437"; CREME="e3d8b8"; BOIS_D="7e624a"; MIEL="b59b73"; LIN="d1b695"; OCRE="b79c62"; CUIVRE="a96e50"; ROUGE="a66355"; PIERRE="b3a58e"
PAV=("baac91","c6b7a0","b7a78e","ccba9f")
LAMES=("b09f7c","c1b090","ac9a79","b4a17e")
PALETTE=Palette("634b50","a58e9b","91718b","b7a56c","627d79",CREME)
LOGIS=Palette("725b42","b39b74","818966","b29b6b","b28b75","e1cfad")
INDIGO="536f91";BORDO="915a54";SAUGE="82937b";LAINE="d8caa3"


def rouleau(m,mode):
    col=(INDIGO,SAUGE,BORDO)[mode%3]
    r=(.18,.21,.15)[mode%3];w=(.80,.70,.90)[mode%3]
    m.fut((-w*.5,r,0),(w*.5,r,0),r,r,col,ÉTOFFE,22)
    for e in (-1,1):
        x=e*(w*.5+.002)
        for k in range(2):m.courbe([(x,r+(r*.23+k*.055)*cos(tau*j/16),(r*.23+k*.055)*sin(tau*j/16)) for j in range(17)],.008,LAINE,ÉTOFFE,6)
        m.fut((x,r,0),(x+e*.006,r,0),.035,.035,BOIS_D,BOIS,12)
    for x in (-w*.29,w*.29):
        m.courbe([(x,r+(r+.009)*cos(tau*j/16),(r+.009)*sin(tau*j/16)) for j in range(17)],.025,NOIX,ÉTOFFE,6)
    m.courbe([(-.09,r*1.95,0),(-.07,r*2.15,0),(.07,r*2.15,0),(.09,r*1.95,0)],.020,BOIS_D,ÉTOFFE,8)


def pliage(m,mode):
    for j in range(3):
        col=(INDIGO,SAUGE,BORDO,LAINE)[(j+mode)%4]; y=.09+j*.14
        m.taille_douce((0,y,0),(.77-.04*j,.16,.58-.03*j),col,ÉTOFFE,coupe=.045)
        m.taille_douce((0,y,.27-j*.015),(.67-.04*j,.046,.023),CREME,ÉTOFFE,coupe=.012)
        for i in range(-4,5):m.taille_douce((i*.065,y-.045,.302-j*.014),(.009,.065,.03),LAINE,ÉTOFFE,coupe=.005)


def etal(m,mode):
    for x in (-1.25,1.25):m.taille_douce((x,.54,0),(.12,1.08,.88),NOIX,BOIS,coupe=.025)
    m.taille_douce((0,.17,0),(2.55,.12,.87),MIEL,BOIS,coupe=.025)
    m.taille_douce((0,.70,-.34),(2.50,.80,.10),INDIGO if mode%2==0 else SAUGE,BOIS,coupe=.025)
    m.taille_douce((0,1.055,0),(2.68,.15,.96),MIEL,BOIS,coupe=.04)
    for j in range(3):
        x=(j-1)*.86
        with m.repere(x,1.166,.05):
            if (j+mode)%2==0:rouleau(m,j%3)
            else:pliage(m,j%3)
        with m.repere(x,.265,0):rouleau(m,(j+mode)%3)


def portique(m,mode):
    # Full size blanket samples draped across a wood beam, no garment or character copy.
    for x in (-1.22,1.22):
        m.poutre((x,.02,-.25),(x,2.28,-.25),.15,NOIX,BOIS)
        m.poutre((x,.02,-.56),(x,.02,.56),.13,BOIS_D,BOIS)
    m.poutre((-1.22,2.26,-.25),(1.22,2.26,-.25),.15,MIEL,BOIS)
    for i in range(2):
        x=(i-.5)*1.12;col=(INDIGO,SAUGE,BORDO)[(i+mode)%3]
        # Distinct face bands and raised hem with deterministic folds.
        for j in range(9):
            xl=x-.53+j*.117;xr=xl+.117;z1=-.19+.03*cos(j*pi);z2=-.19+.03*cos((j+1)*pi)
            for k in range(4):
                y1=.42+k*.43;y2=y1+.43;c=col if k%3 else LAINE
                m.face([(xl,y1,z1),(xr,y1,z2),(xr,y2,z2),(xl,y2,z1)],c,ÉTOFFE)
                m.face([(xl,y2,z1-.015),(xr,y2,z2-.015),(xr,y1,z2-.015),(xl,y1,z1-.015)],c,ÉTOFFE)
            m.poutre((xl,.34,z1),(xl,.42,z1),.012,LAINE,ÉTOFFE)
        m.courbe([(x-.50,.48,-.14),(x,.44,-.14),(x+.50,.48,-.14)],.013,LAINE,ÉTOFFE,7)
        m.courbe([(x-.50,2.15,-.14),(x,2.12,-.14),(x+.50,2.15,-.14)],.017,CREME,ÉTOFFE,7)


def table_pliage(m,mode):
    for x in (-1.13,1.13):
        for z in (-.43,.43):m.poutre((x,.02,z),(x,.88,z),.13,NOIX,BOIS)
    m.taille_douce((0,.95,0),(2.64,.15,1.12),MIEL,BOIS,coupe=.04)
    # An unfolded cloth with corners/guides, stacked travel rolls adjacent.
    m.taille_douce((-.45,1.043,0),(1.48,.036,.89),INDIGO if mode%2==0 else SAUGE,ÉTOFFE,coupe=.035)
    for i in range(4):m.taille_douce((-.92+i*.31,1.067,0),(.035,.009,.82),LAINE,ÉTOFFE,coupe=.008)
    with m.repere(.74,1.060,.05):rouleau(m,mode)
    m.taille_douce((.86,1.056,-.35),(.55,.048,.22),LIN,ÉTOFFE,coupe=.023)


def reserve(m,mode):
    for x in (-1.20,1.20):m.taille_douce((x,1.03,0),(.12,2.06,.65),NOIX,BOIS,coupe=.025)
    m.taille_douce((0,1.03,-.28),(2.42,2.06,.09),INDIGO,BOIS,coupe=.022)
    for y in (.16,.79,1.42,2.06):m.taille_douce((0,y,0),(2.44,.085,.73),MIEL,BOIS,coupe=.026)
    for i in range(3):
        x=(i-1)*.80
        with m.repere(x,.240,.04):rouleau(m,(i+mode)%3)
        with m.repere(x,.838,.04):pliage(m,(i+mode)%3)
        with m.repere(x,1.50,.04):rouleau(m,(i+1+mode)%3)


def panneau(m,mode):
    m.taille_douce((0,0,-.045),(1.72,.94,.12),NOIX,BOIS,coupe=.038);cadre(m,0,0,.031,1.62,.84,.042,MIEL,profondeur=.033)
    for i in range(3):
        x=(i-1)*.43;col=(INDIGO,SAUGE,BORDO)[(i+mode)%3]
        m.taille_douce((x,.06,.10),(.32,.54,.035),col,ÉTOFFE,coupe=.02)
        for y in (-.13,.25):m.poutre((x-.14,y,.13),(x+.14,y,.13),.022,LAINE,ÉTOFFE)
        for k in range(5):m.poutre((x+(k-2)*.05,-.21,.13),(x+(k-2)*.05,-.28,.13),.009,LAINE,ÉTOFFE)


def repas(m,mode):
    for x in (-.21,.21):
        with m.repere(x,0,0):tour(m,(0,0,0),[(0,.095),(.03,.13),(.13,.15),(.14,.125),(.035,.06)],CREME,ÉMAIL,18,boucher=False,nuance=.025)
    m.taille_douce((0,.03,.20),(.34,.055,.20),LIN,ÉTOFFE,coupe=.028)


def construit():
    d=Interieur(100537,"Linge des grands chemins","Porte du linge des chemins",SEUIL,DEHORS,ambiance="boutique",recul=2.40)
    d.plan.update(court="Linge chemins",superpose=True,largeur_entree=.82,largeur_sortie=.82,portee=3.5,accueil=1.71,regard=-.09,orientation_accueil=-1.52,
        eclairage={"fond":"dfd4b8","ambiant":"e6ddc9","energie":.35,"brume":"d6c6ab","densite":.0022,"lueur":.34},
        axe=[[0,0],[0,-1.71],[0,-3.25],[-10.00,-3.25],[-10.00,-6.20]],
        parcours=[[0,-3.25,0],[-10.00,-3.25,0],[-10.00,-6.20,0],[-8.85,-6.20,0],[-1.30,-6.20,H0],[-.40,-6.20,H0],[-.40,-3.95,H0],
           [0,-3.95,H0],[-6.50,-3.95,H0],[0,-3.95,H0],[-.40,-3.95,H0],[-.40,-6.20,H0],[-1.30,-6.20,H0],[-8.85,-6.20,0],[-10.00,-6.20,0],[-10.00,-3.25,0],[0,-3.25,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.94,.53),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-6.9,2.10,1.55,1.58,"jour","LingeF"+str(niveau)+"A",BLEU),Baie(6.9,2.10,1.55,1.58,"jour","LingeF"+str(niveau)+"B",BLEU)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=BLEU))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","LingeF"+str(niveau)+"C",BLEU))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("e5d7b6","e2d6c1")[niveau],bois=BLEU,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("d8c8a9","d3cab8")[niveau],bois=BOIS_D,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("ddccb1","e2d5b9")[niveau],bois=BLEU,lambris=.80)
    hx0,hx1,hz0,hz1=-9.60,-1.30,-7.45,-4.95
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(2.8,.35),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=BOIS_D,portee=1.92,aisseliers=False)
    escalier(d,-8.85,hx1,-6.20,1.66,H0,n=26,ouvert=False,retour=None,couleur=BLEU)
    g=d.lot("GardeLinge","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=BLEU,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=BLEU,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=BOIS_D,portee=1.8,aisseliers=True)














    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Full size samples at the entrance, then rows of rolled bedding and packing tables.
    serie("PortiqueLinge0",portique,0,-4.55,-1.55,0,2.60,1.15,2.35,pi)
    serie("PortiqueLinge1",portique,1,4.55,-1.65,0,2.60,1.15,2.35,pi)
    serie("EtalLinge0",etal,0,7.44,-1.47,0,2.68,.96,1.62,pi)
    serie("EtalLinge1",etal,1,-7.50,-1.50,0,2.68,.96,1.62,pi)
    serie("TablePliage0",table_pliage,0,4.75,-4.55,0,2.64,1.12,1.48)
    serie("TablePliage1",table_pliage,1,4.75,-7.70,0,2.64,1.12,1.48)
    serie("ReserveLinge0",reserve,0,9.45,-4.55,0,2.44,.73,2.12,pi/2)
    serie("ReserveLinge1",reserve,1,-5.42,-4.25,0,2.44,.73,2.12)
    meuble(Meuble("banc","coffre_siege",1.55,.56,.52,537001,PALETTE),1.25,-3.50,0)
    meuble(Meuble("rangement","coffre",1.55,.65,.68,537002,PALETTE),-5.8,-8.22,0)
    d.serie("RouleauLinge0",(-5.8,.721,-8.22),0,rouleau,0)
    # Two occupants share a broad domestic side, spare stock and collection on the right.
    meuble(Meuble("lit","montants",1.52,2.12,1.38,537003,LOGIS),-7.45,-1.53,H0,pi/2)
    meuble(Meuble("lit","alcove",1.20,1.98,1.20,537004,LOGIS),-4.45,-1.53,H0,pi/2)
    meuble(Meuble("rangement","coffre",1.30,.65,.68,537005,LOGIS),-6.0,-3.05,H0)
    d.serie("PliageLinge0",(-6.0,H0+.686,-3.05),0,pliage,0)
    meuble(Meuble("table","pied_central",1.68,1.15,.88,537006,LOGIS),-.20,-1.72,H0)
    d.serie("RepasLinge",(-.20,H0+.886,-1.72),0,repas,0)
    meuble(Meuble("banc","coffre_siege",1.64,.52,.52,537007,LOGIS),-.20,-2.87,H0)
    meuble(Meuble("rangement","commode",1.62,.65,1.09,537008,LOGIS),3.35,-1.50,H0,pi/2)
    d.serie("RouleauLinge1",(3.35,H0+1.131,-1.50),pi/2,rouleau,1)
    serie("PortiqueLinge0",portique,0,6.65,-2.1,H0,2.60,1.15,2.35,pi)
    serie("ReserveLinge1",reserve,1,9.45,-4.75,H0,2.44,.73,2.12,pi/2)
    serie("TablePliage1",table_pliage,1,5.55,-6.80,H0,2.64,1.12,1.48)
    serie("EtalLinge0",etal,0,9.05,-7.40,H0,2.68,.96,1.62,pi/2)
    meuble(Meuble("banc","coffre_siege",1.55,.52,.52,537009,LOGIS),-5.95,-8.28,H0)
    meuble(Meuble("rangement","coffre",1.48,.65,.70,537010,LOGIS),-3.45,-8.28,H0)
    for y,x,z,a,k,hy in [(0,-.8,-8.792,0,0,1.70),(0,-10.31,-2.05,-pi/2,1,1.68),(0,10.31,-2.60,pi/2,2,1.68),(0,-5.1,-5.205,0,2,1.45),
              (H0,-10.31,-1.55,-pi/2,1,1.31),(H0,-10.31,-3.65,-pi/2,2,1.31),(H0,10.31,-2.55,pi/2,1,1.31),(H0,-.3,-8.792,0,0,1.42)]:
        d.serie("PanneauLinge"+str(k),(x,y+hy,z),a,panneau,k)
    t=d.lot("DecorLinge","Ornements")
    for j in range(10):
        for i in range(-2,3):
            x=i*.28+1.45;z=-1.55-j*.18
            t.taille_douce((x,H0+.018,z),(.23,.015,.15),BORDO if (i+j)%3==0 else SAUGE,ÉTOFFE,coupe=.012)
    for y,h,centres in [(0,H0,[(-4.55,-1.70),(4.55,-1.70),(4.75,-4.55),(-5.42,-4.25),(9.45,-4.55),(4.75,-7.7)]),(H0,H,[(-7.45,-1.53),(-4.45,-1.53),(-.2,-1.72),(6.65,-2.1),(5.55,-6.8),(-5.95,-8.28)])]:
        for k,(x,z) in enumerate(centres):
            h0=y+h-.66;d.serie("LanterneLingeH" if y else "LanterneLingeB",(x,h0,z),0,lanterne,.34,.45,teinte="f7e4c4");d.lumiere((x,h0-.239,z),"f7e4c4",5.2,2.4,.16)
    for y in (0,H0):
        for x in (-6.9,6.9):d.lumiere((x,y+2.10,-.62),"f1e4c6",4.0,.95)
    stations=[("Seuil",0,-1.71,0),("Tentures gauche",-4.55,-2.78,0),("Tentures droite",4.55,-2.85,0),("Rouleaux",7.44,-2.62,0),("Pliage",4.75,-3.50,0),("Réserve",7.80,-4.55,0),("Emballe",4.75,-6.60,0),("Volée",-10.00,-6.20,0),
        ("Palier",-.40,-6.20,H0),("Logis",-7.45,-2.97,H0),("Second lit",-4.45,-2.97,H0),("Repas",-.20,-3.82,H0),("Commode",2.28,-1.50,H0),("Tentures hautes",6.65,-3.45,H0),("Pliage haut",5.55,-5.70,H0),("Réserve haute",7.80,-4.75,H0)]
    targets=[(4.55,1.55,-1.65),(-5.11,1.42,-1.36),(3.99,1.42,-1.46),(7.44,1.22,-1.47),(4.75,1.06,-4.55),(9.45,1.22,-4.55),(4.75,1.06,-7.70),(-1.0,2.1,-6.20),(-.20,H0+1.0,-1.72),(-7.45,H0+.82,-1.53),(-4.45,H0+.81,-1.53),(-.20,H0+.94,-1.72),(3.35,H0+1.1,-1.5),(6.09,H0+1.42,-1.91),(5.55,H0+1.06,-6.8),(9.45,H0+1.22,-4.75)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y);d.vue(("arrivee","tentures-gauche","tentures-droite","rouleaux","pliage","reserve","emballe","escalier","palier","logis","lit2","repas","commode","tentures-hautes","pliage-haut","reserve-haute")[k],(x,y+1.67,z),targets[k],72 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100537 and len(p["volees"])==1 and len(p["vues"])==16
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
