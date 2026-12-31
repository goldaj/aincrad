"""E00064 : relais de courriers, invention non canonique."""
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
CLE="e00064";SCENE="E00064";ID=100064
H=4.097934433;U=3.328434601;B=4.91;F=-7.32;R=-.19
SEUIL=(2413.241442871,1228.017510376);DEHORS=(.583541225,-.812083517)
WAL="725446";ASH="ad885f";SCAR="984e4e";GOLD="c3a064";CREAM="e3d4b8";TAN="bd956b";DARK="574d46";OLIVE="8b9468";INK="505460"
def paquet(m,w,d,h,k):
    m.taille_douce((0,h/2,0),(w,h,d),(CREAM,TAN,OLIVE)[k%3],ÉTOFFE,coupe=min(.035,h*.14))
    for j in (-1,1):
        m.courbe([(j*w*.23,.013,-d*.48),(j*w*.23,h*.93,-d*.48),(j*w*.23,h*.99,d*.47),(j*w*.23,.012,d*.47)],.011,WAL,ÉTOFFE,6)
    m.courbe([(-w*.48,h*.5,0),(-w*.48,h*.99,0),(w*.48,h*.99,0),(w*.48,h*.5,0)],.010,WAL,ÉTOFFE,6)
    m.taille_douce((w*.15,h+.01,d*.16),(.12,.015,.09),CREAM,BOIS,coupe=.008)
    for i in range(3):m.bloc((w*.15,h+.020,d*.16+(i-1)*.025),(.075,.006,.007),INK,BOIS)
def sac(m,k=0):
    col=(TAN,OLIVE,SCAR)[k%3]
    m.taille_douce((0,.30,0),(.66,.59,.43),col,ÉTOFFE,coupe=.13)
    m.taille_douce((0,.53,.028),(.64,.23,.42),col,ÉTOFFE,coupe=.06)
    for x in (-.18,.18):
        m.courbe([(x,.14,.22),(x,.50,.23),(x,.59,.19)],.022,WAL,ÉTOFFE,7)
        m.bloc((x,.36,.25),(.073,.086,.022),GOLD,LAITON)
    m.courbe([(-.27,.55,0),(-.28,.86,-.05),(0,.95,-.07),(.28,.86,-.05),(.27,.55,0)],.028,WAL,ÉTOFFE,9)
def trieur(m):
    # Casiers de courrier à ouvertures de formats variés, lettres et paquets originaux.
    for x in (-1.12,1.12):m.taille_douce((x,1.26,0),(.15,2.52,.68),WAL,BOIS,coupe=.031)
    m.bloc((0,1.25,-.30),(2.12,2.47,.07),SCAR,BOIS)
    for i,y in enumerate((.20,.76,1.28,1.81,2.43)):
        m.taille_douce((0,y,0),(2.37,.11,.73),ASH,BOIS,coupe=.029)
        if i==4:continue
        for x in (-.54,0,.54):m.bloc((x,y+.30,0),(.064,.55,.69),WAL,BOIS)
        for j in range(4):
            x=(j-1.5)*.54
            if (j+i)%3==0:
                with m.repere(x,y+.06,.02):paquet(m,.39,.39,.20+.035*(j%3),i+j)
            else:
                for k in range(4):
                    m.taille_douce((x,y+.08+k*.034,.04),(.38,.025,.32),CREAM,ÉTOFFE,coupe=.008)
                    m.bloc((x+.10,y+.100+k*.034,.139),(.073,.007,.062),SCAR,ÉTOFFE)
            m.taille_douce((x,y-.043,.382),(.15,.040,.026),GOLD,LAITON,coupe=.007)
    for i in range(4):m.disque((i-1.5)*.53,2.44,.38,.043,GOLD,LAITON,14,.017)
