"""E00068 : cuisine et réfectoire de voisinage, invention non canonique."""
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
CLE="e00068";SCENE="E00068";ID=100068
H=4.417702141;U=3.588157132;B=8.40;F=-11.37;R=-.19
SEUIL=(3151.999821777,1227.236852417);DEHORS=(.381715755,-.924279764)
WOOD="845840";LIGHT="c7a375";RED="9d5940";YELLOW="c59b4e";IVORY="e0d1b3";GREEN="7b8b52";STONE="76736b";CHAR="494847";COP="b8784e";FOOD="b0a06c"
def bol(m,x,y,z,k=0,r=.17):
    c=(IVORY,GREEN,RED)[k%3]
    m.fut((x,y,z),(x,y+.035,z),r*.49,r*.58,c,ÉMAIL,16)
    m.fut((x,y+.035,z),(x,y+r*.53,z),r*.58,r,c,ÉMAIL,18)
    cercle(m,(x,y+r*.53,z),(1,0,0),(0,0,1),r*.94,r*.052,c,ÉMAIL,18)
    m.fut((x,y+r*.47,z),(x,y+r*.50,z),r*.72,r*.78,"afa46f",ÉMAIL,16)
def cruche(m,x,y,z,k=0):
    c=(IVORY,GREEN,RED)[k%3]
    m.fut((x,y,z),(x,y+.08,z),.075,.13,c,ÉMAIL,18)
    m.fut((x,y+.08,z),(x,y+.26,z),.13,.09,c,ÉMAIL,18)
    m.fut((x,y+.26,z),(x,y+.32,z),.09,.075,c,ÉMAIL,18)
    cercle(m,(x,y+.33,z),(1,0,0),(0,0,1),.072,.013,COP,ÉMAIL,18)
    m.courbe([(x+.09,y+.09,z),(x+.19,y+.14,z),(x+.18,y+.26,z),(x+.08,y+.27,z)],.020,c,ÉMAIL,9)
def table_commune(m):
    for x in (-1.30,1.30):
        for z in (-.43,.43):m.poutre((x,.025,z),(x,.77,z),.16,WOOD,BOIS)
        m.poutre((x,.29,-.46),(x,.29,.46),.12,WOOD,BOIS)
    m.poutre((-1.30,.30,0),(1.30,.30,0),.14,WOOD,BOIS)
    m.taille_douce((0,.83,0),(3.10,.17,1.34),LIGHT,BOIS,coupe=.055)
    m.taille_douce((0,.925,0),(2.98,.024,.48),RED,ÉTOFFE,coupe=.019)
    for i,x in enumerate((-.98,0,.98)):
        for s in (-1,1):
            bol(m,x,.926,s*.39,i+s)
            m.poutre((x+.25,.934,s*.40),(x+.42,.934,s*.40),.018,WOOD,BOIS)
        cruche(m,x,.926,0,i)
def banc_long(m):
    for x in (-1.21,1.21):
        for z in (-.27,.27):m.poutre((x,.02,z),(x,.43,z),.13,WOOD,BOIS)
        m.poutre((x,.16,-.28),(x,.16,.28),.08,WOOD,BOIS)
    m.taille_douce((0,.46,0),(2.80,.15,.65),LIGHT,BOIS,coupe=.036)
    m.taille_douce((0,.565,0),(2.66,.08,.54),GREEN,ÉTOFFE,coupe=.036)
    for i in range(9):m.bloc(((i-4)*.26,.611,0),(.026,.010,.47),YELLOW,ÉTOFFE)
def fourneau_pierre(m):
    # Foyer fictif non interactif, structure creuse.
    m.taille_douce((0,.19,0),(3.21,.38,1.36),STONE,GRÈS,coupe=.038)
    for x in (-1.37,1.37):m.taille_douce((x,.77,0),(.48,1.10,1.24),STONE,GRÈS,coupe=.061)
    m.bloc((0,.76,-.55),(2.35,1.18,.21),CHAR,GRÈS)
    m.bloc((0,1.31,0),(3.19,.25,1.38),STONE,GRÈS)
    for j in range(9):
        x=(j-4)*.32;m.bloc((x,.27,.68),(.29,.12,.021),RED,GRÈS)
    for x in (-.71,.71):
        cercle(m,(x,1.455,0),(1,0,0),(0,0,1),.44,.037,CHAR,FER,22)
        m.fut((x,1.462,0),(x,1.57,0),.33,.37,CHAR,FER,20)
        m.fut((x,1.57,0),(x,1.93,0),.37,.39,CHAR,FER,24)
        cercle(m,(x,1.935,0),(1,0,0),(0,0,1),.39,.025,COP,FER,24)
        m.fut((x,1.94,0),(x,1.99,0),.38,.26,CHAR,FER,22)
        m.boule((x,2.025,0),(.076,.056,.076),COP,LAITON,12,6)
        for s in (-1,1):m.courbe([(x+s*.37,1.67,0),(x+s*.49,1.67,0),(x+s*.49,1.79,0),(x+s*.38,1.79,0)],.017,CHAR,FER,7)
    m.bloc((0,2.51,-.39),(2.26,.62,.56),STONE,GRÈS)
    for s in (-1,1):m.poutre((s*1.12,2.22,-.13),(s*1.54,1.95,.58),.13,WOOD,BOIS)
