"""E00079 : maison des jeux de table, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00079.py -- RACINE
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
CLE="e00079"; SCENE="JeuxE00079"
L,D=16.510578040,8.191999821
H0,H=4.120608704,3.346851155
SEUIL=(2219.763347321,1243.187917480)
DEHORS=(-.543614015,.839335334); DOOR_W,DOOR_H=2.242422258,2.950825037
X=L/2-.18; ZF=-.125; ZR=-D+.18
INDIGO="424d68"; ROUGE="a36452"; NOIX="513b32"; CREME="e3d3a9"; BOIS_D="795541"; MIEL="b49663"; LIN="d1b695"; OCRE="b79c62"; ARDOISE="53636b"; PIERRE="b3a58e"
PAV=("a99c8b","b3a38c","c7b5a2","baae9b")
LAMES=("b09f7c","c1b090","ac9a79","b4a17e")
PALETTE=Palette(BOIS_D,MIEL,INDIGO,OCRE,ROUGE,CREME)
LOGIS=Palette("725b42","b39b74","818966","b29b6b","b28b75","e1cfad")


def pion(m,mode,col):
    if mode%3==0:pts=[(0,.045),(.025,.055),(.06,.040),(.135,.025),(.16,.047),(.19,.035)]
    elif mode%3==1:pts=[(0,.05),(.026,.06),(.07,.041),(.13,.043),(.19,.055),(.22,.047)]
    else:pts=[(0,.047),(.025,.055),(.06,.047),(.16,.028),(.19,.045),(.23,.015)]
    tour(m,(0,0,0),pts,col,BOIS,10 if mode==1 else 14,boucher=True,nuance=.025)
    if mode==1:m.taille_douce((0,.235,0),(.085,.035,.085),col,BOIS,coupe=.012)

def plateau(m,mode):
    m.taille_douce((0,.032,0),(.84,.064,.84),NOIX,BOIS,coupe=.024)
    if mode==0:
        for i in range(6):
            for j in range(6):
                x=(i-2.5)*.117;z=(j-2.5)*.117
                m.bloc((x,.069,z),(.115,.012,.115),(CREME,INDIGO)[(i+j)%2],BOIS)
        for j in (-2,2):
            for i in range(6):
                if (i+j)%3==0:continue
                with m.repere((i-2.5)*.117,.074,j*.117):pion(m,i%3,CREME if j==2 else ROUGE)
    elif mode==1:
        # Round track with radial carved marks rather than copying the grid.
        for q in range(12):
            a=q*tau/12
            with m.repere(.28*cos(a),.070,.28*sin(a),a):m.taille_douce((0,0,0),(.11,.030,.12),(CREME,INDIGO,ROUGE)[q%3],BOIS,coupe=.018)
        m.couronne(0,.073,0,.18,.012,OCRE,BOIS,24)
        for q in (0,3,5,8):
            a=q*tau/12
            with m.repere(.28*cos(a),.083,.28*sin(a)):pion(m,q%3,CREME if q%2 else ROUGE)
    else:
        for i in range(5):
            for j in range(4):
                x=(i-2)*.14;z=(j-1.5)*.16
                m.fut((x,.063,z),(x,.078,z),.045,.045,OCRE,BOIS,12)
                if (i+2*j)%3==0:m.fut((x,.078,z),(x,.13+(i%2)*.03,z),.036,.025,(INDIGO,ROUGE,CREME)[j%3],BOIS,10)
        for i in (-1,1):m.taille_douce((i*.32,.0785,0),(.055,.033,.55),ROUGE,BOIS,coupe=.019)

def plateau_atelier(m,mode):
    with m.repere(0,-.008,0):plateau(m,mode)

def table_jeu(m,mode):
    if mode==1:
        for x in (-.61,.61):
            for z in (-.35,.35):m.poutre((x,-.010,z),(x*.88,.82,z*.9),.13,BOIS_D,BOIS)
    elif mode==2:
        for x in (-.61,.61):m.taille_douce((x,.40,0),(.17,.8,1.05),NOIX,BOIS,coupe=.045)
        m.taille_douce((0,.17,0),(1.32,.14,.21),BOIS_D,BOIS,coupe=.035)
    else:
        m.taille_douce((0,.07,0),(.88,.14,.72),NOIX,BOIS,coupe=.05)
        tour(m,(0,.14,0),[(0,.22),(.17,.21),(.39,.14),(.62,.27),(.67,.27)],NOIX,BOIS,12,boucher=True,nuance=.02)
    m.taille_douce((0,.85,0),(1.67,.16,1.18),MIEL,BOIS,coupe=.075)
    with m.repere(0,.928,0):plateau(m,mode)
    for x in (-.57,.57):m.taille_douce((x,.945,-.40),(.35,.03,.20),LIN,ÉTOFFE,coupe=.025)

def siège(m,mode):
    for x in (-.28,.28):
        for z in (-.23,.23):m.poutre((x,-.010,z),(x*.88,.47,z*.88),.083,BOIS_D,BOIS)
    m.taille_douce((0,.49,0),(.69,.12,.58),MIEL,BOIS,coupe=.045)
    m.taille_douce((0,.565,0),(.58,.07,.50),(INDIGO,ROUGE,LIN)[mode%3],ÉTOFFE,coupe=.045)
    if mode%3!=2:
        for x in (-.29,.29):m.poutre((x,.47,-.25),(x,1.04,-.25),.075,BOIS_D,BOIS)
        m.taille_douce((0,.95,-.25),(.62,.19,.09),INDIGO if mode==0 else ROUGE,BOIS,coupe=.035)

def etal(m,mode):
    m.taille_douce((0,.48,0),(2.20,.96,.75),NOIX,BOIS,coupe=.055)
    for j in range(3):
        x=(j-1)*.65;cadre(m,x,.49,.39,.56,.67,.05,MIEL,profondeur=.031)
        losange(m,x,.50,.373,.105,.15,OCRE,BOIS,.028)
    m.taille_douce((0,1.00,0),(2.31,.15,.86),MIEL,BOIS,coupe=.04)
    for j in range(2):
        with m.repere((j-.5)*1.03,1.073,0):plateau(m,(j+mode)%3)

def étagère(m,mode):
    for x in (-1.0,1.0):m.taille_douce((x,1.00,0),(.12,2.0,.62),NOIX,BOIS,coupe=.025)
    m.taille_douce((0,1.0,-.27),(2.06,2.00,.09),BOIS_D,BOIS,coupe=.025)
    for y in (.16,.75,1.35,1.96):m.taille_douce((0,y,0),(2.08,.085,.66),MIEL,BOIS,coupe=.025)
    for i in range(3):
        for j in range(3):
            x=(j-1)*.64;y=(.2005,.7905,1.3905)[i]
            m.taille_douce((x,y+.10,0),(.50,.20,.43),(INDIGO,ROUGE,BOIS_D)[(i+j+mode)%3],BOIS,coupe=.035)
            m.taille_douce((x,y+.21,0),(.54,.075,.46),MIEL,BOIS,coupe=.025)
            losange(m,x,y+.10,.213,.08,.08,CREME,BOIS,.01)
    m.taille_douce((0,2.08,0),(2.15,.135,.69),NOIX,BOIS,coupe=.045)

def panneau(m,mode):
    m.taille_douce((0,0,-.045),(1.75,1.06,.12),NOIX,BOIS,coupe=.04)
    cadre(m,0,0,.031,1.64,.95,.045,MIEL,profondeur=.033)
    for i in range(5):
        for j in range(3):
            x=(i-2)*.28;y=(j-1)*.23
            m.taille_douce((x,y,.046),(.26,.21,.066),(INDIGO,ROUGE,CREME)[(i+j+mode)%3],BOIS,coupe=.014)
            if (i+j)%3==0:
                losange(m,x,y,.077,.07,.08,OCRE,BOIS,.012)

def repas(m,mode):
    with m.repere(0,-.010,0):repas_pose(m,mode)

def repas_pose(m,mode):
    for x in (-.21,.21):
        with m.repere(x,0,0):tour(m,(0,0,0),[(0,.095),(.03,.13),(.13,.15),(.14,.125),(.035,.06)],CREME,ÉMAIL,18,boucher=False,nuance=.025)
    m.taille_douce((0,.03,.20),(.34,.055,.20),LIN,ÉTOFFE,coupe=.028)
    with m.repere(0,0,-.20):tour(m,(0,0,0),[(0,.08),(.03,.11),(.17,.085),(.18,.064),(.05,.05)],INDIGO,ÉMAIL,16,boucher=False,nuance=.02)

def construit():
    d=Interieur(100079,"Maison des plateaux du soir","Porte des plateaux du soir",SEUIL,DEHORS,ambiance="auberge",recul=2.40)
    d.plan.update(court="Plateaux du soir",superpose=True,largeur_entree=.88,largeur_sortie=.88,portee=3.5,accueil=1.71,regard=-.19,orientation_accueil=-1.52,
        eclairage={"fond":"dec7aa","ambiant":"e9d8bd","energie":.34,"brume":"d2bda5","densite":.0022,"lueur":.33},
        axe=[[0,0],[0,-1.71],[0,-3.15],[-7.05,-3.15],[-7.05,-5.40]],
        parcours=[[0,-3.15,0],[2.30,-3.15,0],[2.30,-7.12,0],[-1.90,-7.12,0],[2.30,-7.12,0],[2.30,-3.15,0],[0,-3.15,0],[-7.05,-3.15,0],[-7.05,-5.40,0],[-6.05,-5.40,0],[1.45,-5.40,H0],[2.35,-5.40,H0],[2.35,-3.46,H0],
           [0,-3.46,H0],[-4.7,-3.46,H0],[0,-3.46,H0],[2.35,-3.46,H0],[2.35,-5.40,H0],[1.45,-5.40,H0],[-6.05,-5.40,0],[-7.05,-5.40,0],[-7.05,-3.15,0],[0,-3.15,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.77,.55),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-5.3,1.85,1.55,1.58,"jour","JeuxF"+str(niveau)+"A",INDIGO),Baie(5.3,1.85,1.55,1.58,"jour","JeuxF"+str(niveau)+"B",INDIGO)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=INDIGO))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","JeuxF"+str(niveau)+"C",INDIGO))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("e5d2af","ded0b8")[niveau],bois=INDIGO,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("cfbfa7","d5ccb2")[niveau],bois=BOIS_D,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("d2bd9e","e2d5b9")[niveau],bois=INDIGO,lambris=.80)
    hx0,hx1,hz0,hz1=-6.75,1.45,-6.65,-4.15
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(3.0,.38),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=BOIS_D,portee=1.92,aisseliers=False)
    escalier(d,-6.05,hx1,-5.40,1.56,H0,n=26,ouvert=False,retour=None,couleur=INDIGO)
    g=d.lot("GardeJeux","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=INDIGO,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=INDIGO,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=BOIS_D,portee=1.8,aisseliers=True)
    # Raccords visuels uniquement : aucun changement de l'Appuis ni du plan.
    # Les bords de dalle et toiture sont entre mur existant et tranche ancienne.
    for niveau in (H0,H0+H):
        toiture=niveau>H0
        lot=d.lot("Solives","Charpente") if toiture else d.lot("Sols")
        bas=niveau-(.191 if toiture else .307)
        dessus=niveau-(.031 if toiture else .004)
        z0=r-.023 if toiture else r-.006
        z1=ZF-.13+.018 if toiture else .025-.007
        for s in (-1,1):
            lot.bloc((s*(X-.124),(bas+dessus)/2,(z0+z1)/2),(.072,dessus-bas,z1-z0),BOIS_D,BOIS)
        if toiture:
            # Légers décalages de hauteur, profondeur aux angles pour éviter coplanarité.
            for zz in (r-.0105,ZF-.12-.0105):
                lot.bloc((0,(bas+dessus)/2+.003,zz),(2*f-.004,dessus-bas,.066),BOIS_D,BOIS)








    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Three visibly different board types and varied seat designs.
    for mode,x,z in [(0,-4.85,-1.63),(1,3.98,-1.63),(2,5.48,-4.32)]:
        serie("TableJeu"+str(mode),table_jeu,mode,x,z,0,1.69,1.20,1.23)
        for i,dx in enumerate((-1.25,1.25)):
            serie("SiegeJeu"+str((mode+i)%3),siège,(mode+i)%3,x+dx,z,0,.70,.60,1.08,-pi/2 if i==0 else pi/2)
    serie("EtalJeu",etal,0,4.32,-7.12,0,2.34,.88,1.40)
    serie("EtagereJeu0",étagère,0,6.6,-7.24,0,2.18,.70,2.16)
    meuble(Meuble("banc","coffre_siege",1.85,.61,.56,79001,PALETTE),-2.8,-3.96,0)
    meuble(Meuble("table","treteaux",1.85,.82,.92,79002,PALETTE),-3.4,-7.12,0)
    d.serie("PlateauJeu2",(-3.4,.926,-7.12),0,plateau_atelier,2)
    serie("EtagereJeu1",étagère,1,-6.10,-7.18,0,2.18,.70,2.16)
    # Upper logis and private game table, not a duplicated showroom.
    meuble(Meuble("lit","alcove",1.62,2.10,1.45,79003,LOGIS),-5.3,-1.52,H0,pi/2)
    meuble(Meuble("rangement","coffre",1.33,.68,.67,79004,LOGIS),-3.2,-1.25,H0)
    meuble(Meuble("rangement","commode",1.68,.64,1.10,79005,LOGIS),-7.15,-3.0,H0,-pi/2)
    meuble(Meuble("table","pied_central",1.48,1.13,.89,79006,LOGIS),-.55,-1.5,H0)
    d.serie("RepasJeu",(-.55,H0+.896,-1.5),0,repas,0)
    meuble(Meuble("banc","coffre_siege",1.60,.58,.55,79007,LOGIS),-.55,-2.62,H0)
    serie("TableJeu2",table_jeu,2,4.58,-1.63,H0,1.69,1.20,1.23)
    serie("SiegeJeu1",siège,1,3.32,-1.63,H0,.70,.60,1.08,-pi/2)
    serie("SiegeJeu2",siège,2,5.83,-1.63,H0,.70,.60,1.08,pi/2)
    meuble(Meuble("banc","dossier",1.75,.61,1.05,79008,LOGIS),6.85,-4.68,H0,pi/2)
    serie("EtagereJeu2",étagère,2,5.8,-7.24,H0,2.18,.70,2.16)
    for y,x,z,a,k,hy in [(0,-.24,-4.32,0,0,1.4),(0,-7.78,-1.7,-pi/2,1,1.63),(0,7.78,-2.0,pi/2,2,1.64),(0,-.75,-7.72,0,2,1.65),
              (H0,-7.78,-1.55,-pi/2,1,1.61),(H0,-7.78,-3.7,-pi/2,2,1.58),(H0,7.78,-3.2,pi/2,1,1.62),(H0,-2.2,-7.72,0,0,1.62)]:
        d.serie("PanneauJeu"+str(k),(x,y+hy,z),a,panneau,k)
        # Blocs de fixation cachés derrière les cadres, spécifiques au mur ou flanc.
        portee=.230 if (x==-.24 and z==-4.32) else (.070289 if abs(x)>7 else .067)
        fixe=d.lot("DecorJeu","Ornements")
        with fixe.repere(x,y+hy,z,a):
            fixe.bloc((0,0,-.105-portee/2),(.37,.37,portee+.012),NOIX,BOIS)
    t=d.lot("DecorJeu","Ornements")
    for j in range(9):
        for e in (-1,1):
            with t.repere(e*.69,.018,-1.28-j*.20,e*pi/4):t.bloc((0,0,0),(.12,.020,.20),INDIGO if j%2 else ROUGE,GRÈS)
    t.taille_douce((-5.1,H0+.015,-3.1),(1.65,.026,.61),INDIGO,ÉTOFFE,coupe=.015)
    for x in (-5.76,-5.49,-5.22,-4.95,-4.68,-4.41):t.bloc((x,H0+.034,-3.33),(.14,.012,.12),CREME,ÉTOFFE)
    for y,h,locs in [(0,H0,[(-4.85,-1.63),(3.98,-1.63),(5.48,-4.32),(4.32,-7.12),(-3.4,-7.12),(-2.8,-3.96)]),
             (H0,H,[(-5.3,-1.52),(-.55,-1.5),(4.58,-1.63),(5.8,-7.24),(-4.0,-7.3)])]:
        for x,z in locs:
            h0=y+h-.66;d.serie("LanterneJeuH" if y else "LanterneJeuB",(x,h0,z),0,lanterne,.38,.474 if y else .46,teinte="f7e1bf");d.lumiere((x,h0-.239,z),"f7e1bf",5.2,2.4,.16)
    for y in (0,H0):
        for x in (-5.3,5.3):d.lumiere((x,y+2.10,-.62),"f5e2be",4.0,.95)
    stations=[("Seuil",0,-1.71,0),("Damier",-4.85,-2.76,0),("Ronde",3.98,-2.75,0),("Pions",5.48,-5.46,0),("Étal",4.32,-6.04,0),("Boîtes",7.05,-5.24,0),("Atelier",-1.90,-7.12,0),("Volée",-7.05,-5.40,0),
        ("Palier",2.35,-5.4,H0),("Logis",-5.32,-3.04,H0),("Repas",-.55,-3.33,H0),("Jeu privé",4.58,-2.80,H0),("Réserve",4.80,-5.40,H0),("Coffre",-3.2,-2.12,H0)]
    targets=[(3.98,1.02,-1.63),(-4.85,.99,-1.63),(3.98,.99,-1.63),(5.48,.99,-4.32),(4.32,1.18,-7.12),(6.6,1.2,-7.24),(-3.4,1.06,-7.12),(-2.0,2.2,-5.40),(-.55,H0+1.04,-1.50),(-5.30,H0+.87,-1.52),(-.55,H0+.98,-1.50),(4.58,H0+.99,-1.63),(5.8,H0+1.2,-7.24),(-3.20,H0+.55,-1.25)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y);d.vue(("arrivee","damier","ronde","pions","etal","boites","atelier","escalier","palier","logis","repas","jeu-prive","reserve","coffre")[k],(x,y+1.67,z),targets[k],70 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100079 and len(p["volees"])==1 and len(p["vues"])==14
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