def comptoir(m):
    for x in (-.99,.99):
        for z in (-.39,.39):m.taille_douce((x,.44,z),(.15,.88,.15),WAL,BOIS,coupe=.04)
    m.bloc((0,.48,-.38),(1.98,.70,.12),SCAR,BOIS)
    m.taille_douce((0,.92,0),(2.26,.19,1.03),ASH,BOIS,coupe=.047)
    m.bloc((0,.36,0),(1.96,.11,.79),WAL,BOIS)
    for j,x in enumerate((-.65,.02,.69)):
        with m.repere(x,.42,0,.07*j):paquet(m,.46,.39,.25,j)
    # Registre anonyme, encrier décoratif et sceau sans emblème réel.
    m.taille_douce((-.37,1.028,.07),(.58,.035,.43),DARK,BOIS,coupe=.014)
    for x in (-.515,-.225):
        m.bloc((x,1.053,.07),(.278,.019,.405),CREAM,ÉTOFFE)
        for i in range(6):m.bloc((x,1.065,(i-2.5)*.052+.07),(.20,.004,.009),INK,BOIS)
    m.fut((.20,1.02,-.16),(.20,1.13,-.16),.065,.050,INK,ÉMAIL,16)
    m.poutre((.19,1.15,-.16),(.29,1.34,.06),.010,DARK,BOIS)
    m.fut((.51,1.02,.15),(.51,1.19,.15),.053,.046,GOLD,LAITON,16)
    m.boule((.51,1.20,.15),(.055,.058,.055),SCAR,BOIS,12,6)
    with m.repere(.80,1.02,-.15):paquet(m,.32,.30,.15,1)
def portant(m):
    for x in (-.94,.94):
        m.taille_douce((x,1.10,0),(.16,2.20,.16),WAL,BOIS,coupe=.032)
        m.poutre((x,.07,-.38),(x,.07,.38),.10,ASH,BOIS)
    m.poutre((-.94,2.12,0),(.94,2.12,0),.09,ASH,BOIS)
    for i,x in enumerate((-.57,0,.57)):
        m.poutre((x,2.10,0),(x,1.85,.08),.018,GOLD,LAITON)
        with m.repere(x,1.01,.07):sac(m,i)
    m.taille_douce((0,.29,0),(1.98,.12,.65),ASH,BOIS,coupe=.027)
    for i,x in enumerate((-.62,.02,.64)):
        with m.repere(x,.36,0,.08*i):paquet(m,.43,.42,.23,i)
def banc_attente(m):
    for x in (-.83,.83):
        for z in (-.26,.26):m.poutre((x,.03,z),(x,.47,z),.11,WAL,BOIS)
        m.poutre((x,.48,-.26),(x,1.09,-.29),.076,WAL,BOIS)
    m.taille_douce((0,.52,0),(1.92,.17,.68),OLIVE,ÉTOFFE,coupe=.056)
    m.taille_douce((0,.89,-.29),(1.90,.32,.14),SCAR,ÉTOFFE,coupe=.051)
    for i in range(7):m.bloc(((i-3)*.255,.91,-.21),(.03,.24,.009),GOLD,ÉTOFFE)
def panneau_routes(m):
    # Destinations fictives : marques géométriques, sans carte ou citation canonique.
    m.taille_douce((0,1.27,0),(1.94,1.80,.13),WAL,BOIS,coupe=.035)
    m.bloc((0,1.27,.078),(1.78,1.62,.04),ASH,BOIS)
    for j in range(3):
        y=.83+j*.46
        m.taille_douce((0,y,.108),(1.53,.34,.026),CREAM,BOIS,coupe=.012)
        for i in range(4):m.bloc((-.21+i*.24,y,.125),(.17,.024,.009),INK,BOIS)
        cercle(m,(-.61,y,.136),(1,0,0),(0,1,0),.083,.022,(SCAR,OLIVE,GOLD)[j],BOIS,8)
    m.bloc((0,.48,.12),(1.56,.092,.17),WAL,BOIS)
def lit_courrier(m):
    for x in (-.52,.52):
        for z in (-.95,.95):m.taille_douce((x,.40,z),(.14,.80,.14),WAL,BOIS,coupe=.036)
    m.taille_douce((0,.37,0),(1.22,.20,2.08),ASH,BOIS,coupe=.046)
    m.taille_douce((0,.56,0),(1.18,.19,2.03),CREAM,ÉTOFFE,coupe=.064)
    m.taille_douce((0,.70,.25),(1.18,.16,1.43),SCAR,ÉTOFFE,coupe=.064)
    for j in range(5):m.face([(-.55,.783,-.35+j*.29),(.55,.783,-.35+j*.29),(0,.783,-.21+j*.29)],GOLD,ÉTOFFE)
    m.taille_douce((0,.72,-.63),(.78,.20,.40),CREAM,ÉTOFFE,coupe=.066)
    m.taille_douce((0,.98,-1.00),(1.17,.65,.14),WAL,BOIS,coupe=.050)
    for i in range(5):m.disque((i-2)*.19,1.02,-.92,.065,GOLD,BOIS,12,.022)
