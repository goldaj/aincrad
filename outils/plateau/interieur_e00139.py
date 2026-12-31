"""E00139 : Corderie des amarres, invention non canonique."""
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
CLE="e00139";SCENE="E00139";ID=100139
H=4.060155240;U=3.297749490;B=6.38;F=-11.11;R=-.19
SEUIL=(2400.529912720,1262.737654114);DEHORS=(.559192924,-.829037558)
BRUN="87684b";NOIR="5c5148";CHANVRE="c3a77c";LIN="e1cba5";BLEU="586e8d";ROUGE="ad745e";VERT="5a806e";ARGENT="8c9693";OR="c6a567";CREME="ddd0b6";BOISF=BRUN;SAUGE=VERT;INDIGO=BLEU;OCRE=CHANVRE
def anneau_corde(m,r=.25,t=.037,k=0):
    # Anneau de cordage à double brin coloré, forme non mécanique.
    for j in range(2):
        pts=[]
        for i in range(41):
            a=i*tau/40;w=8*a+j*pi
            rr=r+t*.35*cos(w);pts.append((rr*cos(a),t*.36*sin(w),rr*sin(a)))
        m.courbe(pts,t*.69,CHANVRE if j else LIN,BOIS,5,cap=False)
def bobine(m,r=.31,h=.50,k=0):
    c=(BRUN,BLEU,VERT)[k%3]
    for y in (.05,h-.05):m.fut((0,y-.045,0),(0,y+.045,0),r*1.17,r*1.17,c,BOIS,24)
    m.fut((0,.09,0),(0,h-.09,0),r*.61,r*.61,BRUN,BOIS,20)
    n=8
    for j in range(n):
        with m.repere(0,.11+j*(h-.22)/(n-1),0,.2*j):anneau_corde(m,r,.033,k)
    cercle(m,(0,h+.012,0),(1,0,0),(0,0,1),r*.42,.015,OR,LAITON,20)
def rouleau(m,r=.27,k=0):
    for j in range(4):
        with m.repere(0,.036+j*.060,0,.27*j):anneau_corde(m,r-.013*j,.035,k)
    for a in (.27,2.1,4.2):
        x=r*cos(a);z=r*sin(a)
        m.courbe([(x*.82,.013,z*.82),(x*1.12,.06,z*1.12),(x*1.03,.22,z*1.03),(x*.71,.26,z*.71)],.023,(BLEU,ROUGE,VERT)[k%3],ÉTOFFE,6)
def pendu(m,r=.30,k=0):
    # Bobine verticale de cordes, boucles irrégulières.
    with m.repere(0,0,0,0):
        for j in range(4):
            pts=[((r+.025*cos(i*.65+j))*cos(i*tau/40),-.02+j*.065+(r*1.28+.012*sin(i*.5))*sin(i*tau/40),j*.036) for i in range(41)]
            m.courbe(pts,.027,CHANVRE if j%2 else LIN,BOIS,5,cap=False)
    m.courbe([(-.06,r*1.30,.04),(0,r*1.5,.04),(.06,r*1.3,.04)],.023,(BLEU,ROUGE,VERT)[k%3],ÉTOFFE,6)
def poulie(m,r=.20):
    for z in (-.075,.075):
        m.disque(0,.20,z,r,BRUN,BOIS,20,.055)
        cercle(m,(0,.20,z*1.2),(1,0,0),(0,1,0),r*.92,.012,OR,LAITON,20)
    m.poutre((0,.20,-.11),(0,.20,.11),.063,ARGENT,FER)
    m.courbe([(-.10,.36,0),(-.07,.51,0),(.07,.51,0),(.10,.36,0)],.034,ARGENT,FER,8)
def rack(m):
    for x in (-1.26,1.26):m.taille_douce((x,1.24,0),(.17,2.48,.78),BRUN,BOIS,coupe=.036)
    m.bloc((0,1.24,-.36),(2.55,2.40,.07),VERT,BOIS)
    for y in (.18,1.08,2.39):m.taille_douce((0,y,0),(2.74,.12,.83),BRUN,BOIS,coupe=.033)
    for i in range(3):
        with m.repere((i-1)*.84,.25,.04,0):bobine(m,.26,.56,i)
        with m.repere((i-1)*.84,1.58,.22,0):pendu(m,.25,i)
        m.courbe([((i-1)*.84,2.12,-.20),((i-1)*.84,2.12,.23),((i-1)*.84,2.18,.23)],.029,ARGENT,FER,6)
