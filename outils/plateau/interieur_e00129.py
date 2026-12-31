"""E00129 : Peintre des enseignes du quartier, invention non canonique."""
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
CLE="e00129";SCENE="E00129";ID=100129
H=4.261030342;U=3.460904770;B=5.48;F=-9.44;R=-.19
SEUIL=(3070.477884521,1264.603319702);DEHORS=(.554118199,.832437999)
NOIR="554650";BRUN="896e54";ROUGE="a55049";INDIGO="5b6587";OR="caa25b";CREME="e5d7b6";VERT="68896d";OCRE="c19c60";GRIS="91918b";LIN="d6c6ab"
BOISF=BRUN;SAUGE=VERT;BLEU=INDIGO;ROSE=ROUGE;TERRE=OCRE
def panneau(m,w=.82,h=.91,k=0):
    # Planche d'enseigne originale, trois profils découpés/peints en relief.
    pts=[(-.42,-.50),(.42,-.50),(.50,-.34),(.50,.37),(.29,.50),(-.29,.50),(-.50,.37),(-.50,-.34)] if k%3==0 else [(-.50,-.38),(-.33,-.50),(.33,-.50),(.50,-.38),(.50,.22),(.27,.44),(0,.50),(-.27,.44),(-.50,.22)] if k%3==1 else [(0,-.50),(.45,-.28),(.50,.08),(.30,.43),(0,.50),(-.30,.43),(-.50,.08),(-.45,-.28)]
    a=[(x*w,y*h,-.05) for x,y in pts];b=[(x*w,y*h,.05) for x,y in pts]
    c=(INDIGO,VERT,ROUGE)[k%3]
    m.face(a[::-1],BRUN,BOIS);m.face(b,c,BOIS)
    for i in range(len(a)):
        j=(i+1)%len(a);m.face([a[i],a[j],b[j],b[i]],NOIR,BOIS)
        m.poutre((b[i][0]*.91,b[i][1]*.91,.068),(b[j][0]*.91,b[j][1]*.91,.068),.022,OR,BOIS)
    z=.078
    if k%3==0:
        cercle(m,(0,0,z),(1,0,0),(0,1,0),min(w,h)*.18,.018,CREME,BOIS,24)
        for i in range(10):
            a=i*tau/10;r=min(w,h);m.poutre((r*.24*cos(a),r*.24*sin(a),z),(r*.34*cos(a),r*.34*sin(a),z),.025,OR,BOIS)
    elif k%3==1:
        m.face([(-w*.26,0,z),(-w*.06,h*.16,z),(w*.19,h*.13,z),(w*.26,0,z),(w*.14,-h*.13,z),(-w*.07,-h*.14,z)],CREME,BOIS)
        m.face([(-w*.23,0,z),(-w*.34,h*.14,z),(-w*.34,-h*.14,z)],OR,BOIS)
        m.disque(w*.13,h*.037,z+.01,.026,NOIR,BOIS,10,.012)
    else:
        for i in range(5):
            a=i*tau/5;x=.14*w*cos(a);y=.14*h*sin(a)
            m.boule((x,y,z),(.11*w,.12*h,.018),CREME,BOIS,14,6)
        m.boule((0,0,z+.02),(.066*w,.07*h,.023),OR,BOIS,12,6)
    for x in (-.31*w,.31*w):
        m.courbe([(x,h*.44,.02),(x,h*.58,.02),(x+.07,h*.62,.02)],.018,NOIR,FER,6)
def chevalet(m,k=0):
    for x in (-.47,.47):
        m.poutre((x,.03,.43),(x*.59,1.96,-.24),.105,BRUN,BOIS)
    m.poutre((0,.03,-.57),(0,1.86,-.18),.10,NOIR,BOIS)
    m.poutre((-.55,.94,.13),(.55,.94,.13),.10,BRUN,BOIS)
    m.taille_douce((0,.99,.14),(1.14,.12,.28),BRUN,BOIS,coupe=.03)
    with m.repere(0,1.49,.18,0):panneau(m,1.02,1.04,k)
