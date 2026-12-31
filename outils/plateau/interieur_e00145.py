"""E00145 : Sellerie des grands chemins, invention non canonique."""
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
CLE="e00145";SCENE="E00145";ID=100145
H=4.179474496;U=3.224551150;B=9.85;F=-8.65;R=-.19
SEUIL=(2368.469347839,1265.246524048);DEHORS=(.551791423,-.833982149)
BRUN="77583f";NOIR="4d4440";CUIR="a8774f";MARRON="956749";ROUGE="a0574b";BLEU="486f88";VERT="6a8a78";CREME="e4d6bc";LIN="c0aa8c";OR="caa15c";FERRO="68736e";BOISF=BRUN;SAUGE=VERT;INDIGO=BLEU
def boucle(m,x,y,z,w=.11,h=.13):
    p=[(x-w/2,y-h/2,z),(x+w/2,y-h/2,z),(x+w/2,y+h/2,z),(x-w/2,y+h/2,z),(x-w/2,y-h/2,z)]
    m.courbe(p,.012,OR,LAITON,6)
    m.poutre((x,y-h*.41,z+.004),(x,y+h*.34,z+.004),.013,OR,LAITON)
def coutures(m,x,y0,z,h,n=8):
    for i in range(n):
        yy=y0+(i+.5)*h/n
        m.poutre((x-.013,yy-.016,z),(x+.013,yy+.016,z),.008,CREME,ÉTOFFE)
def besace(m,k=0,w=.55):
    h=w*.84;l=w*.42;c=(CUIR,ROUGE,MARRON)[k%3]
    m.taille_douce((0,h*.48,0),(w,h,l),c,BOIS,coupe=.06)
    m.taille_douce((0,h*.80,l*.50),(w*.95,h*.33,.075),BRUN,BOIS,coupe=.04)
    m.bloc((0,h*.54,l*.59),(w*.14,h*.43,.026),MARRON,BOIS)
    boucle(m,0,h*.50,l*.62,w*.21,h*.20)
    for x in (-w*.40,w*.40):coutures(m,x,h*.12,l*.515,h*.47)
    m.courbe([(-w*.45,h*.76,0),(-w*.51,h*1.18,-.03),(-w*.32,h*1.4,-.01),(w*.25,h*1.39,0),(w*.49,h*1.13,.02),(w*.44,h*.76,0)],.029,BRUN,BOIS,8)
def sac_dos(m,k=0,w=.49):
    h=w*1.22;l=w*.52;c=(VERT,BLEU,ROUGE)[k%3]
    m.taille_douce((0,h*.49,0),(w,h,l),c,ÉTOFFE,coupe=.09)
    m.taille_douce((0,h*.34,l*.53),(w*.74,h*.42,.10),BRUN,BOIS,coupe=.04)
    for x in (-w*.21,w*.21):
        m.bloc((x,h*.52,l*.63),(.06,h*.69,.027),MARRON,BOIS);boucle(m,x,h*.36,l*.66,w*.19,h*.15)
        m.courbe([(x,h*.88,-l*.31),(x,h*.77,-l*.82),(x,h*.30,-l*.83),(x,h*.11,-l*.43)],.031,BRUN,BOIS,8)
        coutures(m,x,h*.11,l*.638,h*.29,6)
    m.courbe([(-w*.13,h*.98,0),(-w*.10,h*1.09,0),(w*.10,h*1.09,0),(w*.13,h*.98,0)],.022,MARRON,BOIS,6)
def valise(m,k=0,w=.72):
    h=w*.52;l=w*.56;c=(MARRON,CUIR,ROUGE)[k%3]
    m.taille_douce((0,h*.48,0),(w,h,l),c,BOIS,coupe=.055)
    m.taille_douce((0,h*.83,0),(w*.99,h*.19,l*.99),BRUN,BOIS,coupe=.035)
    for x in (-w*.31,w*.31):
        m.bloc((x,h*.42,l*.51),(.065,h*.69,.025),NOIR,BOIS)
        boucle(m,x,h*.54,l*.535,w*.16,h*.23)
        m.bloc((x,h*.946,0),(.07,.028,l*.86),NOIR,BOIS)
    m.courbe([(-w*.16,h*.97,0),(-w*.12,h*1.19,0),(w*.12,h*1.19,0),(w*.16,h*.97,0)],.031,BRUN,BOIS,8)
    for x in (-w*.43,w*.43):coutures(m,x,h*.10,l*.51,h*.63,6)
