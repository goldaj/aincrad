"""E00104 : atelier de panneaux d’émaux sertis, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00104.py -- RACINE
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
CLE="e00104"; SCENE="EmauxE00104"
L,D=19.182223160,8.350896790
H0,H=4.702407902,3.628005104
SEUIL=(3199.595562897,1247.087709961)
DEHORS=(.355759500,-.934577540); DOOR_W,DOOR_H=2.605277905,3.198710609
X=L/2-.18; ZF=-.125; ZR=-D+.18
BLEU="526e79"; VERT="71876b"; NOIX="574437"; CREME="e3d8b8"; BOIS_D="7e624a"; MIEL="b59b73"; LIN="d1b695"; OCRE="b79c62"; CUIVRE="a96e50"; PIERRE="b3a58e"
PAV=("a5aca4","b5b6a7","b0ada0","c3beb0")
LAMES=("b09f7c","c1b090","ac9a79","b4a17e")
PALETTE=Palette(BOIS_D,MIEL,BLEU,OCRE,VERT,CREME)
LOGIS=Palette("725b42","b39b74","818966","b29b6b","b28b75","e1cfad")


def panneau(m,mode):
    # Opaque enamel work samples in metal-set frames, not faux window material.
    # Three silhouettes and different layouts, actual raised lead lines and pieces.
    col=("587f84","a86d55","b0a65e","688767","997f85","d5c39c")
    if mode==0:
        m.taille_douce((0,0,-.045),(1.54,1.56,.14),NOIX,BOIS,coupe=.06)
        cercle(m,(0,0,.048),(1,0,0),(0,1,0),.67,.045,NOIX,BOIS,32)
        for i in range(12):
            a=i*tau/12+.025;b=(i+1)*tau/12-.025
            m.face([(.20*cos(a),.20*sin(a),.074),(.65*cos(a),.65*sin(a),.074),(.65*cos(b),.65*sin(b),.074),(.20*cos(b),.20*sin(b),.074)],col[i%6],ÉMAIL)
            m.courbe([(.20*cos(a),.20*sin(a),.088),(.65*cos(a),.65*sin(a),.088)],.018,NOIX,BOIS,6)
        cercle(m,(0,0,.094),(1,0,0),(0,1,0),.198,.024,NOIX,BOIS,24)
        m.boule((0,0,.09),(.17,.17,.035),OCRE,ÉMAIL,16,8)
    elif mode==1:
        m.taille_douce((0,-.03,-.045),(1.5,1.62,.14),NOIX,BOIS,coupe=.055)
        cadre(m,0,-.03,.04,1.42,1.54,.06,NOIX,profondeur=.033)
        for j in range(4):
            y=-.60+j*.35
            for i in range(3):
                x=(i-1)*.43
                m.taille_douce((x,y,.045),(.40,.32,.045),col[(i+2*j)%6],ÉMAIL,coupe=.018)
                if (i+j)%2==0:losange(m,x,y,.083,.12,.12,CREME,ÉMAIL,.014)
        for x in (-.215,.215):m.taille_douce((x,-.06,.08),(.024,1.46,.035),NOIX,BOIS,coupe=.008)
    else:
        # Vertical arches with scalloped fields, raised metal leads, geometric motifs.
        m.taille_douce((0,-.05,-.045),(1.55,1.57,.14),NOIX,BOIS,coupe=.055)
        cadre(m,0,-.05,.04,1.46,1.48,.06,NOIX,profondeur=.033)
        for i in range(3):
            x=(i-1)*.43
            for j in range(3):
                y=-.53+j*.36
                m.face([(x-.20,y-.16,.075),(x+.20,y-.16,.075),(x+.20,y+.02,.075),(x,y+.16,.075),(x-.20,y+.02,.075)],col[(2*i+j+1)%6],ÉMAIL)
                m.courbe([(x-.20,y+.02,.099),(x,y+.16,.099),(x+.20,y+.02,.099)],.018,NOIX,BOIS,6)
            m.courbe([(x-.20,-.68,.082),(x-.20,.63,.082)],.018,NOIX,BOIS,6)
        m.taille_douce((0,.63,.08),(1.34,.07,.07),OCRE,BOIS,coupe=.018)

def chevalet(m,mode):
    # A-frame, high vivid panel, stable legs.
    for x in (-.67,.67):
        m.poutre((x,.025,.42),(x*.8,1.87,-.08),.11,BOIS_D,BOIS)
        m.poutre((x,.025,-.47),(x*.8,1.87,-.08),.11,BOIS_D,BOIS)
    m.taille_douce((0,.65,.16),(1.56,.13,.32),MIEL,BOIS,coupe=.035)
    m.taille_douce((0,1.78,-.08),(1.43,.14,.16),NOIX,BOIS,coupe=.035)
    with m.repere(0,1.45,.20):panneau(m,mode)

def échantillon(m,mode):
    # Small mounted enamel tiles, different profiles and palettes.
    col=("587f84","a86d55","b0a65e","688767","997f85","d5c39c")
    if mode%3==0:
        m.taille_douce((0,.022,0),(.31,.044,.27),NOIX,BOIS,coupe=.014)
        m.taille_douce((0,.055,0),(.267,.028,.226),col[mode%6],ÉMAIL,coupe=.016)
    elif mode%3==1:
        m.fut((0,.00,0),(0,.050,0),.16,.16,NOIX,BOIS,16)
        m.fut((0,.050,0),(0,.079,0),.126,.125,col[mode%6],ÉMAIL,16)
    else:
        m.face([(-.15,.050,-.11),(.16,.050,-.10),(.10,.05,.15),(-.08,.050,.15)],col[mode%6],ÉMAIL)
        m.courbe([(-.15,.06,-.11),(.16,.06,-.10),(.10,.06,.15),(-.08,.06,.15),(-.15,.06,-.11)],.014,NOIX,BOIS,6)

def table_sertir(m,mode):
    for x in (-.93,.93):
        for z in (-.36,.36):m.poutre((x,.02,z),(x,.83,z),.13,BOIS_D,BOIS)
    m.taille_douce((0,.89,0),(2.43,.15,1.03),MIEL,BOIS,coupe=.045)
    m.taille_douce((-.44,.981,0),(1.17,.052,.77),NOIX,BOIS,coupe=.045)
    for j in range(2):
        for i in range(3):
            with m.repere(-.78+i*.33,1.011,-.18+j*.32):échantillon(m,(i+j+mode)%6)
    for i in range(3):
        x=.39+i*.24
        m.poutre((x,.98,-.25),(x+.06,.98,.18),.032,NOIX,BOIS)
    m.taille_douce((.58,1.02,.29),(.34,.14,.16),BOIS_D,BOIS,coupe=.022)
    m.taille_douce((.57,.972,.10),(.53,.022,.28),LIN,ÉTOFFE,coupe=.022)

def armoire(m,mode):
    m.taille_douce((0,1.04,-.30),(2.24,2.08,.10),NOIX,BOIS,coupe=.025)
    for x in (-1.07,1.07):m.taille_douce((x,1.04,0),(.12,2.08,.66),BOIS_D,BOIS,coupe=.025)
    for y in (.16,.81,1.47,2.06):m.taille_douce((0,y,0),(2.23,.085,.73),MIEL,BOIS,coupe=.025)
    for j in range(3):
        for i in range(4):
            x=(i-1.5)*.51;y=.22+j*.65
            m.taille_douce((x,y+.14,0),(.43,.28,.52),(BLEU,VERT,BOIS_D)[(i+j+mode)%3],BOIS,coupe=.025)
            m.taille_douce((x,y+.31,0),(.46,.065,.54),MIEL,BOIS,coupe=.025)
            losange(m,x,y+.14,.267,.07,.08,CREME,BOIS,.01)
    m.taille_douce((0,2.17,0),(2.30,.14,.75),NOIX,BOIS,coupe=.035)

def repoussoir(m,mode):
    m.taille_douce((0,.09,0),(1.52,.18,.69),NOIX,BOIS,coupe=.055)
    for x in (-.72,.72):m.taille_douce((x,.72,0),(.13,1.30,.62),BOIS_D,BOIS,coupe=.035)
    m.taille_douce((0,.73,-.26),(1.39,.10,.08),NOIX,BOIS,coupe=.025)
    for i in range(3):
        with m.repere((i-1)*.42,.84,.025):
            m.taille_douce((0,0,-.03),(.35,.68,.08),NOIX,BOIS,coupe=.018)
            m.taille_douce((0,0,.025),(.30,.61,.035),(BLEU,VERT,OCRE)[(i+mode)%3],ÉMAIL,coupe=.016)
    m.taille_douce((0,1.25,0),(1.52,.12,.66),MIEL,BOIS,coupe=.035)

def repas(m,mode):
    for x in (-.21,.21):
        with m.repere(x,0,0):tour(m,(0,0,0),[(0,.095),(.03,.13),(.13,.15),(.14,.125),(.035,.06)],CREME,ÉMAIL,18,boucher=False,nuance=.025)
    m.taille_douce((0,.03,.20),(.34,.055,.20),LIN,ÉTOFFE,coupe=.028)
    with m.repere(0,0,-.20):tour(m,(0,0,0),[(0,.08),(.03,.11),(.17,.085),(.18,.064),(.05,.05)],BLEU,ÉMAIL,16,boucher=False,nuance=.02)

def construit():
    d=Interieur(100104,"Atelier des émaux de lumière","Porte des émaux de lumière",SEUIL,DEHORS,ambiance="boutique",recul=2.40)
    d.plan.update(court="Émaux de lumière",superpose=True,largeur_entree=.95,largeur_sortie=.95,portee=3.5,accueil=1.80,regard=-.085,orientation_accueil=-1.52,
        eclairage={"fond":"c8d6cf","ambiant":"e1e9d8","energie":.34,"brume":"d0d9ce","densite":.0022,"lueur":.33},
        axe=[[0,0],[0,-1.80],[0,-2.65],[-8.75,-2.65],[-8.75,-5.60]],
        parcours=[[0,-2.65,0],[-8.75,-2.65,0],[-8.75,-5.60,0],[-7.10,-5.60,0],[1.55,-5.60,H0],[2.55,-5.60,H0],[2.55,-3.60,H0],
           [0,-3.60,H0],[-6.0,-3.60,H0],[0,-3.60,H0],[2.55,-3.60,H0],[2.55,-5.60,H0],[1.55,-5.60,H0],[-7.10,-5.60,0],[-8.75,-5.60,0],[-8.75,-2.65,0],[0,-2.65,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.78,.57),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-5.8,2.10,1.55,1.58,"jour","EmailF"+str(niveau)+"A",BLEU),Baie(5.8,2.10,1.55,1.58,"jour","EmailF"+str(niveau)+"B",BLEU)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=BLEU))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","EmailF"+str(niveau)+"C",BLEU))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("d7e2dc","e1d5c1")[niveau],bois=BLEU,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("cbd5ca","d3cab8")[niveau],bois=BOIS_D,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("d7dbc8","e2d5b9")[niveau],bois=BLEU,lambris=.80)
    hx0,hx1,hz0,hz1=-7.85,1.55,-6.85,-4.35
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(3.05,.37),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=BOIS_D,portee=1.92,aisseliers=False)
    escalier(d,-7.10,hx1,-5.60,1.66,H0,n=30,ouvert=False,retour=None,couleur=BLEU)
    g=d.lot("GardeEmaux","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=BLEU,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=BLEU,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=BOIS_D,portee=1.8,aisseliers=True)











    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Gallery facing the center and customers, working samples separate to the rear.
    for i,(x,z) in enumerate([(-6.3,-1.55),(-4.4,-1.55),(-2.40,-1.55),(3.1,-1.55),(5.05,-1.55),(7.0,-1.55)]):serie("ChevaletEmaux"+str(i%3),chevalet,i%3,x,z,0,1.65,1.02,2.29,pi)
    serie("TableEmaux",table_sertir,0,4.35,-4.55,0,2.46,1.05,1.21)
    serie("TableEmaux",table_sertir,0,-4.35,-3.75,0,2.46,1.05,1.21)
    serie("ArmoireEmaux0",armoire,0,7.85,-6.8,0,2.34,.77,2.24)
    serie("ArmoireEmaux1",armoire,1,-3.2,-7.2,0,2.34,.77,2.24)
    serie("RepoussoirEmaux0",repoussoir,0,7.55,-3.95,0,1.57,.72,1.32)
    serie("RepoussoirEmaux1",repoussoir,1,3.8,-7.2,0,1.57,.72,1.32)
    meuble(Meuble("banc","coffre_siege",1.74,.61,.56,104001,PALETTE),-2.0,-3.75,0)
    # Upper studio plus private residence, no extra windows or texture tricks.
    meuble(Meuble("lit","alcove",1.62,2.12,1.48,104002,LOGIS),-6.0,-1.50,H0,pi/2)
    meuble(Meuble("rangement","coffre",1.37,.68,.70,104003,LOGIS),-3.90,-1.26,H0)
    meuble(Meuble("lit","montants",1.04,1.90,1.14,104004,LOGIS),-2.10,-1.55,H0,pi/2)
    meuble(Meuble("rangement","commode",1.65,.64,1.10,104005,LOGIS),-8.25,-2.60,H0,-pi/2)
    meuble(Meuble("table","pied_central",1.60,1.13,.89,104006,LOGIS),.70,-1.52,H0)
    d.serie("RepasEmaux",(.70,H0+.896,-1.52),0,repas,0)
    meuble(Meuble("banc","coffre_siege",1.68,.60,.56,104007,LOGIS),.70,-2.65,H0)
    serie("TableEmaux",table_sertir,0,4.35,-1.40,H0,2.46,1.05,1.21)
    serie("ChevaletEmaux2",chevalet,2,7.05,-1.55,H0,1.65,1.02,2.29,pi)
    serie("ArmoireEmaux0",armoire,0,7.15,-7.28,H0,2.34,.77,2.24)
    serie("RepoussoirEmaux1",repoussoir,1,6.65,-4.65,H0,1.57,.72,1.32)
    meuble(Meuble("banc","dossier",1.84,.62,1.04,104008,LOGIS),5.0,-6.3,H0)
    serie("ChevaletEmaux0",chevalet,0,-5.4,-7.28,H0,1.65,1.02,2.29)
    for y,x,z,a,k,hy in [(0,-.24,-4.53,0,0,1.35),(0,-9.02,-1.85,-pi/2,1,1.65),(0,9.02,-2.95,pi/2,2,1.62),(0,-.3,-7.72,0,2,1.65),
              (H0,-9.02,-1.55,-pi/2,1,1.62),(H0,-9.02,-4.25,-pi/2,2,1.61),(H0,9.02,-3.25,pi/2,1,1.63),(H0,-.2,-7.72,0,0,1.65)]:
        d.serie("PanneauEmaux"+str(k),(x,y+hy,z),a,panneau,k)
    t=d.lot("DecorEmaux","Ornements")
    for j in range(10):
        for e in (-1,1):
            with t.repere(e*.83,.018,-1.28-j*.20,e*pi/4):t.bloc((0,0,0),(.12,.020,.20),BLEU if j%2 else VERT,GRÈS)
    t.taille_douce((-6.15,H0+.015,-3.18),(1.65,.026,.64),BLEU,ÉTOFFE,coupe=.015)
    for x in (-6.81,-6.54,-6.27,-6.00,-5.73,-5.46):t.bloc((x,H0+.034,-3.42),(.14,.012,.12),CREME,ÉTOFFE)
    for y,h,locs in [(0,H0,[(-6.3,-1.55),(-2.4,-1.55),(3.1,-1.55),(7.0,-1.55),(-4.35,-3.75),(4.35,-4.55),(7.85,-6.8),(-3.2,-7.2)]),
             (H0,H,[(-6.0,-1.50),(-2.10,-1.55),(.7,-1.52),(4.35,-1.40),(7.05,-1.55),(7.15,-7.28)])]:
        for x,z in locs:
            h0=y+h-.66;d.serie("LanterneEmauxH" if y else "LanterneEmauxB",(x,h0,z),0,lanterne,.38,.46,teinte="f7e1bf");d.lumiere((x,h0-.239,z),"f7e1bf",5.2,2.4,.16)
    for y in (0,H0):
        for x in (-5.8,5.8):d.lumiere((x,y+2.10,-.62),"f1e4c6",4.0,.95)
    stations=[("Seuil",0,-1.80,0),("Panneaux gauche",-4.4,-2.78,0),("Panneaux droite",5.05,-2.78,0),("Sertissage",-4.35,-2.74,0),("Assemblage",4.35,-3.52,0),("Échantillons",7.55,-2.95,0),("Réserve",7.38,-5.10,0),("Volée",-8.75,-5.60,0),
        ("Palier",2.55,-5.6,H0),("Logis",-6.0,-3.05,H0),("Enfant",-2.10,-2.70,H0),("Repas",.7,-3.45,H0),("Table haute",4.35,-2.55,H0),("Chevalet",7.05,-2.78,H0),("Réserve haute",8.40,-5.30,H0),("Coffre",-3.90,-2.12,H0)]
    targets=[(3.1,1.55,-1.55),(-4.4,1.45,-1.55),(5.05,1.45,-1.55),(-4.35,.95,-3.75),(4.35,.95,-4.55),(7.55,.80,-3.95),(7.85,1.20,-6.8),(-2.0,2.2,-5.60),(.7,H0+1.04,-1.52),(-6.0,H0+.87,-1.50),(-2.10,H0+.8,-1.55),(.7,H0+.98,-1.52),(4.35,H0+.95,-1.40),(7.05,H0+1.45,-1.55),(7.15,H0+1.20,-7.28),(-3.90,H0+.55,-1.26)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y);d.vue(("arrivee","panneaux-g","panneaux-d","sertissage","assemblage","echantillons","reserve","escalier","palier","logis","enfant","repas","table-haute","chevalet","reserve-haute","coffre")[k],(x,y+1.67,z),targets[k],70 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100104 and len(p["volees"])==1 and len(p["vues"])==16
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