def grand_devidoir(m):
    for x in (-1.10,1.10):
        m.taille_douce((x,.16,0),(.26,.32,1.22),BRUN,BOIS,coupe=.035)
        m.poutre((x,.26,-.46),(x,1.38,0),.15,NOIR,BOIS)
        m.poutre((x,.26,.46),(x,1.38,0),.15,BRUN,BOIS)
    m.poutre((-1.24,1.33,0),(1.24,1.33,0),.09,ARGENT,FER)
    for x in (-.87,.87):
        m.fut((x-.075,1.33,0),(x+.075,1.33,0),.57,.57,BLEU,BOIS,30)
        for i in range(8):
            a=i*tau/8;m.poutre((x,1.33,0),(x,1.33+.54*cos(a),.54*sin(a)),.067,BRUN,BOIS)
    for i in range(18):
        x=-.77+i*.09
        pts=[(x,1.33+.41*cos(a*tau/40),.41*sin(a*tau/40)) for a in range(41)]
        m.courbe(pts,.038,LIN if i%3 else CHANVRE,BOIS,5,cap=False)
    m.courbe([(1.24,1.33,0),(1.39,1.33,.16),(1.42,1.57,.25),(1.56,1.57,.25)],.042,ARGENT,FER,8)
    m.poutre((1.53,1.56,.25),(1.69,1.56,.25),.085,BRUN,BOIS)
def comptoir(m):
    m.taille_douce((0,.47,0),(2.38,.93,.97),VERT,BOIS,coupe=.04)
    for i in range(3):
        x=(i-1)*.74;m.taille_douce((x,.48,.504),(.66,.62,.045),BRUN,BOIS,coupe=.034)
        m.courbe([(x-.22,.35,.535),(x,.66,.535),(x+.22,.35,.535)],.014,LIN,BOIS,6)
    m.taille_douce((0,1.01,0),(2.55,.16,1.10),BRUN,BOIS,coupe=.041)
    with m.repere(-.73,1.10,0,.2):rouleau(m,.26,2)
    m.taille_douce((.48,1.14,.08),(.59,.077,.37),CREME,BOIS,coupe=.021)
    for j in range(5):m.poutre((.23,1.184,-.04+j*.056),(.70,1.184,-.04+j*.056),.010,NOIR,BOIS)
    with m.repere(.95,1.10,-.18,.15):poulie(m,.15)
def table_tresse(m):
    for x in (-1.05,1.05):
        for z in (-.42,.42):m.poutre((x,.03,z),(x,.83,z),.14,BRUN,BOIS)
    m.taille_douce((0,.91,0),(2.57,.16,1.20),NOIR,BOIS,coupe=.036)
    for i in range(3):
        x=(i-1)*.80
        with m.repere(x,1.00,-.07,.31*i):rouleau(m,.27,i)
    pts=[(-1.06+j*.105,1.003,.40+.03*cos(j*.7)) for j in range(21)]
    m.courbe(pts,.026,CHANVRE,BOIS,7)
    for i in range(3):m.poutre((-.60+i*.49,1.02,.29),(-.50+i*.49,1.03,.07),.034,ARGENT,FER)
    m.taille_douce((0,.33,0),(2.18,.11,.84),BRUN,BOIS,coupe=.028)
    for x in (-.65,.65):
        with m.repere(x,.39,0,.1):rouleau(m,.30,1)
def stock(m):
    for x in (-1.14,1.14):m.taille_douce((x,1.20,0),(.16,2.4,.74),BRUN,BOIS,coupe=.034)
    m.bloc((0,1.2,-.34),(2.30,2.35,.075),VERT,BOIS)
    for y in (.18,1.02,1.78,2.36):m.taille_douce((0,y,0),(2.48,.11,.78),BRUN,BOIS,coupe=.028)
    for i in range(3):
        with m.repere((i-1)*.76,.25,0,.2*i):bobine(m,.24,.53,i)
        with m.repere((i-1)*.76,1.09,.075,.22*i):poulie(m,.21)
        with m.repere((i-1)*.76,1.85,.03,.37*i):rouleau(m,.25,i)