def etal_enseignes(m):
    for x in (-1.25,1.25):m.taille_douce((x,1.18,0),(.18,2.38,.75),NOIR,BOIS,coupe=.03)
    m.bloc((0,1.2,-.33),(2.54,2.35,.095),BRUN,BOIS)
    for y in (.22,1.25,2.35):m.taille_douce((0,y,0),(2.76,.10,.81),BRUN,BOIS,coupe=.032)
    for row,y in enumerate((.76,1.79)):
        for i in range(3):
            with m.repere((i-1)*.84,y,.17,0):panneau(m,.69,.76,(i+row)%3)
    for x in (-.78,0,.78):m.disque(x,2.39,.41,.035,OR,LAITON,10,.019)
def pot(m,k=0,r=.12):
    c=(INDIGO,ROUGE,VERT,OCRE,CREME)[k%5]
    m.fut((0,.025,0),(0,.25,0),r*.78,r,c,GRÈS,16)
    cercle(m,(0,.25,0),(1,0,0),(0,0,1),r,.022,CREME,GRÈS,16)
    m.fut((0,.22,0),(0,.232,0),r*.76,r*.76,c,ÉMAIL,16)
def table_pigments(m):
    for x in (-.98,.98):
        for z in (-.43,.43):m.poutre((x,.02,z),(x,.83,z),.14,BRUN,BOIS)
    m.taille_douce((0,.90,0),(2.38,.17,1.25),NOIR,BOIS,coupe=.045)
    m.taille_douce((0,1.0,0),(2.14,.035,1.03),LIN,ÉTOFFE,coupe=.024)
    for i in range(5):
        with m.repere((i-2)*.38,1.024,-.23,i*.28):pot(m,i,.128)
        x=(i-2)*.31
        m.poutre((x,1.029,.41),(x+.08,1.04,.04),.026,BRUN,BOIS)
        m.poutre((x+.08,1.04,.04),(x+.10,1.04,-.04),.036,(INDIGO,ROUGE,VERT,OCRE,CREME)[i],ÉTOFFE)
    m.taille_douce((0,.34,0),(2.02,.12,.80),BRUN,BOIS,coupe=.022)
    for i in range(3):m.taille_douce(((i-1)*.68,.54,0),(.56,.28,.59),CREME,BOIS,coupe=.04)
def comptoir(m):
    m.taille_douce((0,.48,0),(2.04,.95,.90),ROUGE,BOIS,coupe=.04)
    for i in range(3):
        x=(i-1)*.65;m.taille_douce((x,.48,.472),(.59,.62,.045),BRUN,BOIS,coupe=.03)
        m.disque(x,.48,.514,.036,OR,LAITON,10,.018)
    m.taille_douce((0,1.03,0),(2.17,.16,1.03),NOIR,BOIS,coupe=.04)
    with m.repere(-.59,1.45,-.10,.05):panneau(m,.63,.61,2)
    m.taille_douce((.46,1.16,.10),(.62,.085,.38),CREME,BOIS,coupe=.02)
    for j in range(6):m.poutre((.20,1.205,-.05+j*.056),(.66,1.205,-.05+j*.056),.009,NOIR,BOIS)
def stock(m):
    for x in (-1.12,1.12):m.taille_douce((x,1.18,0),(.14,2.36,.70),NOIR,BOIS,coupe=.035)
    m.bloc((0,1.18,-.34),(2.26,2.28,.075),BRUN,BOIS)
    for y in (.21,1.04,1.82,2.30):m.taille_douce((0,y,0),(2.44,.11,.73),BRUN,BOIS,coupe=.027)
    for j,y in enumerate((.28,1.11,1.89)):
        for i in range(4):
            x=(i-1.5)*.51
            if j==0:
                m.taille_douce((x,y+.22,0),(.41,.44,.55),ROUGE,BOIS,coupe=.035)
                m.bloc((x,y+.46,0),(.06,.018,.54),LIN,ÉTOFFE)
            else:
                with m.repere(x,y,0,.2*i):pot(m,i+j,.14)