def coffre(m):
    m.taille_douce((0,.40,0),(1.20,.79,.70),ASH,BOIS,coupe=.040)
    for x in (-.39,.39):
        m.bloc((x,.43,.361),(.075,.76,.032),DARK,FER)
        m.bloc((x,.807,0),(.075,.036,.70),DARK,FER)
    m.taille_douce((0,.48,.38),(.21,.22,.04),GOLD,LAITON,coupe=.025)
    with m.repere(0,.83,0):sac(m,1)
def table_repas(m):
    for x in (-.43,.43):
        for z in (-.32,.32):m.poutre((x,.02,z),(x,.72,z),.10,WAL,BOIS)
    m.taille_douce((0,.77,0),(1.11,.16,.89),ASH,BOIS,coupe=.045)
    m.fut((-.19,.855,.02),(-.19,.887,.02),.20,.21,CREAM,ÉMAIL,18)
    m.fut((.28,.855,-.15),(.28,1.025,-.15),.07,.08,OLIVE,ÉMAIL,16)
    m.boule((-.19,.925,.02),(.12,.062,.105),TAN,ÉMAIL,12,6)
def tapis(m,x,y,z,w,l):
    m.taille_douce((x,y+.015,z),(w,.029,l),SCAR,ÉTOFFE,coupe=.024)
    for s in (-1,1):m.bloc((x+s*(w*.5-.09),y+.034,z),(.08,.013,l-.12),GOLD,ÉTOFFE)
    for j in range(7):
        zz=z+(j-3)*l*.125;m.face([(x-.14,y+.042,zz),(x,y+.042,zz-.095),(x+.14,y+.042,zz),(x,y+.042,zz+.095)],CREAM,ÉTOFFE)
