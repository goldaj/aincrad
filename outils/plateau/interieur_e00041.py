"""E00041 : atelier de savonnier original, sans attribution canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00041.py -- RACINE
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
CLE="e00041"; SCENE="SavonnierE00041"
L,D=13.866667159,12.632275673
H0,H=3.915621423,3.180355870
SEUIL=(2885.150508728,1222.891201172)
DEHORS=(-.311837471,.950135460); DOOR_W,DOOR_H=1.883333400,2.804030802
X=L/2-.18; ZF=-.125; ZR=-D+.18
INDIGO="7c4553"; ROUILLE="bb8655"; CUIVRE="ae8b53"; IVOIRE="e3d3b3"; BOIS_D="836049"; NOIX="554238"; LIN="d1b78f"; SAUGE="687f63"; PIERRE="acaaa0"
PAV=("cbba9e","c7a983","bbab98","d1bb9c")
LAMES=("b79673","bda381","ad8e75","b9a187")
PALETTE=Palette("805d43","c3a47e",INDIGO,CUIVRE,ROUILLE,IVOIRE)
LOGIS=Palette("6e5141","bb9e86","784d57","ae9369","a06d4d","e1ceab")
TEINTES=("99697b","ca9a6d","bda158","718565","8b657b","e0d0b1")


def savon(m,mode):
    # Petits pains moulés de trois silhouettes distinctes, sans recette.
    if mode%3==0:
        m.taille_douce((0,.072,0),(.38,.144,.24),TEINTES[mode%6],ÉMAIL,coupe=.054)
    elif mode%3==1:
        m.fut((0,0,0),(0,.13,0),.145,.145,TEINTES[mode%6],ÉMAIL,16)
        m.couronne(0,.132,0,.113,.013,IVOIRE,ÉMAIL,16)
    else:
        m.taille_douce((0,.065,0),(.38,.13,.22),TEINTES[mode%6],ÉMAIL,coupe=.036)
        for i in range(-2,3):
            m.courbe([(i*.06-.023,.131,-.065),(i*.06,.135,0),(i*.06+.023,.131,.065)],.009,IVOIRE,ÉMAIL,5)
    m.boule((0,.145 if mode%3==0 else .135,0),(.028,.009,.022),IVOIRE,ÉMAIL,8,4)

def moule(m,mode):
    # Cadres démontables sur étal de production, cavités individualisées.
    for x in (-.96,.96):
        for z in (-.40,.40):m.poutre((x,0,z),(x,.91,z),.14,BOIS_D,BOIS)
        m.taille_douce((x,.40,0),(.18,.12,.95),NOIX,BOIS,coupe=.025)
    m.taille_douce((0,.925,0),(2.26,.15,1.20),NOIX,BOIS,coupe=.045)
    for x in (-.97,.97):
        m.taille_douce((x,1.109,0),(.12,.22,.93),CUIVRE,BOIS,coupe=.020)
    for z in (-.42,.42):
        m.taille_douce((0,1.109,z),(1.85,.22,.11),CUIVRE,BOIS,coupe=.020)
    for x in (-.61,-.30,0,.30,.61):
        m.taille_douce((x,1.084,0),(.045,.17,.76),BOIS_D,BOIS,coupe=.008)
    for z in (-.14,.14):
        m.taille_douce((0,1.084,z),(1.84,.17,.045),BOIS_D,BOIS,coupe=.008)
    for j in range(3):
        for i in range(6):
            if (i+j+mode)%5==0:continue
            x=(i-2.5)*.30;z=(j-1)*.28
            m.taille_douce((x,1.069,z),(.235,.14,.205),TEINTES[(i+j+mode)%6],ÉMAIL,coupe=.029)
    # Bac annexe de réserve à côté.
    m.taille_douce((0,.55,0),(2.05,.08,.92),BOIS_D,BOIS,coupe=.028)
    for x in (-.65,0,.65):m.taille_douce((x,.67,0),(.50,.16,.50),LIN,BOIS,coupe=.045)

def decoupe(m,mode):
    # Cadre à fil sur berceau, géométrie décorative non fonctionnelle.
    for x in (-.90,.90):
        for z in (-.40,.40):m.poutre((x,0,z),(x,.95,z),.14,BOIS_D,BOIS)
    m.taille_douce((0,.95,0),(2.20,.12,1.14),NOIX,BOIS,coupe=.045)
    m.taille_douce((0,1.0515,0),(1.60,.085,.65),CUIVRE,BOIS,coupe=.042)
    for z in (-.32,.32):
        m.taille_douce((0,1.14,z),(1.62,.12,.10),BOIS_D,BOIS,coupe=.025)
    for i in range(4):
        x=-.55+i*.24
        m.taille_douce((x,1.183,0),(.22,.18,.48),TEINTES[(i+mode)%6],ÉMAIL,coupe=.024)
    for x in (-.80,.80):
        m.poutre((x,1.07,-.04),(x,1.97,-.04),.11,CUIVRE,BOIS)
        m.poutre((x,1.07,-.35),(x,1.55,-.04),.10,BOIS_D,BOIS)
    m.poutre((-.80,1.97,-.04),(.80,1.97,-.04),.11,CUIVRE,BOIS)
    for i in range(6):
        x=-.70+i*.28
        m.fut((x,1.093,.06),(x,1.92,-.04),.008,.008,"929094",FER,6)
    m.fut((0,1.99,-.04),(0,2.13,-.04),.044,.044,NOIX,BOIS,10)
    m.boule((0,2.16,-.04),(.07,.04,.07),CUIVRE,BOIS,10,5)

def etal(m,mode):
    # Présentoir en alcôves ouvertes et paliers, formats ronds/rectangulaires.
    m.taille_douce((0,1.11,-.29),(2.38,2.22,.11),NOIX,BOIS,coupe=.038)
    for x in (-1.12,1.12):
        m.taille_douce((x,1.11,0),(.15,2.22,.62),INDIGO,BOIS,coupe=.028)
    for j,y in enumerate((.11,.60,1.09,1.58,2.17)):
        m.taille_douce((0,y,0),(2.40,.075,.68),BOIS_D,BOIS,coupe=.025)
        if j==4:continue
        for i in range(5):
            with m.repere((i-2)*.44,y+.039,.09):
                savon(m,(i+j+mode)%6)
        for i in range(5):
            if (i+j+mode)%2:continue
            with m.repere((i-2)*.44,y+.039,-.20):savon(m,(i+j+mode+1)%6)
    m.taille_douce((0,2.23,0),(2.50,.11,.73),INDIGO,BOIS,coupe=.032)
    losange(m,0,2.23,.385,.17,.065,IVOIRE,BOIS,.025)

def paquet(m,mode):
    w=.45+.03*(mode%3);p=.31+.025*(mode%3);h=.19+.02*(mode%3)
    m.taille_douce((0,h/2,0),(w,h,p),LIN,ÉTOFFE,coupe=.035)
    for x in (-w*.29,w*.29):
        m.courbe([(x,.005,-p/2),(x,h+.01,-p/2),(x,h+.01,p/2),(x,.005,p/2)],.012,ROUILLE,ÉTOFFE,5)
    m.taille_douce((0,h+.016,0),(.17,.023,.12),IVOIRE,ÉTOFFE,coupe=.016)
    m.boule((0,h+.032,0),(.034,.009,.035),INDIGO,ÉMAIL,8,4)

def caisse(m,mode):
    w=.92+.10*(mode%2);p=.69;h=.55+.05*(mode%2)
    m.taille_douce((0,h*.50,0),(w,h,p),BOIS_D,BOIS,coupe=.033)
    for x in (-w*.39,w*.39):
        m.taille_douce((x,h*.50,p*.515),(.10,h*.91,.05),NOIX,BOIS,coupe=.012)
    for y in (.16,.34):
        m.taille_douce((0,y,p*.53),(w*.91,.018,.020),CUIVRE,BOIS,coupe=.004)
    m.taille_douce((0,h*.53,p*.55),(.24,.17,.035),IVOIRE,BOIS,coupe=.014)

def enseigne(m,mode):
    m.taille_douce((0,0,-.045),(1.58,1.08,.12),NOIX,BOIS,coupe=.040)
    cadre(m,0,0,.04,1.46,.96,.075,CUIVRE,profondeur=.03)
    # Emblème: trois ovales en relief et feuillage abstrait, aucun texte.
    for x,y,rr in [(-.39,.02,.17),(0,.08,.22),(.39,.02,.17)]:
        m.boule((x,y,.075),(rr,rr*.72,.055),TEINTES[(mode+int((x+.4)*4))%6],ÉMAIL,16,8)
        m.courbe([(x-rr*.60,y-.04,.135),(x,y+.05,.135),(x+rr*.60,y-.04,.135)],.010,IVOIRE,ÉMAIL,5)
    for x in (-.34,.34):
        m.courbe([(x,-.32,.076),(x*.60,-.20,.076),(0,-.24,.076)],.014,SAUGE,BOIS,6)

def tablier(m,mode):
    # Tablier suspendu sur deux chevilles : silhouette textile indépendante.
    m.taille_douce((0,.45,-.04),(1.2,.15,.115),BOIS_D,BOIS,coupe=.035)
    for x in (-.37,.37):
        m.fut((x,.45,0),(x,.45,.11),.033,.033,CUIVRE,BOIS,10)
    pts=[(-.3,.39,.075),(.3,.39,.075),(.25,.08,.105),(.42,-.49,.12),(-.42,-.49,.12),(-.25,.08,.105)]
    ton=("b7a077","b59a9d")[mode%2]
    m.face(pts,ton,ÉTOFFE)
    m.face(list(reversed([(x,y,z-.014) for x,y,z in pts])),ton,ÉTOFFE)
    m.courbe([(-.3,.39,.08),(-.37,.45,.11),(-.2,.39,.08)],.018,IVOIRE,ÉTOFFE,6)
    m.courbe([(.3,.39,.08),(.37,.45,.11),(.2,.39,.08)],.018,IVOIRE,ÉTOFFE,6)
    m.courbe([(-.35,-.43,.13),(.35,-.43,.13)],.012,ROUILLE,ÉTOFFE,6)
    m.bloc((.12,-.14,.15),(.235,.189,.026),INDIGO,ÉTOFFE)

def echantillons_savon(m,mode):
    # Tableau peu profond avec six formes moulées montées sur des tablettes.
    m.taille_douce((0,0,-.045),(1.68,1.10,.12),NOIX,BOIS,coupe=.04)
    for y in (-.40,.07):
        m.taille_douce((0,y,.15),(1.60,.07,.29),BOIS_D,BOIS,coupe=.025)
        for i in range(3):
            with m.repere((i-1)*.49,y+.04,.16):savon(m,(i+mode)%6)
    cadre(m,0,0,.03,1.67,1.09,.07,CUIVRE,profondeur=.047)

def construit():
    d=Interieur(100041,"Savonnerie du pain de rose","Porte du savonnier",SEUIL,DEHORS,ambiance="boutique",recul=2.45)
    d.plan.update(court="Savonnerie",superpose=True,largeur_entree=.78,largeur_sortie=.78,portee=3.5,accueil=1.71,regard=-0.12,orientation_accueil=0.9,
        eclairage={"fond":"c0aaab","ambiant":"e7d8c7","energie":.32,"brume":"b9a3a1","densite":.0024,"lueur":.35},
        axe=[[0,0],[0,-1.71],[0,-3.15],[-5.85,-3.15],[-5.85,-8.2]],
        parcours=[[0,-3.15,0],[-5.85,-3.15,0],[-5.85,-8.2,0],[-4.78,-8.2,0],[2.8,-8.2,H0],[3.75,-8.2,H0],
          [3.75,-5.75,H0],[0,-5.75,H0],[-4.20,-5.75,H0],[0,-5.75,H0],[3.75,-5.75,H0],[3.75,-8.2,H0],
          [3.75,-10.65,H0],[3.75,-8.2,H0],[2.8,-8.2,H0],[-4.78,-8.2,0],[-5.85,-8.2,0],[-5.85,-3.15,0],[0,-3.15,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(1.15,.98),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15)]:
        baies=[Baie(-4.5,1.56,1.78,1.58,"jour","SavF"+str(niveau)+"A",INDIGO),Baie(4.5,1.56,1.78,1.58,"jour","SavF"+str(niveau)+"B",INDIGO)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=INDIGO))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","SavF"+str(niveau)+"C",INDIGO))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("e4cfae","e3d6c1")[niveau],bois=INDIGO,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("d6bfa6","e0d0b7")[niveau],bois=NOIX,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("e2d5bf","dcd0b6")[niveau],bois=INDIGO,lambris=.80)
    hx0,hx1,hz0,hz1=-5.4,2.8,-9.45,-6.95
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(3.05,.34),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=NOIX,portee=1.92,aisseliers=False)
    escalier(d,-4.78,hx1,-8.2,1.66,H0,n=24,ouvert=False,retour=None,couleur=INDIGO)
    g=d.lot("GardeSavonnier","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=INDIGO,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=INDIGO,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H0+H-.19,ton=NOIX,portee=1.8,aisseliers=True)

    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode)
        c,s=abs(cos(a)),abs(sin(a))
        d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Boutique autour de l'entrée ; chaque casier a ses pains et arrangements.
    for x,z,a,k in [(-4.3,-1.30,pi,0),(4.3,-1.30,pi,1),(-3.9,-11.65,0,2),(4.0,-11.65,0,1)]:
        serie("EtalSavons"+str(k),etal,k,x,z,0,2.52,.8,2.30,a)
    meuble(Meuble("table","pied_central",1.82,1.18,.92,41001,PALETTE),2.65,-4.18,0)
    for i in range(2):d.serie("PaquetSavon"+str(i),(2.25+i*.82,.919,-4.18),.2*i,paquet,i)
    meuble(Meuble("table","treteaux",2.35,.95,.94,41002,PALETTE),-3.2,-4.65,0)
    for i in range(3):
        d.serie("Savon"+str(i),(-3.92+i*.72,.939,-4.65),i*.14,savon,i)
    meuble(Meuble("banc","coffre_siege",1.65,.58,.58,41003,PALETTE),-3.2,-5.75,0)
    serie("MouleSavonsA",moule,0,4.35,-7.2,0,2.36,1.26,1.26)
    serie("DecoupeSavonsA",decoupe,1,1.25,-11.15,0,2.30,1.23,2.23)
    meuble(Meuble("rangement","commode",1.8,.66,1.10,41004,PALETTE),5.87,-4.82,0,pi/2)
    # Etage logis et stocks, tables/paquets distincts; étals bas sous aisseliers.
    def lit_appui(s,x,z,a=0.):
        nom,_=meuble(s,x,z,H0,a)
        # Sommier plein entre cadre et matelas, silhouettes historiques conservées.
        d.lots[nom[:-2]].taille_douce((0,.501,0),(s.largeur-.10,.022,s.profondeur-.10),LOGIS.ossature,BOIS,coupe=.004)
    lit_appui(Meuble("lit","baldaquin",1.66,2.10,2.28,41005,LOGIS),-4.75,-1.95,pi/2)
    meuble(Meuble("rangement","coffre",1.8,.73,.68,41006,LOGIS),-5.55,-4.95,H0,-pi/2)
    meuble(Meuble("table","etabli",2.25,1.0,.95,41007,PALETTE),3.7,-2.05,H0)
    for i in range(2):d.serie("PaquetSavon"+str(i),(3.10+1.18*i,H0+.949,-2.05),.13*i,paquet,i)
    meuble(Meuble("banc","dossier",1.74,.58,1.08,41008,LOGIS),3.7,-3.15,H0)
    meuble(Meuble("rangement","etagere",2.0,.65,1.96,41009,LOGIS),5.92,-5.35,H0,pi/2)
    lit_appui(Meuble("lit","montants",1.40,2.03,1.35,41010,LOGIS),-.3,-1.52)
    meuble(Meuble("rangement","commode",1.74,.66,1.12,41011,LOGIS),-5.87,-11.0,H0,-pi/2)
    serie("EtalSavons2",etal,2,1.85,-11.58,H0,2.52,.8,2.30)
    for x,z,k in [(-3.7,-11.5,0),(-2.35,-11.5,1),(-1.1,-11.5,0),(5.65,-11.55,1)]:
        serie("CaisseSavons"+str(k),caisse,k,x,z,H0,1.05,.74,.62)
    for y,x,z,a,k in [(0,0,-12.2283,0,0),(0,-6.52933,-5.25,-pi/2,1),(H0,2.2,-.349,pi,2),(H0,-6.52933,-3.45,-pi/2,3)]:
        d.serie("EmblemeSavon"+str(k),(x,y+(1.45 if k==3 else 1.65),z),a,enseigne,k)
    # Textile de métier et étagères d'échantillons, deux accessoires distincts.
    for y,x,z,a,k in [(0,6.53683,-3.15,pi/2,0),(0,6.53683,-9.6,pi/2,1),(H0,-6.53683,-7.2,-pi/2,0),(H0,6.53683,-9.0,pi/2,1)]:
        d.serie("TablierSavon"+str(k),(x,y+1.50,z),a,tablier,k)
    for y,x,z,a,k in [(0,-6.52933,-2.05,-pi/2,0),(0,-6.52933,-10.0,-pi/2,1),(H0,-2.8,-12.2283,0,2),(H0,6.52933,-2.4,pi/2,1)]:
        d.serie("EchantillonSavon"+str(k),(x,y+1.45,z),a,echantillons_savon,k)
    t=d.lot("CheminSavonnerie","Ornements")
    for j in range(12):
        for side in (-1,1):
            with t.repere(side*.78,.017,-1.25-j*.13,side*pi/4):
                t.bloc((0,0,0),(.12,.017,.19),ROUILLE if j%3 else INDIGO,GRÈS)
    for y,h,locs in [(0,H0,[(-4.3,-1.5),(4.3,-1.5),(-3.2,-4.65),(2.65,-4.18),(4.35,-7.2),(-3.9,-11.35),(1.25,-11.1),(4.0,-11.35)]),
          (H0,H,[(-4.4,-1.6),(-.3,-1.6),(3.7,-2.1),(-4.0,-5.3),(4.0,-5.7),(1.85,-11.2),(-3.8,-11.2)])]:
        for x,z in locs:
            haut=y+h-.66
            d.serie("LanterneSavonH" if y else "LanterneSavonB",(x,haut,z),0,lanterne,.38,.474 if y else .46,teinte="f5dfbd")
            d.lumiere((x,haut-.239,z),"f5dfbd",5.2,2.45,.16)
    for y in (0,H0):
        for x in (-4.2,4.2):d.lumiere((x,y+2.10,-.62),"e9e3ce",4.0,.83)
    stations=[("Seuil",0,-1.71,0),("Etal",-4.3,-2.15,0),("Pains",-3.2,-3.7,0),("Paquets",2.65,-3.13,0),("Moule",2.6,-6.92,0),("Coupe",1.25,-10.0,0),("Volée",-5.85,-8.2,0),("Palier",3.75,-8.2,H0),("Emballage",3.7,-1.05,H0),("Logis",-4.75,-3.37,H0),("Réserve",2.1,-10.48,H0),("Coffre",-4.2,-5.75,H0)]
    targets=[(-3.110775,1.191151,-4.178559),(-4.3,1.5,-1.30),(-3.2,1.05,-4.65),(2.65,1.05,-4.18),(4.35,1.02,-7.2),(1.25,1.40,-11.15),(-1.0,2.2,-8.2),(4.2,H0+1.35,-5.35),(3.7,H0+1.12,-2.05),(-4.75,H0+1.10,-1.95),(1.85,H0+1.35,-11.58),(-5.55,H0+.44,-4.95)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y)
        d.vue(("arrivee","etal","pains","paquets","moule","coupe","escalier","palier","emballage","logis","reserve","coffre")[k],(x,y+1.67,z),targets[k],72 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100041 and len(p["volees"])==1 and len(p["vues"])==12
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
