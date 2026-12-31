"""E00040 - Sculpture des jardins. Invention non canonique.
Statues, colonnettes, bas-reliefs et atelier decoratif originaux sur trois niveaux.
Rejouer Blender -- <racine sortie>. Geometrie et plan editables.
"""
import json,sys,os
from pathlib import Path
from math import sin,cos,pi,tau
from types import SimpleNamespace
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
if os.environ.get("AINCRAD_SOURCE_TOOLS"):sys.path.append(os.environ["AINCRAD_SOURCE_TOOLS"])
from interieurs_001_blender import Interieur,exemplaires,cercle
from ensembles_blender import preparer,livrer,SCENES
from maillage import BOIS,FER,LAITON,CHAUX,GRÈS,ÉTOFFE,VITRE,ÉMAIL
from charpente_logis import Baie,huis,mur,sol,suspension,croisee,point
from boutiques import galerie
from surfaces import verifier_surfaces
CLE="e00040";SCENE="E00040";ID=100040
H=4.467857534;U=3.718233056;T=H+U;B=9.36;F=-12.08;R=-.19
SEUIL=(2734.351882019,1221.791117554);DEHORS=(-.344315239,.938854098)
CENDRE="746c5d";NOIR="4b5148";BLANC="d7d2c4";CRAIE="c3c0ac";SABLE="c9a988";GRIS="8d9b99";TERRE="b47f65";VERT="76948b";BLEU="526e79";LIN="c4b799";LAIT="b09a78"
def socle(m,r=.58,h=.60,c=CRAIE):
    m.taille_douce((0,.07,0),(2*r,.14,2*r),GRIS,GRÈS,coupe=.045)
    m.taille_douce((0,h*.53,0),(r*1.72,h*.76,r*1.72),c,GRÈS,coupe=.037)
    m.taille_douce((0,h-.065,0),(1.96*r,.13,1.96*r),BLANC,GRÈS,coupe=.04)
    for i in range(5):
        x=(i-2)*r*.28;m.poutre((x,.17,r*.87),(x,.42,r*.87),.016,GRIS,GRÈS)
def feuille(m,x,y,z,w,h,col=GRIS,angle=0):
    with m.repere(x,y,z,angle):
        # Feuille en relief, bord asymetrique et nervure centrale.
        pts=[(0,-h/2,0),(-w*.45,-h*.20,.025),(-w*.50,h*.10,.034),(0,h/2,.006),(w*.42,h*.16,.024),(w*.50,-h*.12,.028)]
        for i in range(len(pts)):m.face([pts[i],pts[(i+1)%len(pts)],(0,0,.063)],col,GRÈS)
        m.poutre((0,-h*.42,.009),(0,h*.42,.020),.010,BLANC,GRÈS)
def hibou(m,k=1):
    c=(CRAIE,SABLE,GRIS)[k%3]
    m.boule((0,.10,0),(.30,.115,.25),c,GRÈS,18,8)
    m.boule((0,.48,-.025),(.30,.43,.24),c,GRÈS,20,10)
    m.boule((0,.88,.015),(.27,.26,.23),c,GRÈS,18,8)
    for s in (-1,1):
        m.boule((s*.24,.49,-.007),(.135,.34,.19),BLANC,GRÈS,14,7)
        m.boule((s*.115,.91,.187),(.10,.10,.043),BLANC,GRÈS,12,6)
        m.boule((s*.115,.916,.229),(.045,.044,.020),NOIR,GRÈS,10,5)
        m.face([(s*.10,1.05,.05),(s*.25,1.23,.02),(s*.26,.98,.08)],c,GRÈS)
        for i in range(3):
            yy=.31+i*.14
            m.courbe([(s*.18,yy,.18),(s*.30,yy+.018,.16),(s*.34,yy+.08,.07)],.014,GRIS,GRÈS,5)
    m.face([(-.042,.84,.234),(.043,.84,.234),(0,.74,.307)],SABLE,GRÈS)
    for j in range(5):
        for i in range(3):
            xx=(i-1)*.105;yy=.31+j*.09
            m.courbe([(xx-.039,yy,.216),(xx,yy-.026,.235),(xx+.039,yy,.218)],.009,BLANC,GRÈS,4)
