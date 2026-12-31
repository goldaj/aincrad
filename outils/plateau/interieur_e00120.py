"""E00120 : Maison de la guilde du méridien, création originale, non canonique.
Recette native indépendante; aucun moteur ni inventaire modifié.
"""
from pathlib import Path
import math, json, sys, os, heapq
from math import pi, tau, sin, cos, sqrt

ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
import interieurs_001_blender as atelier
from interieurs_001_blender import Interieur, profil
from ensembles_blender import SCENES
from charpente_logis import Baie, mur, huis, sol, garde, escalier, suspension, croisee, point, poutres
from maillage import BOIS, CHAUX, BLOC, GRÈS, FER, LAITON, ÉTOFFE, ÉMAIL, PLEIN, LAMPE, VITRE, melange

CLE="e00120"; SCENE="E00120"; ID=100120
SEUIL=(3466.659060364,1253.359111938); DEHORS=(.400349043,-.916362725)
W=21.918577025; D=11.634758456; H=4.289751933; U=3.309632477
SX=1.317222177; SY=1.064190507; SZ=1.136206880
DW=2.976922120; DH=2.918010370
X=W/2-.16; FRONT=-.10; BACK=-D+.16
XL=-X+.12; XR=X-.12; ZL=BACK+.12; ZR=FRONT-.12
P=-1.60; Q=5.75; STAIR_Z=-9.16; STAIR_W=1.60
HOLE0=STAIR_Z-.90; HOLE1=STAIR_Z+.90
PINE="937b51"; OAK="664a36"; DARK="3b3830"; WALNUT="7e513a"
TEAL="2c6265"; MOSS="7b937b"; OCHRE="c7a364"; RUST="a95d4c"
LINEN="e4d7b8"; SILVER="999a8d"; BRASS="b89452"; IRON="474b4e"
WALL="d4c6a9"; STONE="a79c86"; BLUE="486684"

class BaieGuilde(Baie):
    def poser(self,d,origine,a,ep):
        if self.type=="depoli":
            d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
        else:super().poser(d,origine,a,ep)

def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,0,-.049),(w,h,.019),"c7d7c6",VITRE)

def fenetres(level,side):
    span=W if side%2==0 else D
    scale=SX if side%2==0 else SZ
    n=max(2,round(span/scale/3.87))
    if side==0 and n%2==0:n+=1
    if side%2:n=2
    result=[]
    for i in range(n):
        if level==0 and side==0 and i==n//2:
            result.append(huis(0,DW,DH,ferme=True,modele="GuildeMeridien",couleur=TEAL));continue
        u=-(i+.5-n/2)*span/n
        ferme=(i+6*4+side*5+level*3)%11==3
        typ="clos" if ferme else "depoli"
        result.append(BaieGuilde(u,min(1.37*scale,span/n*.426),(1.937 if level==0 else 1.548)*SY,(1.481 if level==0 else 1.376)*SY,
                                typ,f"Meridien{level}{side%2}{typ.title()}",TEAL))
    return result

