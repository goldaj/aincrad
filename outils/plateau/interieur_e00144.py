"""E00144 : atelier d’ombrelles et abris de pluie légers, invention non canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00144.py -- RACINE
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
CLE="e00144"; SCENE="OmbrellesE00144"
L,D=19.746133282,10.813793011
H0,H=3.978249048,3.069301548
SEUIL=(3084.324527588,1264.406434021)
DEHORS=(-.539211813,-.842170185); DOOR_W,DOOR_H=2.681866660,2.706117313
X=L/2-.18; ZF=-.125; ZR=-D+.18
BLEU="526e79"; VERT="668b7d"; NOIX="574437"; CREME="e3d8b8"; BOIS_D="7e624a"; MIEL="b59b73"; LIN="d1b695"; OCRE="b79c62"; CUIVRE="a96e50"; ROUGE="a66355"; PIERRE="b3a58e"
PAV=("b1b8b2","b3c2b9","b0ada0","bbc9bc")
LAMES=("b09f7c","c1b090","ac9a79","b4a17e")
PALETTE=Palette(BOIS_D,MIEL,ROUGE,VERT,BLEU,CREME)
LOGIS=Palette("725b42","b39b74","818966","b29b6b","b28b75","e1cfad")


def canopy(m,mode):
    # Three fixed canopy shapes, segmented panels with visible wood ribs and cloth hems.
    n=(8,10,6)[mode%3];rad=(.91,1.06,.81)[mode%3];top=(2.18,2.03,2.30)[mode%3];edge=(1.68,1.79,1.55)[mode%3]
    cols=((BLEU,CREME),(VERT,LIN),(ROUGE,CREME))[mode%3]
    m.fut((0,.12,0),(0,top+.06,0),.035,.023,BOIS_D,BOIS,14)
    m.boule((0,top+.08,0),(.04,.05,.04),MIEL,BOIS,12,8)
    def at(j,r,y):
        a=tau*j/n
        return (r*cos(a),y,r*sin(a))
    for i in range(n):
        j=i+1; a=at(i,rad,edge); b=at(j,rad,edge); c=at(i,rad*.48,(top+edge)/2+.11);d=at(j,rad*.48,(top+edge)/2+.11);col=cols[i%2]
        # Closed, thin canopy panels; top and underside have distinct subtle shading.
        for face in [[(0,top,0),c,d],[c,a,b,d]]:
            m.face(face,col,ÉTOFFE)
            under=[(x,y-.014,z) for x,y,z in reversed(face)];m.face(under,col,ÉTOFFE)
        m.face([a,(a[0],a[1]-.02,a[2]),(b[0],b[1]-.02,b[2]),b],CREME,ÉTOFFE)
        m.courbe([(0,top-.025,0),(c[0],c[1]-.035,c[2]),(a[0],a[1]-.025,a[2])],.017,MIEL,BOIS,7)
        m.poutre((0,top-.38,0),(c[0],c[1]-.035,c[2]),.022,BOIS_D,BOIS)
        m.boule((a[0],a[1]-.035,a[2]),(.024,.024,.024),NOIX,BOIS,8,6)
        if mode==0:
            mid=((a[0]+b[0])/2,edge-.09,(a[2]+b[2])/2);m.face([a,mid,b],cols[(i+1)%2],ÉTOFFE);m.face([(x,y-.012,z) for x,y,z in (b,mid,a)],cols[(i+1)%2],ÉTOFFE)
    # Pedestal rather than magically floating umbrella.
    m.fut((0,.015,0),(0,.14,0),.32,.29,PIERRE,GRÈS,18)
    m.fut((0,.12,0),(0,.33,0),.09,.08,NOIX,BOIS,12)

def plie(m,mode):
    color=(BLEU,VERT,ROUGE)[mode%3]
    m.fut((0,.015,0),(0,1.58,0),.026,.018,BOIS_D,BOIS,12)
    for j in range(8):
        a=tau*j/8;x=.08*cos(a);z=.08*sin(a)
        m.fut((x,.36,z),(x*.18,1.35,z*.18),.037,.012,color,ÉTOFFE,7)
    for y in (.63,.93):m.couronne(0,y,0,.076,.013,CREME,ÉTOFFE,16)
    m.courbe([(0,1.35,0),(0,1.53,0),(.08,1.62,0),(.185,1.54,0),(.18,1.45,0)],.024,NOIX,BOIS,8)

def ratelier(m,mode):
    for x in (-1.10,1.10):m.taille_douce((x,.95,0),(.13,1.90,.57),NOIX,BOIS,coupe=.022)
    m.taille_douce((0,.12,0),(2.28,.13,.61),MIEL,BOIS,coupe=.025)
    m.taille_douce((0,.98,-.25),(2.20,1.57,.08),CREME if mode%2==0 else PIERRE,BOIS,coupe=.026)
    m.taille_douce((0,1.28,-.15),(2.26,.11,.14),BLEU if mode%2==0 else VERT,BOIS,coupe=.025)
    for j in range(4):
        with m.repere((j-1.5)*.51,.185,.05):plie(m,(j+mode)%3)
    m.taille_douce((0,1.94,-.10),(2.35,.14,.64),NOIX,BOIS,coupe=.04)

def table_toile(m,mode):
    for x in (-1.18,1.18):
        for z in (-.43,.43):m.poutre((x,.02,z),(x,.87,z),.14,NOIX,BOIS)
    m.taille_douce((0,.94,0),(2.72,.17,1.16),MIEL,BOIS,coupe=.04)
    # Fabric panels flat on the worktop, curved strips and unfinished ribs.
    for j in range(3):
        x=-.82+j*.55; c=(ROUGE,VERT,CREME)[(j+mode)%3]
        m.face([(x-.22,1.041,-.42),(x+.22,1.041,-.42),(x+.14,1.041,.16),(x,1.041,.36),(x-.14,1.041,.16)],c,ÉTOFFE)
        m.face([(x-.22,1.036,-.42),(x-.14,1.036,.16),(x,1.036,.36),(x+.14,1.036,.16),(x+.22,1.036,-.42)],c,ÉTOFFE)
        m.courbe([(x-.20,1.055,-.36),(x,1.055,.33),(x+.20,1.055,-.36)],.011,CREME,ÉTOFFE,6)
    for k in range(5):
        x=.55+k*.11;m.courbe([(x,1.05,-.42),(x+.03,1.09,-.09),(x+.04,1.06,.35)],.017,BOIS_D,BOIS,7)

def toile_tendue(m,mode):
    # Vertical loom-like sample frame with plain radial fabric, static display.
    for x in (-.92,.92):
        m.poutre((x,.04,-.30),(x,2.08,-.30),.13,NOIX,BOIS)
        m.poutre((x,.02,-.58),(x,.02,.58),.12,NOIX,BOIS)
    for y in (.26,2.04):m.poutre((-.92,y,-.30),(.92,y,-.30),.12,NOIX,BOIS)
    for x in (-.73,.73):m.poutre((x,.43,-.23),(x,1.86,-.23),.065,MIEL,BOIS)
    for y in (.43,1.86):m.poutre((-.73,y,-.23),(.73,y,-.23),.065,MIEL,BOIS)
    for j in range(4):
        for i in range(4):
            x=-.71+i*.355;y=.46+j*.34;col=(BLEU,CREME,VERT,ROUGE)[(i+j+mode)%4];m.face([(x,y,-.17),(x+.35,y,-.17),(x+.35,y+.34,-.16),(x,y+.34,-.16)],col,ÉTOFFE)
            m.face([(x,y+.34,-.177),(x+.35,y+.34,-.177),(x+.35,y,-.177),(x,y,-.177)],col,ÉTOFFE)
    for j in range(5):m.courbe([(-.70,.47+j*.337,-.155),(0,.47+j*.337,-.148),(.70,.47+j*.337,-.155)],.007,CREME,ÉTOFFE,6)

def panneau(m,mode):
    m.taille_douce((0,0,-.045),(1.72,.94,.12),NOIX,BOIS,coupe=.038);cadre(m,0,0,.031,1.62,.84,.042,MIEL,profondeur=.033)
    for i in range(3):
        x=(i-1)*.43;y=.10;r=.17
        for k in range(6):
            a=pi*k/6;b=pi*(k+1)/6;m.face([(x,y,.10),(x+r*cos(a),y+r*sin(a),.105),(x+r*cos(b),y+r*sin(b),.105)],(BLEU,ROUGE,VERT)[(i+mode+k)%3],ÉTOFFE)
        m.courbe([(x,.10,.12),(x,-.15,.12),(x+.04,-.25,.12),(x+.11,-.21,.12)],.012,MIEL,BOIS,7)

def repas(m,mode):
    for x in (-.21,.21):
        with m.repere(x,0,0):tour(m,(0,0,0),[(0,.095),(.03,.13),(.13,.15),(.14,.125),(.035,.06)],CREME,ÉMAIL,18,boucher=False,nuance=.025)
    m.taille_douce((0,.03,.20),(.34,.055,.20),LIN,ÉTOFFE,coupe=.028)


def construit():
    d=Interieur(100144,"Atelier des toiles de pluie","Porte des toiles de pluie",SEUIL,DEHORS,ambiance="boutique",recul=2.40)
    d.plan.update(court="Toiles de pluie",superpose=True,largeur_entree=.90,largeur_sortie=.90,portee=3.5,accueil=1.71,regard=-.06,orientation_accueil=-1.52,
        eclairage={"fond":"c8d6cd","ambiant":"d3e1d7","energie":.35,"brume":"bdd4c6","densite":.0022,"lueur":.33},
        axe=[[0,0],[0,-1.71],[0,-3.65],[-9.08,-3.65],[-9.08,-7.45]],
        parcours=[[0,-3.65,0],[-9.08,-3.65,0],[-9.08,-7.45,0],[-7.90,-7.45,0],[-.70,-7.45,H0],[.45,-7.45,H0],[.45,-5.15,H0],
           [0,-5.15,H0],[-5.7,-5.15,H0],[0,-5.15,H0],[.45,-5.15,H0],[.45,-7.45,H0],[-.70,-7.45,H0],[-7.90,-7.45,0],[-9.08,-7.45,0],[-9.08,-3.65,0],[0,-3.65,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.84,.50),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-6.0,2.12,1.55,1.58,"jour","OmbrellesF"+str(niveau)+"A",BLEU),Baie(6.0,2.12,1.55,1.58,"jour","OmbrellesF"+str(niveau)+"B",BLEU)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=BLEU))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","OmbrellesF"+str(niveau)+"C",BLEU))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("d1ded7","e2d6c1")[niveau],bois=BLEU,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("b7cfc2","d3cab8")[niveau],bois=BOIS_D,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("c4d6c8","e2d5b9")[niveau],bois=BLEU,lambris=.80)
    hx0,hx1,hz0,hz1=-8.65,-.70,-8.70,-6.20
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(2.7,.32),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=BOIS_D,portee=1.92,aisseliers=False)
    escalier(d,-7.90,hx1,-7.45,1.66,H0,n=26,ouvert=False,retour=None,couleur=BLEU)
    g=d.lot("GardeOmbrelles","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=BLEU,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=BLEU,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=BOIS_D,portee=1.8,aisseliers=True)














    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode);c,s=abs(cos(a)),abs(sin(a));d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Visitor sees three different canopy profiles and the folded rack for sale.
    serie("ToileOmbrelle0",canopy,0,-4.85,-1.91,0,1.88,1.88,2.32)
    serie("ToileOmbrelle1",canopy,1,4.85,-2.05,0,2.16,2.16,2.19)
    serie("ToileOmbrelle2",canopy,2,6.70,-5.72,0,1.66,1.66,2.44)
    serie("RatelierPliant0",ratelier,0,8.65,-1.75,0,2.35,.67,2.01,pi/2)
    serie("TableToiles0",table_toile,0,3.55,-5.30,0,2.72,1.16,1.20)
    serie("CadreToile0",toile_tendue,0,-5.32,-4.75,0,1.98,1.18,2.15)
    serie("RatelierPliant1",ratelier,1,-7.44,-1.42,0,2.35,.67,2.01,pi)
    serie("TableToiles1",table_toile,1,3.01,-9.43,0,2.72,1.16,1.20)
    meuble(Meuble("rangement","coffre",1.55,.65,.68,144001,PALETTE),-6.1,-9.72,0)
    meuble(Meuble("banc","coffre_siege",1.55,.56,.52,144002,PALETTE),-2.85,-2.85,0)
    # Couple and helper use three domestic functions: rest, meals, small repair bench.
    meuble(Meuble("lit","montants",1.50,2.12,1.38,144003,LOGIS),-6.05,-1.58,H0,pi/2)
    meuble(Meuble("lit","alcove",1.20,1.98,1.20,144004,LOGIS),-3.10,-1.56,H0,pi/2)
    meuble(Meuble("rangement","coffre",1.32,.65,.68,144005,LOGIS),-4.85,-3.5,H0)
    meuble(Meuble("table","pied_central",1.68,1.15,.88,144006,LOGIS),1.52,-1.72,H0)
    d.serie("RepasOmbrelles",(1.52,H0+.886,-1.72),0,repas,0)
    meuble(Meuble("banc","coffre_siege",1.64,.52,.52,144007,LOGIS),1.52,-2.87,H0)
    meuble(Meuble("rangement","commode",1.62,.65,1.09,144008,LOGIS),5.72,-1.55,H0,pi/2)
    serie("ToileOmbrelle0",canopy,0,6.2,-4.55,H0,1.88,1.88,2.32)
    serie("RatelierPliant1",ratelier,1,8.65,-5.63,H0,2.35,.67,2.01,pi/2)
    serie("TableToiles1",table_toile,1,4.75,-9.43,H0,2.72,1.16,1.20)
    serie("CadreToile1",toile_tendue,1,8.30,-8.66,H0,1.98,1.18,2.15,pi/2)
    meuble(Meuble("banc","coffre_siege",1.55,.52,.52,144009,LOGIS),-4.65,-9.78,H0)
    meuble(Meuble("rangement","coffre",1.55,.65,.70,144010,LOGIS),-2.55,-9.78,H0)
    for y,x,z,a,k,hy in [(0,-.8,-10.407,0,0,1.74),(0,-9.45,-2.05,-pi/2,1,1.68),(0,9.45,-4.25,pi/2,2,1.68),(0,-4.05,-6.455,0,2,1.45),
              (H0,-9.45,-1.55,-pi/2,1,1.31),(H0,-9.45,-4.65,-pi/2,2,1.31),(H0,9.45,-4.05,pi/2,1,1.31),(H0,-.3,-10.407,0,0,1.38)]:
        d.serie("PanneauOmbrelles"+str(k),(x,y+hy,z),a,panneau,k)
    t=d.lot("DecorOmbrelles","Ornements")
    for j in range(10):
        for i in range(-2,3):
            x=i*.28;z=-1.65-j*.16
            t.taille_douce((x,H0+.018,z),(.23,.015,.13),ROUGE if (i+j)%3==0 else VERT,ÉTOFFE,coupe=.012)
    for y,h,centres in [(0,H0,[(-4.85,-1.91),(4.85,-2.05),(6.70,-5.72),(-5.32,-4.75),(3.55,-5.3),(3.01,-9.43)]),(H0,H,[(-6.05,-1.58),(-3.10,-1.56),(1.52,-1.72),(7.45,-3.65),(4.75,-9.43),(-4.65,-9.78)])]:
        for k,(x,z) in enumerate(centres):
            h0=y+h-.66;d.serie("LanterneOmbrellesH" if y else "LanterneOmbrellesB",(x,h0,z),0,lanterne,.34,.42,teinte="f7e4c4");d.lumiere((x,h0-.239,z),"f7e4c4",5.2,2.4,.16)
    for y in (0,H0):
        for x in (-6.0,6.0):d.lumiere((x,y+2.10,-.62),"f1e4c6",4.0,.95)
    stations=[("Seuil",0,-1.71,0),("Ombrelle",-4.85,-3.65,0),("Toile pluie",2.95,-2.05,0),("Abri",6.70,-4.40,0),("Pliants",7.50,-1.75,0),("Découpe",3.55,-4.20,0),("Cadre",-5.32,-3.60,0),("Volée",-9.08,-7.45,0),
        ("Palier",.45,-7.45,H0),("Logis",-6.05,-3.05,H0),("Second lit",-3.10,-3.05,H0),("Repas",1.52,-3.89,H0),("Ombrelle haute",4.40,-4.55,H0),("Pliants hauts",7.60,-5.95,H0),("Table haute",4.75,-8.35,H0),("Cadre haut",7.10,-8.66,H0)]
    targets=[(4.85,1.80,-2.05),(-4.85,1.65,-1.91),(4.85,1.8,-2.05),(6.70,1.55,-5.72),(8.65,1.05,-1.495),(3.55,1.04,-5.3),(-5.32,1.2,-4.75),(-1.0,2.1,-7.45),(1.52,H0+1.0,-1.72),(-6.05,H0+.82,-1.58),(-3.10,H0+.81,-1.56),(1.52,H0+.94,-1.72),(6.2,H0+1.65,-4.55),(8.65,H0+1.10,-5.375),(4.75,H0+1.06,-9.43),(8.46,H0+1.34,-8.50)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y);d.vue(("arrivee","ombrelle","pluie","abri","pliants","decoupe","cadre","escalier","palier","logis","lit2","repas","ombrelle-haute","pliants-hauts","table-haute","cadre-haut")[k],(x,y+1.67,z),targets[k],72 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100144 and len(p["volees"])==1 and len(p["vues"])==16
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