def renard(m):
    c=SABLE
    m.boule((0,.38,-.04),(.24,.34,.32),c,GRÈS,18,8)
    m.boule((0,.75,.10),(.21,.21,.23),c,GRÈS,18,8)
    for s in (-1,1):
        m.face([(s*.08,.84,.17),(s*.21,.86,.08),(s*.15,1.12,.10)],c,GRÈS)
        m.boule((s*.13,.79,.27),(.035,.035,.025),NOIR,GRÈS,10,5)
        m.taille_douce((s*.12,.13,.13),(.15,.24,.31),CRAIE,GRÈS,coupe=.05)
    m.boule((0,.67,.29),(.10,.10,.16),BLANC,GRÈS,14,7)
    m.boule((0,.69,.43),(.05,.04,.04),NOIR,GRÈS,12,6)
    pts=[(.13,.25,-.28),(.35,.25,-.28),(.49,.19,-.12),(.45,.17,.13),(.25,.15,.28),(.07,.17,.31)]
    m.courbe(pts,.135,c,GRÈS,12);m.boule((.075,.17,.312),(.135,.12,.13),BLANC,GRÈS,12,6)
def statue(m,k=0):
    socle(m,.60,.68,CRAIE if k else GRIS)
    with m.repere(0,.69,0,.10):
        hibou(m,k) if k==0 else renard(m)
def colonne(m,h=1.84,r=.26,c=BLANC):
    m.fut((0,.03,0),(0,.12,0),r*1.40,r*1.40,GRIS,GRÈS,20)
    m.fut((0,.12,0),(0,.22,0),r*1.22,r, c,GRÈS,20)
    m.fut((0,.22,0),(0,h-.27,0),r,r*.90,c,GRÈS,20)
    for i in range(10):
        a=i*tau/10
        m.poutre((r*cos(a),.28,r*sin(a)),(r*.89*cos(a),h-.29,r*.89*sin(a)),.026,GRIS,GRÈS)
    m.fut((0,h-.27,0),(0,h-.16,0),r*.90,r*1.38,c,GRÈS,20)
    for i in range(8):
        a=i*tau/8
        m.boule((r*1.09*cos(a),h-.21,r*1.09*sin(a)),(.07,.09,.07),CRAIE,GRÈS,10,5)
    m.taille_douce((0,h-.08,0),(r*2.9,.16,r*2.9),GRIS,GRÈS,coupe=.035)
def ilot_statues(m):
    m.taille_douce((0,.13,0),(3.10,.26,1.62),CENDRE,BOIS,coupe=.065)
    m.taille_douce((0,.37,0),(2.90,.23,1.42),BLANC,GRÈS,coupe=.055)
    for j,x in enumerate((-1.00,0,1.00)):
        m.fut((x,.49,0),(x,.58,0),.40,.38,GRIS,GRÈS,20)
        with m.repere(x,.59,0,.16*(j-1)):
            if j==1:colonne(m,.98,.18,CRAIE)
            elif j==0:hibou(m,0)
            else:renard(m)
def panneau_vigne(m):
    m.taille_douce((0,1.27,0),(2.56,2.41,.24),GRIS,GRÈS,coupe=.055)
    m.taille_douce((0,1.26,.15),(2.30,2.11,.12),BLANC,GRÈS,coupe=.034)
    for x in (-1.05,1.05):m.poutre((x,.29,.232),(x,2.21,.232),.046,SABLE,GRÈS)
    for s in (-1,1):
        pts=[(s*(.22+.35*sin(i*pi/13)),.28+i*.15,.224) for i in range(14)]
        m.courbe(pts,.026,GRIS,GRÈS,6)
        for j in range(8):
            y=.43+j*.24;x=s*(.22+.35*sin(j*pi/8)+.20)
            feuille(m,x,y,.245,.35,.30,GRIS,.15*(j%3-1))
    cercle(m,(0,1.35,.245),(1,0,0),(0,1,0),.31,.026,LAIT,GRÈS,24)
    for i in range(8):
        a=i*tau/8;feuille(m,.16*cos(a),1.35+.16*sin(a),.25,.17,.23,SABLE,a)