def architecture(d):
    # Coque métrique, baies des modèles Cite6, porte extérieure exacte.
    for lev,y,h in ((0,0,H),(1,H,U)):
        color=WALL if lev==0 else "c3cdbf"
        mur(d,0,FRONT,2*X,h-.04,y=y,a=pi,baies=fenetres(lev,0),ton=color,ep=.20,bois=TEAL,lambris=.86)
        mur(d,0,BACK,2*X,h-.04,y=y,baies=fenetres(lev,2),ton=color,ep=.20,bois=TEAL,lambris=.86)
        for side,sgn in ((1,1),(3,-1)):
            mur(d,sgn*X,(FRONT+BACK)/2,FRONT-BACK,h-.04,y=y,a=sgn*pi/2,baies=fenetres(lev,side),ton=color,ep=.20,bois=TEAL,lambris=.86)
    # Rez : seuil dans un vestibule, aile gauche enfilade commune/réserve,
    # aile droite briefing/atelier. Deux lignes de cloison volontairement
    # décalées, arrêt avant la façade et devant le palier de la cage.
    sol(d,XL,-3.3,ZL,-5.75,teintes=("9f8d76","a59175","baaa8c"),mat=BOIS,module=(1.34,.22))
    sol(d,XL,-3.3,-5.75,ZR,teintes=("aa8b64","b39770","9b805d"),mat=BOIS,module=(1.67,.24))
    sol(d,-3.3,3.8,ZL,ZR,teintes=("adab96","b7af92","a49c88"),mat=GRÈS,module=(.61,.51),joindre=.008)
    sol(d,3.8,XR,ZL,-5.50,teintes=("a58d6f","b99e72","917753"),mat=BOIS,module=(1.9,.26))
    sol(d,3.8,XR,-5.50,ZR,teintes=("b0a081","b7aa8c","a69a7f"),mat=GRÈS,module=(.66,.47),joindre=.008)
    # Cloisons basses avec arches ouvertes, et retour transversal loin
    # des travées de pignon. Le hall se décale sur la droite au retour.
    mur(d,-3.30,-3.55,5.50,H-.24,a=pi/2,cloison=True,ep=.20,ton="d9ceb7",bois=TEAL,lambris=.79,
        baies=[huis(.20,1.85,2.50,modele="Commune")])
    mur(d,(-3.3+XL)/2,-5.88,(-3.3-XL),H-.24,cloison=True,ep=.20,ton="c5b89d",bois=TEAL,lambris=.82,
        baies=[huis(0,1.65,2.42,modele="Reserve")])
    mur(d,2.70,-3.30,5.15,H-.24,a=pi/2,cloison=True,ep=.20,ton="dce0ca",bois=TEAL,lambris=.88,
        baies=[huis(-.25,1.80,2.50,modele="Briefing")])
    # L'enfilade des deux ailes laisse une alcôve d'équipement ouverte.
    mur(d,(2.70+XR)/2,-5.62,(XR-2.70),H-.24,cloison=True,ep=.20,ton="c1c9b5",bois=TEAL,lambris=.79,
        baies=[huis(.35,1.85,2.45,modele="Atelier")])
    # Trémie réelle et volée native 22 girons; garde sur trois rives.
    sol(d,XL,XR,HOLE1,ZR,y=H,teintes=("a38d6e","ae997d","9c8260"),module=(1.56,.23))
    sol(d,XL,P,HOLE0,HOLE1,y=H,teintes=("a48b6e","be9e72","a18c70"))
    sol(d,Q,XR,HOLE0,HOLE1,y=H,teintes=("a48b6e","be9e72","a18c70"))
    sol(d,XL,XR,ZL,HOLE0,y=H,teintes=("a48b6e","be9e72","a18c70"))
    escalier(d,P,Q,STAIR_Z,STAIR_W,H,n=22,ouvert=False,retour=None,couleur=TEAL)
    g=d.lot("GardeMeridien","Charpente")
    for border in (HOLE0,HOLE1):
        with g.repere((P+Q)/2+.12,H,border):garde(g,Q-P-.24,haut=1.05,barre=TEAL,ornes=False)
        d.bloc(((P+Q)/2,H+.52,border),(Q-P,1.04,.10),plan=True)
    with g.repere(P,H,STAIR_Z,pi/2):garde(g,HOLE1-HOLE0-.15,haut=1.05,barre=TEAL,ornes=False)
    d.bloc((P,H+.52,STAIR_Z),(.10,1.04,HOLE1-HOLE0),plan=True)
    # Étage haut : couchettes d'expédition, lecture et repos ouvert.
    mur(d,-3.98,-3.74,5.65,U-.24,y=H,a=pi/2,cloison=True,ep=.19,ton="dce0ca",bois=BLUE,lambris=.72,
        baies=[huis(.25,1.65,2.32,modele="Dortoir")])
    mur(d,4.20,-3.14,4.80,U-.24,y=H,a=pi/2,cloison=True,ep=.19,ton="c7d1ca",bois=BLUE,lambris=.77,
        baies=[huis(-.15,1.72,2.34,modele="Lecture")])
    poutres(d,XL,XR,HOLE1+.20,ZR,H-.28,fermer=False,ton=OAK,portee=2.40,aisseliers=False)
    poutres(d,XL,XR,ZL,ZR,H+U-.24,ton=OAK,portee=2.12,aisseliers=False)

# Formes originales : matériaux natifs et reliefs lisibles à hauteur des yeux.
def badge(m,x,y,z,r=.19):
    # Etoile/rose fictive en relief, ni emblème officiel ni copie.
    for i in range(8):
        a=tau*i/8
        m.face([(x,y,z),(x+r*.62*cos(a-.30),y+r*.62*sin(a-.30),z+.009),
                (x+r*cos(a),y+r*sin(a),z+.022),(x+r*.62*cos(a+.30),y+r*.62*sin(a+.30),z+.009)],BRASS,LAITON)
        m.face([(x,y,z),(x+r*.62*cos(a+.30),y+r*.62*sin(a+.30),z-.009),
                (x+r*cos(a),y+r*sin(a),z-.022),(x+r*.62*cos(a-.30),y+r*.62*sin(a-.30),z-.009)],BRASS,LAITON)