def rack(m):
    # Trois rayons - sacs à dos, besaces et malles - de géométries très différentes.
    for x in (-1.43,1.43):m.taille_douce((x,1.22,0),(.18,2.44,.80),BRUN,BOIS,coupe=.035)
    m.bloc((0,1.20,-.39),(2.84,2.36,.095),BLEU,BOIS)
    for y in (.22,1.10,1.85,2.44):m.taille_douce((0,y,0),(3.02,.12,.87),BRUN,BOIS,coupe=.032)
    for j in range(3):
        x=(j-1)*.92
        with m.repere(x,.29,.03,.13*j):sac_dos(m,j,.48)
        with m.repere(x,1.17,.03,-.12*j):besace(m,j,.52)
        with m.repere(x,1.91,.03,.08*j):valise(m,j,.62)
def ilot(m):
    m.taille_douce((0,.20,0),(3.36,.39,1.43),NOIR,BOIS,coupe=.06)
    m.taille_douce((0,.51,0),(3.12,.22,1.34),BRUN,BOIS,coupe=.05)
    for j,x in enumerate((-1.03,0,1.03)):
        with m.repere(x,.64,-.18,.18*j):valise(m,j,.84)
        with m.repere(x,.64,.36,-.17*j):besace(m,j,.47)
def comptoir(m):
    m.taille_douce((0,.47,0),(2.70,.94,.99),BLEU,BOIS,coupe=.045)
    for i in range(4):
        x=(i-1.5)*.64;m.taille_douce((x,.47,.519),(.58,.65,.045),BRUN,BOIS,coupe=.03)
        m.disque(x,.47,.558,.034,OR,LAITON,12,.015)
    m.taille_douce((0,1.00,0),(2.86,.16,1.12),NOIR,BOIS,coupe=.04)
    with m.repere(-.83,1.09,-.03,.22):besace(m,1,.61)
    m.taille_douce((.49,1.14,.11),(.65,.077,.41),CREME,BOIS,coupe=.021)
    for j in range(6):m.poutre((.21,1.184,-.04+j*.056),(.76,1.184,-.04+j*.056),.010,NOIR,BOIS)
    with m.repere(.98,1.09,-.13,.1):valise(m,2,.48)
def banc_montage(m):
    for x in (-1.27,1.27):
        for z in (-.43,.43):m.poutre((x,.03,z),(x,.82,z),.15,BRUN,BOIS)
    m.taille_douce((0,.89,0),(2.94,.18,1.24),BRUN,BOIS,coupe=.045)
    for i in range(3):
        x=(i-1)*.86
        m.taille_douce((x,1.02,0),(.70,.07,.87),(CUIR,LIN,MARRON)[i],ÉTOFFE,coupe=.03)
        for k in range(7):m.poutre((x-.25,1.06,-.34+k*.10),(x-.22,1.06,-.30+k*.10),.011,CREME,ÉTOFFE)
    with m.repere(.99,1.07,-.20,.25):besace(m,2,.44)
    for i in range(5):m.poutre((-.94+i*.30,1.05,.43),(-.83+i*.30,1.065,.13),.028,FERRO,FER)
    m.taille_douce((0,.33,0),(2.55,.12,.85),BRUN,BOIS,coupe=.027)
    for i in range(3):m.taille_douce(((i-1)*.80,.49,0),(.69,.24,.68),CUIR,ÉTOFFE,coupe=.045)
def mur_sangles(m):
    m.taille_douce((0,1.26,-.06),(2.54,2.44,.13),BRUN,BOIS,coupe=.027)
    for i in range(5):
        x=(i-2)*.46
        m.courbe([(x,2.11,-.04),(x,2.11,.16),(x,2.21,.16)],.029,FERRO,FER,6)
        for y in (1.95,1.35,.76):
            m.bloc((x,y,.11),(.09,.56,.035),(CUIR,MARRON,NOIR)[i%3],BOIS)
            boucle(m,x,y-.22,.138,.14,.12)
def reserve(m):
    for x in (-1.38,1.38):m.taille_douce((x,1.20,0),(.17,2.4,.74),BRUN,BOIS,coupe=.033)
    m.bloc((0,1.20,-.34),(2.77,2.35,.075),BLEU,BOIS)
    for y in (.19,.95,1.70,2.37):m.taille_douce((0,y,0),(2.98,.12,.78),BRUN,BOIS,coupe=.03)
    for i in range(4):
        x=(i-1.5)*.68
        for y,j in ((.26,0),(1.02,1)):
            m.taille_douce((x,y+.20,0),(.59,.39,.61),(CREME,CUIR,LIN,MARRON)[(i+j)%4],ÉTOFFE,coupe=.055)
            m.bloc((x,y+.414,0),(.068,.015,.59),ROUGE,ÉTOFFE)
        with m.repere(x,1.77,.03,.11*i):valise(m,i,.58)
