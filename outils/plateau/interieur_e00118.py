"""E00118 : atelier de brosserie, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00118.py -- RACINE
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
CLE="e00118"; SCENE="BrosserieE00118"
L,D=12.165688833,8.395034477
H0,H=3.670061231,2.980906354
SEUIL=(2348.884662018,1253.700979614)
DEHORS=(.494245358,-.869322452); DOOR_W,DOOR_H=1.652311103,2.628181743
X=L/2-.18; ZF=-.125; ZR=-D+.18
BLEU="49706b"; VERT="71815a"; NOIX="3f352c"; CREME="e1dbb9"; BOIS_D="685446"; MIEL="af9164"; LIN="d6c6a5"; OCRE="b18d46"; CUIVRE="96664e"; ROUGE="a55e45"; PIERRE="b2a898"
PAV=("8e8272","a39782","ab9a84","a38970")
LAMES=("a18464","b19270","ad906c","ae936d")
PALETTE=Palette(BOIS_D,MIEL,ROUGE,VERT,BLEU,CREME)
LOGIS=Palette("4c4a3e","a38b67","9c684d","c1b07c","708377","d6c5a5")


def brosse(m,mode):
    # Stiff rectangular scrubbing block, oval garment brush and narrow bottle brush.
    if mode==0:
        m.taille_douce((0,.12,0),(.46,.13,.27),MIEL,BOIS,coupe=.035)
        for i in range(7):
            for j in range(4):m.fut(((i-3)*.058,.01,(j-1.5)*.056),((i-3)*.058,.075,(j-1.5)*.056),.020,.025,OCRE if (i+j)%3 else NOIX,ÉTOFFE,6)
        m.courbe([(-.15,.17,0),(-.13,.26,0),(.13,.26,0),(.15,.17,0)],.034,ROUGE,BOIS,8)
    elif mode==1:
        m.boule((0,.09,0),(.23,.075,.125),MIEL,BOIS,18,8)
        for i in range(7):
            for j in range(5):
                x,z=(i-3)*.058,(j-2)*.044
                if (x/.22)**2+(z/.125)**2<1:m.fut((x,.01,z),(x,.055,z),.015,.021,LIN if i%2 else OCRE,ÉTOFFE,6)
        m.taille_douce((.27,.09,0),(.23,.095,.075),BOIS_D,BOIS,coupe=.021)
    else:
        m.fut((-.18,.055,0),(.26,.055,0),.021,.021,BOIS_D,BOIS,8)
        for j in range(8):
            for k in range(6):
                a=tau*k/6; x=-.23+j*.025
                m.fut((x,.055,0),(x,.055+.05*cos(a),.05*sin(a)),.010,.012,LIN if k%2 else OCRE,ÉTOFFE,6)
        m.fut((.20,.055,0),(.36,.055,0),.035,.035,MIEL,BOIS,10)

def balai(m,mode):
    # Fiber bundle tied to a long handle. Three real silhouettes for chores.
    if mode==0:
        for i in range(17):
            x=(i-8)*.026
            m.fut((x,.015,.025*cos(i)),(x*.26,.48,0),.018,.010,OCRE if i%3 else MIEL,ÉTOFFE,7)
        m.fut((0,.42,0),(0,1.67,0),.025,.022,BOIS_D,BOIS,12)
        for y in (.22,.30,.39):m.couronne(0,y,0,.065,.012,ROUGE,ÉTOFFE,18)
    elif mode==1:
        m.fut((0,.16,0),(0,1.56,0),.025,.022,MIEL,BOIS,10)
        m.taille_douce((0,.24,0),(.43,.11,.14),BLEU,BOIS,coupe=.025)
        for i in range(10):
            for j in (-1,1):m.fut(((i-4.5)*.040,.015,j*.043),((i-4.5)*.040,.19,j*.04),.019,.024,LIN,ÉTOFFE,6)
        m.poutre((-.14,.30,0),(0,.48,0),.045,BOIS_D,BOIS);m.poutre((.14,.30,0),(0,.48,0),.045,BOIS_D,BOIS)
    else:
        m.fut((0,.36,0),(0,1.4,0),.019,.025,BOIS_D,BOIS,10)
        for i in range(12):
            a=tau*i/12
            m.boule((.11*cos(a),.19+.03*cos(3*a),.11*sin(a)),(.062,.16,.052),CREME if i%3 else LIN,ÉTOFFE,10,6)
        m.couronne(0,.35,0,.109,.017,VERT,ÉTOFFE,16)

def comptoir(m,mode):
    for x in (-1.10,1.10):m.taille_douce((x,.53,0),(.14,1.06,.78),NOIX,BOIS,coupe=.022)
    m.taille_douce((0,.15,0),(2.28,.11,.77),MIEL,BOIS,coupe=.025)
    m.taille_douce((0,.72,-.34),(2.25,.84,.09),BLEU,BOIS,coupe=.023)
    m.taille_douce((0,1.06,0),(2.44,.14,.88),MIEL,BOIS,coupe=.036)
    for i in range(3):
        x=(i-1)*.70
        with m.repere(x,1.133,.06):brosse(m,(i+mode)%3)
        m.taille_douce((x,1.16,-.25),(.40,.035,.23),(CREME,ROUGE,VERT)[i],ÉTOFFE,coupe=.025)
    for i in range(4):
        with m.repere((i-1.5)*.54,.21,0):brosse(m,(i+mode)%3)

def ratelier(m,mode):
    for x in (-.98,.98):m.taille_douce((x,.95,0),(.12,1.90,.59),NOIX,BOIS,coupe=.025)
    m.taille_douce((0,.13,0),(2.03,.12,.64),MIEL,BOIS,coupe=.03)
    m.taille_douce((0,1.47,-.15),(2.06,.12,.20),BLEU,BOIS,coupe=.025)
    for j in range(3):
        with m.repere((j-1)*.62,.195,.04):balai(m,(mode+j)%3)
    m.taille_douce((0,1.92,-.10),(2.13,.14,.65),NOIX,BOIS,coupe=.032)

def etabli(m,mode):
    for x in (-.99,.99):
        for z in (-.32,.32):m.poutre((x,.015,z),(x,.88,z),.12,NOIX,BOIS)
    m.taille_douce((0,.95,0),(2.36,.15,.88),MIEL,BOIS,coupe=.04)
    # A row of unfinished brush heads, bundles of fibre and a low clamp-like holding rail.
    for k in range(3):
        x=-.65+k*.55;m.taille_douce((x,1.075,.13),(.43,.095,.26),BOIS_D,BOIS,coupe=.025)
        for i in range(5):
            for j in range(3):m.boule((x+(i-2)*.066,1.123,.13+(j-1)*.055),(.018,.006,.018),NOIX,BOIS,8,4)
    for j in range(8):m.fut((.55+j*.064,1.055,-.29),(.55+j*.064,1.095,.035),.018,.011,OCRE if j%2 else LIN,ÉTOFFE,7)
    m.taille_douce((-.30,1.10,-.27),(.96,.14,.11),VERT,BOIS,coupe=.022)
    m.taille_douce((-.30,1.23,-.27),(.96,.09,.13),NOIX,BOIS,coupe=.025)
    with m.repere(.82,1.028,.24):brosse(m,0)

def panneau(m,mode):
    m.taille_douce((0,0,-.045),(1.72,.94,.12),NOIX,BOIS,coupe=.04)
    cadre(m,0,0,.031,1.62,.84,.045,MIEL,profondeur=.033)
    for j in range(5):
        x=(j-2)*.27;m.fut((x,-.27,.09),(x,.13,.09),.018,.013,MIEL,BOIS,10)
        for i in range(6):m.fut((x+(i-2.5)*.018,.11,.10),(x+(i-2.5)*.032,.29,.12),.009,.008,LIN if j%2 else OCRE,ÉTOFFE,6)
    m.taille_douce((0,-.11,.06),(1.43,.07,.07),BLEU,BOIS,coupe=.017)

def repas(m,mode):
    for x in (-.25,.25):
        with m.repere(x,0,0):tour(m,(0,0,0),[(0,.095),(.03,.13),(.12,.15),(.135,.125),(.035,.06)],CREME,ÉMAIL,17,boucher=False,nuance=.025)
    m.taille_douce((0,.035,.17),(.38,.065,.24),ROUGE,ÉTOFFE,coupe=.022)


def construit():
    d=Interieur(100118,"Brosserie des trois fibres","Porte des trois fibres",SEUIL,DEHORS,ambiance="boutique",recul=2.40)
    d.plan.update(court="Trois fibres",superpose=True,largeur_entree=.65,largeur_sortie=.65,portee=3.5,accueil=1.71,regard=-.12,orientation_accueil=-1.52,
        eclairage={"fond":"d1c6b8","ambiant":"c4d2be","energie":.35,"brume":"d0c5ae","densite":.0022,"lueur":.33},
        axe=[[0,0],[0,-1.71],[0,-2.35],[-5.30,-2.35],[-5.30,-5.77]],
        parcours=[[0,-2.35,0],[-5.30,-2.35,0],[-5.30,-5.77,0],[-4.30,-5.77,0],[2.85,-5.77,H0],[3.60,-5.77,H0],[3.60,-3.35,H0],
           [0,-3.35,H0],[-3.4,-3.35,H0],[0,-3.35,H0],[3.60,-3.35,H0],[3.60,-5.77,H0],[2.85,-5.77,H0],[-4.30,-5.77,0],[-5.30,-5.77,0],[-5.30,-2.35,0],[0,-2.35,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.84,.46),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-3.9,1.80,1.55,1.58,"jour","BrossesF"+str(niveau)+"A",BLEU),Baie(3.9,1.80,1.55,1.58,"jour","BrossesF"+str(niveau)+"B",BLEU)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=BLEU))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","BrossesF"+str(niveau)+"C",BLEU))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("e0d9c0","dfd8bf")[niveau],bois=BLEU,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("bfbea0","d4c6a8")[niveau],bois=BOIS_D,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("b8c5b0","dacbad")[niveau],bois=BLEU,lambris=.80)
    hx0,hx1,hz0,hz1=-4.95,2.85,-7.02,-4.52
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(2.3,.28),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=BOIS_D,portee=1.92,aisseliers=False)
    escalier(d,-4.30,hx1,-5.77,1.66,H0,n=24,ouvert=False,retour=None,couleur=BLEU)
    g=d.lot("GardeBrosses","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=BLEU,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=BLEU,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=BOIS_D,portee=1.8,aisseliers=True)














    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Front counter and long tool rack are distinctly visible upon entering.
    serie("ComptoirFibres0",comptoir,0,-3.24,-1.25,0,2.44,.88,1.42,pi)
    serie("RatelierBalais0",ratelier,0,3.54,-1.17,0,2.13,.65,2.0,pi)
    serie("EtabliFibres0",etabli,0,3.80,-3.73,0,2.38,.88,1.36)
    serie("RatelierBalais1",ratelier,1,5.08,-5.56,0,2.13,.65,2.0,pi/2)
    meuble(Meuble("banc","coffre_siege",1.55,.56,.52,118001,PALETTE),-4.25,-7.40,0)
    serie("ComptoirFibres1",comptoir,1,-2.80,-3.65,0,2.44,.88,1.42)
    meuble(Meuble("rangement","coffre",1.40,.64,.65,118002,PALETTE),.8,-7.52,0)
    d.serie("BrosseEchantillon1",(.8,.676,-7.52),0,brosse,1)
    # At home, the couple shares a bed and a meal; a tall case stores the finished work.
    meuble(Meuble("lit","montants",1.56,2.15,1.36,118003,LOGIS),-3.95,-1.62,H0,pi/2)
    meuble(Meuble("rangement","coffre",1.34,.66,.68,118004,LOGIS),-1.10,-1.02,H0)
    d.serie("BrosseEchantillon0",(-1.10,H0+.689,-1.02),0,brosse,0)
    meuble(Meuble("table","pied_central",1.68,1.10,.88,118005,LOGIS),1.2,-1.22,H0)
    d.serie("RepasFibres",(1.2,H0+.886,-1.22),0,repas,0)
    meuble(Meuble("banc","coffre_siege",1.64,.52,.52,118006,LOGIS),1.2,-2.36,H0)
    serie("RatelierBalais1",ratelier,1,4.92,-2.65,H0,2.13,.65,2.0,pi/2)
    meuble(Meuble("rangement","commode",1.60,.64,1.07,118007,LOGIS),5.08,-7.06,H0,pi/2)
    d.serie("BrosseEchantillon2",(5.08,H0+1.079,-7.06),pi/2,brosse,2)
    meuble(Meuble("banc","coffre_siege",1.50,.52,.52,118008,LOGIS),-3.78,-7.62,H0)
    # Wall sample plaques show actual fibres and brush silhouette, never canonical inscriptions.
    for y,x,z,a,k,hy in [(0,-.25,-4.797,0,0,1.35),(0,-5.67,-1.65,-pi/2,1,1.60),(0,5.67,-2.68,pi/2,2,1.60),(0,-.35,-7.99,0,2,1.66),
              (H0,-5.67,-1.55,-pi/2,1,1.31),(H0,-5.67,-3.32,-pi/2,2,1.31),(H0,5.67,-3.60,pi/2,1,1.31),(H0,-.3,-7.99,0,0,1.62)]:
        d.serie("PanneauFibres"+str(k),(x,y+hy,z),a,panneau,k)
    t=d.lot("DecorBrosses","Ornements")
    for j in range(10):
        for i in range(-3,0):
            x=i*.28;z=-1.6-j*.155
            t.taille_douce((x,H0+.018,z),(.23,.015,.13),ROUGE if (i+j)%3==0 else VERT,ÉTOFFE,coupe=.012)
    for y,h,centres in [(0,H0,[(-3.3,-1.7),(3.55,-1.7),(3.75,-3.75),(-3.5,-4.0),(0,-7.15)]),(H0,H,[(-3.9,-1.65),(1.2,-1.42),(4.85,-2.15),(4.4,-7.15),(-3.5,-3.3)])]:
        for k,(x,z) in enumerate(centres):
            h0=y+h-.66;d.serie("LanterneBrossesH" if y else "LanterneBrossesB",(x,h0,z),0,lanterne,.34,.43,teinte="f7e4c4");d.lumiere((x,h0-.239,z),"f7e4c4",5.2,2.4,.16)
    stations=[("Seuil",0,-1.71,0),("Brosses",-3.24,-2.28,0),("Balais",3.54,-2.18,0),("Montage",3.80,-2.68,0),("Ratelier",3.95,-5.56,0),("Finitions",-2.8,-2.58,0),("Volée",-5.30,-5.77,0),
        ("Palier",3.60,-5.77,H0),("Logis",-3.25,-3.30,H0),("Coffre",-1.10,-2.05,H0),("Repas",1.2,-3.36,H0),("Réserve",3.76,-2.65,H0),("Commode",3.85,-7.06,H0),("Banc",-4.99,-7.62,H0)]
    targets=[(3.54,1.08,-1.17),(-3.24,1.10,-1.25),(3.54,1.10,-1.17),(3.80,1.04,-3.73),(5.08,1.06,-5.56),(-2.8,1.08,-3.65),(-1.0,2.1,-5.77),(1.2,H0+1.03,-1.22),(-3.95,H0+.82,-1.62),(-1.10,H0+.74,-1.02),(1.2,H0+.94,-1.22),(4.92,H0+1.05,-2.65),(5.08,H0+1.08,-7.06),(-3.78,H0+.66,-7.62)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y);d.vue(("arrivee","brosses","balais","montage","ratelier","finitions","escalier","palier","logis","coffre","repas","reserve","commode","banc")[k],(x,y+1.67,z),targets[k],72 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100118 and len(p["volees"])==1 and len(p["vues"])==14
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