def livre(m,x,y,z,w=.32,h=.44,t=.072,col=TEAL):
    m.taille_douce((x,y+t*.5,z),(w,t,h),LINEN,ÉTOFFE,coupe=.012)
    for yy in (y+.009,y+t-.009):m.bloc((x,yy,z),(w+.027,.014,h+.025),col,BOIS)
    m.courbe([(x-w/2-.012,y+.013,z-h/2),(x-w/2-.024,y+t/2,z),(x-w/2-.012,y+t-.012,z+h/2)],.016,col,BOIS,6)

def rondelle(m,x,y,z,r=.08,c=BRASS):
    m.fut((x,y,z),(x,y+.027,z),r,r,c,LAITON,12)

def comptoir(m):
    # Front bombé par cinq panneaux inclinés, niche et registre de prêt.
    for i in range(5):
        x=(i-2)*.34
        m.taille_douce((x,.43,.075+.026*cos(i*pi/4)),(.332,.86,.54),OAK,BOIS,coupe=.022)
        m.bloc((x,.53,.355+.026*cos(i*pi/4)),(.24,.47,.045),TEAL,BOIS)
        for k in range(3):m.bloc((x-.075+k*.075,.53,.387),(.026,.38,.025),PINE,BOIS)
    m.taille_douce((0,.93,.01),(1.89,.16,.79),WALNUT,BOIS,coupe=.045)
    livre(m,-.48,1.021,-.08,.38,.46,.085,RUST)
    for i in range(4):rondelle(m,.23+i*.11,1.017,.17,.031)
    m.fut((.51,1.02,-.18),(.51,1.17,-.18),.063,.052,IRON,FER,16)
    m.courbe([(.51,1.15,-.18),(.57,1.26,-.12),(.63,1.37,-.08)],.013,BRASS,LAITON,7)

def table_commune(m):
    # Plateau octogonal allongé, trois piètements en X; service partagé.
    for x in (-1.20,0,1.20):
        for s in (-1,1):m.poutre((x,.07,s*.43),(x,.76,-s*.25),.115,OAK,BOIS,.14)
        m.poutre((x,.32,-.41),(x,.32,.41),.095,DARK,BOIS)
    m.poutre((-1.26,.32,0),(1.26,.32,0),.17,OAK,BOIS)
    m.taille_douce((0,.83,0),(3.25,.17,1.27),WALNUT,BOIS,coupe=.09)
    m.taille_douce((0,.927,0),(2.86,.016,.39),TEAL,ÉTOFFE,coupe=.035)
    for i in range(9):
        x=(i-4)*.29
        m.face([(x,.938,-.13),(x+.10,.94,0),(x,.938,.13),(x-.10,.94,0)],OCHRE,ÉTOFFE)
    for x,z in ((-1.10,-.33),(-.58,.33),(.56,-.33),(1.12,.33)):
        profil(m,x,.93,z,[(0,.06),(.02,.13),(.035,.16),(.055,.15)],LINEN,ÉMAIL,16)
    profil(m,0,.939,0,[(0,.09),(.035,.17),(.11,.25),(.16,.27),(.17,.23)],MOSS,ÉMAIL,24)
    for i in range(5):
        a=i*tau/5;m.boule((.14*cos(a),1.08,.14*sin(a)),(.066,.075,.066),RUST if i%2 else OCHRE,ÉMAIL,10,7)

def banc_guilde(m):
    for x in (-1.02,0,1.02):
        for z in (-.22,.22):m.taille_douce((x,.27,z),(.11,.54,.11),OAK,BOIS,coupe=.023)
    m.taille_douce((0,.56,0),(2.33,.16,.53),PINE,BOIS,coupe=.04)
    for i in range(3):m.taille_douce(((i-1)*.70,.665,.02),(.65,.07,.45),TEAL if i!=1 else RUST,ÉTOFFE,coupe=.055)
    for x in (-1.06,1.06):
        m.poutre((x,.61,-.23),(x,1.22,-.27),.095,OAK,BOIS)
    m.taille_douce((0,1.14,-.27),(2.20,.15,.11),OAK,BOIS,coupe=.024)
    for i in range(9):
        x=(i-4)*.225;m.poutre((x,.72,-.245),(x+.04,1.08,-.27),.048,WALNUT,BOIS)