def banc_finition(m):
    for x in (-1.03,1.03):
        for z in (-.39,.39):m.poutre((x,.03,z),(x,.82,z),.14,BRUN,BOIS)
    m.taille_douce((0,.89,0),(2.47,.16,1.19),BRUN,BOIS,coupe=.04)
    for i in range(2):
        x=(-.51,.50)[i]
        m.taille_douce((x,1.02,0),(.86,.10,.66),CREME,BOIS,coupe=.033)
        for j in range(3):m.bloc((x,1.078,-.23+j*.22),(.76,.009,.045),INDIGO if i else ROUGE,BOIS)
    for i in range(3):m.poutre((-.37+i*.29,1.025,.48),(-.25+i*.29,1.05,.21),.029,NOIR,BOIS)
def coffre_linge(m):
    m.taille_douce((0,.34,0),(1.19,.67,.67),INDIGO,BOIS,coupe=.046)
    m.taille_douce((0,.72,0),(1.26,.15,.73),BRUN,BOIS,coupe=.035)
    for x in (-.39,.39):m.bloc((x,.37,.352),(.08,.61,.038),OR,LAITON)
    m.disque(0,.39,.39,.041,OR,LAITON,12,.023)
    m.taille_douce((0,.85,0),(.78,.11,.53),LIN,ÉTOFFE,coupe=.048)
def lit(m):
    for x in (-.71,.71):
        for z in (-1.06,1.06):m.taille_douce((x,.36,z),(.15,.72,.15),BRUN,BOIS,coupe=.035)
    m.taille_douce((0,.31,0),(1.60,.20,2.19),NOIR,BOIS,coupe=.035)
    m.taille_douce((0,.51,0),(1.53,.22,2.10),LIN,ÉTOFFE,coupe=.062)
    m.taille_douce((0,.66,.28),(1.55,.14,1.47),INDIGO,ÉTOFFE,coupe=.057)
    for i in range(5):
        z=-.27+i*.25
        for x in (-.41,.41):m.face([(x-.055,.736,z),(x,.736,z+.06),(x+.055,.736,z),(x,.736,z-.06)],OR,ÉTOFFE)
    for x in (-.35,.35):m.taille_douce((x,.66,-.61),(.59,.19,.41),CREME,ÉTOFFE,coupe=.07)
    m.taille_douce((0,.94,-1.03),(1.52,.62,.11),BRUN,BOIS,coupe=.041)
    for i in range(5):m.taille_douce(((i-2)*.25,.95,-.96),(.18,.37,.027),ROUGE,BOIS,coupe=.022)
def table_pause(m):
    for x in (-.55,.55):
        for z in (-.31,.31):m.poutre((x,.02,z),(x,.82,z),.13,BRUN,BOIS)
    m.taille_douce((0,.87,0),(1.38,.15,.86),NOIR,BOIS,coupe=.035)
    m.taille_douce((0,.96,0),(1.10,.021,.34),ROUGE,ÉTOFFE,coupe=.01)
    for i,x in enumerate((-.35,.35)):
        m.fut((x,.982,.11),(x,1.02,.11),.15,.14,CREME,GRÈS,16)
        m.fut((x,1.02,-.18),(x,1.22,-.18),.078,.10,VERT,GRÈS,12)
        for dx in (-.18,.18):
            for dz in (-.17,.17):m.poutre((x+dx,.015,.69+dz),(x+dx,.43,.69+dz),.07,BRUN,BOIS)
        m.taille_douce((x,.47,.69),(.46,.13,.43),ROUGE,ÉTOFFE,coupe=.04)