def coffre(m):
    m.taille_douce((0,.34,0),(1.24,.67,.67),BLEU,BOIS,coupe=.044)
    m.taille_douce((0,.71,0),(1.29,.15,.74),BRUN,BOIS,coupe=.04)
    for x in (-.44,.44):m.bloc((x,.37,.352),(.08,.61,.038),OR,LAITON)
    m.taille_douce((0,.83,0),(.83,.12,.52),CREME,ÉTOFFE,coupe=.045)
def calibrage(m):
    for x in (-1.05,1.05):
        m.taille_douce((x,.42,0),(.16,.84,.96),BRUN,BOIS,coupe=.035)
    m.taille_douce((0,.90,0),(2.57,.16,1.2),VERT,BOIS,coupe=.038)
    m.taille_douce((0,1.006,0),(2.26,.045,.93),CREME,BOIS,coupe=.025)
    for i in range(13):
        x=(i-6)*.16;m.bloc((x,1.033,-.31),(.012,.006,.12 if i%3==0 else .07),NOIR,BOIS)
    for i in range(3):
        z=-.08+i*.18
        m.courbe([(-1.04+j*.104,1.052,z+.035*sin(j*.8+i)) for j in range(21)],.025+i*.004,LIN if i%2 else CHANVRE,BOIS,6)
    m.taille_douce((0,.33,0),(2.17,.11,.84),BRUN,BOIS,coupe=.028)
    for i in range(3):
        x=(i-1)*.68;m.taille_douce((x,.49,0),(.57,.21,.65),BLEU,BOIS,coupe=.034)
def armoire_lot(m):
    for x in (-1.1,1.1):m.poutre((x,.03,0),(x,2.2,0),.15,BRUN,BOIS)
    m.bloc((0,1.11,-.34),(2.22,2.20,.07),BLEU,BOIS)
    for y in (.22,.88,1.52,2.2):m.taille_douce((0,y,0),(2.44,.115,.80),BRUN,BOIS,coupe=.03)
    for i in range(3):
        x=(i-1)*.74
        for y in (.29,.95):
            m.taille_douce((x,y+.24,0),(.66,.46,.60),CREME,ÉTOFFE,coupe=.068)
            m.bloc((x,y+.48,0),(.072,.016,.54),VERT,ÉTOFFE)
        with m.repere(x,1.68,0,i*.25):poulie(m,.16)
def chevet(m):
    m.taille_douce((0,.30,0),(.64,.60,.59),BRUN,BOIS,coupe=.034)
    m.bloc((0,.34,.31),(.52,.25,.033),VERT,BOIS);m.disque(0,.34,.333,.032,OR,LAITON,10,.015)
    m.taille_douce((0,.65,0),(.70,.12,.65),BRUN,BOIS,coupe=.03)
    m.fut((-.14,.72,-.06),(-.14,.86,-.06),.08,.06,NOIR,FER,12)
    m.fut((-.14,.86,-.06),(-.14,1.13,-.06),.12,.10,CREME,VITRE,14)
    m.taille_douce((.15,.74,.15),(.22,.06,.20),CREME,BOIS,coupe=.014)
def lit(m):
    for x in (-.73,.73):
        for z in (-1.06,1.06):m.taille_douce((x,.35,z),(.15,.70,.15),BRUN,BOIS,coupe=.035)
    m.taille_douce((0,.32,0),(1.63,.19,2.19),BRUN,BOIS,coupe=.045)
    m.taille_douce((0,.52,0),(1.56,.22,2.10),CREME,ÉTOFFE,coupe=.07)
    m.taille_douce((0,.66,.27),(1.58,.15,1.47),BLEU,ÉTOFFE,coupe=.055)
    for i in range(6):
        z=-.30+i*.24
        m.bloc((0,.742,z),(1.42,.009,.034),LIN,ÉTOFFE)
    for x in (-.35,.35):m.taille_douce((x,.66,-.62),(.61,.19,.41),CREME,ÉTOFFE,coupe=.072)
    m.taille_douce((0,.94,-1.03),(1.56,.65,.11),BRUN,BOIS,coupe=.041)
    for i in range(5):
        x=(i-2)*.25;m.courbe([(x-.08,.80,-.967),(x,.99,-.967),(x+.08,.8,-.967)],.019,LIN,BOIS,6)
