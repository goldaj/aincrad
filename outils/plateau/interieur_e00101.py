"""E00101 : Fleuriste des jardins suspendus, invention non canonique."""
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
CLE="e00101";SCENE="E00101";ID=100101
H=4.239179236;U=3.270614593;B=6.26;F=-10.30;R=-.19
SEUIL=(2557.043229370,1244.328876343);DEHORS=(.346771940,-.937949477)
BOISF="b69467";VERT="506e4d";SAUGE="9bb08a";BLEU="9abdbb";LIN="ead8c2";ROSE="bf747a";VIOLET="7d6495";OCRE="c49a46";TERRE="b57b5f";BRUN="735b46";OR="c6a567";NOIR="49544a"
def feuille(m,x,y,z,w,h,ang,k=0):
    with m.repere(x,y,z,ang):
        pts=[(0,0,0),(-w*.39,h*.25,.015),(-w*.45,h*.63,.027),(0,h,.046),(w*.42,h*.65,.014),(w*.35,h*.25,.01)]
        c=VERT if k%2 else SAUGE
        for i in range(len(pts)):m.face([pts[i],pts[(i+1)%6],(0,h*.48,.065)],c,BOIS)
        m.poutre((0,0,.005),(0,h*.91,.041),.008,"6e8e62",BOIS)
def fleur(m,x,y,z,typ=0,r=.095):
    c=(ROSE,VIOLET,LIN,OCRE)[typ%4]
    # six petals nonidentiques autour d'un disque, lisibles en volume.
    m.boule((x,y,z),(r*.34,r*.23,r*.34),OCRE if typ%4!=3 else BRUN,BOIS,10,5)
    for i in range(5+typ%2):
        a=i*tau/(5+typ%2)
        m.boule((x+r*.82*cos(a),y+.015,z+r*.82*sin(a)),(r*.64,r*.26,r*.60),c,ÉTOFFE,8,4)
def bouquet(m,k=0,taille=.84):
    for i in range(6):
        a=i*tau/6+k*.32;rr=.10+i*.019;h=taille*(.60+.055*i);x=rr*cos(a);z=rr*sin(a)
        m.courbe([(0,.02,0),(x*.4,h*.3,z*.4),(x*.84,h*.68,z*.9),(x,h,z)],.013,VERT,BOIS,5)
        feuille(m,x*.48,h*.38,z*.48,.16,.24,a+1,i)
        feuille(m,x*.78,h*.61,z*.78,.13,.20,a-1,i+1)
        if k%3==1:
            for j in range(5):
                m.boule((x+.036*cos(j*tau/3),h+j*.052,z+.036*sin(j*tau/3)),(.052,.039,.049),VIOLET if j%2 else "aa88bc",ÉTOFFE,8,4)
        else:fleur(m,x,h,z,(i+k)%4,.070+.011*(i%3))
def vase(m,k=0):
    r=.18+.035*(k%3);h=.39+.055*(k%2);c=(TERRE,BLEU,LIN)[k%3]
    for a,b,ra,rb in ((.02,.08,.72,.92),(.08,.27,.92,1),(.27,.35,1,.65),(.35,h,.65,.76)):
        m.fut((0,a,0),(0,b,0),r*ra,r*rb,c,GRÈS,18)
    cercle(m,(0,.27,0),(1,0,0),(0,0,1),r*.98,.012,OR,GRÈS,20)
    cercle(m,(0,h,0),(1,0,0),(0,0,1),r*.76,.019,BRUN,GRÈS,20)
    with m.repere(0,h-.035,0,.4*k):bouquet(m,k,.64+.13*(k%3))
def bac_jardin(m,k=0):
    m.taille_douce((0,.19,0),(.93,.36,.73),TERRE,GRÈS,coupe=.07)
    m.taille_douce((0,.38,0),(1.0,.11,.80),LIN,GRÈS,coupe=.03)
    m.bloc((0,.443,0),(.87,.026,.66),BRUN,GRÈS)
    for i in range(3):
        with m.repere((i-1)*.26,.45,(i%2-.5)*.24,i*.77):bouquet(m,k+i,.46+.08*i)