def briefing(m):
    # Table à carte de relief abstraite, mini collines et repères sculptés.
    # Pas de copie d'une carte canonique; l'échelle est une maquette fictive.
    for s in (-1,1):
        m.taille_douce((s*.94,.39,0),(.28,.78,1.01),DARK,BOIS,coupe=.06)
        m.bloc((s*.94,.23,0),(.49,.12,1.18),OAK,BOIS)
    m.taille_douce((0,.83,0),(2.65,.18,1.72),WALNUT,BOIS,coupe=.06)
    m.bloc((0,.94,0),(2.36,.045,1.43),OCHRE,BOIS)
    def elevation(x,z):return .982+.13*math.exp(-((x+.48)**2*4+(z+.16)**2*7))+.10*math.exp(-((x-.65)**2*4+(z-.24)**2*12))
    for ix in range(19):
        for iz in range(11):
            a=-1.12+ix*2.24/19;b=-.67+iz*1.34/11
            x2=a+2.24/19;z2=b+1.34/11
            pts=[(x,elevation(x,z),z) for x,z in ((a,b),(x2,b),(x2,z2),(a,z2))]
            color="739888" if abs(a+b*.55)<.09 else (MOSS if elevation(a,b)>.99 else "bfaa7a")
            m.face(pts,color,BOIS)
    for x,z,col in ((-.79,.31,TEAL),(.56,-.27,RUST),(.11,.11,OCHRE)):
        y=elevation(x,z)
        m.fut((x,y,z),(x,y+.13,z),.034,.024,col,BOIS,10)
        m.boule((x,y+.15,z),(.043,.043,.043),BRASS,LAITON,9,6)
    for x,z in ((-1.16,-.71),(1.16,.71)):
        m.fut((x,.950,z),(x,1.14,z),.043,.038,IRON,FER,10)

def sac(m,x,y,z,col=RUST):
    # Sac de voyage souple à boucle, roulé de toile et sangles.
    m.taille_douce((x,y+.26,z),(.47,.52,.33),col,ÉTOFFE,coupe=.075)
    m.taille_douce((x,y+.45,z+.02),(.49,.15,.37),WALNUT,BOIS,coupe=.04)
    for xx in (x-.14,x+.14):
        m.bloc((xx,y+.28,z+.18),(.038,.41,.018),OAK,BOIS)
        m.bloc((xx,y+.24,z+.194),(.057,.064,.023),BRASS,LAITON)
        m.courbe([(xx,y+.11,z-.16),(xx-.045,y+.27,z-.23),(xx,y+.43,z-.16)],.016,WALNUT,BOIS,7)
    m.fut((x-.235,y+.60,z),(x+.235,y+.60,z),.095,.095,LINEN,ÉTOFFE,14)
    for xx in (x-.15,x+.15):m.fut((xx-.015,y+.60,z),(xx+.015,y+.60,z),.109,.109,OAK,BOIS,12)

def coffre(m):
    # Coffre de prêt à couvercle nervuré, ferrures et charnières.
    m.taille_douce((0,.36,0),(1.44,.72,.72),PINE,BOIS,coupe=.055)
    m.taille_douce((0,.78,0),(1.51,.19,.80),OAK,BOIS,coupe=.04)
    for x in (-.49,.49):
        m.bloc((x,.39,.373),(.102,.71,.036),IRON,FER)
        m.bloc((x,.87,0),(.101,.032,.77),IRON,FER)
        for y in (.16,.65):m.boule((x,y,.403),(.027,.027,.018),BRASS,LAITON,8,6)
    m.bloc((0,.57,.404),(.16,.22,.038),IRON,FER)
    m.fut((0,.58,.423),(0,.58,.449),.043,.037,BRASS,LAITON,14)

def rayons(m):
    # Rayonnage d'usage, sacs et rouleaux. 3 travées, 2 niveaux.
    for x in (-1.13,0,1.13):
        m.taille_douce((x,1.09,-.25),(.105,2.18,.13),OAK,BOIS,coupe=.02)
        m.bloc((x,.10,.01),(.18,.20,.63),DARK,BOIS)
    for y in (.25,1.06,1.91):
        m.taille_douce((0,y,0),(2.39,.11,.73),PINE,BOIS,coupe=.024)
    for i,x in enumerate((-.75,-.24,.33,.79)):
        if i%2==0:sac(m,x,.31,0,RUST if i==0 else TEAL)
        else:m.taille_douce((x,.46,0),(.39,.30,.46),WALNUT,BOIS,coupe=.03)
    for i,x in enumerate((-.76,-.22,.39,.81)):
        m.fut((x-.19,1.22,0),(x+.19,1.22,0),.095,.095,LINEN if i%2 else MOSS,ÉTOFFE,12)
        m.bloc((x,1.31,0),(.035,.030,.18),OAK,BOIS)

