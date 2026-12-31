"""E00160 : maison de soins et équipement des familiers, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00160.py -- RACINE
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
CLE="e00160"; SCENE="FamiliersE00160"
L,D=12.406044281,12.323309764
H0,H=3.805843715,3.091191944
SEUIL=(3449.170142822,1269.795820923)
DEHORS=(.370071058,-.929003451); DOOR_W,DOOR_H=1.684955533,2.725417463
X=L/2-.18; ZF=-.125; ZR=-D+.18
BLEU="526e79"; VERT="71876b"; NOIX="574437"; CREME="e3d8b8"; BOIS_D="7e624a"; MIEL="b59b73"; LIN="d1b695"; OCRE="b79c62"; CUIVRE="a96e50"; ROUGE="a66355"; PIERRE="b3a58e"
PAV=("b1bbb0","c0c6b7","b0ada0","c3beb0")
LAMES=("b6aa89","c5b794","baa987","bda98b")
PALETTE=Palette(BOIS_D,MIEL,ROUGE,VERT,BLEU,CREME)
LOGIS=Palette("725b42","b39b74","818966","b29b6b","b28b75","e1cfad")


def bol(m,mode):
    col=(CREME,BLEU,ROUGE)[mode%3]
    tour(m,(0,0,0),[(0,.15),(.022,.20),(.13,.25),(.16,.24),(.08,.15),(.04,.11)],col,ÉMAIL,22,boucher=False,nuance=.025)
    if mode==1:m.fut((0,.06,0),(0,.065,0),.15,.15,"7a9c9b",ÉMAIL,22)
    elif mode==0:
        for k in range(8):
            a=k*2.399963;m.boule((.10*cos(a),.067,.10*sin(a)),(.04,.022,.03),OCRE if k%2 else MIEL,ÉTOFFE,8,5)


def couchage(m,mode):
    # Open, ventilated resting pallet; two silhouettes, no animal or confinement.
    if mode==0:
        m.fut((0,.02,0),(0,.17,0),.57,.57,BOIS_D,BOIS,24)
        m.couronne(0,.255,0,.49,.078,MIEL,BOIS,28)
        m.boule((0,.23,0),(.46,.13,.43),VERT,ÉTOFFE,22,10)
        for k in range(15):
            a=tau*k/15;m.poutre((.55*cos(a),.15,.55*sin(a)),(.54*cos(a),.30,.54*sin(a)),.025,MIEL,BOIS)
    else:
        m.taille_douce((0,.11,0),(1.17,.20,.81),NOIX,BOIS,coupe=.07)
        m.taille_douce((0,.26,.02),(1.04,.18,.70),BLEU if mode==1 else ROUGE,ÉTOFFE,coupe=.08)
        m.taille_douce((0,.40,-.28),(1.08,.22,.21),LIN,ÉTOFFE,coupe=.05)
    # Side water and empty bowl, tucked into the bed's own footprint.
    with m.repere(.82,0,.12):bol(m,1)


def abri(m,mode):
    # A low open-front shelter with either pitched or rounded rear canopy.
    m.taille_douce((0,.12,0),(1.85,.22,1.22),NOIX,BOIS,coupe=.04)
    m.taille_douce((0,.29,.02),(1.60,.14,1.08),VERT if mode==0 else BLEU,ÉTOFFE,coupe=.05)
    for x in (-.81,.81):
        m.poutre((x,.20,-.52),(x,1.15,-.52),.12,BOIS_D,BOIS)
        m.poutre((x,.20,.50),(x,1.15,.50),.12,BOIS_D,BOIS)
        m.taille_douce((x,.58,0),(.12,.70,1.08),MIEL,BOIS,coupe=.025)
    m.taille_douce((0,.60,-.54),(1.60,.78,.12),MIEL,BOIS,coupe=.03)
    if mode==0:
        for s in (-1,1):
            m.face([(0,1.55,-.67),(0,1.55,.67),(s*.97,1.12,.67),(s*.97,1.12,-.67)],BLEU,BOIS)
            m.face([(s*.97,1.10,-.67),(s*.97,1.10,.67),(0,1.53,.67),(0,1.53,-.67)],BLEU,BOIS)
            m.poutre((0,1.56,-.68),(s*.98,1.11,-.68),.065,BOIS_D,BOIS)
            m.poutre((0,1.56,.68),(s*.98,1.11,.68),.065,BOIS_D,BOIS)
        m.poutre((0,1.56,-.68),(0,1.56,.68),.075,BOIS_D,BOIS)
    else:
        for i in range(8):
            a=pi*i/8;b=pi*(i+1)/8
            x1=.94*cos(a);y1=1.09+.46*sin(a);x2=.94*cos(b);y2=1.09+.46*sin(b)
            m.face([(x1,y1,-.67),(x2,y2,-.67),(x2,y2,.67),(x1,y1,.67)],VERT if i%2 else LIN,ÉTOFFE)
            m.face([(x1,y1-.02,.67),(x2,y2-.02,.67),(x2,y2-.02,-.67),(x1,y1-.02,-.67)],VERT if i%2 else LIN,ÉTOFFE)
            m.poutre((x1,y1,-.68),(x2,y2,-.68),.04,BOIS_D,BOIS);m.poutre((x1,y1,.68),(x2,y2,.68),.04,BOIS_D,BOIS)
    m.taille_douce((0,.41,-.40),(.76,.19,.25),LIN,ÉTOFFE,coupe=.05)


def plateforme(m,mode):
    # Low animal enrichment platforms, not a recognisable creature or restraint.
    for x in (-.66,.66):
        m.fut((x,.02,0),(x,.84+(.18 if x>0 else 0),0),.10,.10,BOIS_D,BOIS,14)
        for j in range(8):m.couronne(x,.13+j*.075,0,.105,.017,LIN,ÉTOFFE,18)
    m.taille_douce((-.66,.85,0),(.79,.12,.75),MIEL,BOIS,coupe=.05)
    m.taille_douce((.66,1.04,0),(.79,.12,.75),MIEL,BOIS,coupe=.05)
    m.poutre((-.55,.91,.06),(.50,1.10,.06),.17,BOIS_D,BOIS,largeur=.35)
    m.taille_douce((-.66,.94,0),(.66,.09,.58),VERT,ÉTOFFE,coupe=.04)
    m.taille_douce((.66,1.13,0),(.66,.09,.58),BLEU,ÉTOFFE,coupe=.04)
    m.taille_douce((0,.07,0),(1.82,.12,.92),NOIX,BOIS,coupe=.05)


def table_soins(m,mode):
    for x in (-.97,.97):
        for z in (-.38,.38):m.poutre((x,.02,z),(x,.86,z),.13,NOIX,BOIS)
    m.taille_douce((0,.94,0),(2.32,.16,.99),MIEL,BOIS,coupe=.04)
    m.taille_douce((-.33,1.052,0),(1.18,.06,.79),VERT,ÉTOFFE,coupe=.04)
    # Washbowl and gentle brush sample, folded cloth, no restraint.
    with m.repere(.77,1.022,.08):bol(m,1)
    m.taille_douce((.52,1.06,-.31),(.49,.07,.29),LIN,ÉTOFFE,coupe=.028)
    m.taille_douce((-.45,1.10,.20),(.36,.08,.17),MIEL,BOIS,coupe=.025)
    for i in range(7):
        x=-.60+i*.05
        for j in range(3):m.fut((x,1.12,.20+(j-1)*.045),(x,1.17,.20+(j-1)*.045),.011,.010,OCRE,ÉTOFFE,6)


def reserve(m,mode):
    for x in (-1.10,1.10):m.taille_douce((x,1.0,0),(.12,2.0,.62),NOIX,BOIS,coupe=.025)
    m.taille_douce((0,.99,-.26),(2.24,2.0,.09),BLEU,BOIS,coupe=.025)
    for y in (.16,.79,1.42,2.0):m.taille_douce((0,y,0),(2.28,.085,.70),MIEL,BOIS,coupe=.025)
    for i in range(3):
        x=(i-1)*.69
        with m.repere(x,.208,.04):bol(m,i)
        m.taille_douce((x,1.02,0),(.55,.35,.55),(CREME,VERT,LIN)[i],ÉTOFFE,coupe=.04)
        m.taille_douce((x,1.67,.02),(.58,.42,.55),(MIEL,ROUGE,BLEU)[(i+mode)%3],BOIS,coupe=.04)


def panneau(m,mode):
    m.taille_douce((0,0,-.045),(1.72,.94,.12),NOIX,BOIS,coupe=.038);cadre(m,0,0,.031,1.62,.84,.042,MIEL,profondeur=.033)
    # Abstract paw-shaped motifs (not any specific creature), with small leaf symbols.
    for i in range(3):
        x=(i-1)*.44;col=(BLEU,VERT,ROUGE)[(i+mode)%3]
        m.boule((x,-.11,.10),(.12,.10,.03),col,BOIS,12,8)
        for j in range(3):m.boule((x+(j-1)*.072,.075+.015*(j%2),.10),(.042,.049,.025),col,BOIS,10,6)


def repas(m,mode):
    for x in (-.21,.21):
        with m.repere(x,0,0):tour(m,(0,0,0),[(0,.095),(.03,.13),(.13,.15),(.14,.125),(.035,.06)],CREME,ÉMAIL,18,boucher=False,nuance=.025)
    m.taille_douce((0,.03,.20),(.34,.055,.20),LIN,ÉTOFFE,coupe=.028)


def construit():
    d=Interieur(100160,"Maison des petites pattes","Porte des petites pattes",SEUIL,DEHORS,ambiance="boutique",recul=2.40)
    d.plan.update(court="Petites pattes",superpose=True,largeur_entree=.65,largeur_sortie=.65,portee=3.5,accueil=1.71,regard=-.18,orientation_accueil=-1.52,
        eclairage={"fond":"d1ded0","ambiant":"dbe6ca","energie":.35,"brume":"d0ddc4","densite":.0022,"lueur":.34},
        axe=[[0,0],[0,-1.71],[0,-3.15],[-5.46,-3.15],[-5.46,-8.45]],
        parcours=[[0,-3.15,0],[-5.46,-3.15,0],[-5.46,-8.45,0],[-4.30,-8.45,0],[2.85,-8.45,H0],[3.72,-8.45,H0],[3.72,-5.30,H0],
           [0,-5.30,H0],[-3.4,-5.30,H0],[0,-5.30,H0],[3.72,-5.30,H0],[3.72,-8.45,H0],[2.85,-8.45,H0],[-4.30,-8.45,0],[-5.46,-8.45,0],[-5.46,-3.15,0],[0,-3.15,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.68,.56),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-3.9,1.80,1.55,1.58,"jour","FamiliersF"+str(niveau)+"A",BLEU),Baie(3.9,1.80,1.55,1.58,"jour","FamiliersF"+str(niveau)+"B",BLEU)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=BLEU))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","FamiliersF"+str(niveau)+"C",BLEU))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("e0e5d2","dfdac4")[niveau],bois=BLEU,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("c9d7bb","d3cab8")[niveau],bois=BOIS_D,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("d2dfc6","e2d5b9")[niveau],bois=BLEU,lambris=.80)
    hx0,hx1,hz0,hz1=-5.0,2.85,-9.70,-7.20
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(2.6,.34),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=BOIS_D,portee=1.92,aisseliers=False)
    escalier(d,-4.30,hx1,-8.45,1.66,H0,n=25,ouvert=False,retour=None,couleur=BLEU)
    g=d.lot("GardeFamiliers","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=BLEU,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=BLEU,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=BOIS_D,portee=1.8,aisseliers=True)














    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Open shelters and resting places, reachable from the central customer aisle.
    serie("AbriPattes0",abri,0,-3.48,-1.45,0,1.98,1.34,1.63,pi)
    serie("AbriPattes1",abri,1,3.55,-1.45,0,1.98,1.34,1.60,pi)
    serie("PlateformePattes",plateforme,0,-3.35,-5.08,0,2.14,.94,1.23)
    serie("TableSoinsPattes",table_soins,0,3.65,-5.10,0,2.32,.99,1.25)
    serie("ReservePattes0",reserve,0,5.15,-8.90,0,2.28,.70,2.08,pi/2)
    serie("CouchagePattes0",couchage,0,3.33,-11.20,0,2.18,1.15,.42)
    serie("CouchagePattes1",couchage,1,-2.83,-11.20,0,2.18,.85,.53)
    meuble(Meuble("banc","coffre_siege",1.55,.56,.52,160001,PALETTE),1.25,-3.85,0)
    meuble(Meuble("rangement","coffre",1.42,.65,.68,160002,PALETTE),-4.90,-10.82,0,-pi/2)
    # Keeper and assistant's upstairs quarters, secondary resting and supply corner.
    meuble(Meuble("lit","montants",1.50,2.10,1.38,160003,LOGIS),-3.85,-1.64,H0,pi/2)
    meuble(Meuble("rangement","coffre",1.30,.65,.68,160004,LOGIS),-1.10,-1.18,H0)
    meuble(Meuble("table","pied_central",1.68,1.15,.88,160005,LOGIS),1.62,-1.72,H0)
    d.serie("RepasPattes",(1.62,H0+.886,-1.72),0,repas,0)
    meuble(Meuble("banc","coffre_siege",1.64,.52,.52,160006,LOGIS),1.62,-2.87,H0)
    serie("CouchagePattes2",couchage,2,-3.70,-4.04,H0,2.18,.85,.53)
    serie("TableSoinsPattes",table_soins,0,4.68,-4.15,H0,2.32,.99,1.25,pi/2)
    serie("ReservePattes1",reserve,1,5.15,-8.90,H0,2.28,.70,2.08,pi/2)
    serie("CouchagePattes0",couchage,0,-3.40,-11.25,H0,2.18,1.15,.42)
    meuble(Meuble("rangement","commode",1.50,.65,1.04,160007,LOGIS),4.70,-1.48,H0,pi/2)
    d.serie("BolPrive",(4.70,H0+1.046,-1.48),pi/2,bol,2)
    for y,x,z,a,k,hy in [(0,-.8,-11.917,0,0,1.70),(0,-5.70,-2.05,-pi/2,1,1.68),(0,5.70,-3.65,pi/2,2,1.68),(0,-.42,-7.42,0,2,1.45),
              (H0,-5.70,-1.55,-pi/2,1,1.31),(H0,-5.70,-5.32,-pi/2,2,1.31),(H0,5.70,-3.10,pi/2,1,1.31),(H0,-.3,-11.917,0,0,1.42)]:
        d.serie("PanneauPattes"+str(k),(x,y+hy,z),a,panneau,k)
    t=d.lot("DecorFamiliers","Ornements")
    for j in range(10):
        for i in range(-2,3):
            x=i*.28;z=-1.65-j*.16
            t.taille_douce((x,H0+.018,z),(.23,.015,.13),ROUGE if (i+j)%3==0 else VERT,ÉTOFFE,coupe=.012)
    for y,h,centres in [(0,H0,[(-3.48,-1.70),(3.55,-1.70),(3.65,-5.1),(-3.35,-5.08),(5.15,-8.90),(3.33,-11.2)]),(H0,H,[(-3.85,-1.64),(-1.1,-1.18),(1.62,-1.72),(4.68,-4.15),(5.15,-8.90),(-3.4,-11.25)])]:
        for k,(x,z) in enumerate(centres):
            h0=y+h-.66;d.serie("LanternePattesH" if y else "LanternePattesB",(x,h0,z),0,lanterne,.34,.45,teinte="f7e4c4");d.lumiere((x,h0-.239,z),"f7e4c4",5.2,2.4,.16)
    for y in (0,H0):
        for x in (-3.9,3.9):d.lumiere((x,y+2.10,-.62),"f1e4c6",4.0,.95)
    stations=[("Seuil",0,-1.71,0),("Abri bois",-3.48,-3.05,0),("Abri toile",3.55,-2.68,0),("Plateforme",-3.35,-3.95,0),("Soins",3.65,-4.02,0),("Réserve",3.55,-8.90,0),("Couchage",3.33,-10.05,0),("Volée",-5.46,-8.45,0),
        ("Palier",3.72,-8.45,H0),("Logis",-3.85,-3.05,H0),("Coffre",-1.1,-2.22,H0),("Repas",1.62,-3.89,H0),("Couchage haut",-3.70,-5.06,H0),("Soins hauts",3.55,-4.15,H0),("Réserve haute",3.55,-8.90,H0),("Abri nourrice",-3.40,-10.1,H0)]
    targets=[(3.55,.97,-1.45),(-3.48,.96,-1.45),(3.55,.97,-1.45),(-3.35,.96,-5.08),(3.65,1.07,-5.1),(5.15,1.23,-8.90),(3.33,.29,-11.20),(-1.0,2.1,-8.45),(1.62,H0+1.0,-1.72),(-3.85,H0+.82,-1.64),(-1.1,H0+.74,-1.18),(1.62,H0+.94,-1.72),(-3.70,H0+.38,-4.04),(4.68,H0+1.07,-4.15),(5.15,H0+1.23,-8.90),(-3.4,H0+.30,-11.25)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y);d.vue(("arrivee","abri-bois","abri-toile","plateforme","soins","reserve","couchage","escalier","palier","logis","coffre","repas","couchage-haut","soins-hauts","reserve-haute","abri-nourrice")[k],(x,y+1.67,z),targets[k],72 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100160 and len(p["volees"])==1 and len(p["vues"])==16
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