def etal(m):
    # Deux niveaux décalés, vases haut arrière et pots bas devant, visibles sans traversée de plateau.
    for x in (-1.30,1.30):m.taille_douce((x,.68,-.35),(.18,1.36,.63),VERT,BOIS,coupe=.035)
    m.taille_douce((0,.30,.42),(2.81,.12,.87),BOISF,BOIS,coupe=.025)
    m.taille_douce((0,1.23,-.41),(2.81,.12,.63),BOISF,BOIS,coupe=.025)
    for x in (-1.23,1.23):m.poutre((x,.04,.62),(x,.23,.62),.13,VERT,BOIS)
    for i in range(3):
        with m.repere((i-1)*.92,.365,.42,0):bac_jardin(m,i)
        with m.repere((i-1)*.90,1.295,-.41,i*.27):vase(m,i+1)
def jardiniere_etage(m):
    # Trois paniers plantés et deux arrosoirs sur une seule desserte basse, distinct de l'étal.
    for x in (-.98,.98):
        for z in (-.31,.31):m.poutre((x,.015,z),(x,.56,z),.14,VERT,BOIS)
    m.taille_douce((0,.62,0),(2.24,.15,.85),BOISF,BOIS,coupe=.04)
    for x,k in ((-.62,1),(.62,2)):
        with m.repere(x,.70,0,0):bac_jardin(m,k)
    m.taille_douce((0,.21,0),(2.05,.11,.73),BOISF,BOIS,coupe=.025)
    for i in range(2):
        m.taille_douce(((i-.5)*.8,.39,0),(.66,.27,.54),(LIN,ROSE)[i],ÉTOFFE,coupe=.045)
def arrosoir(m,k=0):
    c=(BLEU,TERRE,VERT)[k%3]
    m.boule((0,.26,0),(.28,.25,.23),c,GRÈS,18,8)
    m.fut((0,.42,0),(0,.50,0),.13,.14,c,GRÈS,16)
    m.courbe([(-.20,.32,0),(-.38,.47,0),(-.33,.61,0),(-.13,.56,0)],.034,OR,FER,8)
    m.courbe([(.20,.24,0),(.42,.34,0),(.55,.53,0)],.045,c,GRÈS,10)
    m.fut((.52,.51,0),(.59,.57,0),.08,.12,c,GRÈS,16)
def comptoir(m):
    m.taille_douce((0,.48,0),(2.61,.94,.98),VERT,BOIS,coupe=.045)
    for i in range(5):
        x=(i-2)*.49
        m.taille_douce((x,.52,.515),(.40,.67,.06),BOISF,BOIS,coupe=.027)
        m.courbe([(x-.14,.35,.55),(x,.66,.55),(x+.14,.35,.55)],.014,SAUGE,BOIS,6)
    m.taille_douce((0,1.01,0),(2.74,.16,1.12),BOISF,BOIS,coupe=.04)
    with m.repere(-.78,1.09,-.05,-.2):vase(m,2)
    m.taille_douce((.39,1.133,.15),(.47,.077,.32),LIN,BOIS,coupe=.015)
    for i in range(5):m.poutre((.19,1.173,.03+i*.05),(.58,1.173,.03+i*.05),.009,BRUN,BOIS)
    m.taille_douce((.92,1.15,-.13),(.44,.12,.35),ROSE,ÉTOFFE,coupe=.025)
def table_bouquets(m):
    for x in (-1.07,1.07):
        for z in (-.43,.43):m.poutre((x,.03,z),(x,.84,z),.14,VERT,BOIS)
    m.taille_douce((0,.89,0),(2.60,.17,1.24),BOISF,BOIS,coupe=.035)
    m.taille_douce((-.30,.993,.02),(1.31,.04,.96),LIN,ÉTOFFE,coupe=.023)
    for i in range(4):
        # Tiges coupées et fleurs de préparation étalées sur le tissu.
        x=-.82+i*.30;z=.36
        m.poutre((x,.997,z),(x+.07,1.016,z-.53),.018,VERT,BOIS)
        fleur(m,x+.07,1.033,z-.53,i,.080)
        with m.repere(x,1.019,z-.20,pi/2):feuille(m,0,0,0,.13,.17,0,i)
    with m.repere(.60,.99,-.13,0):arrosoir(m,1)
    for k in range(3):m.courbe([(.36+i*.04,1.02,.28+k*.08+.055*sin(i*.80)) for i in range(12)],.012,(ROSE,LIN,SAUGE)[k],ÉTOFFE,5)