def tapis(m,x,y,z,w,l):
    m.taille_douce((x,y+.016,z),(w,.031,l),INDIGO,ÉTOFFE,coupe=.016)
    for i in range(7):
        z2=z+(i-3)*l*.125
        for j in range(3):
            x2=x+(j-1)*w*.22;m.face([(x2-.075,y+.039,z2),(x2,y+.039,z2+.075),(x2+.075,y+.039,z2),(x2,y+.039,z2-.075)],OR if i%2 else CREME,ÉTOFFE)

def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c5d0be",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"b5c3b0",VITRE)
class BaiePeinte(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Peintre des enseignes du quartier","Porte de l atelier des enseignes",SEUIL,DEHORS,ambiance="boutique",recul=1.35)
    d.plan.update(superpose=True,court="Enseignes",largeur_entree=1.07,largeur_sortie=1.07,portee=2.58,accueil=1.37,eclairage={"fond":"bfc0c6","ambiant":"e4ddc9","energie":.29,"brume":"b5bac5","densite":.002,"lueur":.32})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"d7c6b3",.86),(1,H,U-.19,"c1cbd2",.76)):
        sx=1.627199948/2.26;sz=10.098758657/10.24;fy=H/3.829
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,1.627199948,3.051382919,ferme=True,couleur=BRUN,modele="PortePeinte"));continue
                typ="clos" if (i+0*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaiePeinte(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Peinte{niveau}{int(j%2)}"+typ.title(),VERT))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,11.980799619,sx),ton=col,lambris=lambris,bois=BOISF)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,11.980799619,sx),ton=col,lambris=lambris,bois=BOISF)
        for s,j in ((-1,3),(1,1)):mur(d,s*B,(F+R)/2,R-F,ht,y=y,a=s*pi/2,baies=baies(j,2,10.098758657,sz),ton=col,lambris=lambris,bois=BOISF)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("a6b0a7","b2b6ab","9aaca3","b4b8a8"),module=(.76,.68),joindre=.011)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.90,3.90,-7.90,1.53),teinte=BOISF,lames=("b2a488","bcaf92","a59477","bda58b"))
    def meuble(n,xyz,a,f,dim,station):
        d.serie(n,xyz,a,f);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    d.plan["vues"]["montee"][0]=-4.836;d.plan["vues"]["descente"][0]=4.866
    def chevalet_rouge(m):chevalet(m,2)
    def chevalet_vert(m):chevalet(m,1)
    def chevalet_bleu(m):chevalet(m,0)
    meuble("EtalEnseignes",(-4.46,0,-3.15),-pi/2,etal_enseignes,(2.81,2.50,.84),("Enseignes",-3.14,-3.15))
    meuble("ChevaletSoleil",(3.70,0,-2.74),0,chevalet_bleu,(1.18,2.15,1.21),("Soleil",3.70,-1.34))
    meuble("ComptoirEnseignes",(0,0,-3.28),0,comptoir,(2.21,1.94,1.07),("Commande",0,-1.99))
    meuble("TablePigments",(3.62,0,-5.56),pi/2,table_pigments,(2.42,1.36,1.29),("Pigments",2.26,-5.56))
    meuble("ChevaletPoisson",(-4.04,0,-5.75),0,chevalet_vert,(1.18,2.15,1.21),("Poisson",-2.89,-5.75))
    tapis(d.lot("TapisVente"),0,0,-4.91,2.28,2.45)
    meuble("StockCouleurs",(-4.45,H,-3.78),-pi/2,stock,(2.47,2.40,.77),("Couleurs",-3.29,-3.78))
    meuble("BancFinition",(-1.45,H,-3.11),0,banc_finition,(2.51,1.20,1.24),("Finition",-1.45,-1.81))
    meuble("ChevaletFleur",(-2.51,H,-5.76),0,chevalet_rouge,(1.18,2.15,1.21),("Fleur",-2.51,-4.36))
    meuble("LitPeintre",(3.59,H,-4.65),0,lit,(1.65,1.30,2.22),("Logis",2.15,-4.65))
    meuble("CoffreLinge",(4.27,H,-1.44),0,coffre_linge,(1.30,.95,.77),("Linge",4.27,-2.58))
    meuble("TablePause",(0,H,-5.83),0,table_pause,(1.42,1.27,1.63),("Repas",0,-4.54))
    meuble("ChevaletSoleil",(1.12,H,-1.34),pi,chevalet_bleu,(1.18,2.15,1.21),("Enseigne personnelle",1.12,-2.67))
    tapis(d.lot("TapisHaut"),0,H,-2.92,1.74,2.0)
    for y,ceil,poses in ((0,H-.26,((-3.10,-3.15,1.52),(3.70,-2.74,1.45),(0,-3.28,1.55),(2.65,-5.56,1.43),(-3.0,-5.90,1.35))),(H,H+U-.25,((-3.1,-3.78,1.29),(-1.64,-3.11,1.53),(-2.51,-5.76,1.35),(2.85,-4.65,1.28),(0,-5.83,1.34),(.75,-2.43,1.25)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.47,ceil,taille=.38,teinte="fbe5c2",niveau=e,rayon=4.8)
    for nom,pos,target,fov,level in (("entree",(0,1.67,-1.44),(-2.57,1.34,-3.15),65,0),("enseignes",(-3.14,1.67,-3.15),(-4.46,1.36,-3.15),65,0),("soleil",(3.70,1.67,-1.34),(3.70,1.49,-2.74),65,0),("commande",(0,1.67,-1.99),(0,1.24,-3.28),65,0),("pigments",(2.26,1.67,-5.56),(3.62,1.08,-5.56),65,0),("poisson",(-3.35,1.67,-4.83),(-4.04,1.50,-5.75),65,0),("couleurs",(-3.29,H+1.67,-3.78),(-4.45,H+1.29,-3.78),65,1),("finition",(-1.45,H+1.67,-1.81),(-1.45,H+1.06,-3.11),65,1),("fleur",(-2.51,H+1.67,-4.36),(-2.51,H+1.49,-5.76),65,1),("logis",(2.15,H+1.67,-4.65),(3.59,H+.75,-4.65),65,1),("linge",(4.27,H+1.67,-2.58),(4.27,H+.69,-1.44),65,1),("repas",(0,H+1.67,-4.54),(0,H+.98,-5.83),65,1),("enseigne_privee",(1.12,H+1.67,-2.67),(1.12,H+1.49,-1.34),65,1)):
        d.vue(nom,pos,target,fov,level)
    d.plan["parcours"]=[[0,-1.99],[-2.64,-1.99],[-3.14,-3.15],[-3.14,-4.66],[-2.89,-5.75],[-2.89,-6.75],[-4.836,-6.75],[-4.836,-7.90],[-3.90,-7.90],[3.90,-7.90,H],[4.866,-7.90,H],[4.866,-6.32,H],[2.15,-6.32,H],[2.15,-4.65,H],[2.15,-2.58,H],[4.27,-2.58,H],[2.15,-2.58,H],[1.12,-2.67,H],[.15,-2.67,H],[.15,-1.81,H],[-1.45,-1.81,H],[-3.29,-1.81,H],[-3.29,-3.78,H],[-3.29,-4.36,H],[-2.51,-4.36,H],[0,-4.54,H],[1.30,-4.54,H],[1.30,-6.52,H],[4.866,-6.32,H],[4.866,-7.90,H],[3.90,-7.90,H],[-3.90,-7.90],[-4.836,-7.90],[-4.836,-6.75],[-2.89,-6.75],[-2.89,-5.75],[2.26,-5.56],[2.26,-4.15],[2.48,-1.34],[3.70,-1.34],[0,-1.37]]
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
