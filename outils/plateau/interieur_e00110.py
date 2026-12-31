"""E00110 : maison collective de repos, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00110.py -- RACINE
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
CLE="e00110"; SCENE="ReposE00110"
L,D=23.499378176,11.034483134
H0,H=4.066293611,3.302735213
SEUIL=(2638.329664459,1259.657932739)
DEHORS=(-.364389210,.931246747); DOOR_W,DOOR_H=3.191622276,2.911929246
X=L/2-.18; ZF=-.125; ZR=-D+.18
BLEU="637b7c"; VERT="7f9374"; NOIX="574437"; CREME="e3d8b8"; BOIS_D="7e624a"; MIEL="b59b73"; LIN="d1b695"; OCRE="b79c62"; CUIVRE="a96e50"; PIERRE="b3a58e"
PAV=("b1bbb0","c0c6b7","b0ada0","c3beb0")
LAMES=("b09f7c","c1b090","ac9a79","b4a17e")
PALETTE=Palette(BOIS_D,MIEL,BLEU,OCRE,VERT,CREME)
LOGIS=Palette("725b42","b39b74","818966","b29b6b","b28b75","e1cfad")


def couche(m,mode):
    # Day rest furniture, distinct from dormitory bunk beds.
    for x in (-.43,.43):
        for z in (-.90,.90):m.poutre((x,.025,z),(x*.95,.48,z*.96),.12,BOIS_D,BOIS)
    m.taille_douce((0,.47,0),(1.17,.16,2.14),NOIX,BOIS,coupe=.055)
    m.taille_douce((0,.59,0),(1.09,.12,2.03),CREME,ÉTOFFE,coupe=.055)
    if mode==0:
        m.taille_douce((0,.69,-.70),(.88,.16,.44),LIN,ÉTOFFE,coupe=.072)
        m.taille_douce((0,.673,.34),(1.03,.095,1.03),BLEU,ÉTOFFE,coupe=.042)
        for x in (-.40,.40):m.courbe([(x,.72,-.06),(x,.721,.37),(x,.721,.78)],.009,CREME,ÉTOFFE,6)
        m.taille_douce((0,.89,-.97),(1.12,.43,.13),MIEL,BOIS,coupe=.035)
    else:
        # Inclined upholstered wooden headrest, contiguous to cushion.
        m.poutre((0,.66,-.14),(0,1.06,-.88),.17,LIN,ÉTOFFE,largeur=.98)
        m.poutre((0,.59,-.14),(0,.99,-.92),.10,BOIS_D,BOIS,largeur=1.09)
        m.taille_douce((0,.69,.38),(1.02,.11,.95),VERT,ÉTOFFE,coupe=.052)
        for x in (-.47,.47):
            m.poutre((x,.47,-.88),(x,.84,-.88),.08,BOIS_D,BOIS)
        m.taille_douce((0,1.00,-.98),(.89,.15,.25),CREME,ÉTOFFE,coupe=.054)

def écran(m,mode):
    # Tall semi-private linen screen, two decorative wooden forms.
    for x in (-.77,.77):
        m.taille_douce((x,1.10,0),(.14,2.20,.14),BOIS_D,BOIS,coupe=.035)
        m.taille_douce((x,.07,0),(.30,.14,.56),NOIX,BOIS,coupe=.032)
    m.taille_douce((0,.84,0),(1.47,1.44,.075),CREME if mode==0 else LIN,ÉTOFFE,coupe=.032)
    for j in range(7):m.taille_douce((-.66+j*.22,.84,.05),(.043,1.39,.035),LIN if mode==0 else CREME,ÉTOFFE,coupe=.011)
    m.taille_douce((0,1.54,0),(1.59,.10,.15),VERT,BOIS,coupe=.035)
    if mode==0:
        for x in (-.5,0,.5):m.courbe([(x-.12,1.63,.02),(x,2.08,.02),(x+.12,1.63,.02)],.035,MIEL,BOIS,7)
    else:
        for j in range(5):
            x=(j-2)*.24;m.poutre((x,1.61,0),(x+.12,2.10,0),.035,BOIS_D,BOIS);m.poutre((x+.12,1.61,0),(x,2.1,0),.035,MIEL,BOIS)
    m.taille_douce((0,2.14,0),(1.63,.11,.16),BLEU,BOIS,coupe=.03)

def verseuse(m,mode):
    col=("adb9ae","d1c7af","a1b7ab")[mode%3]
    tour(m,(0,0,0),[(0,.11),(.035,.16),(.25,.19),(.42,.10),(.48,.12),(.48,.09),(.06,.08)],col,ÉMAIL,18,boucher=False,nuance=.025)
    m.courbe([(-.11,.36,0),(-.23,.38,0),(-.29,.22,0),(-.16,.13,0)],.029,col,ÉMAIL,7)

def chevet(m,mode):
    for x in (-.25,.25):
        for z in (-.22,.22):m.poutre((x,.025,z),(x,.67,z),.085,BOIS_D,BOIS)
    m.taille_douce((0,.70,0),(.76,.11,.65),MIEL,BOIS,coupe=.035)
    m.taille_douce((0,.32,0),(.65,.075,.53),BLEU,BOIS,coupe=.025)
    m.taille_douce((0,.405,.02),(.48,.10,.41),CREME,ÉTOFFE,coupe=.03)
    with m.repere(.10,.759,-.05):verseuse(m,mode)
    with m.repere(-.22,.759,.10):tour(m,(0,0,0),[(0,.07),(.025,.10),(.11,.11),(.12,.08),(.03,.055)],BLEU,ÉMAIL,14,boucher=False,nuance=.02)

def banc(m,mode):
    for x in (-.83,.83):
        for z in (-.26,.26):m.poutre((x,.02,z),(x,.49,z),.12,BOIS_D,BOIS)
    m.taille_douce((0,.54,0),(1.88,.15,.65),MIEL,BOIS,coupe=.06)
    for x in (-.58,0,.58):m.taille_douce((x,.64,.0),(.52,.095,.57),(VERT,BLEU,LIN)[mode%3],ÉTOFFE,coupe=.04)
    for x in (-.85,.85):m.poutre((x,.50,-.29),(x,1.13,-.29),.105,BOIS_D,BOIS)
    m.taille_douce((0,1.04,-.30),(1.84,.22,.11),BLEU,BOIS,coupe=.035)
    for x in (-.56,0,.56):losange(m,x,1.05,-.229,.09,.07,CREME,BOIS,.022)

def linge(m,mode):
    for x in (-1.09,1.09):m.taille_douce((x,1.06,0),(.12,2.10,.66),NOIX,BOIS,coupe=.025)
    m.taille_douce((0,1.06,-.29),(2.28,2.11,.10),BLEU,BOIS,coupe=.025)
    for y in (.16,.82,1.48,2.11):m.taille_douce((0,y,0),(2.29,.085,.73),MIEL,BOIS,coupe=.025)
    for j in range(3):
        for i in range(4):
            x=(i-1.5)*.51;y=.22+j*.66
            if (i+j+mode)%4==0:
                with m.repere(x,y,0):verseuse(m,(i+j)%3)
            else:
                for k in range(3):m.taille_douce((x,y+.045+k*.075,0),(.45-.03*k,.075,.51-.025*k),(CREME,LIN,VERT,BLEU)[(i+j+k)%4],ÉTOFFE,coupe=.035)
    m.taille_douce((0,2.18,0),(2.36,.14,.74),NOIX,BOIS,coupe=.035)

def table_eau(m,mode):
    # Drinking/rest table, no prescriptions or treatment simulation.
    for x in (-.91,.91):
        for z in (-.34,.34):m.poutre((x,.018,z),(x,.80,z),.12,BOIS_D,BOIS)
    m.taille_douce((0,.86,0),(2.25,.15,.88),MIEL,BOIS,coupe=.05)
    m.taille_douce((0,.951,0),(1.69,.035,.68),LIN,ÉTOFFE,coupe=.03)
    for j in range(3):
        with m.repere((j-1)*.52,.970,-.06):verseuse(m,j)
    for x in (-.48,0,.48):
        with m.repere(x,.970,.24):tour(m,(0,0,0),[(0,.065),(.027,.11),(.12,.13),(.13,.11),(.03,.055)],BLEU,ÉMAIL,14,boucher=False,nuance=.02)

def panneau(m,mode):
    m.taille_douce((0,0,-.045),(1.81,1.04,.12),NOIX,BOIS,coupe=.04)
    cadre(m,0,0,.031,1.70,.96,.045,MIEL,profondeur=.033)
    m.taille_douce((0,0,.048),(1.54,.81,.039),VERT if mode==0 else BLEU,BOIS,coupe=.022)
    for i in range(5):
        x=(i-2)*.30;m.courbe([(x-.14,-.27,.086),(x,-.01,.095),(x+.14,.26,.095)],.017,CREME,BOIS,6)
        for e in (-1,1):m.boule((x+e*.08,0,.092),(.065,.035,.015),LIN,BOIS,10,5)

def repas(m,mode):
    for x in (-.21,.21):
        with m.repere(x,0,0):tour(m,(0,0,0),[(0,.095),(.03,.13),(.13,.15),(.14,.125),(.035,.06)],CREME,ÉMAIL,18,boucher=False,nuance=.025)
    m.taille_douce((0,.03,.20),(.34,.055,.20),LIN,ÉTOFFE,coupe=.028)
    with m.repere(0,0,-.20):verseuse(m,2)

def construit():
    d=Interieur(100110,"Maison des haltes sereines","Porte des haltes sereines",SEUIL,DEHORS,ambiance="auberge",recul=2.65)
    d.plan.update(court="Haltes sereines",superpose=True,largeur_entree=1.05,largeur_sortie=1.05,portee=3.5,accueil=1.85,regard=-.12,orientation_accueil=-1.52,
        eclairage={"fond":"c8d6cf","ambiant":"e1e9d8","energie":.34,"brume":"d0d9ce","densite":.0022,"lueur":.33},
        axe=[[0,0],[0,-1.85],[0,-3.45],[-10.35,-3.45],[-10.35,-7.45]],
        parcours=[[0,-3.45,0],[-10.35,-3.45,0],[-10.35,-7.45,0],[-9.10,-7.45,0],[-.95,-7.45,H0],[.05,-7.45,H0],[.05,-4.75,H0],
           [0,-4.75,H0],[-7.30,-4.75,H0],[0,-4.75,H0],[.05,-4.75,H0],[.05,-7.45,H0],[-.95,-7.45,H0],[-9.10,-7.45,0],[-10.35,-7.45,0],[-10.35,-3.45,0],[0,-3.45,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.85,.61),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-7.3,2.45,1.55,1.58,"jour","ReposF"+str(niveau)+"A",BLEU),Baie(7.3,2.45,1.55,1.58,"jour","ReposF"+str(niveau)+"B",BLEU)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=BLEU))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","ReposF"+str(niveau)+"C",BLEU))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("e1e6d5","e1dcca")[niveau],bois=BLEU,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("d2decf","d3cab8")[niveau],bois=BOIS_D,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("d7dbc8","e2d5b9")[niveau],bois=BLEU,lambris=.80)
    hx0,hx1,hz0,hz1=-9.85,-.95,-8.70,-6.20
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(3.05,.37),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=BOIS_D,portee=1.92,aisseliers=False)
    escalier(d,-9.10,hx1,-7.45,1.66,H0,n=28,ouvert=False,retour=None,couleur=BLEU)
    g=d.lot("GardeRepos","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=BLEU,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=BLEU,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=BOIS_D,portee=1.8,aisseliers=True)












    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Public welcome opposite chilled rest alcoves. Two kinds of rest couch.
    for mode,x,z,a in [(0,-6.8,-1.6,pi/2),(1,-3.7,-1.6,-pi/2),(0,4.0,-1.6,pi/2),(1,7.0,-1.6,-pi/2),(0,7.2,-4.8,pi/2),(1,7.2,-7.45,pi/2)]:
        serie("CoucheRepos"+str(mode),couche,mode,x,z,0,1.22,2.18,1.22,a)
    serie("BancRepos0",banc,0,-8.60,-1.65,0,1.91,.69,1.15,pi/2)
    serie("BancRepos1",banc,1,1.95,-1.30,0,1.91,.69,1.15,pi)
    serie("BancRepos2",banc,2,-5.7,-4.58,0,1.91,.69,1.15)
    for x,z,a,k in [(-5.3,-1.70,pi/2,0),(5.5,-1.70,pi/2,1),(5.45,-4.80,pi/2,1),(5.45,-7.45,pi/2,0),(8.70,-6.15,0,0)]:serie("EcranRepos"+str(k),écran,k,x,z,0,1.67,.57,2.20,a)
    for i,(x,z) in enumerate([(-6.8,-2.62),(-3.7,-2.62),(4.0,-2.62),(7.0,-2.62),(7.2,-3.72),(7.2,-8.50)]):serie("ChevetRepos"+str(i%2),chevet,i%2,x,z,0,.78,.68,1.30)
    serie("TableEauRepos",table_eau,0,3.8,-4.7,0,2.28,.91,1.48)
    serie("TableEauRepos",table_eau,0,9.25,-9.6,0,2.28,.91,1.48)
    serie("LingeRepos0",linge,0,10.45,-3.6,0,2.4,.74,2.24,pi/2)
    serie("LingeRepos1",linge,1,10.45,-7.4,0,2.4,.74,2.24,pi/2)
    serie("LingeRepos0",linge,0,-5.8,-10.0,0,2.4,.74,2.24)
    meuble(Meuble("table","treteaux",1.90,.83,.94,110001,PALETTE),-2.95,-10.0,0)
    d.serie("RepasRepos",(-2.95,.946,-10.0),0,repas,0)
    # Upstairs: family and clean linen service, calm space without crowding.
    meuble(Meuble("lit","baldaquin",1.68,2.16,2.0,110002,LOGIS),-8.5,-1.55,H0,pi/2)
    meuble(Meuble("rangement","coffre",1.35,.67,.67,110003,LOGIS),-6.40,-1.27,H0)
    meuble(Meuble("lit","montants",1.08,1.91,1.15,110004,LOGIS),-4.52,-1.55,H0,pi/2)
    meuble(Meuble("rangement","commode",1.65,.64,1.10,110005,LOGIS),-10.55,-3.65,H0,-pi/2)
    meuble(Meuble("table","pied_central",1.60,1.13,.89,110006,LOGIS),-1.30,-1.65,H0)
    d.serie("RepasRepos",(-1.30,H0+.896,-1.65),0,repas,0)
    meuble(Meuble("banc","coffre_siege",1.68,.60,.56,110007,LOGIS),-1.30,-2.85,H0)
    serie("EcranRepos1",écran,1,-3.04,-3.12,H0,1.67,.57,2.20,pi/2)
    serie("BancRepos0",banc,0,3.1,-1.55,H0,1.91,.69,1.15,pi)
    serie("TableEauRepos",table_eau,0,5.6,-1.55,H0,2.28,.91,1.48)
    serie("CoucheRepos1",couche,1,8.0,-1.65,H0,1.22,2.18,1.22,pi/2)
    serie("ChevetRepos0",chevet,0,8.0,-2.72,H0,.78,.68,1.30)
    serie("LingeRepos0",linge,0,10.5,-3.55,H0,2.4,.74,2.24,pi/2)
    serie("LingeRepos1",linge,1,9.05,-10.0,H0,2.4,.74,2.24)
    serie("LingeRepos0",linge,0,6.0,-10.0,H0,2.4,.74,2.24)
    serie("BancRepos2",banc,2,6.05,-6.35,H0,1.91,.69,1.15)
    meuble(Meuble("rangement","commode",1.80,.67,1.10,110008,LOGIS),2.1,-9.85,H0)
    for y,x,z,a,k,hy in [(0,-.24,-6.47,0,0,1.4),(0,-11.25,-4.02,-pi/2,1,1.63),(0,11.25,-1.5,pi/2,0,1.64),(0,-1.7,-10.55,0,1,1.65),
              (H0,-11.25,-1.55,-pi/2,1,1.61),(H0,-11.25,-5.50,-pi/2,0,1.58),(H0,11.25,-1.55,pi/2,1,1.62),(H0,-1.6,-10.55,0,0,1.62)]:
        d.serie("PanneauRepos"+str(k),(x,y+hy,z),a,panneau,k)
    t=d.lot("DecorRepos","Ornements")
    for j in range(11):
        for e in (-1,1):
            with t.repere(e*.90,.018,-1.28-j*.20,e*pi/4):t.bloc((0,0,0),(.12,.020,.20),BLEU if j%2 else VERT,GRÈS)
    t.taille_douce((-8.10,H0+.015,-3.20),(1.85,.026,.64),BLEU,ÉTOFFE,coupe=.015)
    for x in (-8.82,-8.53,-8.24,-7.95,-7.66,-7.37):t.bloc((x,H0+.034,-3.46),(.14,.012,.12),CREME,ÉTOFFE)
    for y,h,locs in [(0,H0,[(-6.8,-1.6),(-3.7,-1.6),(4.0,-1.6),(7.0,-1.6),(7.2,-4.8),(7.2,-7.45),(9.25,-9.6),(-5.8,-10.0)]),
             (H0,H,[(-8.5,-1.55),(-4.52,-1.55),(-1.3,-1.65),(5.6,-1.55),(8.0,-1.65),(9.05,-10.0),(6.0,-10.0)])]:
        for x,z in locs:
            h0=y+h-.66;d.serie("LanterneReposH" if y else "LanterneReposB",(x,h0,z),0,lanterne,.38,.46,teinte="f7e1bf");d.lumiere((x,h0-.239,z),"f7e1bf",5.2,2.4,.16)
    for y in (0,H0):
        for x in (-7.3,7.3):d.lumiere((x,y+2.10,-.62),"f1e4c6",4.0,.95)
    stations=[("Seuil",0,-1.85,0),("Repos gauche",-6.8,-3.45,0),("Repos droit",8.40,-3.15,0),("Eau",3.8,-3.65,0),("Alcôve centrale",7.2,-5.9,0),("Linge",8.80,-3.60,0),("Préparation",9.25,-8.45,0),("Volée",-10.35,-7.45,0),
        ("Palier",.05,-7.45,H0),("Logis",-8.5,-2.94,H0),("Enfant",-4.52,-2.74,H0),("Repas",-.02,-1.65,H0),("Eau haute",5.6,-2.72,H0),("Halte privée",8.0,-3.57,H0),("Linge haut",8.60,-7.95,H0),("Coffre",-6.40,-2.12,H0)]
    targets=[(4.0,1.15,-1.60),(-6.8,.82,-1.6),(7.0,.83,-1.6),(3.8,1.16,-4.7),(7.2,.83,-4.8),(10.45,1.23,-3.6),(9.25,1.16,-9.6),(-4.0,2.2,-7.45),(-1.3,H0+1.04,-1.65),(-8.5,H0+.87,-1.55),(-4.52,H0+.8,-1.55),(-1.30,H0+.98,-1.65),(5.6,H0+1.15,-1.55),(8.0,H0+.83,-1.65),(9.05,H0+1.20,-10.0),(-6.40,H0+.55,-1.27)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y);d.vue(("arrivee","repos-g","repos-d","eau","alcove","linge","preparation","escalier","palier","logis","enfant","repas","eau-haute","halte-privee","linge-haut","coffre")[k],(x,y+1.67,z),targets[k],70 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100110 and len(p["volees"])==1 and len(p["vues"])==16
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