def reserve(m):
    for x in (-1.25,1.25):m.taille_douce((x,1.25,0),(.16,2.50,.65),BOISF,BOIS,coupe=.027)
    m.bloc((0,1.25,-.32),(2.52,2.49,.07),VERT,BOIS)
    for y in (.16,.96,1.57,2.49):m.bloc((0,y,0),(2.69,.105,.69),BOISF,BOIS)
    # Deux arrosoirs vers les bords, parallèles au rayon; pas de bec dépassant côté client.
    for x,a,k in ((-.63,pi,0),(.63,0,1)):
        with m.repere(x,.23,0,a):arrosoir(m,k)
    for j,y in enumerate((1.03,1.63)):
        for i in range(3):
            x=(i-1)*.83
            m.taille_douce((x,y+.19,0),(.67,.37,.53),(LIN,ROSE,SAUGE)[(i+j)%3],ÉTOFFE,coupe=.06)
            m.bloc((x,y+.38,0),(.065,.012,.51),OR,ÉTOFFE)
def suspension_fleur(m):
    for k in range(3):
        x=(k-1)*.74
        m.courbe([(x,1.92,0),(x-.24,1.62,0),(x-.25,1.18,0)],.018,VERT,FER,6)
        with m.repere(x,1.05,0,k*.5):vase(m,k+1)
    m.poutre((-1.15,1.94,0),(1.15,1.94,0),.10,BOISF,BOIS)
def lit_fleur(m):
    for x in (-.78,.78):
        for z in (-1.08,1.08):m.taille_douce((x,.37,z),(.15,.74,.15),BOISF,BOIS,coupe=.04)
    m.taille_douce((0,.34,0),(1.74,.20,2.21),VERT,BOIS,coupe=.045)
    m.taille_douce((0,.54,0),(1.66,.25,2.16),LIN,ÉTOFFE,coupe=.07)
    m.taille_douce((0,.69,.27),(1.68,.16,1.48),ROSE,ÉTOFFE,coupe=.06)
    for i in range(5):
        z=-.34+i*.28
        for x in (-.49,0,.49):m.face([(x-.05,.775,z),(x,.775,z+.055),(x+.05,.775,z),(x,.775,z-.055)],LIN,ÉTOFFE)
    for x in (-.39,.39):m.taille_douce((x,.70,-.60),(.64,.19,.42),LIN,ÉTOFFE,coupe=.08)
    m.taille_douce((0,.94,-1.05),(1.67,.67,.12),VERT,BOIS,coupe=.045)
    for i in range(5):
        x=(i-2)*.26;m.courbe([(x-.08,.79,-.978),(x,1.02,-.978),(x+.08,.79,-.978)],.015,OR,BOIS,5)
def chevet(m):
    m.taille_douce((0,.35,0),(.70,.70,.65),VERT,BOIS,coupe=.04)
    m.bloc((0,.46,.344),(.59,.27,.042),BOISF,BOIS);m.disque(0,.46,.37,.037,OR,LAITON,10,.019)
    m.taille_douce((0,.73,0),(.78,.11,.70),BOISF,BOIS,coupe=.033)
    with m.repere(-.15,.82,0,0):vase(m,1)
    m.taille_douce((.19,.82,.16),(.23,.05,.22),LIN,BOIS,coupe=.015)
def repas(m):
    m.fut((0,.03,0),(0,.84,0),.21,.14,VERT,BOIS,16)
    m.fut((0,.02,0),(0,.12,0),.38,.36,BOISF,BOIS,18)
    m.fut((0,.83,0),(0,.97,0),.64,.64,BOISF,BOIS,24)
    for x in (-.30,.30):
        m.fut((x,.97,.12),(x,1.01,.12),.15,.14,LIN,GRÈS,14)
        m.fut((x,1.01,-.20),(x,1.20,-.20),.075,.095,BLEU,GRÈS,12)
        for dx in (-.18,.18):
            for dz in (-.18,.18):m.poutre((x*2.7+dx,.015,dz),(x*2.7+dx,.43,dz),.073,VERT,BOIS)
        m.taille_douce((x*2.7,.48,0),(.54,.13,.50),ROSE,ÉTOFFE,coupe=.04)