def prep_island(m):
    for x in (-1.3,1.3):
        for z in (-.42,.42):m.poutre((x,.025,z),(x,.83,z),.17,WOOD,BOIS)
    m.taille_douce((0,.86,0),(2.98,.19,1.24),LIGHT,BOIS,coupe=.046)
    m.bloc((0,.33,0),(2.68,.11,1.03),WOOD,BOIS)
    for i,x in enumerate((-.92,.04,.96)):
        bol(m,x,.965,-.12,i,.22)
        for n in range(5):
            a=n*tau/5
            m.boule((x+.13*cos(a),1.10,-.12+.13*sin(a)),(.066,.055,.061),(YELLOW,GREEN,RED)[(i+n)%3],ÉMAIL,10,5)
        cruche(m,x,.39,.02,i)
    m.taille_douce((-.37,.973,.35),(.65,.04,.38),WOOD,BOIS,coupe=.037)
    for j in range(4):m.boule((-.58+j*.14,1.03,.35),(.064,.05,.06),GREEN,ÉMAIL,10,5)
def vaisselier(m):
    for x in (-1.25,1.25):m.taille_douce((x,1.35,0),(.18,2.70,.72),WOOD,BOIS,coupe=.031)
    m.bloc((0,1.36,-.33),(2.40,2.60,.07),RED,BOIS)
    for k,y in enumerate((.20,.85,1.47,2.12,2.66)):
        m.taille_douce((0,y,0),(2.68,.11,.80),LIGHT,BOIS,coupe=.023)
        if k<4:
            for i,x in enumerate((-.88,-.30,.30,.88)):
                if (k+i)%2:cruche(m,x,y+.06,0,i+k)
                else:
                    for j in range(2):bol(m,x,y+.06+j*.075,0,i+k,.18)
    for i in range(9):m.disque((i-4)*.27,2.65,.43,.037,COP,LAITON,12,.015)
def panier_food(m):
    for i,x in enumerate((-.52,.49)):
        for y in range(8):cercle(m,(x,.08+y*.067,0),(1,0,0),(0,0,1),.32+y*.011,.024,LIGHT if y%2 else WOOD,BOIS,20)
        for j in range(18):
            a=j*tau/18;m.poutre((x+.32*cos(a),.06,.32*sin(a)),(x+.40*cos(a+.05),.59,.40*sin(a+.05)),.016,LIGHT,BOIS)
        for j in range(7):
            a=j*tau/7;m.boule((x+.22*cos(a),.52,.22*sin(a)),(.09,.08,.08),(GREEN,YELLOW,RED)[(i+j)%3],ÉMAIL,12,6)
def racle(m):
    # Panneau de service : ustensiles suspendus non fonctionnels.
    m.taille_douce((0,1.40,0),(2.77,1.83,.14),RED,BOIS,coupe=.047)
    m.bloc((0,1.40,.08),(2.58,1.67,.04),LIGHT,BOIS)
    for i in range(6):
        x=(i-2.5)*.43
        m.boule((x,2.08,.14),(.034,.034,.024),CHAR,FER,10,5)
        m.poutre((x,2.05,.15),(x,1.33+.10*(i%3),.15),.026,WOOD,BOIS)
        if i%2:m.boule((x,1.18+.1*(i%3),.15),(.135,.15,.041),COP,LAITON,14,7)
        else:m.taille_douce((x,1.17+.1*(i%3),.15),(.18,.31,.043),WOOD,BOIS,coupe=.034)
    m.bloc((0,.67,.12),(2.51,.10,.18),WOOD,BOIS)
def lit_gardien(m):
    for x in (-.58,.58):
        for z in (-1,1):m.taille_douce((x,.39,z),(.14,.78,.14),WOOD,BOIS,coupe=.028)
    m.taille_douce((0,.37,0),(1.32,.19,2.15),WOOD,BOIS,coupe=.04)
    m.taille_douce((0,.56,0),(1.28,.20,2.09),IVORY,ÉTOFFE,coupe=.061)
    m.taille_douce((0,.70,.24),(1.28,.16,1.43),GREEN,ÉTOFFE,coupe=.057)
    for j in range(7):m.bloc((0,.785,-.35+j*.21),(1.18,.013,.034),YELLOW,ÉTOFFE)
    m.taille_douce((0,.70,-.58),(.85,.18,.42),IVORY,ÉTOFFE,coupe=.063)
    m.taille_douce((0,1.0,-1.03),(1.24,.66,.13),WOOD,BOIS,coupe=.038)