def coffre(m):
    m.taille_douce((0,.34,0),(1.35,.67,.68),BLEU,BOIS,coupe=.044)
    m.taille_douce((0,.71,0),(1.40,.15,.74),BRUN,BOIS,coupe=.038)
    for x in (-.47,.47):m.bloc((x,.37,.352),(.08,.61,.038),OR,LAITON)
    m.taille_douce((0,.83,0),(.92,.12,.52),CREME,ÉTOFFE,coupe=.045)
def lit(m):
    for x in (-.81,.81):
        for z in (-1.06,1.06):m.taille_douce((x,.37,z),(.15,.74,.15),BRUN,BOIS,coupe=.035)
    m.taille_douce((0,.32,0),(1.80,.19,2.19),BRUN,BOIS,coupe=.045)
    m.taille_douce((0,.52,0),(1.73,.22,2.10),CREME,ÉTOFFE,coupe=.07)
    m.taille_douce((0,.66,.27),(1.74,.15,1.47),BLEU,ÉTOFFE,coupe=.055)
    for i in range(5):
        z=-.29+i*.28
        for j in range(4):
            x=(j-1.5)*.37
            m.face([(x-.14,.742,z),(x,.742,z+.095),(x+.14,.742,z),(x,.742,z-.095)],(LIN,VERT,CREME)[(i+j)%3],ÉTOFFE)
    for x in (-.39,.39):m.taille_douce((x,.66,-.62),(.68,.19,.41),CREME,ÉTOFFE,coupe=.072)
    m.taille_douce((0,.94,-1.03),(1.72,.65,.11),BRUN,BOIS,coupe=.041)
    for x in (-.53,0,.53):
        m.taille_douce((x,.97,-.956),(.47,.48,.12),CUIR,ÉTOFFE,coupe=.06)
        for k in (-1,1):
            m.poutre((x-.16,.86+(.14 if k>0 else 0),-.887),(x+.16,1.00-(.14 if k>0 else 0),-.887),.009,CREME,ÉTOFFE)
        m.boule((x,.94,-.884),(.027,.027,.014),OR,LAITON,10,5)
def chevet(m):
    m.taille_douce((0,.30,0),(.70,.60,.59),BRUN,BOIS,coupe=.034)
    m.bloc((0,.34,.31),(.59,.25,.033),VERT,BOIS);m.disque(0,.34,.333,.032,OR,LAITON,10,.015)
    m.taille_douce((0,.65,0),(.76,.12,.65),BRUN,BOIS,coupe=.03)
    m.fut((-.14,.72,-.06),(-.14,.86,-.06),.08,.06,NOIR,FER,12)
    m.fut((-.14,.86,-.06),(-.14,1.13,-.06),.12,.10,CREME,VITRE,14)
    m.taille_douce((.15,.74,.15),(.22,.06,.20),CREME,BOIS,coupe=.014)
def table_pause(m):
    for x in (-.74,.74):
        for z in (-.36,.36):m.poutre((x,.02,z),(x,.82,z),.13,BRUN,BOIS)
    m.taille_douce((0,.87,0),(1.78,.15,.99),NOIR,BOIS,coupe=.036)
    m.taille_douce((0,.96,0),(1.45,.021,.34),ROUGE,ÉTOFFE,coupe=.01)
    for x in (-.46,.46):
        m.fut((x,.982,.11),(x,1.015,.11),.15,.14,CREME,GRÈS,16)
        m.fut((x,1.02,-.18),(x,1.22,-.18),.078,.10,BLEU,GRÈS,12)
        for dx in (-.21,.21):
            for dz in (-.19,.19):m.poutre((x+dx,.015,.77+dz),(x+dx,.43,.77+dz),.07,BRUN,BOIS)
        m.taille_douce((x,.47,.77),(.53,.13,.48),ROUGE,ÉTOFFE,coupe=.04)
def tapis(m,x,y,z,w,l):
    m.taille_douce((x,y+.016,z),(w,.031,l),BLEU,ÉTOFFE,coupe=.016)
    for i in range(8):
        zz=z+(i-3.5)*l*.102
        m.bloc((x,y+.038,zz),(w*.87,.009,.041),LIN,ÉTOFFE)