def reparation(m):
    # Table de couture de voyage, outils non martiaux, cuir, bobines.
    for x in (-.78,.78):
        for z in (-.32,.32):m.taille_douce((x,.44,z),(.12,.88,.13),OAK,BOIS,coupe=.02)
    m.taille_douce((0,.91,0),(1.95,.16,.94),PINE,BOIS,coupe=.045)
    m.taille_douce((-.37,1.003,.06),(.78,.022,.54),RUST,ÉTOFFE,coupe=.05)
    for i in range(8):
        x=-.68+i*.085;m.poutre((x,1.019,.31),(x+.034,1.023,.27),.011,LINEN,ÉTOFFE)
    for i in range(3):
        x=.30+i*.24
        m.fut((x,1.0,-.20),(x,1.07,-.20),.064,.064,OAK,BOIS,14)
        m.fut((x,1.071,-.20),(x,1.20,-.20),.043,.043,LINEN if i%2 else TEAL,ÉTOFFE,14)
        m.fut((x,1.201,-.20),(x,1.23,-.20),.065,.065,OAK,BOIS,14)
    with m.repere(.53,1.00,.12,pi*.13):livre(m,0,0,0,.31,.43,.051,BLUE)

def lit_expedition(m):
    # Couchette d'expédition à tête cintrée, plis et rouleau de voyage.
    for x in (-.65,.65):
        for z in (-.91,.91):m.taille_douce((x,.33,z),(.13,.66,.13),OAK,BOIS,coupe=.025)
        m.poutre((x,.65,-.91),(x,1.20,-.95),.11,OAK,BOIS)
    m.taille_douce((0,.39,0),(1.46,.17,2.05),PINE,BOIS,coupe=.03)
    m.taille_douce((0,.58,0),(1.42,.24,1.97),LINEN,ÉTOFFE,coupe=.085)
    m.taille_douce((0,.74,.27),(1.43,.14,1.42),BLUE,ÉTOFFE,coupe=.05)
    for i in range(8):
        z=-.34+i*.18
        m.courbe([(-.63,.808,z),(-.18,.822,z+.015),(.17,.831,z+.01),(.64,.808,z)],.013,MOSS,ÉTOFFE,6)
    m.taille_douce((0,.76,-.70),(1.12,.15,.40),LINEN,ÉTOFFE,coupe=.059)
    m.courbe([(-.63,1.13,-.94),(-.30,1.28,-.94),(0,1.32,-.94),(.30,1.28,-.94),(.63,1.13,-.94)],.055,OAK,BOIS,8)
    for i in range(7):
        x=(i-3)*.17;m.poutre((x,.76,-.94),(x,1.20+.09*(1-abs(x)/.6),-.94),.038,PINE,BOIS)

def lecture(m):
    # Bibliothèque à arches, livres en reliures irrégulières et atlas.
    for x in (-.88,.88):m.taille_douce((x,1.16,-.22),(.14,2.32,.48),OAK,BOIS,coupe=.027)
    m.bloc((0,1.16,-.30),(1.68,2.22,.075),DARK,BOIS)
    for y in (.26,.84,1.44,2.05):
        m.taille_douce((0,y,0),(1.86,.10,.65),PINE,BOIS,coupe=.018)
    for row,y in enumerate((.33,.91,1.51)):
        for i in range(7):
            x=-.70+i*.205;hh=.32+.075*sin(i*1.9+row)
            m.taille_douce((x,y+hh/2,.045),(.156,hh,.41), (TEAL,RUST,BLUE,MOSS,OCHRE)[(i+row)%5],BOIS,coupe=.015)
            m.bloc((x,y+hh*.72,.262),(.126,.021,.014),BRASS,LAITON)
    m.taille_douce((0,2.29,0),(1.95,.14,.68),OAK,BOIS,coupe=.055)
    for x in (-.62,.62):m.fut((x,2.36,.02),(x,2.45,.02),.08,.035,BRASS,LAITON,12)

def repos(m):
    # Canapé de repos, dossier courbe, traverses et coussins en relief.
    for x in (-.79,.79):
        for z in (-.30,.30):m.taille_douce((x,.24,z),(.15,.48,.15),OAK,BOIS,coupe=.032)
    m.taille_douce((0,.49,0),(1.96,.14,.76),WALNUT,BOIS,coupe=.05)
    for x in (-.43,.43):
        m.taille_douce((x,.62,.04),(.79,.18,.70),TEAL,ÉTOFFE,coupe=.086)
        m.taille_douce((x,.94,-.31),(.79,.43,.23),BLUE,ÉTOFFE,coupe=.075)
    for x in (-.93,.93):
        m.courbe([(x,.58,.35),(x,.88,.22),(x,.92,-.27),(x,1.00,-.37)],.085,OAK,BOIS,8)
    for i in range(5):
        x=(i-2)*.32;m.boule((x,.64,.405),(.018,.018,.018),BRASS,LAITON,7,5)

