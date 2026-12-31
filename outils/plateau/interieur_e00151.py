"""E00151 : atelier de peignes, boutons et petits accessoires, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00151.py -- RACINE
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
CLE="e00151"; SCENE="PeignesE00151"
L,D=16.806400349,9.904551515
H0,H=3.994470374,3.244398763
SEUIL=(3054.566372681,1275.450981140)
DEHORS=(.554553991,.832147746); DOOR_W,DOOR_H=2.282600047,2.860495630
X=L/2-.18; ZF=-.125; ZR=-D+.18
BLEU="526e79"; VERT="71876b"; NOIX="574437"; CREME="e3d8b8"; BOIS_D="7e624a"; MIEL="b59b73"; LIN="d1b695"; OCRE="b79c62"; CUIVRE="a96e50"; ROUGE="a66355"; PIERRE="b3a58e"
PAV=("c2b9cb","c9c4bb","bdb7c2","cbd0c2")
LAMES=("b09f7c","c1b090","ac9a79","b4a17e")
PALETTE=Palette("634b50","a58e9b","91718b","b7a56c","627d79",CREME)
LOGIS=Palette("725b42","b39b74","818966","b29b6b","b28b75","e1cfad")
MAUVE="88758f";PRUNE="735765";CLAIR="e5d6c3"


def peigne(m,mode):
    col=(MIEL,CREME,PRUNE)[mode%3];w=(.38,.32,.29)[mode%3];n=(12,15,8)[mode%3];h=(.12,.10,.14)[mode%3]
    if mode==0:
        m.taille_douce((0,.038,-.055),(w,.07,.14),col,BOIS,coupe=.022)
        for j in range(n):
            x=(j-(n-1)/2)*(w-.035)/(n-1);m.fut((x,.035,.005),(x,.022,.005+h),.009,.006,col,BOIS,7)
        m.courbe([(-w*.36,.08,-.075),(0,.085,-.105),(w*.36,.08,-.075)],.008,OCRE,BOIS,6)
    elif mode==1:
        m.boule((0,.045,-.045),(w*.52,.034,.105),col,BOIS,16,6)
        for j in range(n):
            x=(j-(n-1)/2)*(w-.045)/(n-1);m.fut((x,.034,.015),(x,.022,.015+h),.006,.004,col,BOIS,6)
        m.boule((0,.083,-.08),(.045,.012,.026),PRUNE,BOIS,12,6)
    else:
        m.taille_douce((0,.035,-.03),(w,.065,.09),col,BOIS,coupe=.019)
        for j in range(n):
            x=(j-(n-1)/2)*(w-.035)/(n-1);m.fut((x,.032,.01),(x,.018,.01+h),.010,.007,col,BOIS,7)
        m.courbe([(-.10,.049,-.06),(-.13,.061,-.19),(-.06,.073,-.23),(.04,.06,-.21),(.03,.049,-.06)],.022,col,BOIS,8)

def barrette(m,mode):
    col=(MAUVE,ROUGE,VERT)[mode%3]
    m.courbe([(-.18,.03,0),(-.12,.06,-.02),(0,.075,-.035),(.12,.06,-.02),(.18,.03,0)],.020,NOIX,BOIS,8)
    if mode==0:
        for i in range(5):
            a=tau*i/5;m.boule((.055*cos(a),.084,.055*sin(a)),(.045,.025,.042),col,ÉTOFFE,10,6)
        m.boule((0,.114,0),(.03,.020,.03),OCRE,BOIS,10,6)
    elif mode==1:
        for i in (-1,1):m.boule((i*.065,.075,.015),(.075,.023,.042),col,ÉTOFFE,10,6)
        m.taille_douce((0,.10,.015),(.065,.039,.08),CREME,ÉTOFFE,coupe=.014)
    else:
        for i in range(3):m.boule(((i-1)*.075,.087,.015),(.037,.024,.037),col if i%2 else CREME,BOIS,10,6)

def boutons(m,mode):
    # Small decorative sample buttons on a textile card; hole marks are visual.
    m.taille_douce((0,.022,0),(.39,.04,.32),LIN,ÉTOFFE,coupe=.018)
    for i in range(2):
        for j in range(3):
            x=(j-1)*.112;z=(i-.5)*.12;r=(.038,.046,.041)[(j+mode)%3]
            m.fut((x,.045,z),(x,.071,z),r,r,(MIEL,PRUNE,CREME)[(i+j+mode)%3],BOIS,12)
            for e in (-1,1):m.boule((x+e*.012,.076,z),(.006,.004,.006),NOIX,BOIS,7,4)

def tiroirs(m,mode):
    for x in (-1.20,1.20):m.taille_douce((x,.59,0),(.12,1.18,.88),NOIX,BOIS,coupe=.025)
    m.taille_douce((0,.18,0),(2.42,.12,.87),BOIS_D,BOIS,coupe=.025)
    for j in range(3):
        for i in range(4):
            x=(i-1.5)*.58;y=.36+j*.25
            m.taille_douce((x,y,.17),(.55,.22,.52),MAUVE if (i+j+mode)%2 else CLAIR,BOIS,coupe=.018)
            m.courbe([(x-.055,y,.445),(x-.04,y+.045,.474),(x+.04,y+.045,.474),(x+.055,y,.445)],.014,CUIVRE,FER,6)
    m.taille_douce((0,1.13,0),(2.52,.14,.95),MIEL,BOIS,coupe=.04)
    for j in range(4):
        x=(j-1.5)*.58
        m.taille_douce((x,1.222,.06),(.50,.055,.65),(MAUVE,CLAIR,VERT)[j%3],ÉTOFFE,coupe=.025)
        with m.repere(x,1.254,.13):peigne(m,j%3)
        with m.repere(x,1.254,-.16):barrette(m,(j+mode)%3)

def panneau(m,mode):
    m.taille_douce((0,0,-.045),(1.72,.94,.12),NOIX,BOIS,coupe=.038);cadre(m,0,0,.031,1.62,.84,.042,MIEL,profondeur=.033)
    for i in range(3):
        x=(i-1)*.48; m.taille_douce((x,0,.056),(.36,.64,.035),(MAUVE,CLAIR,VERT)[i],ÉTOFFE,coupe=.02)
        m.courbe([(x-.13,.09,.11),(x+.13,.09,.11)],.025,CUIVRE,BOIS,7)
        for j in range(8):
            xx=x+(j-3.5)*.03;m.poutre((xx,.075,.11),(xx,-.13,.11),.014,OCRE,BOIS)

def etabli(m,mode):
    for x in (-1.05,1.05):
        for z in (-.35,.35):m.poutre((x,.02,z),(x,.88,z),.13,NOIX,BOIS)
    m.taille_douce((0,.95,0),(2.48,.15,.93),MIEL,BOIS,coupe=.04)
    # Work in progress: rough blanks and peignes ready to polish, held on cloth.
    for i in range(3):
        x=-.68+i*.62
        m.taille_douce((x,1.05,-.22),(.47,.055,.31),MIEL if i%2 else CREME,BOIS,coupe=.025)
        for j in range(8):m.poutre((x+(j-3.5)*.045,1.08,-.15),(x+(j-3.5)*.045,1.08,-.045),.008,NOIX,BOIS)
        m.taille_douce((x,1.038,.22),(.48,.025,.31),MAUVE,ÉTOFFE,coupe=.02)
        with m.repere(x,1.055,.23):peigne(m,i)
    with m.repere(.95,1.03,-.20):boutons(m,mode)

def table_essai(m,mode):
    # Vanity with simple, nonreflective silver-colored disc and ornamental tray.
    for x in (-.78,.78):
        for z in (-.36,.36):m.poutre((x,.02,z),(x,.85,z),.12,NOIX,BOIS)
    m.taille_douce((0,.91,0),(1.84,.15,.92),MIEL,BOIS,coupe=.04)
    m.poutre((0,.99,-.29),(0,1.76,-.29),.075,BOIS_D,BOIS)
    m.fut((0,1.57,-.29),(0,1.57,-.22),.34,.34,CUIVRE,FER,28)
    m.fut((0,1.57,-.21),(0,1.57,-.20),.29,.29,"c5c6bf",FER,28)
    m.taille_douce((0,1.01,.22),(.74,.035,.32),MAUVE,ÉTOFFE,coupe=.022)
    with m.repere(-.19,1.035,.13):peigne(m,mode)
    with m.repere(.20,1.035,.17):barrette(m,mode)

def repas(m,mode):
    for x in (-.21,.21):
        with m.repere(x,0,0):tour(m,(0,0,0),[(0,.095),(.03,.13),(.13,.15),(.14,.125),(.035,.06)],CREME,ÉMAIL,18,boucher=False,nuance=.025)
    m.taille_douce((0,.03,.20),(.34,.055,.20),LIN,ÉTOFFE,coupe=.028)


def construit():
    d=Interieur(100151,"Atelier des peignes de brume","Porte des peignes de brume",SEUIL,DEHORS,ambiance="boutique",recul=2.40)
    d.plan.update(court="Peignes de brume",superpose=True,largeur_entree=.80,largeur_sortie=.80,portee=3.5,accueil=1.71,regard=-.15,orientation_accueil=-1.52,
        eclairage={"fond":"d1c9da","ambiant":"e3d6e0","energie":.35,"brume":"d0c0d0","densite":.0022,"lueur":.34},
        axe=[[0,0],[0,-1.71],[0,-3.15],[-7.66,-3.15],[-7.66,-7.0]],
        parcours=[[0,-3.15,0],[-7.66,-3.15,0],[-7.66,-7.0,0],[-6.60,-7.0,0],[1.10,-7.0,H0],[2.20,-7.0,H0],[2.20,-4.88,H0],
           [0,-4.88,H0],[-5.60,-4.88,H0],[0,-4.88,H0],[2.20,-4.88,H0],[2.20,-7.0,H0],[1.10,-7.0,H0],[-6.60,-7.0,0],[-7.66,-7.0,0],[-7.66,-3.15,0],[0,-3.15,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.62,.62),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-5.0,2.10,1.55,1.58,"jour","PeignesF"+str(niveau)+"A",BLEU),Baie(5.0,2.10,1.55,1.58,"jour","PeignesF"+str(niveau)+"B",BLEU)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=BLEU))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","PeignesF"+str(niveau)+"C",BLEU))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("e0d5df","e1d9d4")[niveau],bois=BLEU,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("cfc0d1","d6c8c0")[niveau],bois=BOIS_D,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("d2c8d8","ddd3c4")[niveau],bois=BLEU,lambris=.80)
    hx0,hx1,hz0,hz1=-7.35,1.10,-8.25,-5.75
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(2.45,.32),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=BOIS_D,portee=1.92,aisseliers=False)
    escalier(d,-6.60,hx1,-7.0,1.66,H0,n=26,ouvert=False,retour=None,couleur=BLEU)
    g=d.lot("GardePeignes","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=BLEU,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=BLEU,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=BOIS_D,portee=1.8,aisseliers=True)














    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Visitor sees shallow drawers with differently shaped combs and hair clips.
    serie("TiroirsPeignes0",tiroirs,0,-4.85,-1.46,0,2.52,.95,1.42,pi)
    serie("TiroirsPeignes1",tiroirs,1,4.85,-1.46,0,2.52,.95,1.42,pi)
    serie("EssaiPeignes0",table_essai,0,4.90,-4.12,0,1.84,.92,1.92)
    serie("EssaiPeignes1",table_essai,1,-4.85,-5.05,0,1.84,.92,1.92)
    serie("EtabliPeignes",etabli,0,5.25,-8.40,0,2.48,.93,1.24)
    serie("TiroirsPeignes0",tiroirs,0,7.05,-5.70,0,2.52,.95,1.42,pi/2)
    meuble(Meuble("banc","coffre_siege",1.55,.56,.52,151001,PALETTE),-2.85,-4.85,0)
    meuble(Meuble("rangement","coffre",1.55,.65,.68,151002,PALETTE),-5.8,-8.92,0)
    d.serie("CarteBoutons0",(-5.8,.686,-8.92),0,boutons,0)
    # Upper occupation for siblings, with a second bedroom corner and craft finishing space.
    meuble(Meuble("lit","alcove",1.52,2.10,1.42,151003,LOGIS),-5.45,-1.58,H0,pi/2)
    meuble(Meuble("lit","montants",1.15,1.96,1.12,151004,LOGIS),-2.25,-1.58,H0,pi/2)
    meuble(Meuble("rangement","coffre",1.30,.65,.68,151005,LOGIS),-4.30,-3.32,H0)
    d.serie("CarteBoutons1",(-4.3,H0+.686,-3.32),0,boutons,1)
    meuble(Meuble("table","pied_central",1.68,1.15,.88,151006,LOGIS),1.52,-1.72,H0)
    d.serie("RepasPeignes",(1.52,H0+.886,-1.72),0,repas,0)
    meuble(Meuble("banc","coffre_siege",1.64,.52,.52,151007,LOGIS),1.52,-2.87,H0)
    meuble(Meuble("rangement","commode",1.62,.65,1.09,151008,LOGIS),5.72,-1.55,H0,pi/2)
    d.serie("PeignePrive",(5.72,H0+1.096,-1.55),pi/2,peigne,1)
    serie("EssaiPeignes2",table_essai,2,6.20,-4.75,H0,1.84,.92,1.92,pi/2)
    serie("TiroirsPeignes1",tiroirs,1,7.15,-7.10,H0,2.52,.95,1.42,pi/2)
    serie("EtabliPeignes",etabli,1,4.40,-8.55,H0,2.48,.93,1.24)
    meuble(Meuble("rangement","coffre",1.45,.65,.70,151009,LOGIS),-4.62,-9.02,H0)
    meuble(Meuble("banc","coffre_siege",1.55,.52,.52,151010,LOGIS),-2.55,-9.02,H0)
    for y,x,z,a,k,hy in [(0,-.8,-9.48,0,0,1.70),(0,-7.98,-2.05,-pi/2,1,1.70),(0,7.98,-4.10,pi/2,2,1.70),(0,-.42,-6.04,0,2,1.45),
              (0,-2.75,-.351,pi,1,1.96),(0,2.75,-.351,pi,2,1.96),(H0,-7.98,-2.05,-pi/2,1,1.4),(H0,-7.98,-4.65,-pi/2,2,1.4),(H0,7.98,-3.25,pi/2,1,1.4),(H0,-.3,-9.48,0,0,1.42)]:
        d.serie("PanneauPeignes"+str(k),(x,y+hy,z),a,panneau,k)
    t=d.lot("DecorPeignes","Ornements")
    for j in range(10):
        for i in range(-2,3):
            x=i*.28;z=-1.65-j*.16
            t.taille_douce((x,H0+.018,z),(.23,.015,.13),MAUVE if (i+j)%3==0 else VERT,ÉTOFFE,coupe=.012)
    for y,h,centres in [(0,H0,[(-4.85,-1.70),(4.85,-1.70),(4.90,-4.12),(-4.85,-5.05),(5.25,-8.4),(-2.85,-4.85)]),(H0,H,[(-5.45,-1.58),(-2.25,-1.58),(1.52,-1.72),(6.20,-4.75),(4.40,-8.55),(-4.62,-9.02)])]:
        for k,(x,z) in enumerate(centres):
            h0=y+h-.66;d.serie("LanternePeignesH" if y else "LanternePeignesB",(x,h0,z),0,lanterne,.34,.45,teinte="f7e4c4");d.lumiere((x,h0-.239,z),"f7e4c4",5.2,2.4,.16)
    for y in (0,H0):
        for x in (-5.0,5.0):d.lumiere((x,y+2.10,-.62),"f1e4c6",4.0,.95)
    stations=[("Seuil",0,-1.71,0),("Peignes",-4.85,-2.60,0),("Barrettes",4.85,-2.60,0),("Essai",4.90,-3.10,0),("Tiroirs",5.95,-5.70,0),("Essai gauche",-4.85,-3.95,0),("Finition",5.25,-7.34,0),("Volée",-7.66,-7.0,0),
        ("Palier",2.20,-7.0,H0),("Logis",-5.45,-3.10,H0),("Second lit",-2.25,-3.10,H0),("Repas",1.52,-3.89,H0),("Commode",4.65,-1.55,H0),("Essai haut",5.05,-4.75,H0),("Tiroirs hauts",6.02,-7.10,H0),("Finition haute",4.40,-7.48,H0)]
    targets=[(4.85,1.24,-1.46),(-4.85,1.24,-1.46),(4.85,1.24,-1.46),(4.9,1.57,-4.12),(7.05,1.24,-5.70),(-4.85,1.57,-5.05),(5.25,1.06,-8.4),(-1.0,2.1,-7.0),(1.52,H0+1.0,-1.72),(-5.45,H0+.82,-1.58),(-2.25,H0+.81,-1.58),(1.52,H0+.94,-1.72),(5.72,H0+1.10,-1.55),(6.20,H0+1.57,-4.75),(7.15,H0+1.24,-7.10),(4.4,H0+1.06,-8.55)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y);d.vue(("arrivee","peignes","barrettes","essai","tiroirs","essai-gauche","finition","escalier","palier","logis","lit2","repas","commode","essai-haut","tiroirs-hauts","finition-haute")[k],(x,y+1.67,z),targets[k],72 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100151 and len(p["volees"])==1 and len(p["vues"])==16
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