def tapis(m,x,y,z,w,l):
    m.taille_douce((x,y+.017,z),(w,.033,l),SAUGE,ÉTOFFE,coupe=.017)
    for i in range(6):
        for j in range(3):
            xx=x+(j-1)*w*.22;zz=z+(i-2.5)*l*.145
            m.face([(xx-.06,y+.039,zz),(xx,y+.039,zz+.093),(xx+.06,y+.039,zz),(xx,y+.039,zz-.093)],LIN if i%2 else ROSE,ÉTOFFE)

def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c5d0be",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"b5c3b0",VITRE)
class BaieFleur(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Fleuriste des jardins suspendus","Porte du fleuriste",SEUIL,DEHORS,ambiance="boutique",recul=1.47)
    d.plan.update(superpose=True,court="Fleuriste",largeur_entree=1.29,largeur_sortie=1.29,portee=2.81,accueil=1.36,eclairage={"fond":"c4d2b7","ambiant":"e2d9c6","energie":.29,"brume":"c6d3bc","densite":.002,"lueur":.32})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"e1ddc2",.86),(1,H,U-.19,"cbd6ba",.76)):
        sx=1.840644420/2.26;sz=10.919724288/10.24;fy=H/4.031
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,1.840644420,2.883609394,ferme=True,couleur=VERT,modele="PorteFleur"));continue
                typ="clos" if (i+10*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieFleur(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Fleur{niveau}{int(j%2)}"+typ.title(),VERT))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,13.552355375,sx),ton=col,lambris=lambris,bois=BOISF)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,13.552355375,sx),ton=col,lambris=lambris,bois=BOISF)
        for s,j in ((-1,3),(1,1)):mur(d,s*B,(F+R)/2,R-F,ht,y=y,a=s*pi/2,baies=baies(j,2,10.919724288,sz),ton=col,lambris=lambris,bois=BOISF)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("a6b0a7","b2b6ab","9aaca3","b4b8a8"),module=(.76,.68),joindre=.011)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.90,3.90,-8.60,1.56),teinte=BOISF,lames=("b2a488","bcaf92","a59477","bda58b"))
    def meuble(n,xyz,a,f,dim,station):
        d.serie(n,xyz,a,f);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    d.plan["vues"]["montee"][0]=-4.836;d.plan["vues"]["descente"][0]=4.866
    meuble("EtalBouquets",(-4.91,0,-2.83),-pi/2,etal,(3.0,2.67,1.74),("Bouquets",-3.45,-2.83))
    meuble("ComptoirFleur",(.0,0,-3.24),0,comptoir,(2.75,2.21,1.16),("Commande",0,-1.89))
    meuble("TableBouquets",(4.55,0,-3.70),pi/2,table_bouquets,(2.64,1.67,1.30),("Preparation",3.17,-3.7))
    meuble("ReserveFleurs",(4.97,0,-6.36),pi/2,reserve,(2.81,2.57,.85),("Arrosoirs",3.60,-6.36))
    meuble("Jardinieres",(-4.89,0,-5.70),-pi/2,jardiniere_etage,(2.30,1.91,.90),("Compositions",-3.45,-5.7))
    meuble("SuspensionFleur",(0,0,-6.22),0,suspension_fleur,(2.4,2.55,.60),("Suspensions",0,-4.95))
    m=d.lot("TapisVente");tapis(m,0,0,-1.40,2.01,1.77);tapis(m,-2.62,0,-4.88,1.29,2.73);tapis(m,2.64,0,-4.88,1.23,2.65)
    meuble("ReserveFleurs",(-5.09,H,-5.80),-pi/2,reserve,(2.81,2.57,.85),("Rubans",-3.78,-5.80))
    meuble("TableBouquets",(-2.20,H,-4.00),0,table_bouquets,(2.64,1.67,1.30),("Atelier",-2.20,-2.71))
    meuble("LitFleuristes",(4.31,H,-4.8),0,lit_fleur,(1.78,1.31,2.25),("Logis",2.80,-4.8))
    meuble("ChevetFleuri",(5.48,H,-6.47),0,chevet,(.82,2.19,.76),("Chevet",5.70,-5.17))
    meuble("RepasFleuristes",(0,H,-6.34),0,repas,(2.22,1.22,1.33),("Repas",0,-5.13))
    meuble("SuspensionFleur",(-.10,H,-1.0),pi,suspension_fleur,(2.40,2.55,.60),("Sechage",-.1,-2.13))
    meuble("Jardinieres",(4.97,H,-2.25),pi/2,jardiniere_etage,(2.30,1.91,.90),("Ornement",3.52,-2.25))
    m=d.lot("TapisHaut");tapis(m,2.80,H,-4.8,1.08,2.67);tapis(m,0,H,-6.34,2.71,1.62)
    for y,ceil,poses in ((0,H-.26,((-3.9,-2.83,1.45),(0,-3.24,1.53),(3.8,-3.70,1.50),(3.7,-6.36,1.23),(-3.7,-5.70,1.28),(0,-6.22,1.35))),(H,H+U-.25,((-3.9,-5.80,1.28),(-2.20,-4.00,1.63),(3.8,-4.8,1.22),(0,-6.34,1.38),(3.7,-1.96,1.23)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.52,ceil,taille=.38,teinte="fbe6c5",niveau=e,rayon=4.8)
    for nom,pos,target,fov,level in (("entree",(0,1.67,-1.44),(0,1.2,-3.24),65,0),("bouquets",(-3.45,1.67,-2.83),(-4.91,1.44,-2.83),67,0),("commande",(0,1.67,-1.89),(0,1.17,-3.24),65,0),("preparation",(3.17,1.67,-3.70),(4.55,1.02,-3.70),65,0),("arrosoirs",(3.60,1.67,-6.36),(4.97,1.23,-6.36),65,0),("compositions",(-3.45,1.67,-5.70),(-4.89,1.12,-5.08),65,0),("suspensions",(0,1.67,-4.95),(.74,1.48,-6.22),67,0),("rubans",(-3.78,H+1.67,-5.80),(-5.09,H+1.23,-5.80),65,1),("atelier",(-2.20,H+1.67,-2.71),(-2.20,H+1.02,-4.00),65,1),("logis",(2.80,H+1.67,-4.8),(4.31,H+.78,-4.8),65,1),("chevet",(5.70,H+1.67,-5.17),(5.48,H+1.1,-6.47),63,1),("repas",(0,H+1.67,-5.13),(0,H+.98,-6.34),64,1),("sechage",(-.10,H+1.67,-2.13),(.64,H+1.48,-1.0),65,1),("ornement",(3.52,H+1.67,-2.25),(4.97,H+1.12,-1.63),65,1)):
        d.vue(nom,pos,target,fov,level)
    d.plan["parcours"]=[[0,-1.89],[-2.85,-1.89],[-3.45,-2.83],[-3.45,-5.70],[-3.45,-7.40],[-4.836,-7.40],[-4.836,-8.60],[-3.90,-8.60],[3.90,-8.60,H],[4.866,-8.60,H],[4.866,-7.30,H],[3.0,-7.30,H],[2.80,-4.8,H],[2.80,-2.0,H],[3.52,-2.25,H],[2.8,-2.0,H],[-.10,-2.13,H],[-2.2,-2.71,H],[-3.96,-2.71,H],[-3.96,-5.80,H],[-3.78,-5.80,H],[-2.75,-6.75,H],[-1.60,-5.13,H],[0,-5.13,H],[1.68,-5.13,H],[1.68,-7.18,H],[4.866,-7.30,H],[4.866,-8.60,H],[3.90,-8.60,H],[-3.90,-8.60],[-4.836,-8.60],[-4.836,-7.40],[-3.45,-7.40],[-2.75,-7.40],[-2.75,-4.95],[0,-4.95],[3.17,-4.95],[3.17,-3.70],[3.17,-4.95],[3.60,-6.36],[3.17,-4.95],[2.03,-1.89],[0,-1.36]]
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
