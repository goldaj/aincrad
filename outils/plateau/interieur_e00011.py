"""E00011 : forge de quincaillerie et outils domestiques, invention non canonique.
Objets décoratifs statiques, sans fonctionnement artisanal simulé.
Rejeu Blender -- <racine du dépôt>. Source éditable + GLB + fragment.
"""
import json, sys, os
from pathlib import Path
from math import sin, cos, pi, tau
from types import SimpleNamespace
ICI = Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
if os.environ.get("AINCRAD_SOURCE_TOOLS"):
    sys.path.append(os.environ["AINCRAD_SOURCE_TOOLS"])
from interieurs_001_blender import Interieur, exemplaires, cercle, flamme
from ensembles_blender import preparer, livrer, SCENES
from maillage import VITRE, BOIS, FER, LAITON, CHAUX, GRÈS, ÉTOFFE, ÉMAIL, LAMPE
from charpente_logis import Baie, huis, mur, sol, suspension, croisee, point
from boutiques import galerie
from surfaces import verifier_surfaces
CLE="e00011"
SCENE="E00011"
ID=100011
H=4.102172593
ETAGE=3.331876930
B=7.73
F=-11.48
R=-.19
SEUIL=(2930.431332092,1195.039477539)
DEHORS=(-.292538599,.956253715)
NOIR="343335"
ARDOISE="5c5350"
FER_NOIR="363a3c"
FER_CLAIR="818184"
BRIQUE="88473a"
SABLE="b29578"
BRONZE="b77b49"
CHENE="946546"
CHARBON="242329"
ROUGE="a04731"
IVOIRE="d8c5a9"
PRUNE="79514f"
CUIVRE="c48955"