def table_etude(m):
    for x in (-.57,.57):
        m.poutre((x,.05,-.28),(x,.72,-.24),.12,OAK,BOIS)
        m.poutre((x,.05,.28),(x,.72,.24),.12,OAK,BOIS)
    m.taille_douce((0,.78,0),(1.52,.14,.91),WALNUT,BOIS,coupe=.04)
    livre(m,-.35,.86,.08,.42,.49,.11,TEAL)
    livre(m,.20,.86,-.10,.32,.46,.06,RUST)
    m.fut((.48,.86,.18),(.48,1.06,.18),.074,.06,LINEN,ÉMAIL,14)

def embleme(m):
    # Étendard original à face double, meridien stylisé, tissu ondulé.
    w=.92;h=1.42
    for i in range(8):
        x=-w/2+i*w/8;x2=x+w/8
        for j in range(12):
            y=.24+j*h/12;y2=y+h/12
            pts=[(u,v,.033*sin(u*11+v*.8)) for u,v in ((x,y),(x2,y),(x2,y2),(x,y2))]
            m.face(pts,TEAL,ÉTOFFE);m.face(pts[::-1],TEAL,ÉTOFFE)
    m.poutre((-.51,1.69,0),(.51,1.69,0),.034,OAK,BOIS)
    for x in (-.45,.45):m.boule((x,1.70,0),(.047,.046,.045),BRASS,LAITON,9,6)
    badge(m,0,.96,.042,.31)
    for x in (-.32,.32):m.poutre((x,.24,.046),(x,.36,.046),.022,OCHRE,ÉTOFFE)

def poser(d,name,fn,x,z,y,w,depth,h,a=0):
    d.serie(name,(x,y,z),a,fn)
    c,s=abs(cos(a)),abs(sin(a))
    d.bloc((x,y+h/2,z),(w*c+depth*s,h,w*s+depth*c))
    return (x,z,y)


def tableau_departs(m):
    # Écritoire verticale de départ et carte stylisée sur panneau oblique,
    # marque de guilde, routes et fiches sans texte canonique imprimé.
    for x in (-.43,.43):
        m.taille_douce((x,.045,0),(.14,.09,.48),DARK,BOIS,coupe=.022)
        m.poutre((x,.08,-.13),(x,1.67,-.13),.082,OAK,BOIS)
    m.taille_douce((0,1.20,-.13),(1.04,.91,.10),DARK,BOIS,coupe=.037)
    m.bloc((0,1.20,-.067),(.90,.77,.021),OCHRE,BOIS)
    for i in range(5):
        x=-.38+.19*i
        pts=[(x,1.00,-.05),(x+.07,1.14,-.048),(x-.04,1.31,-.047),(x+.08,1.44,-.046)]
        m.courbe(pts,.012,TEAL,BOIS,7)
        m.fut((x,1.00,-.045),(x,1.00,-.021),.036,.025,RUST,BOIS,8)
    badge(m,0,1.57,-.031,.15)
    for i in range(3):
        x=-.32+.32*i
        m.taille_douce((x,.75,-.035),(.24,.16,.026),LINEN,ÉTOFFE,coupe=.015)