def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c5d0be",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"b5c3b0",VITRE)
class BaieSellerie(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Sellerie des grands chemins","Porte de la sellerie",SEUIL,DEHORS,ambiance="boutique",recul=1.78)
    d.plan.update(superpose=True,court="Sellerie",largeur_entree=1.75,largeur_sortie=1.75,portee=3.55,accueil=1.49,eclairage={"fond":"b9b8b5","ambiant":"e0d1bf","energie":.29,"brume":"b6c0c6","densite":.002,"lueur":.32})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"c9b8a5",.86),(1,H,U-.19,"c5d0d5",.76)):
        sx=2.821233416/2.26;sz=9.313103360/10.24;fy=H/4.031
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,2.821233416,2.842996544,ferme=True,couleur="a13d39",modele="PorteSellerie"));continue
                typ="clos" if (i+10*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieSellerie(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Sellerie{niveau}{int(j%2)}"+typ.title(),VERT))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,20.772267273,sx),ton=col,lambris=lambris,bois=BOISF)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,20.772267273,sx),ton=col,lambris=lambris,bois=BOISF)
        for s,j in ((-1,3),(1,1)):mur(d,s*B,(F+R)/2,R-F,ht,y=y,a=s*pi/2,baies=baies(j,2,9.313103360,sz),ton=col,lambris=lambris,bois=BOISF)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("a6b0a7","b2b6ab","9aaca3","b4b8a8"),module=(.76,.68),joindre=.011)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-4.05,4.05,-7.16,1.56),teinte=BOISF,lames=("b2a488","bcaf92","a59477","bda58b"))
    def meuble(n,xyz,a,f,dim,station):
        d.serie(n,xyz,a,f);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    d.plan["vues"]["montee"][0]=-4.986;d.plan["vues"]["descente"][0]=5.016
    meuble("RatelierSacs",(-8.27,0,-3.22),-pi/2,rack,(3.08,2.52,1.01),("Sacs",-7.15,-3.22))
    meuble("IlotMalles",(-4.75,0,-3.64),0,ilot,(3.42,1.35,1.48),("Malles",-4.75,-2.14))
    meuble("ComptoirSellerie",(0,0,-3.1),0,comptoir,(2.91,1.93,1.18),("Commande",0,-1.80))
    meuble("BancMontage",(4.93,0,-3.61),0,banc_montage,(2.99,1.83,1.31),("Coutures",4.93,-2.30))
    meuble("Sangles",(-8.24,0,-6.59),-pi/2,mur_sangles,(2.58,2.5,.38),("Sangles",-6.84,-6.59))
    meuble("ReserveCuir",(9.03,0,-2.65),pi/2,reserve,(3.03,2.48,.86),("Cuirs",7.98,-2.65))
    meuble("IlotMalles",(6.00,0,-5.95),0,ilot,(3.42,1.35,1.48),("Voyage",6.00,-4.72))
    meuble("RatelierSacs",(8.97,0,-6.30),pi/2,rack,(3.08,2.52,1.01),("Sacoches",8.11,-6.30))
    meuble("CoffreEquipement",(-4.80,0,-.96),pi,coffre,(1.46,.95,.82),("Emballages",-4.80,-2.10))
    meuble("CoffreEquipement",(4.73,0,-.96),pi,coffre,(1.46,.95,.82),("Colis",4.73,-2.10))
    m=d.lot("TapisVente");tapis(m,0,0,-1.31,2.29,1.72);tapis(m,-2.2,0,-4.78,1.4,2.17);tapis(m,2.2,0,-4.78,1.4,2.17)
    meuble("ReserveCuir",(-8.26,H,-2.95),-pi/2,reserve,(3.03,2.48,.86),("Réserve",-6.84,-2.95))
    meuble("BancMontage",(-4.54,H,-3.55),0,banc_montage,(2.99,1.83,1.31),("Montage",-4.54,-2.19))
    meuble("Sangles",(-8.28,H,-.97),pi,mur_sangles,(2.58,2.5,.38),("Echantillons",-6.70,-1.35))
    meuble("IlotMalles",(-.40,H,-3.55),0,ilot,(3.42,1.35,1.48),("Commandes prêtes",-.4,-2.12))
    meuble("LitSellerie",(6.43,H,-4.70),0,lit,(1.85,1.30,2.26),("Logis",4.88,-4.70))
    meuble("ChevetSellerie",(7.91,H,-5.96),0,chevet,(.82,1.19,.71),("Chevet",7.91,-4.70))
    meuble("TablePause",(3.65,H,-2.31),0,table_pause,(1.86,1.27,1.72),("Repas",3.65,-.91))
    meuble("CoffreEquipement",(8.51,H,-2.18),pi/2,coffre,(1.46,.95,.82),("Linge",7.16,-2.18))
    meuble("RatelierSacs",(-8.17,H,-6.51),-pi/2,rack,(3.08,2.52,1.01),("Modèles",-6.79,-6.51))
    meuble("CoffreEquipement",(0,H,-5.52),0,coffre,(1.46,.95,.82),("Colis prêts",0,-4.72))
    m=d.lot("TapisHaut");tapis(m,-2.50,H,-3.50,1.48,2.35);tapis(m,4.88,H,-4.70,1.34,2.61)
    for y,ceil,poses in ((0,H-.26,((-6.7,-3.22,1.4),(-4.75,-3.64,1.55),(0,-3.1,1.61),(4.93,-3.61,1.57),(-6.8,-6.59,1.33),(7.0,-3.79,1.31),(6.00,-5.95,1.41),(6.99,-6.48,1.29))),(H,H+U-.25,((-6.84,-4.23,1.31),(-4.54,-3.55,1.60),(-.40,-3.55,1.41),(5.5,-4.70,1.25),(3.65,-2.31,1.42),(7.16,-2.18,1.22),(-6.79,-6.51,1.26),(0,-5.52,1.27)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.47,ceil,taille=.38,teinte="fbe5c2",niveau=e,rayon=4.8)
    for nom,pos,target,fov,level in (("entree",(0,1.67,-1.49),(-4.75,.97,-3.64),67,0),("sacs",(-7.15,1.67,-3.22),(-8.27,1.39,-3.22),65,0),("malles",(-4.75,1.67,-2.14),(-4.75,.97,-3.64),65,0),("commande",(0,1.67,-1.80),(0,1.21,-3.1),65,0),("coutures",(4.93,1.67,-2.30),(4.93,1.10,-3.61),65,0),("sangles",(-6.84,1.67,-6.59),(-8.24,1.34,-6.59),65,0),("cuirs",(7.98,1.67,-2.65),(9.03,1.24,-2.65),65,0),("voyage",(6.00,1.67,-4.72),(6.00,.97,-5.95),65,0),("sacoches",(8.11,1.67,-6.30),(8.97,1.33,-6.30),65,0),("reserve",(-6.84,H+1.67,-2.95),(-8.26,H+1.24,-2.95),65,1),("montage",(-4.54,H+1.67,-2.19),(-4.54,H+1.10,-3.55),65,1),("pretes",(-.40,H+1.67,-2.12),(-.40,H+.97,-3.55),65,1),("logis",(4.88,H+1.67,-4.70),(6.43,H+.77,-4.70),65,1),("chevet",(7.91,H+1.67,-4.70),(7.91,H+.81,-5.96),65,1),("repas",(3.65,H+1.67,-.91),(3.65,H+.97,-2.31),65,1),("linge",(7.16,H+1.67,-2.18),(8.51,H+.73,-2.18),65,1),("modeles",(-6.79,H+1.67,-6.51),(-8.17,H+1.34,-6.51),65,1)):d.vue(nom,pos,target,fov,level)
    d.plan["parcours"]=[[0,-1.80],[-4.75,-2.14],[-7.15,-2.14],[-7.15,-3.22],[-7.15,-6.59],[-4.986,-6.59],[-4.986,-7.16],[-4.05,-7.16],[4.05,-7.16,H],[5.016,-7.16,H],[5.016,-5.98,H],[4.88,-4.70,H],[4.99,-3.15,H],[7.16,-3.15,H],[7.16,-2.18,H],[5.08,-1.03,H],[3.65,-.91,H],[-.40,-.91,H],[-.40,-2.12,H],[-4.54,-2.19,H],[-6.84,-2.19,H],[-6.84,-2.95,H],[-6.79,-6.51,H],[-5.20,-5.74,H],[-3.17,-5.74,H],[-3.17,-4.72,H],[0,-4.72,H],[2.12,-4.72,H],[2.12,-5.90,H],[5.016,-5.98,H],[5.016,-7.16,H],[4.05,-7.16,H],[-4.05,-7.16],[-4.986,-7.16],[-4.986,-6.59],[-7.15,-6.59],[-4.986,-6.59],[-4.986,-5.28],[-2.60,-5.28],[2.40,-5.28],[2.82,-4.72],[6.00,-4.72],[8.11,-4.72],[8.11,-6.30],[8.11,-2.65],[7.98,-2.65],[7.98,-2.30],[4.93,-2.30],[0,-1.49]]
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