def table_pause(m):
    for x in (-.53,.53):
        for z in (-.31,.31):m.poutre((x,.02,z),(x,.82,z),.13,BRUN,BOIS)
    m.taille_douce((0,.87,0),(1.37,.15,.85),VERT,BOIS,coupe=.036)
    m.taille_douce((0,.96,0),(1.10,.021,.34),ROUGE,ÉTOFFE,coupe=.01)
    for x in (-.35,.35):
        m.fut((x,.982,.11),(x,1.015,.11),.15,.14,CREME,GRÈS,16)
        m.fut((x,1.02,-.18),(x,1.22,-.18),.078,.10,BLEU,GRÈS,12)
        for dx in (-.18,.18):
            for dz in (-.17,.17):m.poutre((x+dx,.015,.69+dz),(x+dx,.43,.69+dz),.07,BRUN,BOIS)
        m.taille_douce((x,.47,.69),(.46,.13,.43),ROUGE,ÉTOFFE,coupe=.04)
def tapis(m,x,y,z,w,l):
    m.taille_douce((x,y+.016,z),(w,.031,l),BLEU,ÉTOFFE,coupe=.016)
    for i in range(8):
        zz=z+(i-3.5)*l*.102
        m.bloc((x,y+.038,zz),(w*.87,.009,.041),LIN,ÉTOFFE)