def tapis(m,x,y,z,w,l):
    m.taille_douce((x,y+.016,z),(w,.031,l),RED,ÉTOFFE,coupe=.024)
    for s in (-1,1):m.bloc((x+s*(w*.5-.09),y+.037,z),(.064,.01,l-.12),YELLOW,ÉTOFFE)
    for i in range(7):
        zz=z+(i-3)*l*.13;m.face([(x-.12,y+.043,zz),(x,y+.043,zz-.10),(x+.12,y+.043,zz),(x,y+.043,zz+.10)],IVORY,ÉTOFFE)
def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"d8d1b2",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"c4b397",VITRE)
class BaieManger(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Cuisine des longues tablées","Porte du réfectoire de quartier",SEUIL,DEHORS,ambiance="boutique",recul=1.48)
    d.plan.update(superpose=True,court="Réfectoire",largeur_entree=1.33,largeur_sortie=1.33,portee=2.76,accueil=1.31,eclairage={"fond":"beac88","ambiant":"e1cba5","energie":.31,"brume":"c6b89a","densite":.002,"lueur":.37})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"dccab1",1.01),(1,H,U-.19,"d1c7a4",.79)):
        sx=2.430755519/2.26;sz=12.102620482/10.24;fy=H/3.829
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,2.430755519,3.163577767,ferme=True,couleur=RED,modele="PorteManger"));continue
                typ="clos" if (i+8*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieManger(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Manger{niveau}{int(j%2)}"+typ.title(),WOOD))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,17.897244176,sx),ton=col,lambris=lambris,bois=WOOD)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,17.897244176,sx),ton=col,lambris=lambris,bois=WOOD)
        for s,j in ((-1,3),(1,1)):mur(d,s*B,(F+R)/2,R-F,ht,y=y,a=s*pi/2,baies=baies(j,2,12.102620482,sz),ton=col,lambris=lambris,bois=WOOD)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("bcaa93","a69983","c1ae95","a29883"),module=(.78,.78),joindre=.013)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-4.3,4.3,-9.60,1.64),teinte=WOOD,lames=("b2a488","bcaf92","a59477","bda58b"))
    def meuble(n,xyz,a,f,dim,station):
        d.serie(n,xyz,a,f);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("TableCommune",(-3.64,0,-3.11),0,table_commune,(3.14,1.28,1.39),("Tablée ouest",-3.64,-1.99))
    meuble("TableCommune",(3.64,0,-3.11),0,table_commune,(3.14,1.28,1.39),("Tablée est",3.64,-1.99))
    for x in (-3.64,3.64):
        for z in (-1.98,-4.24):
            d.serie("BancLong",(x,0,z),0,banc_long);d.bloc((x,.33,z),(2.84,.66,.69))
    # Visites aux extrémités des tablées, hors bancs.
    d.plan["stations"][-2]=["Tablée ouest",-1.68,-3.11,0]
    d.plan["stations"][-1]=["Tablée est",1.68,-3.11,0]
    meuble("Fourneau",(-7.02,0,-6.79),-pi/2,fourneau_pierre,(3.24,2.86,1.41),("Foyer",-5.72,-6.79))
    meuble("PrepIsland",(-2.44,0,-6.60),0,prep_island,(3.04,1.23,1.30),("Préparation",-2.44,-5.43))
    meuble("Vaisselier",(7.02,0,-6.64),pi/2,vaisselier,(2.75,2.74,.84),("Vaisselle",5.67,-6.64))
    meuble("PanierFood",(2.25,0,-6.63),0,panier_food,(1.85,.64,.92),("Provisions",2.25,-5.54))
    d.serie("RacleService",(0,.06,-8.66),0,racle)
    m=d.lot("TapisAvant");tapis(m,0,0,-3.15,1.68,3.0);tapis(m,0,0,-6.70,1.56,2.2)
    meuble("TableCommune",(-3.64,H,-3.22),0,table_commune,(3.14,1.28,1.39),("Repas gardiens",-1.68,-3.22))
    for z in (-2.09,-4.35):
        d.serie("BancLong",(-3.64,H,z),0,banc_long);d.bloc((-3.64,H+.33,z),(2.84,.66,.69))
    meuble("LitGardien",(6.43,H,-2.81),0,lit_gardien,(1.36,1.35,2.19),("Couche est",5.18,-2.81))
    meuble("LitGardien",(4.12,H,-2.81),0,lit_gardien,(1.36,1.35,2.19),("Couche ouest",2.87,-2.81))
    meuble("Vaisselier",(-6.86,H,-6.60),-pi/2,vaisselier,(2.75,2.74,.84),("Réserve",-5.60,-6.60))
    meuble("PrepIsland",(-2.44,H,-6.36),0,prep_island,(3.04,1.23,1.30),("Préparation haute",-2.44,-5.19))
    meuble("PanierFood",(3.64,H,-6.30),0,panier_food,(1.85,.64,.92),("Livres de bouche",3.64,-5.21))
    meuble("Vaisselier",(7.02,H,-6.30),pi/2,vaisselier,(2.75,2.74,.84),("Stock",5.67,-6.30))
    m=d.lot("TapisHaut");tapis(m,0,H,-3.12,2.00,3.25);tapis(m,5.22,H,-2.81,1.03,2.90);tapis(m,0,H,-6.50,1.60,2.15)
    for y,ceil,poses in ((0,H-.27,((-3.64,-3.11,1.57),(3.64,-3.11,1.57),(-6.42,-6.79,1.30),(-2.44,-6.60,1.48),(2.25,-6.63,1.28),(6.1,-6.64,1.30))), (H,H+U-.25,((-3.64,-3.22,1.4),(4.1,-2.81,1.1),(6.43,-2.81,1.1),(-5.65,-6.6,1.2),(-2.44,-6.36,1.4),(3.64,-6.3,1.2),(5.67,-6.3,1.2)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.52,ceil,taille=.38,teinte="f4dfb1",niveau=e,rayon=5.8)
    for nom,pos,target,fov,level in (("entree",(0,1.67,-1.48),(-3.64,1.1,-3.11),72,0),("table_ouest",(-1.68,1.67,-3.11),(-3.64,1.03,-3.11),65,0),("table_est",(1.68,1.67,-3.11),(3.64,1.03,-3.11),65,0),("foyer",(-5.72,1.67,-6.79),(-7.02,1.8,-6.79),65,0),("preparation",(-2.44,1.67,-5.43),(-2.44,1.08,-6.60),64,0),("vaisselle",(5.67,1.67,-6.64),(7.02,1.4,-6.64),63,0),("provisions",(2.25,1.67,-5.54),(2.25,.62,-6.63),62,0),("ustensiles",(0,1.67,-7.55),(0,1.43,-8.66),62,0),("repas_haut",(-1.68,H+1.67,-3.22),(-3.64,H+1.1,-3.22),65,1),("logis_est",(5.18,H+1.67,-2.81),(6.43,H+.85,-2.81),62,1),("logis_ouest",(2.87,H+1.67,-2.81),(4.12,H+.85,-2.81),62,1),("reserve",(-5.60,H+1.67,-6.6),(-6.86,H+1.37,-6.60),63,1),("preparation_haute",(-2.44,H+1.67,-5.19),(-2.44,H+1.10,-6.36),63,1),("paniers",(3.64,H+1.67,-5.21),(3.64,H+.67,-6.30),62,1),("stock",(5.67,H+1.67,-6.30),(7.02,H+1.4,-6.30),62,1)):
        d.vue(nom,pos,target,fov,level)
    d.plan["vues"]["montee"][0]=-5.236;d.plan["vues"]["descente"][0]=5.266
    d.plan["parcours"]=[[0,-1.68],[-1.68,-1.68],[-1.68,-3.11],[-1.68,-5.43],[-2.44,-5.43],[-5.72,-5.43],[-5.72,-6.79],[-5.236,-8.34],[-5.236,-9.60],[-4.3,-9.60],[4.3,-9.60,H],[5.266,-9.60,H],[5.266,-8.32,H],[5.67,-7.58,H],[5.67,-6.30,H],[5.67,-5.21,H],[3.64,-5.21,H],[2.87,-5.21,H],[2.87,-2.81,H],[2.87,-1.42,H],[5.18,-1.42,H],[5.18,-2.81,H],[5.18,-1.42,H],[2.87,-1.42,H],[-1.68,-1.42,H],[-1.68,-3.22,H],[-1.68,-5.19,H],[-2.44,-5.19,H],[-5.60,-5.19,H],[-5.60,-6.60,H],[-5.60,-8.35,H],[5.266,-8.35,H],[5.266,-9.60,H],[4.3,-9.60,H],[-4.3,-9.60],[-5.236,-9.60],[-5.236,-8.34],[-5.72,-6.79],[-5.72,-5.43],[-2.44,-5.43],[-.50,-5.43],[0,-7.55],[0,-5.54],[1.68,-5.54],[2.25,-5.54],[5.67,-5.54],[5.67,-6.64],[5.67,-5.54],[1.68,-5.54],[1.68,-3.11],[1.68,-1.68],[0,-1.31]]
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
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,4.7,4.9),10.8,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
