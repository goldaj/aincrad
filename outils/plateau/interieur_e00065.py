"""E00065 : atelier de potier, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00065.py -- RACINE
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
CLE="e00065"; SCENE="PoterieE00065"
L,D=20.652089109,9.666206874
H0,H=4.379335950,3.556995248
SEUIL=(3105.832284546,1227.424857483)
DEHORS=(-.589196358,-.807989884); DOOR_W,DOOR_H=2.804911141,3.136103205
X=L/2-.18; ZF=-.125; ZR=-D+.18
TERRE="b47a56"; ARGILE="c4a48b"; CELADON="748f7d"; CRAIE="e4d8c6"; OCRE="a18a63"; BOIS_D="765e48"; NOIR="473e37"; BRIQUE="985e4d"; LIN="d1b99b"; PIERRE="b7aa92"
PAV=("bda58c","bea98e","c2b49a","a5a18e")
LAMES=("b89b72","bca47d","b79873","ae916d")
PALETTE=Palette(BOIS_D,ARGILE,CELADON,OCRE,TERRE,CRAIE)
LOGIS=Palette("725b42","b39b74","818966","b29b6b","b28b75","e1cfad")


def jarre(m,mode):
    h=(1.03,1.30,1.48)[mode%3];w=(.37,.46,.54)[mode%3];co=(CELADON,TERRE,CRAIE)[mode%3]
    # Profiles distinctly amphora, ovoid, and broad-neck storage jar.
    profils=[[(0,.44),(.07,.55),(.30,.75),(.63,1.0),(.77,.74),(.89,.43),(1.,.50)],[(0,.50),(.08,.72),(.32,1.),(.65,.94),(.86,.64),(1.,.62)],[(0,.65),(.05,.70),(.26,.86),(.64,.90),(.88,.81),(1.,.92)]]
    pts=[(y*h,r*w) for y,r in profils[mode%3]]; pts.extend([(h,.88*pts[-1][1]),(h-.07,.82*pts[-1][1]),(.12,w*.37)])
    tour(m,(0,0,0),pts,co,ÉMAIL if mode!=1 else GRÈS,26,boucher=False,nuance=.025)
    for y,r in [(h*.10,w*.57),(h*.64,w*.94)]:m.couronne(0,y,0,r,.014,BOIS_D if mode==1 else CRAIE,GRÈS,24)
    if mode==0:
        for dx in (-1,1):m.courbe([(dx*w*.44,h*.84,0),(dx*w*.92,h*.76,0),(dx*w*.95,h*.60,0),(dx*w*.75,h*.52,0)],.042,co,ÉMAIL,9)

def echantillons(m,mode):
    # Panel of glaze tests; chips packed loosely on pegs, geometric marks, no text.
    m.taille_douce((0,0,-.045),(1.90,1.14,.11),BOIS_D,BOIS,coupe=.035)
    cadre(m,0,0,.03,1.78,1.02,.04,OCRE,profondeur=.023)
    colors=("748f7d","b4c7ab","bca17e","a45d49","b48b6d","8b9b93","a1baac","d4c7ad","778d83","9e8470","d7b296","a3947f")
    for j in range(3):
        for i in range(4):
            x=(i-1.5)*.39;y=(j-1)*.31;co=colors[(i+4*j+mode)%12]
            m.taille_douce((x,y,.056),(.30,.23,.065),co,ÉMAIL,coupe=.04)
            if (i+j)%3==0:losange(m,x,y,.095,.07,.07,CRAIE,GRÈS,.01)

def tour_potier(m,mode):
    # Broad kicking wheel for large jars, decorative static, no simulation.
    m.taille_douce((0,.11,0),(1.65,.22,1.32),BOIS_D,BOIS,coupe=.055)
    for x in (-.70,.70):
        m.taille_douce((x,.52,0),(.15,.80,1.20),ARGILE,BOIS,coupe=.045)
    m.fut((0,.18,0),(0,.32,0),.57,.57,NOIR,BOIS,24)
    m.fut((0,.28,0),(0,.90,0),.10,.10,OCRE,BOIS,12)
    m.fut((0,.86,0),(0,.94,0),.69,.67,NOIR,BOIS,28)
    tour(m,(0,.94,0),[(0,.30),(.07,.43),(.23,.44),(.40,.35),(.55,.21),(.63,.24),(.63,.20),(.10,.19)],ARGILE,GRÈS,24,boucher=False,nuance=.03)
    m.couronne(0,1.03,0,.36,.016,TERRE,GRÈS,24)
    m.couronne(0,1.22,0,.40,.015,TERRE,GRÈS,24)
    m.taille_douce((0,.48,-.59),(1.32,.11,.14),BOIS_D,BOIS,coupe=.025)

def four(m,mode):
    # Masonry kiln, closed rear, open refractory aperture via true discrete arch.
    m.taille_douce((0,.14,0),(2.72,.28,1.83),NOIR,GRÈS,coupe=.075)
    # Back and sides; central opening front remains physically clear.
    m.taille_douce((0,1.14,-.67),(2.43,1.76,.28),BRIQUE,GRÈS,coupe=.055)
    for sx in (-1,1):
        m.taille_douce((sx*1.03,1.03,.04),(.46,1.51,1.39),BRIQUE,GRÈS,coupe=.065)
        for k in range(5):
            m.taille_douce((sx*.97,.39+k*.255,.79),(.50,.236,.13),(TERRE,BRIQUE,ARGILE)[k%3],GRÈS,coupe=.028)
    for i in range(11):
        a=(i+.5)*pi/11
        with m.repere(.93*cos(a),1.40+.93*sin(a),.78):
            # beveled voussoirs follow arc (orientation in XY via manual coordinates)
            m.poutre((-.155*sin(a),.155*cos(a),0),(.155*sin(a),-.155*cos(a),0),.34,(TERRE,BRIQUE,ARGILE)[i%3],GRÈS)
    # Low cap supported behind arch, flue clearly joined.
    m.taille_douce((0,2.38,-.04),(2.45,.31,1.45),BRIQUE,GRÈS,coupe=.085)
    m.taille_douce((0,2.70,-.34),(.69,.46,.64),BRIQUE,GRÈS,coupe=.04)
    m.taille_douce((0,2.95,-.34),(.84,.14,.76),NOIR,GRÈS,coupe=.03)
    m.taille_douce((0,.27,.15),(1.40,.11,1.16),NOIR,GRÈS,coupe=.035)
    for i,(x,z) in enumerate([(-.43,.47),(.11,.29),(.37,.45),(-.20,.04)]):
        m.taille_douce((x,.36,z),(.23+.04*i,.12,.19),("47352b","6d4332","725040","3e3029")[i],GRÈS,coupe=.035)
        if i%2: m.taille_douce((x+.05,.42,z),(.09,.033,.08),"a85a37",PLEIN,coupe=.016)

def rack(m,mode):
    for x in (-1.32,1.32):
        for z in (-.33,.33):m.poutre((x,.015,z),(x,2.05,z),.12,BOIS_D,BOIS)
    for y in (.16,.94,1.73):
        m.taille_douce((0,y,0),(2.78,.11,.78),OCRE,BOIS,coupe=.025)
    for i in range(3):
        for j in range(4):
            x=(j-1.5)*.60;y=.22+i*.78
            if (i+j+mode)%5==0:continue
            with m.repere(x,y,0):
                tour(m,(0,0,0),[(0,.13),(.03,.18),(.18,.23),(.36,.20),(.42,.12),(.42,.10),(.09,.08)],(ARGILE,TERRE,CRAIE)[(i+j+mode)%3],GRÈS,18,boucher=False,nuance=.035)
                if i==2:m.couronne(0,.18,0,.225,.011,ARGILE,GRÈS,18)

def table_terre(m,mode):
    for x in (-.82,.82):
        for z in (-.31,.31):m.poutre((x,.015,z),(x,.87,z),.12,BOIS_D,BOIS)
    m.taille_douce((0,.86,0),(2.05,.14,.88),OCRE,BOIS,coupe=.045)
    m.taille_douce((-.55,.95,0),(.65,.035,.68),ARGILE,GRÈS,coupe=.025)
    m.taille_douce((-.50,1.01,0),(.44,.13,.38),TERRE,GRÈS,coupe=.055)
    for i in range(3):m.taille_douce((.19+i*.20,.956,(-1)**i*.10),(.08,.04,.45),BOIS_D,BOIS,coupe=.02)
    with m.repere(.66,.944,-.16):
        tour(m,(0,0,0),[(0,.12),(.03,.18),(.12,.22),(.16,.19),(.16,.16),(.03,.11)],CELADON,ÉMAIL,18,boucher=False,nuance=.03)

def vaisselle(m,mode):
    for i,x in enumerate((-.24,.24)):
        with m.repere(x,0,0):
            tour(m,(0,0,0),[(0,.09),(.03,.12),(.11,.16),(.14,.155),(.14,.13),(.035,.06)],CRAIE,ÉMAIL,18,boucher=False,nuance=.025)
            m.taille_douce((0,.075,0),(.09,.035,.08),OCRE,GRÈS,coupe=.016)
    m.taille_douce((0,.03,-.25),(.32,.055,.20),LIN,ÉTOFFE,coupe=.025)

def construit():
    d=Interieur(100065,"Atelier des grandes jarres","Porte des grandes jarres",SEUIL,DEHORS,ambiance="boutique",recul=2.65)
    d.plan.update(court="Grandes jarres",superpose=True,largeur_entree=.95,largeur_sortie=.95,portee=3.5,accueil=1.85,regard=-0.0987569,orientation_accueil=-1.0032587,
        eclairage={"fond":"dfc2a4","ambiant":"e9d8bd","energie":.34,"brume":"d2bda5","densite":.0022,"lueur":.33},
        axe=[[0,0],[0,-1.85],[0,-3.15],[-9.05,-3.15],[-9.05,-6.30]],
        parcours=[[0,-3.15,0],[-9.05,-3.15,0],[-9.05,-6.30,0],[-7.6,-6.30,0],[.55,-6.30,H0],[1.45,-6.30,H0],[1.45,-4.40,H0],
           [0,-4.40,H0],[-6.3,-4.40,H0],[0,-4.40,H0],[1.45,-4.40,H0],[1.45,-6.30,H0],[.55,-6.30,H0],[-7.6,-6.30,0],[-9.05,-6.30,0],[-9.05,-3.15,0],[0,-3.15,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.91,.73),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-6.5,2.15,1.55,1.58,"jour","PotF"+str(niveau)+"A",CELADON),Baie(6.5,2.15,1.55,1.58,"jour","PotF"+str(niveau)+"B",CELADON)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=CELADON))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","PotF"+str(niveau)+"C",CELADON))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("e0d1b5","e3d8ba")[niveau],bois=CELADON,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("d1bda3","e3d8bc")[niveau],bois=BOIS_D,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("d6c6ab","e3d6c4")[niveau],bois=CELADON,lambris=.80)
    hx0,hx1,hz0,hz1=-8.3,.55,-7.55,-5.05
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(3.15,.42),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=BOIS_D,portee=1.92,aisseliers=False)
    escalier(d,-7.6,hx1,-6.30,1.66,H0,n=28,ouvert=False,retour=None,couleur=CELADON)
    g=d.lot("GardePoterie","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=CELADON,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=CELADON,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=BOIS_D,portee=1.8,aisseliers=True)




    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Showroom, ceramics differ in archaeological silhouette rather than only color.
    for i,(x,z) in enumerate([(-7.3,-1.35),(-5.65,-1.45),(-4.05,-1.33),(-2.40,-1.40),(3.10,-1.30),(4.65,-1.42),(6.1,-1.34)]):
        serie("JarrePoterie"+str(i%3),jarre,i%3,x,z,0,1.15,1.15,1.50,i*.29)
    serie("EtabliTerre",table_terre,0,-5.7,-4.39,0,2.1,.91,1.16)
    serie("TourPoterie",tour_potier,0,5.15,-3.80,0,1.66,1.34,1.64)
    serie("FourPoterie",four,0,8.35,-7.75,0,2.74,1.85,3.06)
    serie("RackPoterie0",rack,0,3.05,-8.63,0,2.83,.81,2.11)
    serie("RackPoterie1",rack,1,8.87,-3.9,0,2.83,.81,2.11,pi/2)
    serie("EtabliTerre",table_terre,0,5.6,-6.98,0,2.1,.91,1.16)
    meuble(Meuble("banc","coffre_siege",1.74,.61,.56,65001,PALETTE),-3.1,-4.52,0)
    for i in range(3):serie("JarrePoterie"+str(i),jarre,i,-6.5+i*1.64,-8.55,0,1.15,1.15,1.50,i*.4)
    # Upper floor family and glaze sample study. Clear north/south circulation.
    meuble(Meuble("lit","baldaquin",1.70,2.20,2.00,65002,LOGIS),-6.65,-1.75,H0,pi/2)
    meuble(Meuble("rangement","coffre",1.28,.68,.67,65003,LOGIS),-4.60,-1.45,H0)
    meuble(Meuble("rangement","commode",1.66,.69,1.12,65004,LOGIS),-8.88,-1.82,H0,-pi/2)
    meuble(Meuble("table","pied_central",1.62,1.15,.88,65005,LOGIS),-1.85,-1.71,H0)
    d.serie("RepasPoterie",(-1.85,H0+.886,-1.71),0,vaisselle,0)
    meuble(Meuble("banc","dossier",1.77,.62,1.05,65006,LOGIS),-1.85,-2.85,H0)
    meuble(Meuble("lit","montants",1.05,1.92,1.15,65007,LOGIS),-3.80,-2.75,H0,pi/2)
    serie("EtabliTerre",table_terre,0,4.0,-2.0,H0,2.1,.91,1.16)
    serie("RackPoterie2",rack,2,8.65,-3.55,H0,2.83,.81,2.11,pi/2)
    serie("RackPoterie0",rack,0,4.2,-8.63,H0,2.83,.81,2.11)
    meuble(Meuble("banc","coffre_siege",1.75,.65,.56,65008,LOGIS),8.65,-6.36,H0,pi/2)
    meuble(Meuble("rangement","commode",1.82,.68,1.09,65009,LOGIS),6.75,-1.45,H0)
    d.serie("RepasPoterie",(6.75,H0+1.096,-1.45),0,vaisselle,1)
    for i,(x,z) in enumerate([(-7.4,-8.74),(-5.6,-8.74),(7.7,-8.74),(9.05,-8.74)]):serie("JarrePoterie"+str(i%3),jarre,i%3,x,z,H0,1.15,1.15,1.50,i*.3)
    for y,x,z,a,k,hy in [(0,-.84,-5.22,0,0,1.36),(0,-9.82,-1.6,-pi/2,1,1.65),(0,-9.82,-4.5,-pi/2,2,1.66),(0,9.82,-1.4,pi/2,2,1.65),(0,1.1,-9.20,0,1,1.75),
              (H0,-9.82,-2.0,-pi/2,1,1.65),(H0,-9.82,-4.40,-pi/2,2,1.61),(H0,9.82,-1.4,pi/2,0,1.63),(H0,9.82,-5.5,pi/2,2,1.65),(H0,1.0,-9.20,0,1,1.63)]:
        d.serie("PlaquePoterie"+str(k),(x,y+hy,z),a,echantillons,k)
    t=d.lot("DecorPoterie","Ornements")
    for j in range(10):
        for e in (-1,1):
            with t.repere(e*.90,.018,-1.28-j*.20,e*pi/4):t.bloc((0,0,0),(.14,.020,.20),TERRE if j%2 else CELADON,GRÈS)
    t.taille_douce((-6.60,H0+.015,-3.2),(1.80,.026,.64),CELADON,ÉTOFFE,coupe=.015)
    for x in (-7.29,-7.01,-6.73,-6.45,-6.17,-5.89):t.bloc((x,H0+.034,-3.44),(.14,.012,.12),CRAIE,ÉTOFFE)
    for y,h,locs in [(0,H0,[(-6.3,-1.4),(-2.8,-1.4),(-5.7,-4.39),(3.7,-1.4),(5.15,-3.8),(5.6,-6.98),(8.35,-7.75),(-4.2,-8.55)]),
              (H0,H,[(-6.65,-1.75),(-1.85,-1.71),(4.0,-2.0),(8.65,-3.55),(4.2,-8.63),(-6.2,-8.55)])]:
        for x,z in locs:
            h0=y+h-.66;d.serie("LanternePoterieH" if y else "LanternePoterieB",(x,h0,z),0,lanterne,.38,.46,teinte="f7d6b3");d.lumiere((x,h0-.239,z),"f7d6b3",5.4,2.4,.16)
    for y in (0,H0):
        for x in (-6.5,6.5):d.lumiere((x,y+2.10,-.62),"f6e5c7",4.0,.95)
    d.lumiere((8.35,.76,-6.95),"c87841",2.55,1.4,.30)
    stations=[("Seuil",0,-1.85,0),("Exposition",-5.65,-2.65,0),("Argile",-5.7,-3.48,0),("Tour",5.15,-2.62,0),("Four",7.60,-5.30,0),("Séchage",3.05,-7.75,0),("Préparation",5.60,-6.00,0),("Volée",-9.05,-6.30,0),
       ("Palier",1.45,-6.30,H0),("Logis",-6.65,-3.05,H0),("Repas",-.51,-1.71,H0),("Enfant",-3.80,-3.74,H0),("Glaçures",4.0,-3.00,H0),("Séchage haut",7.65,-3.55,H0),("Réserve",4.2,-7.75,H0),("Commode",6.75,-2.40,H0)]
    targets=[(4.0,1.20,-4.40),(-5.65,.95,-1.45),(-5.7,1.1,-4.39),(5.15,1.19,-3.80),(8.35,1.55,-7.75),(3.05,1.10,-8.63),(5.6,1.0,-6.98),(-3.0,2.4,-6.30),(4.0,H0+1.03,-2.0),(-6.65,H0+.91,-1.75),(-1.85,H0+1.0,-1.71),(-3.80,H0+.75,-2.75),(4.0,H0+1.03,-2.0),(8.65,H0+1.1,-3.55),(4.2,H0+1.05,-8.63),(6.75,H0+1.17,-1.45)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y);d.vue(("arrivee","jarres","argile","tour","four","sechage","preparation","escalier","palier","logis","repas","enfant","glacures","sechage-haut","reserve","commode")[k],(x,y+1.67,z),targets[k],70 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100065 and len(p["volees"])==1 and len(p["vues"])==16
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
