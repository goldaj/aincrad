"""E00036 : atelier de papetier original, sans attribution canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00036.py -- RACINE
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
CLE="e00036"; SCENE="PapetierE00036"
L,D=16.297955936,9.569103191
H0,H=4.231469322,3.521506447; H2=H0+H
SEUIL=(2506.527699890,1207.798082581)
DEHORS=(.496973945,-.867765462); DOOR_W,DOOR_H=2.213544496,3.104813722
X=L/2-.18; ZF=-.125; ZR=-D+.18
INDIGO="667360"; ROUILLE="b49451"; CUIVRE="a87851"; IVOIRE="e2d3b6"; BOIS_D="655145"; NOIX="514239"; LIN="d7c19a"; SAUGE="7c8e74"; PIERRE="acaaa0"
PAV=("a6a6a2","b9b6aa","b1b2ac","b9ad9b")
LAMES=("b39069","bda17e","ad8e75","b9a187")
PALETTE=Palette("765848","c1a17f",INDIGO,CUIVRE,ROUILLE,IVOIRE)
LOGIS=Palette("735b4d","b8a18e","435361","aa8961","9c735c","ded5b6")
TEINTES=("778476","b49451","b5a06a","80907c","795e79","c0a99a")


def presse(m,mode):
    # Vis décorative, portique massif, plaques et feuilles pressées.
    m.taille_douce((0,.10,0),(2.3,.20,1.56),NOIX,BOIS,coupe=.07)
    for x in (-.90,.90):
        m.taille_douce((x,1.23,0),(.27,2.30,.54),BOIS_D,BOIS,coupe=.04)
        m.taille_douce((x,.36,0),(.36,.22,1.22),CUIVRE,BOIS,coupe=.035)
    m.taille_douce((0,2.25,0),(2.32,.30,.67),BOIS_D,BOIS,coupe=.08)
    m.taille_douce((0,.62,0),(1.72,.24,1.17),BOIS_D,BOIS,coupe=.06)
    for j in range(10):
        y=.747+.0145*j
        m.bloc((.024*sin(j),y,.017*cos(j)),(1.35,.015,.96),TEINTES[5] if j%3==0 else IVOIRE,ÉTOFFE)
    m.taille_douce((0,.974,0),(1.65,.18,1.15),INDIGO,BOIS,coupe=.055)
    m.fut((0,1.062,0),(0,2.72,0),.115,.115,CUIVRE,FER,16)
    m.courbe([(.132*cos(tau*i/12),1.25+i*.011,.132*sin(tau*i/12)) for i in range(84)],.022,NOIX,FER,5)
    m.fut((-1.12,2.59,0),(1.12,2.59,0),.042,.042,BOIS_D,BOIS,12)
    for x in (-1.12,1.12):m.boule((x,2.59,0),(.094,.094,.094),CUIVRE,BOIS,12,6)

def feuillet(m,mode):
    # Paquet de feuilles de format varié, tranche irrégulière et ficelle.
    w=.72+.08*(mode%3);p=.50+.07*(mode%3)
    for j in range(7):
        m.bloc((.014*sin(j+mode),.012+j*.013,.010*cos(j)),(w,.012,p),("d9cfb4","e5dbc6","c9c4a8")[j%3],ÉTOFFE)
    for x in (-w*.23,w*.23):
        m.courbe([(x,.005,-p/2),(x,.105,-p/2),(x,.105,p/2),(x,.005,p/2)],.012,ROUILLE,ÉTOFFE,5)

def sechoir(m,mode):
    # Feuilles suspendues entre tasseaux, aucune géométrie plate réutilisée.
    for x in (-1.13,1.13):
        for z in (-.32,.32):
            m.taille_douce((x,1.12,z),(.11,2.24,.11),BOIS_D,BOIS,coupe=.018)
        m.poutre((x,.27,-.32),(x,2.10,.32),.050,CUIVRE,BOIS)
    for j in range(3):
        y=.75+j*.68
        m.fut((-1.13,y,0),(1.13,y,0),.028,.028,NOIX,BOIS,8)
        for i in range(3):
            x=-.74+i*.74;w=.53+.045*((i+mode)%3);h=.49+.035*((j+mode)%3)
            # Bord biseauté, léger relief en vagues; double face explicite.
            vertices=[]
            for q in range(5):
                u=-w/2+w*q/4
                vertices.append((x+u,y-.045,.035*sin(q*1.1+i)))
            for q in range(5):
                u=w/2-w*q/4
                vertices.append((x+u,y-h,.065*sin(q*.8+j)+.035))
            m.face(vertices,("ded6ba","c9cfbd","eee4ce","c6b997")[(j+i+mode)%4],ÉTOFFE)
            m.face(list(reversed([(a,b,c-.005) for a,b,c in vertices])),IVOIRE,ÉTOFFE)
            for u in (-w*.32,w*.32):
                m.taille_douce((x+u,y-.028,.035),(.064,.090,.058),ROUILLE,BOIS,coupe=.008)

def casier(m,mode):
    m.taille_douce((0,1.03,-.31),(2.40,2.06,.10),NOIX,BOIS,coupe=.028)
    for x in (-1.15,1.15):m.taille_douce((x,1.03,0),(.13,2.06,.60),INDIGO,BOIS,coupe=.025)
    for y in (.1,.52,.94,1.36,1.78,2.04):
        m.taille_douce((0,y,0),(2.40,.07,.63),BOIS_D,BOIS,coupe=.025)
        if y>=2:continue
        for i in range(3):
            with m.repere(-.74+i*.74,y+.040,.011):
                # Small stacks fit flat in each rack cell.
                for k in range(5):
                    m.bloc((.01*sin(k+i),.012+k*.016,0),(.56,.014,.47),("e5daca","d5c9ad","bfcab8")[(i+k+mode)%3],ÉTOFFE)
    for x in (-.41,.41):m.taille_douce((x,1.02,0),(.050,2.02,.58),NOIX,BOIS,coupe=.012)
    m.taille_douce((0,2.09,0),(2.48,.10,.69),INDIGO,BOIS,coupe=.03)

def bac(m,mode):
    # Table à cadre creux et feuille de pâte figurée, sans liquide simulé.
    for x in (-.90,.90):
        for z in (-.44,.44):m.poutre((x,.045,z),(x,.88,z),.14,BOIS_D,BOIS)
    m.taille_douce((0,.88,0),(2.2,.15,1.26),NOIX,BOIS,coupe=.055)
    for x in (-1.0,1.0):m.taille_douce((x,1.08,0),(.12,.29,1.30),CUIVRE,BOIS,coupe=.025)
    for z in (-.58,.58):m.taille_douce((0,1.08,z),(1.91,.29,.12),CUIVRE,BOIS,coupe=.025)
    m.taille_douce((0,.985,0),(1.83,.045,1.03),"a6b0a7",ÉMAIL,coupe=.02)
    # Cadre retiré, grille et pâte figurée accoudés au plateau.
    m.taille_douce((.39,1.21,.13),(1.34,.08,.84),INDIGO,BOIS,coupe=.035)
    for i in range(10):
        x=-.18+i*.126
        m.fut((x,1.275,-.24),(x,1.275,.49),.009,.009,CUIVRE,FER,6)
    for j in range(7):
        z=-.22+j*.113
        m.fut((-.18,1.286,z),(.98,1.286,z),.009,.009,CUIVRE,FER,6)
    m.taille_douce((.38,1.307,.09),(1.02,.018,.58),IVOIRE,ÉTOFFE,coupe=.015)

def echantillon(m,mode):
    m.taille_douce((0,0,-.045),(1.55,1.12,.1),NOIX,BOIS,coupe=.025)
    for j in range(2):
        for i in range(3):
            x=(i-1)*.44;y=(j-.5)*.49
            m.taille_douce((x,y,.04),(.37,.40,.044),("eee2c9","cfc9ae","b8c2ae","ead1b3","d1c7d2")[(j*3+i+mode)%5],ÉTOFFE,coupe=.015)
            for k in range(3):
                m.boule((x-.10+k*.1,y-.10+.07*sin(k*2),.067),(.012,.012,.008),CUIVRE,ÉTOFFE,8,4)

def construit():
    d=Interieur(100036,"Papeterie du feuillet blond","Porte du papetier",SEUIL,DEHORS,ambiance="boutique",recul=2.55)
    d.plan.update(court="Papeterie",superpose=True,largeur_entree=.90,largeur_sortie=.90,portee=3.5,accueil=1.71,regard=-0.12,orientation_accueil=-1.55,
        eclairage={"fond":"aeb5a5","ambiant":"e7e1ce","energie":.33,"brume":"b5b4a1","densite":.0024,"lueur":.35},
        axe=[[0,0],[0,-1.71],[0,-2.8],[-7.05,-2.8],[-7.05,-4.95]],
        parcours=[[0,-2.8,0],[-7.05,-2.8,0],[-7.05,-4.95,0],[-6.15,-4.95,0],[2.45,-4.95,H0],[3.32,-4.95,H0],
          [3.32,-2.85,H0],[0,-2.85,H0],[-5.15,-2.85,H0],[0,-2.85,H0],[3.32,-2.85,H0],[3.32,-4.95,H0],[6.62,-4.95,H0],
          [6.62,-7.475,H0],[5.13,-7.475,H0],[-2.6,-7.475,H2],[-3.55,-7.475,H2],[-3.55,-4.85,H2],[2.0,-4.85,H2],[5.25,-4.85,H2],
          [2.0,-4.85,H2],[-3.55,-4.85,H2],[-3.55,-7.475,H2],[-2.6,-7.475,H2],[5.13,-7.475,H0],[6.62,-7.475,H0],
          [6.62,-4.95,H0],[3.32,-4.95,H0],[2.45,-4.95,H0],[-6.15,-4.95,0],[-7.05,-4.95,0],[-7.05,-2.8,0],[0,-2.8,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(1.15,.98),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15),(2,H2,H-.12)]:
        baies=[Baie(-4.5,1.56,1.78,1.58,"jour","PapF"+str(niveau)+"A",INDIGO),Baie(4.5,1.56,1.78,1.58,"jour","PapF"+str(niveau)+"B",INDIGO)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=INDIGO))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","PapF"+str(niveau)+"C",INDIGO))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("e5dcca","d3dadd","e4d7bf")[niveau],bois=INDIGO,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("c9ced0","d3d8d1","e0d4c3")[niveau],bois=NOIX,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("d4d8d6","d9d4c6","e1cfbb")[niveau],bois=INDIGO,lambris=.80)
    hx0,hx1,hz0,hz1=-6.75,2.45,-6.19,-3.71
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(3.05,.34),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=NOIX,portee=1.92,aisseliers=False)
    escalier(d,-6.15,hx1,-4.95,1.68,H0,n=26,ouvert=False,retour=None,couleur=INDIGO)
    g=d.lot("GardePapetier","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=INDIGO,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=INDIGO,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    fx0,fx1,fz0,fz1=-2.6,5.8,-8.70,-6.25
    for x0,x1,z0,z1 in [(-f,f,r,fz0),(-f,f,fz1,.025),(-f,fx0,fz0,fz1),(fx1,f,fz0,fz1)]:
        sol(d,x0,x1,z0,z1,y=H2,teintes=("a68b7c","bda58e","ad9781","c5b099"),mat=BOIS,module=(3.05,.33),joindre=.005)
        poutres(d,x0,x1,z0,z1,H2-.26,ton=NOIX,portee=1.92,aisseliers=False)
    escalier(d,5.13,fx0,-7.475,1.65,H2,bas=H0,n=22,ouvert=False,retour=None,couleur=INDIGO)
    for z in (fz0+.09,fz1-.09):
        with g.repere((fx0+fx1)/2,H2,z):garde(g,fx1-fx0,barre=INDIGO,ornes=False)
        d.bloc(((fx0+fx1)/2,H2+.53,z),(fx1-fx0,1.06,.12),plan=False)
    with g.repere(fx1,H2,(fz0+fz1)/2,pi/2):garde(g,fz1-fz0,barre=INDIGO,ornes=False)
    d.bloc((fx1,H2+.53,(fz0+fz1)/2),(.12,1.06,fz1-fz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H2+H-.19,ton=NOIX,portee=1.925,aisseliers=True)


    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode)
        c,s=abs(cos(a)),abs(sin(a))
        d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Vente avant et fabrication arrière ; les grands dispositifs ont leur silhouette propre.
    for x,z,a,k in [(-5.1,-1.25,pi,0),(5.0,-1.28,pi,1),(-4.3,-8.60,0,2),(4.7,-8.60,0,1)]:
        serie("CasierPapier"+str(k),casier,k,x,z,0,2.5,.76,2.16,a)
    serie("PresseFeuillesA",presse,0,4.35,-4.78,0,2.40,1.60,2.76)
    serie("BacFeuillesA",bac,0,3.8,-7.0,0,2.30,1.42,1.35)
    meuble(Meuble("table","treteaux",2.4,.95,.94,36001,PALETTE),-1.6,-1.15,0)
    for i in range(2):d.serie("Feuillet"+str(i),(-2.24+1.25*i,.933,-1.15),.13*i,feuillet,i)
    meuble(Meuble("banc","coffre_siege",1.58,.56,.58,36002,PALETTE),-.6,-8.45,0)
    meuble(Meuble("rangement","commode",1.88,.65,1.10,36003,PALETTE),7.10,-4.70,0,pi/2)
    # Etage de séchage : racks de papier, table de tri, paquets et assise.
    for x,z,a,k in [(-5.2,-1.5,pi,0),(-2.2,-1.5,pi,1),(3.3,-1.5,pi,2),(-5.2,-8.55,0,1)]:
        serie("SechoirPapier"+str(k),sechoir,k,x,z,H0,2.40,.76,2.25,a)
    serie("CasierPapier2",casier,2,-7.19,-7.94,H0,2.5,.76,2.16,-pi/2)
    meuble(Meuble("table","etabli",2.35,.92,.95,36004,PALETTE),.45,-1.14,H0)
    for i in range(2):d.serie("Feuillet"+str(i),(-.23+1.25*i,H0+.943,-1.14),.13*i,feuillet,i)
    meuble(Meuble("banc","dossier",1.80,.62,1.12,36005,PALETTE),-7.1,-2.03,H0,-pi/2)
    meuble(Meuble("rangement","coffre",1.70,.69,.78,36006,PALETTE),6.95,-1.65,H0,pi/2)
    # Habitation : deux couchages distincts, rangements, papier et table de lecture.
    def lit_appui(s,x,z,a):
        nom,_=meuble(s,x,z,H2,a)
        # Sommier plein entre cadre et matelas, silhouettes historiques conservées.
        d.lots[nom[:-2]].taille_douce((0,.501,0),(s.largeur-.10,.022,s.profondeur-.10),LOGIS.ossature,BOIS,coupe=.004)
    lit_appui(Meuble("lit","alcove",1.58,2.1,1.56,36007,LOGIS),-5.8,-1.68,pi/2)
    lit_appui(Meuble("lit","montants",1.45,2.06,1.37,36008,LOGIS),5.65,-1.8,-pi/2)
    meuble(Meuble("rangement","commode",1.84,.70,1.18,36009,LOGIS),-6.85,-5.70,H2,-pi/2)
    meuble(Meuble("table","pied_central",1.64,1.22,.92,36010,LOGIS),1.95,-2.2,H2)
    d.serie("Feuillet2",(1.95,H2+.913,-2.2),.18,feuillet,2)
    meuble(Meuble("banc","treteaux_banc",1.54,.56,.52,36011,LOGIS),1.95,-3.35,H2)
    meuble(Meuble("rangement","etagere",2.05,.70,2.15,36012,LOGIS),6.95,-3.7,H2,pi/2)
    meuble(Meuble("rangement","coffre",1.72,.73,.68,36013,LOGIS),-6.1,-8.30,H2)
    # Décor textural en panneaux de papier, hors fenêtres et charpentes.
    for y,x,z,a,k in [(0,0,-9.1751,0,0),(0,7.755,-2.9,pi/2,1),(H0,-7.755,-1.25,-pi/2,2),(H2,2.28,-.339,pi,3),(H2,-7.755,-4.3,-pi/2,4)]:
        d.serie("FeuilletsMur"+str(k),(x,y+1.8,z),a,echantillon,k)
    t=d.lot("LosangesPapier","Ornements")
    for x in (-1,1):
        for j in range(12):
            with t.repere(x*.89,.017,-1.25-j*.13,x*pi/4):
                t.bloc((0,0,0),(.10,.017,.18),ROUILLE if j%3 else INDIGO,GRÈS)
    for y,h,locs in [(0,H0,[(-4.2,-1.5),(4.3,-1.5),(-4.3,-7.9),(4.3,-7.9),(5.0,-4.5)]),
       (H0,H,[(-5.2,-1.5),(3.3,-1.5),(-5.2,-8.45),(3.3,-5.7)]),(H2,H,[(-5.7,-1.6),(5.7,-1.6),(1.95,-2.3),(-5.3,-7.7),(6.30,-5.2)])]:
      for x,z in locs:
        haut=y+h-.67
        d.serie("LanternePapierH" if y>=H2 else "LanternePapierB",(x,haut,z),0,lanterne,.38,.484 if y>=H2 else .46,teinte="f4dfb7")
        d.lumiere((x,haut-.239,z),"f4dfb7",5.2,2.35,.15)
    for y in (0,H0,H2):
        for x in (-4.2,4.2):d.lumiere((x,y+2.10,-.62),"e9e3ce",4.0,.83)
    stations=[("Seuil",0,-1.71,0),("Casier",-5.1,-2.1,0),("Presse",2.8,-3.58,0),("Moule",2.1,-7.0,0),("Volée basse",-7.05,-4.95,0),("Palier bas",3.32,-4.95,H0),("Séchage",-5.2,-2.85,H0),("Tri",0,-2.85,H0),("Paquets",3.3,-2.85,H0),("Volée haute",6.62,-7.475,H0),("Palier haut",-3.55,-7.475,H2),("Alcôve",-5.6,-3.36,H2),("Lecture",.55,-2.2,H2),("Lit",5.65,-3.33,H2)]
    for nom,x,z,y in stations:d.repere(nom,x,z,y)
    for k,(nom,x,z,y) in enumerate(stations):
        targets=[(3.938134,1.191151,-1.198328),(-5.1,1.35,-1.25),(4.35,1.5,-4.78),(3.8,1.09,-7.0),(-1.0,2.3,-4.95),(3.3,H0+1.4,-1.5),(-5.2,H0+1.45,-1.5),(0,H0+1.15,-1.14),(3.3,H0+1.5,-1.5),(1,H0+2.2,-7.475),(-6.1,H2+.7,-8.30),(-5.8,H2+1.0,-1.68),(1.95,H2+.94,-2.2),(5.65,H2+.9,-1.8)]
        d.vue(("arrivee","casier","presse","moule","escalier1","palier1","sechage","tri","paquets","escalier2","palier2","alcove","lecture","lit")[k],(-4.4,y+1.67,-4.2) if k==11 else (x,y+1.67,z),targets[k],72 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100036 and len(p["volees"])==2 and len(p["vues"])==14
    assert abs(sum(v*v for v in p["dehors"])-1)<1e-4
    for nom,lot in d.lots.items():assert lot.faces and len(lot.uv2)==len(lot.sommets),nom
    assert max(x+w/2 for x,z,w,dep,y in p["pieces"]) <= L/2
    assert min(z-dep/2 for x,z,w,dep,y in p["pieces"]) >= -D
    assert max(y for x,z,w,dep,y in p["pieces"])==H2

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