def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"d5d9c2",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"c9c4a4",VITRE)
class BaieCourrier(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Relais du ruban rouge","Porte du relais de quartier",SEUIL,DEHORS,ambiance="boutique",recul=1.38)
    d.plan.update(superpose=True,court="Courriers",largeur_entree=.95,largeur_sortie=.95,portee=2.57,accueil=1.20,eclairage={"fond":"bbad93","ambiant":"d6c6a9","energie":.29,"brume":"c6b18b","densite":.002,"lueur":.32})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"dcc9a4",.82),(1,H,U-.19,"cfc8a8",.73)):
        sx=1.475277743/2.26;sz=8.059586288/10.24;fy=H/3.829
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,1.475277743,2.934587677,ferme=True,couleur=SCAR,modele="PorteCourrier"));continue
                typ="clos" if (i+8*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieCourrier(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Courrier{niveau}{int(j%2)}"+typ.title(),WAL))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,10.862221963,sx),ton=col,lambris=lambris,bois=WAL)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,10.862221963,sx),ton=col,lambris=lambris,bois=WAL)
        for s,j in ((-1,3),(1,1)):mur(d,s*B,(F+R)/2,R-F,ht,y=y,a=s*pi/2,baies=baies(j,2,8.059586288,sz),ton=col,lambris=lambris,bois=WAL)
    sol(d,-B,B,F,R,mat=BOIS,teintes=("aa9270","927d60","b39c7c","ae987d"),module=(1.61,.39),joindre=.009)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.31,3.31,-5.88,1.45),teinte=WAL,lames=("aa9b81","b9a17c","a18b71","ae997d"))
    def meuble(n,xyz,a,f,dim,station):
        d.serie(n,xyz,a,f);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("Trieur",(-3.89,0,-2.61),-pi/2,trieur,(2.40,2.54,.79),("Courrier trié",-2.65,-2.61))
    meuble("Comptoir",(0,0,-2.85),0,comptoir,(2.32,1.39,1.08),("Registre",0,-1.72))
    meuble("BancAttente",(3.91,0,-2.60),pi/2,banc_attente,(1.95,1.14,.73),("Attente",2.80,-2.60))
    meuble("Portant",(1.85,0,-4.43),0,portant,(2.04,2.25,.84),("Tournées",1.85,-3.52))
    d.serie("PanneauRoutes",(-.83,.19,-4.95),0,panneau_routes)
    m=d.lot("TapisAvant");tapis(m,0,0,-2.84,2.96,2.00)
    meuble("Trieur",(-3.86,H,-2.71),-pi/2,trieur,(2.4,2.54,.79),("Archives",-2.55,-2.71))
    meuble("LitCourrier",(3.50,H,-2.66),0,lit_courrier,(1.26,1.32,2.14),("Couche",2.28,-2.66))
    meuble("TableRepas",(-.12,H,-2.85),0,table_repas,(1.16,1.08,.94),("Repas",-.12,-1.84))
    meuble("BancAttente",(-1.83,H,-3.77),0,banc_attente,(1.95,1.14,.73),("Pause",-1.83,-2.96))
    meuble("Coffre",(1.42,H,-4.41),0,coffre,(1.26,1.81,.75),("Départ",1.42,-3.42))
    m=d.lot("TapisHaut");tapis(m,-.12,H,-2.85,1.93,2.05);tapis(m,2.28,H,-2.62,.82,2.47)
    for y,ceil,poses in ((0,H-.27,((-3,-2.61,1.35),(0,-2.85,1.47),(3.10,-2.60,1.32),(-1.83,-4.25,1.29),(1.85,-4.30,1.30))), (H,H+U-.25,((-3,-2.71,1.35),(0,-2.85,1.38),(2.9,-2.66,1.12),(-1.83,-3.77,1.27),(1.42,-4.41,1.18)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.52,ceil,taille=.38,teinte="f1dfb5",niveau=e,rayon=4.4)
    for nom,pos,target,fov,level in (("entree",(0,1.67,-1.4),(-2.8,1.3,-2.61),68,0),("tri",(-2.65,1.67,-2.61),(-3.89,1.38,-2.61),62,0),("registre",(0,1.67,-1.72),(0,1.12,-2.85),62,0),("attente",(2.80,1.67,-2.6),(3.91,.80,-2.60),61,0),("tournees",(1.85,1.67,-3.52),(1.85,1.45,-4.43),62,0),("marques",(-.83,1.67,-4.11),(-.83,1.34,-4.95),63,0),("archives",(-2.55,H+1.67,-2.71),(-3.86,H+1.38,-2.71),62,1),("couche",(2.28,H+1.67,-2.66),(3.50,H+.87,-2.66),62,1),("repas",(-.12,H+1.67,-1.84),(-.12,H+1.05,-2.85),63,1),("pause",(-1.83,H+1.67,-2.96),(-1.83,H+.81,-3.77),62,1),("depart",(1.42,H+1.67,-3.42),(1.42,H+1.25,-4.41),63,1)):
        d.vue(nom,pos,target,fov,level)
    d.plan["vues"]["montee"][0]=-4.246;d.plan["vues"]["descente"][0]=4.276
    d.plan["parcours"]=[[0,-1.72],[-2.65,-1.72],[-2.65,-2.61],[-2.95,-3.56],[-2.95,-4.72],[-4.246,-4.72],[-4.246,-5.88],[-3.31,-5.88],[3.31,-5.88,H],[4.276,-5.88,H],[4.276,-4.64,H],[2.47,-4.64,H],[2.47,-3.85,H],[2.28,-2.66,H],[2.28,-1.84,H],[-.12,-1.84,H],[-2.55,-1.84,H],[-2.55,-2.71,H],[-1.83,-2.96,H],[-2.55,-2.71,H],[-2.55,-1.84,H],[2.28,-1.84,H],[2.28,-3.42,H],[1.42,-3.42,H],[2.28,-3.42,H],[2.47,-3.85,H],[2.47,-4.64,H],[4.276,-4.64,H],[4.276,-5.88,H],[3.31,-5.88,H],[-3.31,-5.88],[-4.246,-5.88],[-4.246,-4.72],[-2.95,-4.72],[-2.95,-3.56],[-2.65,-2.61],[-2.65,-1.72],[0,-1.72],[2.80,-1.72],[2.80,-2.60],[1.85,-3.52],[1.85,-1.70],[-1.60,-1.70],[-1.60,-3.90],[.10,-3.90],[-.83,-4.11],[-1.56,-3.85],[-1.56,-1.72],[0,-1.20]]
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