def ameu(d):
    # Dispositions dynamiques : meubles à dégagement généreux, fonctions
    # différentes par pièce. L'ouverture de la salle commune depuis le hall
    # se fait en biais (cloisons asymétriques en enfilade).
    poser(d,"TableauDepartsMeridien",tableau_departs,1.35,-4.18,0,1.08,.56,1.76,0)
    poser(d,"ComptoirMeridien",comptoir,-.95,-2.62,0,1.92,.84,1.40,pi/2)
    poser(d,"TableCommuneMeridien",table_commune,-6.58,-3.07,0,3.32,1.32,1.32)
    poser(d,"BancMeridien",banc_guilde,-6.58,-1.52,0,2.40,.67,1.27)
    poser(d,"BancMeridien",banc_guilde,-6.58,-4.55,0,2.40,.67,1.27,pi)
    poser(d,"RayonsMeridien",rayons,-8.70,-9.50,0,2.44,.82,2.25)
    poser(d,"CoffreMeridien",coffre,-6.00,-8.69,0,1.56,.94,.93)
    poser(d,"BriefingMeridien",briefing,6.42,-3.03,0,2.72,1.78,1.22)
    poser(d,"BancMeridien",banc_guilde,8.85,-1.80,0,2.40,.67,1.27,pi/2)
    poser(d,"ReparationMeridien",reparation,8.25,-8.14,0,2.02,.98,1.31)
    poser(d,"CoffreMeridien",coffre,9.44,-10.04,0,1.56,.94,.93)
    poser(d,"RayonsMeridien",rayons,7.30,-10.03,0,2.44,.82,2.25)
    poser(d,"LitMeridien",lit_expedition,-6.40,-2.65,H,1.52,2.14,1.40)
    poser(d,"LitMeridien",lit_expedition,-8.75,-2.65,H,1.52,2.14,1.40)
    poser(d,"LitMeridien",lit_expedition,-6.40,-6.14,H,1.52,2.14,1.40,pi)
    poser(d,"CoffreMeridien",coffre,-8.85,-5.69,H,1.56,.94,.93)
    poser(d,"BibliothequeMeridien",lecture,7.66,-3.05,H,2.01,.95,2.52,pi/2)
    poser(d,"TableEtudeMeridien",table_etude,6.14,-1.78,H,1.58,.96,1.18)
    poser(d,"CanapeMeridien",repos,1.60,-4.47,H,2.05,.89,1.19,pi/2)
    poser(d,"TableEtudeMeridien",table_etude,-.65,-4.47,H,1.58,.96,1.18,pi/2)
    poser(d,"CoffreMeridien",coffre,8.76,-8.10,H,1.56,.94,.93)
    # L'étendard est accroché au parement (pas d'appui, pas au passage).
    d.serie("FanionMeridien",(-2.95,1.04,-4.93),pi/2,embleme)
    # Lueurs localisées loin des volées, palette miel/cuivre le soir.
    for y,ceil,poses in ((0,H-.24,[(-6.3,-3.05),(1.0,-3.5),(6.4,-3.1),(-7.3,-8.1),(8.2,-7.2)]),
                         (H,H+U-.20,[(-7.2,-3.7),(1.0,-4.3),(7.5,-2.9),(8.2,-7.7)])):
        for x,z in poses:suspension(d,x,z,ceil-.52,ceil,taille=.43,teinte="f5d6a0" if y==0 else "e5dfc2",niveau=1.72,rayon=5.2,mouvement=.46)
    # Tapis et liserés sans collision, formes non masquantes.
    m=d.lot("TapisMeridien")
    for x,z,y,w,l,col in ((-6.57,-3.06,0,4.10,3.05,"7c8774"),(6.42,-3.03,0,3.52,2.38,"8b8977"),(.30,-4.47,H,3.35,2.55,"71848a")):
        m.taille_douce((x,y+.019,z),(w,.031,l),col,ÉTOFFE,coupe=.018)
        for zz in (z-l/2+.11,z+l/2-.11):
            m.bloc((x,y+.038,zz),(w-.16,.008,.055),OCHRE,ÉTOFFE)
        for xx in (x-w/2+.11,x+w/2-.11):
            m.bloc((xx,y+.038,z),(.055,.008,l-.16),OCHRE,ÉTOFFE)