def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c5d0be",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"b5c3b0",VITRE)
class BaieCorde(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Corderie des amarres","Porte de la corderie",SEUIL,DEHORS,ambiance="boutique",recul=1.52)
    d.plan.update(superpose=True,court="Corderie",largeur_entree=1.24,largeur_sortie=1.24,portee=2.81,accueil=1.37,eclairage={"fond":"c3c0ae","ambiant":"dcd7c2","energie":.29,"brume":"b5c3c3","densite":.002,"lueur":.32})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"c8c9bc",.86),(1,H,U-.19,"d5dad4",.76)):
        sx=1.870777736/2.26;sz=11.802482605/10.24;fy=H/3.829
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,1.870777736,2.907533473,ferme=True,couleur=BRUN,modele="PorteCorde"));continue
                typ="clos" if (i+0*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieCorde(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Corde{niveau}{int(j%2)}"+typ.title(),VERT))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,13.774221914,sx),ton=col,lambris=lambris,bois=BOISF)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,13.774221914,sx),ton=col,lambris=lambris,bois=BOISF)
        for s,j in ((-1,3),(1,1)):mur(d,s*B,(F+R)/2,R-F,ht,y=y,a=s*pi/2,baies=baies(j,2,11.802482605,sz),ton=col,lambris=lambris,bois=BOISF)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("a6b0a7","b2b6ab","9aaca3","b4b8a8"),module=(.76,.68),joindre=.011)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.90,3.90,-9.41,1.56),teinte=BOISF,lames=("b2a488","bcaf92","a59477","bda58b"))
    def meuble(n,xyz,a,f,dim,station):
        d.serie(n,xyz,a,f);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    d.plan["vues"]["montee"][0]=-4.836;d.plan["vues"]["descente"][0]=4.866
    meuble("RatelierCordages",(-5.21,0,-4.16),-pi/2,rack,(2.81,2.52,.88),("Cordages",-3.82,-4.16))
    meuble("ComptoirCordes",(0,0,-3.00),0,comptoir,(2.59,1.78,1.15),("Commande",0,-1.70))
    meuble("TableTresse",(4.66,0,-3.94),pi/2,table_tresse,(2.63,1.37,1.24),("Tresses",3.24,-3.94))
    meuble("Devidoir",(0,0,-6.76),0,grand_devidoir,(3.47,1.98,1.28),("Dévidoir",0,-5.43))
    meuble("StockPoulies",(5.23,0,-7.16),pi/2,stock,(2.53,2.42,.84),("Poulies",3.85,-7.16))
    meuble("CoffreTresses",(-5.08,0,-7.05),-pi/2,coffre,(1.33,.95,.79),("Colis",-3.80,-7.05))
    tapis(d.lot("TapisVente"),0,0,-1.36,2.13,1.80)
    meuble("ArmoireLots",(-5.22,H,-5.95),-pi/2,armoire_lot,(2.48,2.24,.84),("Réserve",-3.85,-5.95))
    meuble("TableCalibrage",(-2.00,H,-3.42),0,calibrage,(2.63,1.37,1.24),("Atelier",-2.00,-2.14))
    meuble("LitCordier",(4.33,H,-4.65),0,lit,(1.69,1.29,2.23),("Logis",2.84,-4.65))
    meuble("ChevetCordier",(5.34,H,-6.35),0,chevet,(.75,1.18,.69),("Linge",5.69,-5.38))
    meuble("TablePause",(0,H,-6.56),0,table_pause,(1.43,1.27,1.63),("Repas",0,-5.23))
    meuble("RatelierCordages",(5.18,H,-2.02),pi/2,rack,(2.81,2.52,.88),("Cordes prêtes",3.82,-2.02))
    meuble("CoffreLinge",(-4.47,H,-1.39),0,coffre,(1.33,.95,.79),("Effets",-3.13,-1.39))
    tapis(d.lot("TapisHaut"),2.84,H,-4.65,1.04,2.50)
    for y,ceil,poses in ((0,H-.26,((-3.9,-4.16,1.44),(0,-3.00,1.51),(3.8,-3.94,1.47),(0,-6.76,1.61),(3.9,-7.16,1.33),(-3.8,-7.05,1.26))),(H,H+U-.25,((-3.85,-5.95,1.27),(-2.00,-3.42,1.52),(3.6,-4.65,1.23),(0,-6.56,1.40),(3.82,-1.96,1.28)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.47,ceil,taille=.38,teinte="fbe5c2",niveau=e,rayon=4.8)
    for nom,pos,target,fov,level in (("entree",(0,1.67,-1.44),(.65,1.3,-6.76),62,0),("cordages",(-3.82,1.67,-4.16),(-5.21,1.35,-4.16),66,0),("commande",(0,1.67,-1.70),(0,1.18,-3.0),65,0),("tresses",(3.24,1.67,-3.94),(4.66,1.08,-3.94),65,0),("devidoir",(0,1.67,-5.43),(0,1.33,-6.76),65,0),("poulies",(3.85,1.67,-7.16),(5.23,1.32,-7.16),65,0),("colis",(-3.80,1.67,-7.05),(-5.08,.72,-7.05),65,0),("reserve",(-3.85,H+1.67,-5.95),(-5.22,H+1.29,-5.95),65,1),("atelier",(-2.00,H+1.67,-2.14),(-2.00,H+1.12,-3.42),65,1),("logis",(2.84,H+1.67,-4.65),(4.33,H+.76,-4.65),65,1),("linge",(5.69,H+1.67,-5.38),(5.34,H+.75,-6.35),65,1),("repas",(0,H+1.67,-5.23),(0,H+.98,-6.56),65,1),("cordes_pretes",(3.82,H+1.67,-2.02),(5.18,H+1.35,-2.02),65,1),("effets",(-3.13,H+1.67,-1.39),(-4.47,H+.73,-1.39),65,1)):
        d.vue(nom,pos,target,fov,level)
    d.plan["parcours"]=[[0,-1.70],[-3.13,-1.70],[-3.82,-4.16],[-3.82,-7.05],[-3.82,-8.19],[-4.836,-8.19],[-4.836,-9.41],[-3.90,-9.41],[3.90,-9.41,H],[4.866,-9.41,H],[4.866,-8.02,H],[2.84,-8.02,H],[2.84,-4.65,H],[2.84,-1.96,H],[3.82,-2.02,H],[2.84,-1.96,H],[-2.00,-2.14,H],[-3.85,-2.14,H],[-3.85,-5.95,H],[-3.0,-7.98,H],[-1.40,-7.98,H],[-1.40,-5.23,H],[0,-5.23,H],[1.50,-5.23,H],[1.50,-8.02,H],[4.866,-8.02,H],[4.866,-9.41,H],[3.90,-9.41,H],[-3.90,-9.41],[-4.836,-9.41],[-4.836,-8.19],[-3.82,-8.19],[-3.82,-7.05],[-2.45,-5.43],[0,-5.43],[3.24,-5.43],[3.24,-3.94],[3.24,-5.43],[3.85,-7.16],[3.24,-5.43],[2.42,-1.70],[0,-1.37]]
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