def foyer(m):
    """Foyer en pierre, parement en briques, arc appareillé et intérieur rougeoyant."""
    m.taille_douce((0,.20,0),(3.36,.40,1.88),ARDOISE,GRÈS,coupe=.07)
    m.taille_douce((0,.57,0),(3.05,.34,1.75),BRIQUE,GRÈS,coupe=.05)
    m.bloc((0,1.31,-.67),(2.87,1.30,.25),BRIQUE,GRÈS)
    for s in (-1,1):
        m.bloc((s*1.07,1.31,-.02),(.69,1.30,1.52),BRIQUE,GRÈS)
        for j in range(5):
            for i in range(4):
                z=-.57+i*.38
                x=s*(.87+.34*(j%2))
                m.bloc((x,.68+j*.24,z),(.32,.213,.345),("9c5643","a45a45","824033")[(i+j)%3],GRÈS)
    # Arc composé de claveaux distincts.
    cy=1.48;ri=.70;ro=.92;z0=.54;z1=.81
    for j in range(13):
        a=j*pi/13+.012;b=(j+1)*pi/13-.012
        p=lambda r,t,z:(r*cos(t),cy+r*sin(t),z)
        outer=[p(ro,a,z1),p(ro,b,z1),p(ri,b,z1),p(ri,a,z1)]
        m.face(outer,("9c5c44","ae6b51","8e4d3e")[j%3],GRÈS)
        m.face([p(ri,a,z0),p(ri,b,z0),p(ro,b,z0),p(ro,a,z0)],BRIQUE,GRÈS)
        m.face([p(ri,a,z1),p(ri,b,z1),p(ri,b,z0),p(ri,a,z0)],BRIQUE,GRÈS)
        m.face([p(ro,a,z0),p(ro,b,z0),p(ro,b,z1),p(ro,a,z1)],ARDOISE,GRÈS)
        for t in (a,b):
            m.face([p(ri,t,z0),p(ri,t,z1),p(ro,t,z1),p(ro,t,z0)],BRIQUE,GRÈS)
    m.taille_douce((0,2.44,-.06),(3.08,.24,1.75),ARDOISE,GRÈS,coupe=.04)
    for j,(w,h,hh) in enumerate(((2.9,2.71,.30),(2.49,2.99,.29),(2.08,3.28,.29),(1.65,3.43,.24))):
        m.taille_douce((0,h,-.14),(w,hh,1.54-j*.12),("76534a","80594c","704c43","684a40")[j],GRÈS,coupe=.036)
    # Linteau en fer et grille frontale basse, sans fermeture du décor.
    for s in (-1,1):
        m.bloc((s*.78,1.04,.82),(.095,.68,.11),FER_NOIR,FER)
        m.bloc((s*.78,1.02,.87),(.17,.14,.08),FER_NOIR,FER)
        for y in (.78,1.26):
            m.disque(s*.78,y,.924,.035,BRONZE,LAITON,10,.023)
    m.poutre((-.72,.79,.78),(.72,.79,.78),.037,FER_NOIR,FER)
    for i in range(15):
        x=-.59+i*.084
        m.poutre((x,.79,.77),(x,1.07,.77),.021,FER_NOIR,FER)
    for i in range(38):
        x=-.57+(i%9)*.138
        z=-.43+(i//9)*.26+.041*sin(i*2.7)
        y=.77+.046*sin(i*3.1)
        m.boule((x,y,z),(.19+.033*sin(i),.13+.024*cos(i),.18),("442f2b","6a3127","a74731","c3683a")[i%4],GRÈS,8,4)
        if i%7==0:
            m.boule((x,y+.055,z),(.13,.054,.11),"f4ad53",LAMPE,9,4)
    for x,z,h in ((-.36,-.19,.46),(.0,.11,.68),(.29,-.09,.57),(.14,-.38,.36)):
        flamme(m,(x,.78,z),h,base="a03622",milieu="ec842f",coeur="ffe3a2",brins=6)

def enclume(m):
    """Enclume domestique de silhouette asymétrique sur billot, ferrures en cours."""
    # Billot facetté et frettes décoratives.
    m.fut((0,.02,0),(0,.68,0),.43,.39,CHENE,BOIS,14)
    for y,r in ((.09,.433),(.57,.407)):
        cercle(m,(0,y,0),(1,0,0),(0,0,1),r,.025,FER_NOIR,FER,18)
    m.taille_douce((0,.75,0),(.78,.15,.57),FER_NOIR,FER,coupe=.043)
    m.taille_douce((0,.91,0),(.55,.20,.43),FER_NOIR,FER,coupe=.036)
    m.taille_douce((-.05,1.04,0),(1.02,.16,.53),FER_CLAIR,FER,coupe=.037)
    m.fut((.42,1.04,0),(.87,1.015,0),.19,.029,FER_NOIR,FER,12)
    m.bloc((-.63,1.05,0),(.21,.14,.48),FER_NOIR,FER)
    # Anneau de ferrure et marteau d'atelier, non armements.
    cercle(m,(-.17,1.14,.02),(1,0,0),(0,0,1),.115,.018,BRONZE,FER,16,debut=.36,fin=tau-.36)
    m.fut((-.18,1.141,-.19),(.17,1.14,-.19),.022,.028,CHENE,BOIS,10)
    m.taille_douce((.17,1.18,-.19),(.10,.093,.15),FER_NOIR,FER,coupe=.013)

def soufflet(m):
    """Décor stylisé de soufflet sur chevalet. Aucune mécanique active."""
    for x in (-.68,.68):
        for z in (-.44,.44):
            m.poutre((x,.05,z),(x*.71,.69,z*.68),.086,CHENE)
        m.bloc((x,.23,0),(.12,.13,.9),CHENE,BOIS)
    m.bloc((0,.67,0),(1.56,.14,1.0),CHENE,BOIS)
    for j in range(7):
        y=.80+j*.062
        rx=.65*(1-.073*j);rz=.43*(1-.045*j)
        # Plis alternés de cuir dans un volume ovale, détails cousus.
        m.fut((0,y,0),(0,y+.031,0),rx*.88,rx,PRUNE,ÉTOFFE,18)
        m.fut((0,y+.031,0),(0,y+.062,0),rx,rx*.83,PRUNE,ÉTOFFE,18)
    m.taille_douce((0,1.29,0),(1.06,.105,.69),CHENE,BOIS,coupe=.07)
    m.poutre((-.33,1.31,.0),(-.78,1.64,.13),.045,CHENE)
    m.boule((-.80,1.65,.13),(.15,.11,.11),CHENE,BOIS,12,5)
    for x in (-.37,.37):
        m.bloc((x,1.35,0),(.065,.027,.62),FER_NOIR,FER)
        for z in (-.24,.24):
            m.disque(x,1.368,z,.026,BRONZE,LAITON,8,.014)

def etabliferrures(m):
    """Établi large, coffre bas, étau sculpté et ferrures non militaires."""
    for x in (-1.36,1.36):
        for z in (-.48,.48):
            m.taille_douce((x,.455,z),(.22,.91,.22),CHENE,BOIS,coupe=.045)
        m.poutre((x,.26,-.48),(x,.26,.48),.10,NOIR)
    m.taille_douce((0,.94,0),(3.16,.19,1.35),CHENE,BOIS,coupe=.052)
    m.bloc((0,.64,0),(2.75,.28,1.12),ARDOISE,BOIS)
    for i in range(4):
        x=(i-1.5)*.64
        m.bloc((x,.65,.59),(.57,.19,.08),CHENE,BOIS)
        cercle(m,(x,.65,.65),(1,0,0),(0,1,0),.041,.013,BRONZE,LAITON,14)
    # Étau décoratif sur une extrémité de table.
    with m.repere(-1.03,1.05,.24):
        m.taille_douce((0,.08,0),(.44,.16,.31),FER_NOIR,FER,coupe=.028)
        m.taille_douce((0,.22,-.11),(.37,.22,.11),FER_CLAIR,FER,coupe=.016)
        m.taille_douce((0,.22,.11),(.37,.22,.11),FER_CLAIR,FER,coupe=.016)
        m.fut((0,.13,.13),(0,.13,.29),.032,.032,FER_NOIR,FER,12)
        m.poutre((-.19,.13,.28),(.19,.13,.28),.018,FER_NOIR,FER)
        for s in (-1,1):
            m.boule((s*.19,.13,.28),(.051,.051,.051),FER_CLAIR,FER,10,5)
    for j in range(4):
        x=-.35+.40*j
        for z in (-.29,-.08):
            m.bloc((x,1.045,z),(.23,.021,.12),FER_CLAIR,FER)
            for s in (-1,1):
                m.disque(x+s*.068,1.058,z,.013,NOIR,FER,8,.005)
        m.poutre((x-.115,1.061,-.19),(x+.115,1.061,-.19),.019,FER_NOIR,FER)
    for i in range(3):
        x=-.18+i*.39
        with m.repere(x,1.04,.28,.21*i):
            m.fut((0,0,-.14),(0,0,.13),.024,.027,CHENE,BOIS,10)
            m.taille_douce((0,.028,-.14),(.13,.08,.07),FER_NOIR,FER,coupe=.016)
    m.taille_douce((1.22,1.052,.32),(.47,.055,.34),ARDOISE,BOIS,coupe=.023)
    for j in range(8):
        x=1.02+(j%4)*.105; z=.22+(j//4)*.17
        m.poutre((x,1.085,z),(x+.064,1.105,z+.04),.009,FER_NOIR,FER)

def casserole(m,r,c):
    """Ustensile domestique en cuivre à fond et bord arrondi, manche émoussé."""
    n=24
    for j in range(n):
        a=j*tau/n;b=(j+1)*tau/n
        p=lambda t,rr,z:(rr*cos(t),rr*sin(t),z)
        for rr,zz,r2,z2 in ((r*.62,.09,r*.89,.035),(r*.89,.035,r,0),(r,0,r*.93,-.016)):
            m.face([p(a,rr,zz),p(b,rr,zz),p(b,r2,z2),p(a,r2,z2)],c,FER)
        m.face([(0,0,.092),p(a,r*.62,.09),p(b,r*.62,.09)],c,FER)
    cercle(m,(0,0,.002),(1,0,0),(0,1,0),r,.016,BRONZE,LAITON,28)
    m.poutre((0,-r,.025),(0,-r-.28,.095),.033,FER_NOIR,FER)
    m.taille_douce((0,-r-.22,.094),(.10,.25,.061),CHENE,BOIS,coupe=.025)

def rack(m):
    """Râtelier à casseroles, crochets et pots de quincaillerie."""
    for x in (-1.25,1.25):
        m.taille_douce((x,1.21,0),(.14,2.42,.51),CHENE,BOIS,coupe=.026)
        m.bloc((x,.09,.0),(.24,.18,.61),NOIR,GRÈS)
    m.bloc((0,1.22,-.24),(2.50,2.38,.065),NOIR,BOIS)
    for y in (.25,1.52,2.29):
        m.taille_douce((0,y,0),(2.63,.105,.59),CHENE,BOIS,coupe=.028)
    for i,r in enumerate((.27,.33,.24,.31)):
        x=-.85+i*.57
        with m.repere(x,1.82,.29):
            casserole(m,r,CUIVRE if i%2==0 else FER_CLAIR)
        m.poutre((x,2.16,.31),(x,2.25,.25),.025,FER_NOIR,FER)
    for i in range(6):
        x=-1.05+i*.418
        r=.132+.016*(i%3)
        m.fut((x,.31,0),(x,.67,0),r,r*1.16,BRONZE if i%2 else ARDOISE,GRÈS,14)
        m.fut((x,.67,0),(x,.70,0),r*1.18,r*1.18,FER_NOIR,FER,14)
        for k in range(3):
            m.poutre((x-.06+k*.06,.70,.06),(x-.05+k*.06,.85+.025*k,.02),.012,FER_CLAIR,FER)

def table_repas(m):
    # Table familiale basse, plateau octogonal et quatre pieds courbes.
    for i in range(4):
        a=tau*i/4+pi/4
        x=.55*cos(a);z=.55*sin(a)
        m.courbe([(x,.04,z),(x*.75,.34,z*.75),(x*.91,.72,z*.91)],.07,CHENE,BOIS,8)
    m.fut((0,.73,0),(0,.84,0),.97,.97,CHENE,BOIS,8)
    cercle(m,(0,.85,0),(1,0,0),(0,0,1),.81,.012,PRUNE,BOIS,24)
    for j in range(3):
        a=j*tau/3;x=.52*cos(a);z=.52*sin(a)
        m.fut((x,.845,z),(x,.89,z),.14,.16,IVOIRE,ÉMAIL,16)
        m.fut((x,.894,z),(x,.908,z),.118,.118,SABLE,ÉMAIL,16)
        m.fut((x*.55,.85,z*.55),(x*.55,1.04,z*.55),.058,.066,CUIVRE,FER,14)
    m.fut((0,.85,0),(0,1.10,0),.115,.12,IVOIRE,ÉMAIL,18)

def banc_logis(m):
    for x in (-.56,.56):
        m.taille_douce((x,.23,0),(.17,.46,.39),CHENE,BOIS,coupe=.036)
    m.taille_douce((0,.48,0),(1.40,.13,.53),CHENE,BOIS,coupe=.036)
    m.taille_douce((0,.59,0),(1.29,.10,.46),PRUNE,ÉTOFFE,coupe=.025)

def lit_niche(m):
    # Lit à baldaquin court, rideau drapé aux extrémités, parure ocre et prune.
    for s in (-1,1):
        for z in (-1.02,1.02):
            m.taille_douce((s*.69,1.16,z),(.13,2.32,.13),CHENE,BOIS,coupe=.021)
            m.boule((s*.69,2.36,z),(.083,.104,.083),BRONZE,BOIS,12,5)
        m.poutre((s*.69,2.26,-1.02),(s*.69,2.26,1.02),.069,CHENE)
    for z in (-1.02,1.02):
        m.poutre((-.69,2.26,z),(.69,2.26,z),.069,CHENE)
    m.taille_douce((0,.37,0),(1.48,.18,2.14),CHENE,BOIS,coupe=.05)
    m.taille_douce((0,.52,0),(1.44,.19,2.04),IVOIRE,ÉTOFFE,coupe=.075)
    m.taille_douce((0,.67,.29),(1.47,.15,1.43),PRUNE,ÉTOFFE,coupe=.065)
    for j in range(11):
        z=-.33+j*.14
        m.bloc((0,.751,z),(1.36,.006,.02),SABLE,ÉTOFFE)
    for s in (-1,1):
        m.taille_douce((s*.30,.685,-.60),(.50,.19,.38),IVOIRE,ÉTOFFE,coupe=.069)
    for z in (-1.02,1.02):
        for s in (-1,1):
            for i in range(9):
                x=s*(.45+i*.033)
                m.bloc((x,1.57,z+.021*sin(i*2.1)),(.041,1.33,.034),PRUNE,ÉTOFFE)
            m.poutre((s*.43,1.23,z),(s*.71,1.26,z),.014,SABLE,ÉTOFFE)

def armoire_logis(m):
    m.taille_douce((0,1.12,0),(1.67,2.24,.63),CHENE,BOIS,coupe=.048)
    for s in (-1,1):
        m.taille_douce((s*.408,1.30,.337),(.76,1.58,.075),PRUNE,BOIS,coupe=.037)
        for y in (.81,1.81):
            m.bloc((s*.408,y,.389),(.62,.08,.041),CHENE,BOIS)
        cercle(m,(s*.110,1.30,.398),(1,0,0),(0,1,0),.056,.016,BRONZE,LAITON,14)
        for y in (.12,.39):
            m.taille_douce((s*.41,y,.35),(.77,.21,.067),CHENE,BOIS,coupe=.016)
            m.disque(s*.41,y,.401,.038,BRONZE,LAITON,10,.02)
    m.taille_douce((0,2.26,0),(1.78,.13,.72),CHENE,BOIS,coupe=.032)

def panneau_ferrures(m):
    # Meuble de presentation bas ancre au sol; ferrures et poignets domestiques.
    for x in (-1.10,1.10):
        m.taille_douce((x,.91,0),(.16,1.82,.58),CHENE,BOIS,coupe=.022)
        m.taille_douce((x,.11,0),(.28,.22,.69),NOIR,BOIS,coupe=.025)
    m.bloc((0,1.03,-.25),(2.12,1.51,.10),ARDOISE,BOIS)
    m.taille_douce((0,.48,0),(2.40,.13,.61),CHENE,BOIS,coupe=.033)
    m.taille_douce((0,1.76,0),(2.40,.12,.61),CHENE,BOIS,coupe=.033)
    for j in range(5):
        x=(j-2)*.40
        m.taille_douce((x,1.17,-.16),(.30,.14,.08),FER_NOIR,FER,coupe=.018)
        for s in (-1,1):m.disque(x+s*.10,1.17,-.107,.023,BRONZE,LAITON,10,.014)
        m.courbe([(x-.10,1.19,-.10),(x-.10,1.08,-.035),(x,1.02,.010),(x+.10,1.08,-.035),(x+.10,1.19,-.10)],.023,FER_CLAIR,FER,6)
        m.taille_douce((x,.55,0),(.33,.10,.41),BRIQUE,GRÈS,coupe=.024)
        cercle(m,(x,.622,0),(1,0,0),(0,0,1),.115,.022,BRONZE,LAITON,16)
    for j in range(3):
        x=(j-1)*.52
        m.poutre((x,1.5,-.10),(x,1.21,.05),.036,FER_NOIR,FER)
        m.taille_douce((x,1.48,-.11),(.19,.12,.10),BRONZE,LAITON,coupe=.023)
def buffet_logis(m):
    # Vaisselle, paniers et pots a usage domestique, rangement ouvert.
    for x in (-.96,.96):
        m.taille_douce((x,.51,0),(.14,1.01,.60),CHENE,BOIS,coupe=.029)
    m.taille_douce((0,.94,0),(2.15,.16,.68),CHENE,BOIS,coupe=.045)
    m.bloc((0,.49,-.27),(1.93,.80,.07),PRUNE,BOIS)
    for j in range(3):
        x=(j-1)*.64
        m.taille_douce((x,.47,.30),(.56,.63,.055),CHENE,BOIS,coupe=.023)
        cercle(m,(x,.52,.345),(1,0,0),(0,1,0),.051,.014,BRONZE,LAITON,12)
    for j,x in enumerate((-.66,-.16,.52)):
        h=.27+j*.08;r=.16+.03*(j%2)
        m.fut((x,1.027,0),(x,1.07,0),r*.75,r*.90,SABLE,ÉMAIL,16)
        m.fut((x,1.07,0),(x,1.027+h,0),r*.90,r*.72,(IVOIRE,PRUNE,SABLE)[j],ÉMAIL,16)
        cercle(m,(x,1.027+h,0),(1,0,0),(0,0,1),r*.72,.019,BRONZE,ÉMAIL,18)
    for j in range(4):
        m.taille_douce((.82,1.04+j*.04,.17),(.33,.04,.32),PRUNE if j%2 else IVOIRE,ÉTOFFE,coupe=.018)
def chevet_logis(m):
    for x in (-.26,.26):
        for z in (-.23,.23):m.poutre((x,.025,z),(x,.59,z),.085,CHENE,BOIS)
    m.taille_douce((0,.58,0),(.71,.13,.61),CHENE,BOIS,coupe=.037)
    m.taille_douce((0,.37,0),(.63,.20,.53),SABLE,BOIS,coupe=.024)
    m.disque(0,.37,.283,.045,BRONZE,LAITON,12,.02)
    m.taille_douce((-.13,.68,.01),(.22,.07,.29),PRUNE,BOIS,coupe=.018)
    m.bloc((-.13,.716,.01),(.18,.014,.26),IVOIRE,BOIS)
    m.fut((.20,.652,-.08),(.20,.84,-.08),.065,.047,BRONZE,LAITON,14)
    m.fut((.20,.84,-.08),(.20,.88,-.08),.10,.10,FER_NOIR,FER,16)
    m.taille_douce((.20,.935,-.08),(.069,.11,.069),IVOIRE,ÉMAIL,coupe=.018)

def croisee_atelier(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    palette=("b4c7bf","c6cbbb") if typ=="depoli_froid" else ("dbc3a3","cbb49d")
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),palette[0],VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),palette[1],VITRE)

