"""E00053 : comptoir de dépôts et échanges, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00053.py -- RACINE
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
CLE="e00053"; SCENE="DepotsE00053"
L,D=13.367466466,10.646069027
H0,H=4.193089233,3.405721471
SEUIL=(2968.511805725,1229.305790100)
DEHORS=(-.369746747,.929132575); DOOR_W,DOOR_H=1.815533306,3.002729349
X=L/2-.18; ZF=-.125; ZR=-D+.18
BLEU="364c66"; OR="b8955b"; CUIVRE="a67f54"; IVOIRE="e6d9bb"; BOIS_D="75553f"; NOIX="493c32"; LIN="d7c3a2"; SAUGE="839184"; PIERRE="acaaa0"
PAV=("a3a9aa","b9b8b2","9fa6aa","b6b9b6")
LAMES=("b79673","bda381","ad8e75","b9a187")
PALETTE=Palette("765840","bda17c",BLEU,CUIVRE,"977e59",IVOIRE)
LOGIS=Palette("674e42","b6a18b","54677a","b19b73","998775","e3d7bd")
TEINTES=("66768d","947f60","a49d83","869a83","876c5e","d6c6a9")


def paquet(m,mode):
    # Boîtes déposées, trois formes et attaches stylistiques.
    w=.42+.022*(mode%3);p=.38+.035*(mode%3);h=.29+.04*(mode%3)
    col=TEINTES[mode%6]
    if mode%3==0:
        m.taille_douce((0,h*.5,0),(w,h,p),BOIS_D,BOIS,coupe=.04)
        m.taille_douce((0,h+.028,0),(w+.04,.056,p+.04),col,BOIS,coupe=.028)
        for x in (-w*.32,w*.32):
            m.taille_douce((x,h*.52,p*.54),(.05,h*.85,.025),NOIX,BOIS,coupe=.008)
    elif mode%3==1:
        m.taille_douce((0,h*.5,0),(w,h,p),LIN,ÉTOFFE,coupe=.065)
        for x in (-w*.27,w*.27):
            m.courbe([(x,.005,-p/2),(x,h+.01,-p/2),(x,h+.01,p/2),(x,.005,p/2)],.018,NOIX,ÉTOFFE,6)
    else:
        tour(m,(0,0,0),[(0,p*.42),(.05,p*.52),(h*.70,p*.48),(h,p*.32)],col,BOIS,14,boucher=True,nuance=.04)
        m.couronne(0,h*.65,0,p*.48,.023,NOIX,BOIS,16)
        m.fut((0,h,0),(0,h+.045,0),p*.35,p*.35,CUIVRE,BOIS,12)
    m.taille_douce((0,h*.52,p*.57),(.14,.11,.022),IVOIRE,BOIS,coupe=.014)
    for k in range(3):m.bloc((-.039+k*.039,h*.52,p*.60),(.010,.060,.009),BLEU,BOIS)

def casier(m,mode):
    # Carcasse à quatre colonnes et trois niveaux, contenu instancié à part.
    m.taille_douce((0,1.10,-.31),(2.47,2.20,.1),NOIX,BOIS,coupe=.035)
    for x in (-1.18,-.60,0,.60,1.18):
        m.taille_douce((x,1.10,0),(.085,2.20,.63),BLEU,BOIS,coupe=.027)
    for y in (.12,.78,1.44,2.15):
        m.taille_douce((0,y,0),(2.47,.085,.67),BOIS_D,BOIS,coupe=.025)
        if y>=2:continue
        for i in range(4):
            x=(i-1.5)*.59
            m.taille_douce((x,y+.035,.35),(.20,.052,.04),CUIVRE,BOIS,coupe=.009)
    m.taille_douce((0,2.22,0),(2.57,.14,.76),BLEU,BOIS,coupe=.045)

def balance(m,mode):
    # Balance statique ornementale : bras et deux plateaux suspendus.
    m.taille_douce((0,.07,0),(.91,.14,.56),NOIX,BOIS,coupe=.045)
    tour(m,(0,0,0),[(.14,.20),(.20,.15),(.40,.085),(.74,.085),(.83,.13)],CUIVRE,LAITON,18,boucher=True,nuance=.025)
    m.fut((-.60,.83,0),(.60,.83,0),.028,.028,OR,LAITON,12)
    m.boule((0,.83,0),(.067,.06,.05),NOIX,BOIS,12,6)
    m.boule((0,.91,0),(.045,.045,.045),OR,LAITON,10,5)
    for x in (-.56,.56):
        for i in range(3):
            a=tau*i/3
            xx=x+.19*cos(a);z=.19*sin(a)
            m.courbe([(x,.82,0),(xx,.30,z)],.011,OR,LAITON,6)
        with m.repere(x,.22,0):
            tour(m,(0,0,0),[(0,.13),(.035,.18),(.08,.22),(.08,.20),(.04,.16),(.025,.11)],OR,LAITON,22,boucher=False,nuance=.02)
    for x in (-.44,-.58):
        m.fut((x,.31,0),(x,.39,0),.045,.033,NOIX,BOIS,12)

def livre(m,mode):
    m.taille_douce((0,.035,0),(.60,.07,.45),BLEU,BOIS,coupe=.026)
    for x in (-.14,.14):
        m.taille_douce((x,.078,0),(.26,.021,.40),IVOIRE,ÉTOFFE,coupe=.009)
        for i in range(6):m.bloc((x,.094,-.14+i*.051),(.18,.005,.009),NOIX,BOIS)
    m.courbe([(0,.09,-.20),(0,.105,0),(0,.09,.20)],.009,OR,ÉTOFFE,6)

def guichet(m,mode):
    # Comptoir à niches fermées, plan de travail avec quelques objets de classement.
    m.taille_douce((0,.48,0),(2.63,.96,.93),BLEU,BOIS,coupe=.065)
    for i in range(3):
        x=(i-1)*.81
        cadre(m,x,.49,.48,.68,.67,.06,OR,profondeur=.033)
        losange(m,x,.55,.52,.11,.16,IVOIRE,BOIS,.025)
        m.boule((x,.30,.525),(.045,.029,.025),CUIVRE,LAITON,10,5)
    m.taille_douce((0,.99,0),(2.77,.16,1.09),NOIX,BOIS,coupe=.061)
    m.taille_douce((.60,1.084,.11),(1.02,.024,.72),LIN,ÉTOFFE,coupe=.025)
    with m.repere(.63,1.102,.08):livre(m,mode)
    for i in range(3):
        x=.55+i*.19
        m.fut((x,1.108,-.22),(x,1.15,-.22),.05,.05,OR,LAITON,12)
    with m.repere(-.53,1.075,0):balance(m,mode)

def banc_attente(m,mode):
    for x in (-.75,.75):
        for z in (-.21,.21):m.poutre((x,.035,z),(x*.95,.48,z*.93),.11,BOIS_D,BOIS)
    m.taille_douce((0,.53,0),(1.80,.14,.58),NOIX,BOIS,coupe=.045)
    m.taille_douce((0,.63,0),(1.69,.105,.51),LIN,ÉTOFFE,coupe=.045)
    for x in (-.78,.78):m.poutre((x,.49,-.25),(x,1.03,-.25),.095,BOIS_D,BOIS)
    m.taille_douce((0,.92,-.27),(1.78,.20,.10),BLEU,BOIS,coupe=.03)
    for i in range(3):
        x=(i-1)*.48
        losange(m,x,.92,-.205,.09,.056,OR,BOIS,.024)

def cloison(m,mode):
    # Petite séparation ajourée entre espace public et zone de tri.
    for x in (-.71,.71):
        m.taille_douce((x,.67,0),(.14,1.34,.14),NOIX,BOIS,coupe=.024)
        m.taille_douce((x,.06,0),(.27,.12,.43),BOIS_D,BOIS,coupe=.025)
    m.taille_douce((0,.36,0),(1.41,.56,.11),BLEU,BOIS,coupe=.026)
    for x in (-.44,-.15,.15,.44):
        m.poutre((x,.64,0),(x+.11,1.24,0),.035,BOIS_D,BOIS)
        m.poutre((x+.11,.64,0),(x,1.24,0),.035,OR,BOIS)
    m.taille_douce((0,1.29,0),(1.48,.10,.13),NOIX,BOIS,coupe=.026)

def panneau(m,mode):
    # Plaque d'accueil : cases numérales stylisées en formes, pas d'écriture.
    m.taille_douce((0,0,-.045),(1.76,.94,.13),BLEU,BOIS,coupe=.045)
    cadre(m,0,0,.036,1.64,.82,.075,OR,profondeur=.032)
    for i in range(3):
        x=(i-1)*.48
        m.taille_douce((x,.02,.055),(.40,.48,.05),IVOIRE,ÉTOFFE,coupe=.028)
        if i%2:losange(m,x,.07,.102,.11,.12,NOIX,BOIS,.022)
        else:m.disque(x,.07,.102,.09,OR,BOIS,16,.028)
        for k in range(3):m.bloc((x,.02-.07*k,.088),(.20,.014,.013),NOIX,BOIS)

def chevet(m,mode):
    for x in (-.23,.23):
        for z in (-.21,.21):m.poutre((x,.035,z),(x,.64,z),.075,BOIS_D,BOIS)
    m.taille_douce((0,.66,0),(.70,.11,.61),NOIX,BOIS,coupe=.045)
    m.taille_douce((0,.31,0),(.55,.085,.48),BLEU,BOIS,coupe=.027)
    m.taille_douce((0,.39,0),(.44,.12,.42),LIN,ÉTOFFE,coupe=.03)
    with m.repere(.04,.721,-.02):
        tour(m,(0,0,0),[(0,.09),(.03,.13),(.21,.14),(.25,.07),(.32,.08)],"b4b8aa",ÉMAIL,16,boucher=True,nuance=.025)

def repas(m,mode):
    for x in (-.18,.18):
        with m.repere(x,0,0):
            tour(m,(0,0,0),[(0,.09),(.04,.13),(.11,.15),(.13,.14),(.13,.11),(.035,.075)],IVOIRE,ÉMAIL,16,boucher=False,nuance=.025)
            m.boule((0,.08,0),(.066,.035,.065),"b39c74",GRÈS,10,5)
    m.taille_douce((0,.035,.22),(.32,.065,.19),LIN,ÉTOFFE,coupe=.028)
    with m.repere(0,0,-.22):
        tour(m,(0,0,0),[(0,.065),(.025,.09),(.16,.085),(.18,.073),(.18,.055)],"a6acaf",ÉMAIL,14,boucher=False,nuance=.03)

def construit():
    d=Interieur(100053,"Comptoir des dépôts tranquilles","Porte du comptoir des dépôts",SEUIL,DEHORS,ambiance="boutique",recul=2.40)
    d.plan.update(court="Dépôts",superpose=True,largeur_entree=.75,largeur_sortie=.75,portee=3.5,accueil=1.71,regard=-0.12,orientation_accueil=-1.3,
        eclairage={"fond":"aeb5bd","ambiant":"e7ded2","energie":.33,"brume":"b2b7bd","densite":.0024,"lueur":.35},
        axe=[[0,0],[0,-1.71],[0,-2.8],[-5.65,-2.8],[-5.65,-7.35]],
        parcours=[[0,-2.8,0],[-5.65,-2.8,0],[-5.65,-7.35,0],[-4.8,-7.35,0],[2.65,-7.35,H0],[3.55,-7.35,H0],
          [3.55,-4.75,H0],[0,-4.75,H0],[-3.4,-4.75,H0],[0,-4.75,H0],[3.55,-4.75,H0],[3.55,-7.35,H0],[2.65,-7.35,H0],[-4.8,-7.35,0],
          [-5.65,-7.35,0],[-5.65,-2.8,0],[0,-2.8,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.76,.66),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-4.0,1.56,1.78,1.58,"jour","DepF"+str(niveau)+"A",BLEU),Baie(4.0,1.56,1.78,1.58,"jour","DepF"+str(niveau)+"B",BLEU)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=BLEU))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","DepF"+str(niveau)+"C",BLEU))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("dcd9ce","dfd2c2")[niveau],bois=BLEU,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("c9cfd2","e0d2bf")[niveau],bois=NOIX,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("d6d8d2","d5c9b9")[niveau],bois=BLEU,lambris=.80)
    hx0,hx1,hz0,hz1=-5.4,2.65,-8.60,-6.10
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(3.05,.34),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=NOIX,portee=1.92,aisseliers=False)
    escalier(d,-4.8,hx1,-7.35,1.66,H0,n=26,ouvert=False,retour=None,couleur=BLEU)
    g=d.lot("GardeDepots","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=BLEU,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=BLEU,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=NOIX,portee=1.8,aisseliers=True)


    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode)
        c,s=abs(cos(a)),abs(sin(a))
        d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    def casier_pose(x,z,y,a,mode):
        serie("CasiersDepot",casier,0,x,z,y,2.60,.79,2.30,a)
        c,s=cos(a),sin(a)
        # Compartiments de 0.59m : trois formes réellement différenciées,
        # toutes volontairement modestes pour garder accès au rangement.
        for j,hy in enumerate((.12,.78,1.44)):
            for i in range(4):
                if (i+j+mode)%5==0:continue
                k=(i+j+mode)%3;u=(i-1.5)*.59;v=.025
                d.serie("PaquetDepot"+str(k),(x+c*u-s*v,y+hy+.046,z+s*u+c*v),a,paquet,k)
    # Semences placement : accueil visible à droite, attente à gauche, dépôt latéral.
    serie("GuichetDepot",guichet,0,3.9,-3.7,0,2.84,1.12,2.07)
    serie("BancAttente",banc_attente,0,-3.3,-.90,0,1.85,.64,1.06,pi)
    casier_pose(5.5,-8.1,0,pi/2,1)
    casier_pose(-3.3,-4.20,0,pi,0)
    casier_pose(1.25,-9.65,0,0,2)
    meuble(Meuble("table","etabli",2.20,.96,.94,53001,PALETTE),-1.4,-9.45,0)
    d.serie("PaquetDepot0",(-2.0,.946,-9.45),0,paquet,0)
    d.serie("PaquetDepot1",(-.83,.946,-9.45),0,paquet,1)
    serie("ClaustraDepot0",cloison,0,3.95,-5.24,0,1.51,.45,1.34)
    meuble(Meuble("rangement","commode",1.9,.70,1.16,53002,PALETTE),5.72,-1.55,0,pi/2)
    meuble(Meuble("banc","coffre_siege",1.62,.58,.56,53003,PALETTE),-3.10,-5.83,0)
    # Étage archive et logis : rangement privatif, table du registre et vie quotidienne.
    casier_pose(4.75,-9.50,H0,0,0)
    casier_pose(-4.70,-9.83,H0,0,2)
    meuble(Meuble("table","treteaux",2.35,.95,.94,53004,PALETTE),3.7,-1.28,H0)
    d.serie("RegistreDepot",(3.7,H0+.946,-1.28),0,livre,0)
    meuble(Meuble("banc","dossier",1.85,.60,1.08,53005,LOGIS),3.7,-2.38,H0)
    meuble(Meuble("lit","alcove",1.6,2.12,1.54,53006,LOGIS),-4.58,-1.55,H0,pi/2)
    serie("ChevetDepot",chevet,0,-2.75,-1.25,H0,.74,.66,1.05)
    meuble(Meuble("rangement","commode",1.88,.70,1.16,53007,LOGIS),-5.62,-4.0,H0,-pi/2)
    meuble(Meuble("table","pied_central",1.55,1.18,.90,53008,LOGIS),.90,-2.65,H0)
    d.serie("RepasDepot",(.90,H0+.906,-2.65),0,repas,0)
    meuble(Meuble("banc","coffre_siege",1.58,.58,.56,53009,LOGIS),.90,-3.75,H0)
    serie("ClaustraDepot1",cloison,1,-2.0,-3.20,H0,1.51,.45,1.34,pi/2)
    meuble(Meuble("rangement","coffre",1.80,.73,.68,53010,LOGIS),-.3,-1.25,H0)
    d.serie("PaquetDepot2",(-.3,H0+.686,-1.25),0,paquet,2)
    meuble(Meuble("banc","coffre_siege",1.55,.55,.56,53011,LOGIS),5.72,-5.30,H0,pi/2)
    meuble(Meuble("rangement","commode",1.42,.52,1.04,53012,LOGIS),5.72,-7.15,H0,pi/2)
    d.serie("RegistreDepot",(5.72,H0+1.046,-7.15),pi/2,livre,0)
    # Décor fonctionnel sur le vrai flanc de la volée et plaquettes de classement.
    for y,x,z,a,k in [(0,-.20,-6.34,0,0),(0,-6.25,-1.85,-pi/2,1),(0,-6.25,-4.1,-pi/2,2),(0,6.25,-5.0,pi/2,0),(0,-3.5,-10.16,0,1),
         (H0,-6.25,-2.6,-pi/2,1),(H0,-6.25,-6.15,-pi/2,2),(H0,6.25,-3.5,pi/2,0),(H0,-.55,-10.16,0,2),(H0,6.25,-5.55,pi/2,1),(0,4.0,-10.16,0,2)]:
        haut=y+(1.45 if y else (1.1 if z==-6.34 and x<-2 else 1.53))
        d.serie("PanneauDepot"+str(k),(x,haut,z),a,panneau,k)
    t=d.lot("CheminDepots","Ornements")
    for j in range(10):
        for side in (-1,1):
            with t.repere(side*.69,.017,-1.35-j*.15,side*pi/4):t.bloc((0,0,0),(.12,.018,.20),BLEU if j%2 else OR,GRÈS)
    t.taille_douce((-4.1,H0+.016,-3.39),(1.65,.028,.76),BLEU,ÉTOFFE,coupe=.016)
    for x in (-4.73,-4.47,-4.21,-3.95,-3.69,-3.43):t.bloc((x,H0+.034,-3.66),(.14,.012,.12),IVOIRE,ÉTOFFE)
    for y,h,locs in [(0,H0,[(-3.3,-1.3),(3.9,-3.7),(5.5,-8.1),(-3.3,-4.2),(-1.4,-9.45),(4.0,-9.65)]),
     (H0,H,[(-4.58,-1.55),(3.7,-1.28),(4.4,-5.2),(5.42,-9.5),(-5.64,-8.86),(-3,-9.53)])]:
        for x,z in locs:
            haut=y+h-.66
            d.serie("LanterneDepotH" if y else "LanterneDepotB",(x,haut,z),0,lanterne,.38,.46,teinte="f5e1bc")
            d.lumiere((x,haut-.239,z),"f5e1bc",5.2,2.45,.16)
    for y in (0,H0):
        for x in (-4.0,4.0):d.lumiere((x,y+2.10,-.62),"e9e3ce",4.0,.83)
    stations=[("Seuil",0,-1.71,0),("Attente",-3.3,-1.85,0),("Guichet",3.9,-2.63,0),("Casiers",4.35,-8.1,0),("Tri",-1.4,-8.56,0),("Volée",-5.65,-7.35,0),("Palier",3.55,-7.35,H0),("Registre",5.45,-1.28,H0),("Alcôve",-4.58,-2.91,H0),("Repas",-.35,-2.65,H0),("Archive",4.0,-8.35,H0),("Réserve",-4.2,-8.92,H0),("Coffre",-.3,-2.15,H0),("Attente secondaire",-3.3,-3.20,0)]
    targets=[(3.826516,1.191151,-2.772301),(-3.3,.82,-.90),(3.9,1.4,-3.7),(5.5,1.25,-8.1),(-1.4,1.18,-9.45),(-.8,2.2,-7.35),(.90,H0+1.1,-2.65),(3.7,H0+1.13,-1.28),(-4.58,H0+.9,-1.55),(.90,H0+.95,-2.65),(4.75,H0+1.35,-9.5),(-4.70,H0+1.35,-9.83),(-.3,H0+.85,-1.25),(-3.3,1.25,-4.2)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y)
        d.vue(("arrivee","attente","guichet","casiers","tri","escalier","palier","registre","alcove","repas","archive","reserve","coffre","depot")[k],(-3.4,y+1.67,-4.1) if k==8 else (x,y+1.67,z),targets[k],72 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100053 and len(p["volees"])==1 and len(p["vues"])==14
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