def parcours(d):
    # Recherche de trajectoires horizontales bornée sur les boîtes de plan,
    # rayon conservateur .28 m (le contrôle native demeure obligatoire).
    radius=.395; step=.13
    def libre(x,z,y):
        # Les trajectoires horizontales évitent l'emprise des volées,
        # y compris sous les marches: Godot peut s'engager sur leur rampe.
        # Les seuls points franchissant ce masque sont les transitions
        # explicites pied/haut de chaque escalier, jamais un trajet de pièce.
        for px,py,pz,qx,qy,qz,w in d.plan["volees"]:
            if abs(y-py)>.02 and abs(y-qy)>.02:continue
            if min(px,qx)-.53 < x < max(px,qx)+.53 and min(pz,qz)-w/2-.53 < z < max(pz,qz)+w/2+.53:return False
        if not any(abs(yy-y)<.02 and abs(x-cx)<=w/2+.001 and abs(z-cz)<=dep/2+.001
                   for cx,cz,w,dep,yy in d.plan["pieces"]):return False
        for cx,cz,w,dep,lo,h in d.plan["murs"]:
            if lo+h>=y+.025 and lo<y+1.79 and max(abs(x-cx)-w/2,0)**2+max(abs(z-cz)-dep/2,0)**2<radius**2:return False
        return True
    def segment(a,b,y):
        n=max(1,math.ceil(math.dist(a,b)/.08))
        return all(libre(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n,y) for i in range(n+1))
    def chercher(a,b,y):
        if not libre(*a,y) or not libre(*b,y):raise ValueError(f"Station bloquée {a} -> {b} au niveau {y}")
        if segment(a,b,y):return [b]
        def tokey(q):return tuple(round(v/step) for v in q)
        def xy(k):return (k[0]*step,k[1]*step)
        def near(q):
            ix,iz=tokey(q)
            cand=[(ix+i,iz+j) for i in range(-2,3) for j in range(-2,3)]
            ok=[k for k in cand if segment(q,xy(k),y)]
            if not ok:raise ValueError("Grille inaccessible "+str(q))
            return min(ok,key=lambda k:math.dist(q,xy(k)))
        start,goal=near(a),near(b); costs={start:0}; prev={}; queue=[(0,start)]
        while queue:
            _,k=heapq.heappop(queue)
            if k==goal:break
            for i,j in ((-1,0),(1,0),(0,-1),(0,1),(-1,-1),(-1,1),(1,-1),(1,1)):
                q=k[0]+i,k[1]+j
                if not segment(xy(k),xy(q),y):continue
                g=costs[k]+math.hypot(i,j)
                if g<costs.get(q,math.inf):
                    costs[q]=g;prev[q]=k;heapq.heappush(queue,(g+math.dist(q,goal),q))
        if goal not in costs:raise ValueError("Pas de trajet "+str((a,b,y)))
        pts=[xy(goal)];k=goal
        while k!=start:k=prev[k];pts.append(xy(k))
        pts= [a]+list(reversed(pts))+[b]
        out=[]; curr=pts[0]; i=1
        while i<len(pts):
            j=i
            while j+1<len(pts) and segment(curr,pts[j+1],y):j+=1
            out.append(pts[j]);curr=pts[j];i=j+1
        return out
    # Stations/cadrages: d'abord vrais points libres; vue par station.
    entries=[
        ("Vestibule","entree",0,-1.70,0,(1.35,1.29,-4.18)),
        ("Table commune","commune",-4.48,-3.08,0,(-6.58,1.0,-3.07)),
        ("Réserve de route","reserve",-8.70,-8.0,0,(-8.70,1.1,-9.50)),
        ("Comptoir des expéditions","comptoir",.66,-2.62,0,(-.95,1.02,-2.62)),
        ("Table des itinéraires","briefing",4.35,-3.03,0,(6.42,1.05,-3.03)),
        ("Réparation des sacs","atelier",8.25,-6.80,0,(8.25,1.03,-8.14)),
        ("Coffres de prêt","stock",4.75,-6.85,0,(7.30,1.2,-10.03)),
        ("Escalier","montee",P-.72,STAIR_Z,0,(2.3,2.40,STAIR_Z)),
        ("Palier","palier",Q+.72,STAIR_Z,H,(2.2,H+.9,-6.04)),
        ("Couchettes","dortoir",-4.90,-2.65,H,(-6.40,H+.9,-2.65)),
        ("Repos","repos",3.17,-4.47,H,(1.60,H+.9,-4.47)),
        ("Bibliothèque","livres",6.12,-3.05,H,(7.66,H+1.16,-3.05)),
        ("Étude","etude",.65,-4.47,H,(-.65,H+.9,-4.47)),
        ("Réserves hautes","haut",8.76,-6.80,H,(8.76,H+.6,-8.10)),
    ]
    for title,key,x,z,y,target in entries:
        d.repere(title,x,z,y);d.vue(key,(x,y+1.67,z),target,65 if key!="entree" else 71,int(y>0))
    downstairs=[(x,z) for _,_,x,z,y,_ in entries if y==0]
    upstairs=[(x,z) for _,_,x,z,y,_ in entries if y>0]
    route=[[*downstairs[0],0]]
    def add(a,b,y):
        route.extend([[x,z,y] for x,z in chercher(a,b,y)])
    for a,b in zip(downstairs,downstairs[1:]):
        if b==(4.75,-6.85):
            add(a,(6.4,-6.65),0);add((6.4,-6.65),b,0)
        else:add(a,b,0)
    route.extend([[P,STAIR_Z,0],[Q,STAIR_Z,H],[Q+.72,STAIR_Z,H]])
    for a,b in zip(upstairs,upstairs[1:]):add(a,b,H)
    add(upstairs[-1],upstairs[0],H)
    route.extend([[Q,STAIR_Z,H],[P,STAIR_Z,0],[P-.72,STAIR_Z,0]])
    add(downstairs[-1],downstairs[0],0)
    d.plan["parcours"]=route
    print("Guilde, route",len(route),"points",flush=True)

def construire(cle=CLE):
    d=Interieur(ID,"Maison de la guilde du méridien","Porte du méridien",SEUIL,DEHORS,ambiance="boutique",recul=2.0)
    d.plan.update(superpose=True,court="Guilde du méridien",largeur_entree=1.20,largeur_sortie=1.20,portee=3.2,accueil=1.7,orientation_accueil=-0.498499,regard=-0.133775,
                  eclairage={"fond":"a4b7a9","ambiant":"e0d1b3","energie":.27,"brume":"adbdb4","densite":.002,"lueur":.32})
    architecture(d);ameu(d);parcours(d);return d

def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[CLE]=(SCENE,"interieur_e00120")
    SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(CLE,sortie)
    f=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
if __name__=="__main__":main()