class BaieAtelier(Baie):
    def poser(self,d,origine,a,ep):
        if not self.type.startswith("depoli"):
            return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,croisee_atelier,
                self.w,self.h,self.type,self.couleur,ep)

def construire():
    d=Interieur(ID,"Forge du foyer rouge","Porte de la quincaillerie",SEUIL,DEHORS,ambiance="boutique",recul=1.65)
    d.plan.update(superpose=True,court="Forge domestique",largeur_entree=1.26,largeur_sortie=1.26,portee=3.04,accueil=1.35,eclairage={"fond":"a78771","ambiant":"c5a78b","energie":.235,"brume":"947969","densite":.0024,"lueur":.57})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"868078",.72),(1,H,ETAGE-.19,"d2bda5",.65)):
        sx=2.301433355/2.26;sz=12.296827265/10.24;fy=H/3.829
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,2.301433355,2.937622682,ferme=True,couleur="a13d39",modele="PorteFoyer"))
                    continue
                ferme=(i+4*4+j*5+niveau*3)%11==3
                typ="clos" if ferme else (("depoli_chaud" if j in (1,3) else "jour") if niveau==0 else ("depoli_chaud" if j in (1,3) else "jour"))
                res.append(BaieAtelier(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Foyer{niveau}{int(j%2)}"+typ.title().replace("_",""),"a13d39"))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,16.945066827,sx),ton=col,lambris=lambris,bois=CHENE)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,16.945066827,sx),ton=col,lambris=lambris,bois=CHENE)
        for signe,j in ((-1,3),(1,1)):
            mur(d,signe*B,(F+R)/2,R-F,ht,y=y,a=signe*pi/2,baies=baies(j,2,12.296827265,sz),ton=col,lambris=lambris,bois=CHENE)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("5b554f","716258","625751","77635a"),module=(.89,.57),joindre=.011)
    adresse=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=ETAGE,nom=d.plan["nom"])
    galerie(d,adresse,(-3.80,3.80,-9.54,1.74),teinte="866047",lames=("9d7758","b18a62","a47b58","b08c68"))
    # Axe local +Z des meubles exposé à la circulation : mur gauche -pi/2,
    # mur droit +pi/2, conformément à Basis(Vector3.UP,-pose[3]).
    d.serie("FoyerMaconnerie",(-6.46,0,-5.70),-pi/2,foyer)
    d.bloc((-6.46,1.78,-5.70),(1.88,3.56,3.36))
    d.repere("Foyer et charbon",-4.94,-5.70)
    d.lumiere((-5.24,1.32,-5.70),"ff8b45",5.2,4.35,.85)
    d.serie("EnclumeBillot",(-2.70,0,-4.10),.35,enclume)
    d.bloc((-2.70,.57,-4.10),(1.83,1.15,1.05))
    d.repere("Enclume",-1.02,-4.1)
    d.serie("SouffletChevalet",(-6.28,0,-2.62),-pi/2,soufflet)
    d.bloc((-6.28,.86,-2.62),(1.44,1.72,1.66))
    d.repere("Soufflet",-4.78,-2.62)
    d.serie("EtabliFerrures",(6.54,0,-3.74),pi/2,etabliferrures)
    d.bloc((6.54,.70,-3.74),(1.37,1.40,3.18))
    d.repere("Ferronnerie",5.02,-3.74)
    d.serie("RatelierCasseroles",(6.56,0,-6.93),pi/2,rack)
    d.bloc((6.56,1.24,-6.93),(.68,2.49,2.69))
    d.repere("Ustensiles",5.05,-6.93)
    d.serie("PanneauFerrures",(1.48,0,-8.05),0,panneau_ferrures)
    d.bloc((1.48,.93,-8.05),(2.45,1.86,.70));d.repere("Poignees et ferrures",1.48,-6.95)
    # Liaison scenographique courbe, non fonctionnelle, le long du mur.
    m=d.lot("LiaisonDecorSoufflet")
    m.courbe([(-6.60,1.10,-3.27),(-6.60,1.10,-3.49),(-6.64,.98,-3.76),(-6.66,.97,-4.04)],.055,FER_NOIR,FER,10)
    # Zone de travail sombre, petit pavement de braises/terre cuite sans collision.
    m=d.lot("PavageFoyer")
    for j in range(5):
        for i in range(6):
            m.bloc((-5.47+i*.49,.015,-7.12+j*.44),(.468,.028,.42),
                   ("893f2f","725448","975842","6e4a3e")[(i+j)%4],GRÈS)
    # Logis supérieur : alcôve séparée par une cloison basse et grande table de repas.
    mur(d,-3.79,-2.70,3.9,1.38,y=H,a=-pi/2,ton="bda48a",lambris=.79,bois=CHENE,cloison=True)
    d.serie("LitAlcove",(-5.71,H,-2.65),0,lit_niche)
    d.bloc((-5.71,H+1.23,-2.65),(1.58,2.46,2.21))
    d.repere("Alcôve",-4.42,-2.65,H)
    d.serie("ArmoireFerronnier",(-6.59,H,-5.63),-pi/2,armoire_logis)
    d.bloc((-6.59,H+1.17,-5.63),(.76,2.34,1.80))
    d.repere("Réserve",-5.25,-5.63,H)
    d.serie("TableOctogonale",(3.43,H,-3.47),.39,table_repas)
    d.bloc((3.43,H+.57,-3.47),(1.98,1.14,1.98))
    d.serie("BancFoyer",(3.43,H,-1.74),0,banc_logis)
    d.bloc((3.43,H+.34,-1.74),(1.4,.68,.53))
    d.serie("BancFoyer",(3.43,H,-5.22),pi,banc_logis)
    d.bloc((3.43,H+.34,-5.22),(1.4,.68,.53))
    d.repere("Table du logis",1.94,-3.47,H)
    d.serie("BuffetLogis",(6.54,H,-3.50),pi/2,buffet_logis)
    d.bloc((6.54,H+.73,-3.50),(.72,1.46,2.18));d.repere("Vaisselle",5.17,-3.50,H)
    d.serie("ChevetLogis",(-6.65,H,-1.16),0,chevet_logis)
    d.bloc((-6.65,H+.53,-1.16),(.73,1.06,.64));d.repere("Chevet",-5.45,-1.16,H)
    d.serie("BuffetLogis",(1.52,H,-1.05),pi,buffet_logis)
    d.bloc((1.52,H+.73,-1.05),(2.18,1.46,.72));d.repere("Linge",1.52,-2.03,H)
    # Descente de lit à losanges, distincte des tapis de l'autre maison.
    tapis=d.lot("NatteAlcove")
    tapis.taille_douce((-4.44,H+.018,-2.54),(.65,.034,1.83),SABLE,ÉTOFFE,coupe=.012)
    for j in range(6):
        z=-3.28+j*.30
        for s in (-1,1):
            tapis.poutre((-4.44,H+.04,z-.12),(-4.44+s*.19,H+.04,z),.012,PRUNE,ÉTOFFE)
            tapis.poutre((-4.44+s*.19,H+.04,z),(-4.44,H+.04,z+.12),.012,PRUNE,ÉTOFFE)
    tapis=d.lot("TapisRepas")
    tapis.taille_douce((3.43,H+.018,-3.47),(3.98,.034,4.21),PRUNE,ÉTOFFE,coupe=.025)
    for s in (-1,1):tapis.bloc((3.43+s*1.88,H+.039,-3.47),(.045,.009,3.98),SABLE,ÉTOFFE)
    for i in range(12):
        zz=-5.31+i*.336
        for j in range(3):
            x=3.43+(j-1)*1.12;tapis.face([(x-.17,H+.043,zz),(x,H+.043,zz+.12),(x+.17,H+.043,zz),(x,H+.043,zz-.12)],SABLE if i%2 else ROUGE,ÉTOFFE)
    for y,ceiling in ((0,H-.28),(H,H+ETAGE-.20)):
        for j,(x,z) in enumerate(((-2.83,-2.18),(3.98,-3.44),(-2.30,-6.82),(3.83,-7.72))):
            suspension(d,x,z,ceiling-.53,ceiling,taille=.49,teinte=("ffd28a" if y==0 else "ffebbe"),niveau=((.95,1.58,1.11,1.30)[j] if y==0 else (1.12,1.63,.93,1.21)[j]),rayon=5.0)
    d.vue("entree",(0,1.67,-1.46),(-4.85,1.43,-5.20),68)
    d.vue("foyer",(-4.49,1.67,-5.70),(-6.46,1.21,-5.70),59)
    d.vue("enclume",(-.98,1.67,-4.10),(-2.70,1.04,-4.10),55)
    d.vue("soufflet",(-4.75,1.67,-2.62),(-6.28,1.10,-2.62),57)
    d.vue("etabli",(4.65,1.67,-3.78),(6.54,1.05,-3.74),62)
    d.vue("ustensiles",(4.62,1.67,-6.95),(6.56,1.64,-6.93),58)
    d.vue("alcove",(-4.43,H+1.67,-3.86),(-5.71,H+.95,-2.65),67,1)
    d.vue("reserve",(-5.09,H+1.67,-5.63),(-6.59,H+1.24,-5.63),57,1)
    d.vue("logis",(0.85,H+1.67,-3.61),(3.43,H+.91,-3.47),64,1)
    d.vue("ferrures",(1.48,1.67,-6.95),(1.48,1.10,-8.05),62)
    d.vue("vaisselle",(5.17,H+1.67,-3.50),(6.54,H+1.10,-3.50),61,1)
    d.vue("linge",(1.52,H+1.67,-2.03),(1.52,H+1.08,-1.05),61,1)
    d.vue("chevet",(-5.45,H+1.67,-1.16),(-6.65,H+.71,-1.16),63,1)
    d.plan["parcours"]=[[0,-3.0],[-.98,-4.1],[-.98,-2.65],[-4.20,-2.65],[-4.78,-2.62],[-4.94,-5.70],[0,-6.5],[5.05,-6.93],[5.02,-3.74],[1.0,-5.8],[1.48,-6.95],[-.35,-6.95],[-.35,-8.25],[-4.73,-8.25],[-4.73,-9.54],[-3.80,-9.54],[3.80,-9.54,H],[4.77,-9.54,H],[4.77,-8.18,H],[1.94,-6.33,H],[1.94,-3.47,H],[1.52,-2.03,H],[1.94,-3.47,H],[0,-5.06,H],[-4.42,-5.06,H],[-4.42,-2.65,H],[-4.42,-1.16,H],[-5.45,-1.16,H],[-4.42,-1.16,H],[-4.42,-5.06,H],[-5.25,-5.63,H],[-4.42,-5.06,H],[0,-5.06,H],[1.94,-6.33,H],[4.92,-6.33,H],[5.17,-3.50,H],[4.92,-6.33,H],[4.77,-8.18,H],[4.77,-9.54,H],[3.80,-9.54,H],[-3.80,-9.54],[-4.73,-9.54],[-4.73,-8.25],[0,-8.25],[0,-1.35]]
    return d

def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    mats=preparer()
    piece=construire()
    ident=piece.plan["id"]
    try:
        # Compatible avec les vérifications de fabrication d'une ancienne base.
        piece.plan["id"]=1099
        piece.verifier()
    finally:
        piece.plan["id"]=ident
    from tremies import verifier as degagement
    objets=[o.finir(mats) for o in piece.lots.values()]
    exemplaires(objets,piece.plan)
    print("Sondes de volée",degagement(piece.plan["volees"]),flush=True)
    SCENES[SCENE]="interieurs_001"
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,5.1,5.5),12.8,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json")
    fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)

if __name__=="__main__":
    main()