def banc_taille(m):
    for x in (-1.30,1.30):
        for z in (-.43,.43):m.poutre((x,.025,z),(x,.83,z),.17,CENDRE,BOIS)
        m.poutre((x,.28,-.45),(x,.28,.45),.10,NOIR,BOIS)
    m.taille_douce((0,.86,0),(3.2,.18,1.29),CENDRE,BOIS,coupe=.045)
    m.taille_douce((-.72,1.09,-.03),(1.07,.29,.92),CRAIE,GRÈS,coupe=.065)
    with m.repere(-.74,1.25,-.03,.21):colonne(m,.48,.15,SABLE)
    m.taille_douce((.72,1.05,-.10),(.66,.22,.59),GRIS,GRÈS,coupe=.048)
    for j in range(7):
        a=.31*j;x=.25+j*.19;z=.39+.035*sin(a)
        m.poutre((x,.965,z),(x+.11,.976,z-.15),.025,NOIR,FER)
        m.poutre((x+.05,.972,z-.09),(x+.19,.98,z-.25),.037,CENDRE,BOIS)
    for j in range(11):
        x=(j%5-2)*.13-.72;z=.23+(j//5)*.11
        m.taille_douce((x,1.02,z),(.078,.06,.065),BLANC if j%2 else GRIS,GRÈS,coupe=.012)
    m.taille_douce((0,.33,0),(2.83,.13,.89),CENDRE,BOIS,coupe=.02)
    for x in (-.88,0,.88):m.taille_douce((x,.52,0),(.76,.25,.71),GRIS,GRÈS,coupe=.04)
def rayons_fragments(m):
    for x in (-1.37,1.37):m.taille_douce((x,1.31,0),(.17,2.62,.76),CENDRE,BOIS,coupe=.03)
    m.bloc((0,1.31,-.34),(2.7,2.53,.08),NOIR,BOIS)
    for y in (.22,.96,1.71,2.57):m.taille_douce((0,y,0),(2.94,.11,.80),CENDRE,BOIS,coupe=.03)
    for row,y in enumerate((.28,1.02,1.77)):
        for j in range(4):
            x=(j-1.5)*.67
            if (j+row)%3==0:
                with m.repere(x,y,0,.17*j):colonne(m,.50,.18,CRAIE)
            else:
                m.taille_douce((x,y+.16,.0),(.50,.32,.49),(CRAIE,SABLE,GRIS)[(j+row)%3],GRÈS,coupe=.055)
                for i in range(3):m.poutre((x+(i-1)*.14,y+.05,.253),(x+(i-1)*.14,y+.27,.253),.014,BLANC,GRÈS)
def table_maquette(m):
    for x in (-1.08,1.08):
        for z in (-.43,.43):m.poutre((x,.03,z),(x,.84,z),.13,CENDRE,BOIS)
    m.taille_douce((0,.90,0),(2.72,.16,1.24),CENDRE,BOIS,coupe=.04)
    m.taille_douce((0,1.002,0),(2.52,.045,1.06),LIN,ÉTOFFE,coupe=.028)
    for j,x in enumerate((-.90,0,.90)):
        with m.repere(x,1.03,-.12,.16*j):colonne(m,.54,.13,(CRAIE,SABLE,GRIS)[j])
    for x in (-.66,.35):
        m.taille_douce((x,1.051,.34),(.57,.043,.31),BLANC,BOIS,coupe=.018)
        for j in range(4):m.poutre((x-.19,1.076,.22+j*.064),(x+.16,1.076,.22+j*.064),.008,GRIS,BOIS)
def lit_sculpteur(m):
    for x in (-.67,.67):
        for z in (-1.02,1.02):m.taille_douce((x,.40,z),(.15,.80,.15),CENDRE,BOIS,coupe=.03)
    m.taille_douce((0,.35,0),(1.55,.20,2.18),CENDRE,BOIS,coupe=.045)
    m.taille_douce((0,.54,0),(1.49,.20,2.12),BLANC,ÉTOFFE,coupe=.07)
    m.taille_douce((0,.68,.26),(1.50,.16,1.47),BLEU,ÉTOFFE,coupe=.058)
    for j in range(7):m.bloc((0,.765,-.34+j*.20),(1.31,.008,.025),LIN,ÉTOFFE)
    for x in (-.31,.31):m.taille_douce((x,.66,-.59),(.55,.18,.40),BLANC,ÉTOFFE,coupe=.07)
    m.taille_douce((0,.94,-1.03),(1.42,.64,.12),CENDRE,BOIS,coupe=.04)
    for i in range(5):m.taille_douce(((i-2)*.25,.95,-.956),(.18,.37,.025),GRIS,BOIS,coupe=.02)
def coffre_pierre(m):
    for j in range(3):
        x=(j-1)*.78;m.taille_douce((x,.30,0),(.69,.60,.63),CENDRE,BOIS,coupe=.04)
        m.taille_douce((x,.64,0),(.73,.15,.67),LIN,BOIS,coupe=.03)
        m.disque(x,.36,.33,.045,LAIT,LAITON,12,.022)
def tapis(m,x,y,z,w,l,col=BLEU):
    m.taille_douce((x,y+.018,z),(w,.035,l),col,ÉTOFFE,coupe=.019)
    for s in (-1,1):m.bloc((x+s*(w/2-.078),y+.040,z),(.052,.009,l-.11),LIN,ÉTOFFE)
    for i in range(9):
        for j in range(3):
            xx=x+(j-1)*w*.22;zz=z+(i-4)*l*.095
            m.face([(xx-.12,y+.043,zz),(xx,y+.043,zz+.081),(xx+.12,y+.043,zz),(xx,y+.043,zz-.081)],BLANC if i%2 else VERT,ÉTOFFE)
def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c8d1d0",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"b6c4bd",VITRE)
class BaieJardin(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Sculpture des jardins","Porte du sculpteur",SEUIL,DEHORS,ambiance="boutique",recul=1.80)
    d.plan.update(superpose=True,court="Sculpture",largeur_entree=1.60,largeur_sortie=1.60,portee=3.5,accueil=1.43,eclairage={"fond":"b4c1bf","ambiant":"d3d9d4","energie":.28,"brume":"b4bfba","densite":.002,"lueur":.31})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"ced0c1",.82),(1,H,U-.22,"d9d2c3",.76),(2,T,U-.20,"c8d1ca",.78)):
        sx=2.693166628/2.26;sz=12.826482789/10.24;fy=H/3.737
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,2.693166628,3.278262071,ferme=True,couleur="a13d39",modele="PorteJardins"));continue
                typ="clos" if (i+5*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieJardin(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Jardin{niveau}{int(j%2)}"+typ.title(),CENDRE))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,19.829333051,sx),ton=col,lambris=lambris,bois=CENDRE)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,19.829333051,sx),ton=col,lambris=lambris,bois=CENDRE)
        for s,j in ((-1,3),(1,1)):mur(d,s*B,(F+R)/2,R-F,ht,y=y,a=s*pi/2,baies=baies(j,2,12.826482789,sz),ton=col,lambris=lambris,bois=CENDRE)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("aeb3a4","bfc5bb","b9b8a7","b0b3a9"),module=(.76,.70),joindre=.008)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-4.42,4.42,-10.20,1.61),teinte=CENDRE,lames=("a6a18c","b5a68b","908c78","a79c86"),couvrir=False)
    galerie(d,adr,(4.10,-4.10,-1.94,1.63),teinte=CENDRE,lames=("a6a18c","b5a68b","908c78","a79c86"),bas_sol=H,face_rue=True)
    for nom,x in (("montee",-5.356),("descente",5.386),("monteeHaut",5.036),("descenteHaut",-5.066)):d.plan["vues"][nom][0]=x
    def meuble(n,xyz,a,f,dim,station,*args):
        d.serie(n,xyz,a,f,*args);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("StatueHibou",(-6.62,0,-3.44),0,statue,(1.22,1.94,1.22),("Hibou",-6.62,-2.14),0)
    meuble("StatueRenard",(6.57,0,-3.45),0,statue,(1.22,1.87,1.22),("Renard",6.57,-2.14),1)
    meuble("IlotStatues",(0,0,-3.94),0,ilot_statues,(3.14,1.84,1.65),("Sculptures",0,-2.51))
    meuble("PanneauVigne",(-7.93,0,-6.64),-pi/2,panneau_vigne,(2.61,2.49,.38),("Vigne",-6.49,-6.64))
    meuble("RayonsFragments",(7.96,0,-6.57),pi/2,rayons_fragments,(3.00,2.64,.82),("Fragments",6.61,-6.57))
    meuble("TableMaquette",(0,0,-7.42),0,table_maquette,(2.74,1.66,1.27),("Maquettes",0,-6.16))
    meuble("CoffrePierre",(-3.82,0,-.96),pi,coffre_pierre,(2.34,.77,.71),("Rangement",-3.82,-2.14))
    meuble("CoffrePierre",(3.82,0,-.96),pi,coffre_pierre,(2.34,.77,.71),("Commandes",3.82,-2.14))
    m=d.lot("TapisVente");tapis(m,0,0,-1.62,2.34,2.1,VERT);tapis(m,-4.45,0,-5.70,2.12,3.22);tapis(m,4.45,0,-5.70,2.12,3.22)
    meuble("BancTaille",(-4.43,H,-5.22),0,banc_taille,(3.22,1.78,1.33),("Taille",-4.43,-3.82))
    meuble("RayonsFragments",(-8.04,H,-7.34),-pi/2,rayons_fragments,(3.0,2.64,.82),("Blocs",-6.61,-7.34))
    meuble("TableMaquette",(3.55,H,-5.52),0,table_maquette,(2.74,1.66,1.27),("Dessins",3.55,-4.22))
    meuble("PanneauVigne",(8.06,H,-7.37),pi/2,panneau_vigne,(2.61,2.49,.38),("Relief",6.63,-7.37))
    meuble("StatueRenard",(0,H,-7.62),0,statue,(1.22,1.87,1.22),("Finition",0,-6.37),1)
    meuble("CoffrePierre",(-8.04,H,-3.16),-pi/2,coffre_pierre,(2.34,.77,.71),("Outils",-6.64,-3.16))
    meuble("CoffrePierre",(8.04,H,-3.16),pi/2,coffre_pierre,(2.34,.77,.71),("Modeles",6.64,-3.16))
    meuble("IlotStatues",(0,H,-3.85),0,ilot_statues,(3.14,1.84,1.65),("Essais",0,-5.17))
    tapis(d.lot("TapisAtelier"),-.2,H,-4.92,1.81,3.12)
    meuble("LitSculpteur",(-6.45,T,-5.57),0,lit_sculpteur,(1.60,1.31,2.20),("Logis",-4.97,-5.57))
    meuble("CoffrePierre",(-7.75,T,-8.92),-pi/2,coffre_pierre,(2.34,.77,.71),("Coffres",-6.44,-8.92))
    meuble("RayonsFragments",(7.94,T,-7.12),pi/2,rayons_fragments,(3.0,2.64,.82),("Reserve",6.50,-7.12))
    meuble("TableMaquette",(0,T,-7.52),0,table_maquette,(2.74,1.66,1.27),("Etudes",0,-6.15))
    meuble("PanneauVigne",(3.47,T,-9.60),0,panneau_vigne,(2.61,2.49,.38),("Relief fini",3.47,-8.30))
    meuble("StatueHibou",(-7.15,T,-3.12),0,statue,(1.22,1.94,1.22),("Sentinelle",-5.77,-3.12),0)
    meuble("IlotStatues",(4.05,T,-3.89),0,ilot_statues,(3.14,1.84,1.65),("Collection",4.05,-5.23))
    m=d.lot("TapisLogis");tapis(m,-4.99,T,-5.56,1.48,2.83,VERT);tapis(m,0,T,-7.52,3.23,2.64)
    for y,ceil,poses in ((0,H-.27,((-6.15,-3.44,1.45),(0,-3.60,1.58),(6.16,-3.45,1.45),(-6.0,-6.40,1.4),(6.0,-6.5,1.4),(0,-7.12,1.23))), (H,T-.27,((-4.4,-5.13,1.57),(-6.9,-7.1,1.15),(3.6,-5.3,1.51),(6.9,-7.1,1.25),(0,-7.4,1.3))), (T,T+U-.25,((-5.7,-5.55,1.25),(-6.4,-8.64,1.17),(0,-7.45,1.48),(5.8,-7.12,1.25),(3.4,-9.0,1.22)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.52,ceil,taille=.43,teinte="f7e3c2",niveau=e,rayon=5.0)
    for nom,pos,target,fov,level in (("entree",(0,1.67,-1.53),(-4.62,1.12,-4.36),69,0),("hibou",(-6.62,1.67,-2.14),(-6.62,1.19,-3.44),62,0),("renard",(6.57,1.67,-2.14),(6.57,1.17,-3.45),62,0),("statues",(0,1.67,-2.51),(0,1.13,-3.94),63,0),("vigne",(-6.49,1.67,-6.64),(-7.93,1.31,-6.64),64,0),("fragments",(6.61,1.67,-6.57),(7.96,1.32,-6.57),61,0),("maquettes",(0,1.67,-6.16),(0,1.11,-7.42),62,0),("taille",(-4.43,H+1.67,-3.82),(-4.43,H+1.12,-5.22),62,1),("blocs",(-6.61,H+1.67,-7.34),(-8.04,H+1.32,-7.34),61,1),("dessins",(3.55,H+1.67,-4.22),(3.55,H+1.1,-5.52),61,1),("relief",(6.63,H+1.67,-7.37),(8.06,H+1.31,-7.37),64,1),("finition",(0,H+1.67,-6.37),(0,H+1.2,-7.62),61,1),("chambre",(-4.97,T+1.67,-5.57),(-6.45,T+.9,-5.57),61,1),("coffres",(-6.44,T+1.67,-8.92),(-7.75,T+.49,-8.92),61,1),("reserve",(6.5,T+1.67,-7.12),(7.94,T+1.30,-7.12),61,1),("etudes",(0,T+1.67,-6.15),(0,T+1.14,-7.52),62,1),("relief_fini",(3.47,T+1.67,-8.30),(3.47,T+1.30,-9.60),62,1)):
        d.vue(nom,pos,target,fov,level)
    d.plan["parcours"]=[[0,-2.51],[-3.4,-2.51],[-3.82,-2.14],[-6.62,-2.14],[-5.25,-2.14],[-5.25,-3.44],[-5.25,-6.64],[-6.49,-6.64],[-5.356,-8.65],[-5.356,-10.2],[-4.42,-10.2],
      [4.42,-10.2,H],[5.386,-10.2,H],[5.386,-8.55,H],[5.48,-7.03,H],[5.48,-4.18,H],[5.036,-4.22,H],[5.036,-1.94,H],[4.10,-1.94,H],[-4.10,-1.94,T],[-5.066,-1.94,T],[-5.066,-3.65,T],[-5.77,-3.12,T],[-5.066,-3.65,T],[-4.97,-5.57,T],[-4.97,-8.92,T],[-6.44,-8.92,T],[-4.15,-8.70,T],[-2.15,-6.15,T],[0,-6.15,T],[3.47,-6.15,T],[4.05,-5.23,T],[3.47,-6.15,T],[6.5,-7.12,T],[5.40,-8.30,T],[3.47,-8.30,T],[2.12,-6.15,T],[-2.15,-6.15,T],[-5.066,-3.65,T],[-5.066,-1.94,T],[-4.10,-1.94,T],[4.10,-1.94,H],[5.036,-1.94,H],[5.036,-3.74,H],[3.55,-4.22,H],[5.38,-4.22,H],[6.64,-3.16,H],[6.64,-4.22,H],[6.63,-7.37,H],[4.5,-7.37,H],[2.10,-6.37,H],[0,-6.37,H],[0,-5.17,H],[0,-6.37,H],[-1.85,-6.37,H],[-2.45,-4.0,H],[-4.43,-3.82,H],[-6.61,-3.82,H],[-6.64,-3.16,H],[-6.61,-3.82,H],[-6.61,-7.34,H],[-5.3,-8.73,H],[0,-8.73,H],[5.386,-8.55,H],[5.386,-10.2,H],[4.42,-10.2,H],[-4.42,-10.2],[-5.356,-10.2],[-5.356,-8.65],[-5.356,-6.16],[-2.05,-6.16],[0,-6.16],[3.33,-6.16],[6.61,-6.57],[5.25,-3.44],[5.25,-2.14],[6.57,-2.14],[3.82,-2.14],[0,-1.43]]
    return d
def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    mats=preparer();piece=construire();ident=piece.plan["id"]
    try:piece.plan["id"]=1099;piece.verifier()
    finally:piece.plan["id"]=ident
    from tremies import verifier as degagement
    objets=[o.finir(mats) for o in piece.lots.values()]
    exemplaires(objets,piece.plan)
    print("Sondes de volée",degagement(piece.plan["volees"]),flush=True)
    SCENES[SCENE]="interieurs_001"
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,6.3,7.0),15.0,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
