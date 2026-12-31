"""E00153 : Atelier des cachets illustrés, invention non canonique."""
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
CLE="e00153";SCENE="E00153";ID=100153
H=3.770212815;U=3.062251725;B=7.85;F=-9.08;R=-.19
SEUIL=(2629.471065979,1267.876795349);DEHORS=(.369584583,-.929197092)
NOIR="3e4148";BRUN="887050";PRUNE="79586c";ROSE="bf8c90";CREME="e5d7b8";INDIGO="5e709b";OR="c6a066";VERT="6a877a";ARGENT="89979e";LIN="bdad92";BOISF=BRUN;SAUGE=VERT;BLEU=INDIGO
def motif(m,x,y,z,r,k=0,c=INDIGO):
    # Impression abstraite, aucun texte ni symbole canonique/administratif.
    cercle(m,(x,y,z),(1,0,0),(0,0,1),r*.92,.009,c,BOIS,24)
    if k%3==0:
        for i in range(6):
            a=i*tau/6;xx=x+r*.46*cos(a);zz=z+r*.46*sin(a)
            m.boule((xx,y,zz),(r*.25,.008,r*.20),c,BOIS,10,5)
        m.fut((x,y-.006,z),(x,y+.006,z),r*.18,r*.18,OR,BOIS,12)
    elif k%3==1:
        for i in range(4):
            a=i*tau/4;dx=cos(a)*r;dz=sin(a)*r
            m.face([(x,y,z),(x+dx*.38-dz*.19,y,z+dz*.38+dx*.19),(x+dx*.73,y,z+dz*.73),(x+dx*.38+dz*.19,y,z+dz*.38-dx*.19)],c,BOIS)
        cercle(m,(x,y+.002,z),(1,0,0),(0,0,1),r*.17,.009,OR,BOIS,14)
    else:
        for i in range(3):
            pts=[(x-r*.64+j*r*1.28/12,y,z+(i-1)*r*.28+r*.10*sin(j*.7+i)) for j in range(13)]
            m.courbe(pts,.012,c,BOIS,5)
def cachet(m,r=.15,h=.40,k=0):
    c=(BRUN,PRUNE,INDIGO)[k%3]
    if k%2:m.taille_douce((0,.055,0),(2*r,.11,2*r),BRUN,BOIS,coupe=.019)
    else:m.fut((0,.012,0),(0,.105,0),r,r,BRUN,BOIS,20)
    m.fut((0,.105,0),(0,.15,0),r*.78,r*.48,OR,LAITON,16)
    m.fut((0,.15,0),(0,h-.10,0),r*.48,r*.38,c,BOIS,18)
    m.boule((0,h-.072,0),(r*.66,.075,r*.66),c,BOIS,18,8)
    cercle(m,(0,.095,0),(1,0,0),(0,0,1),r*.95,.014,OR,LAITON,20)
def plaque(m,r=.19,k=0):
    m.taille_douce((0,.055,0),(2*r,.11,2*r),ARGENT,FER,coupe=.029)
    motif(m,0,.117,0,r*.80,k,NOIR)
def carte(m,w=.48,l=.35,k=0):
    m.taille_douce((0,.014,0),(w,.026,l),CREME,ÉTOFFE,coupe=.012)
    for x in (-w*.45,w*.45):m.bloc((x,.03,0),(.010,.004,l*.90),OR,BOIS)
    for z in (-l*.44,l*.44):m.bloc((0,.03,z),(w*.89,.004,.010),OR,BOIS)
    motif(m,0,.039,0,min(w,l)*.33,k,(PRUNE,INDIGO,VERT)[k%3])
def encrier(m,k=0):
    c=(PRUNE,INDIGO,VERT)[k%3]
    m.taille_douce((0,.071,0),(.27,.14,.23),NOIR,BOIS,coupe=.035)
    m.taille_douce((0,.149,0),(.24,.029,.20),c,ÉTOFFE,coupe=.022)
    m.fut((.20,.005,0),(.20,.20,0),.09,.076,c,GRÈS,14)
    m.fut((.20,.20,0),(.20,.23,0),.076,.086,OR,LAITON,14)
def etal(m):
    for x in (-1.28,1.28):m.taille_douce((x,1.19,0),(.16,2.38,.75),NOIR,BOIS,coupe=.032)
    m.bloc((0,1.19,-.34),(2.58,2.33,.07),PRUNE,BOIS)
    for y in (.22,.94,1.65,2.31):m.taille_douce((0,y,0),(2.79,.11,.80),BRUN,BOIS,coupe=.028)
    for row,y in enumerate((.28,1.0,1.71)):
        for i in range(5):
            x=(i-2)*.49
            with m.repere(x,y,0,.12*i):
                if row==1:plaque(m,.183,i)
                else:cachet(m,.13+.017*(i%3),.40+.035*(i%2),i+row)
def ilot(m):
    for x in (-1.29,1.29):
        for z in (-.43,.43):m.poutre((x,.03,z),(x,.82,z),.14,BRUN,BOIS)
    m.taille_douce((0,.89,0),(2.99,.16,1.27),NOIR,BOIS,coupe=.04)
    m.taille_douce((0,.992,0),(2.68,.041,1.06),PRUNE,ÉTOFFE,coupe=.025)
    for i in range(5):
        x=(i-2)*.49
        with m.repere(x,1.015,.29,.12*(i-2)):carte(m,.43,.32,i)
        with m.repere(x,1.015,-.26,.17*i):cachet(m,.13,.43,i)
def bureau(m):
    m.taille_douce((0,.48,0),(2.43,.96,.91),PRUNE,BOIS,coupe=.05)
    for i in range(3):
        x=(i-1)*.76;m.taille_douce((x,.47,.475),(.67,.64,.046),BRUN,BOIS,coupe=.034)
        m.disque(x,.47,.516,.034,OR,LAITON,12,.017)
    m.taille_douce((0,1.03,0),(2.56,.16,1.08),BRUN,BOIS,coupe=.045)
    with m.repere(-.73,1.12,-.15,.12):cachet(m,.17,.48,1)
    with m.repere(-.26,1.12,.15,0):encrier(m,2)
    with m.repere(.55,1.12,.05,-.10):carte(m,.63,.41,0)
def presse(m):
    # Petite presse illustrative sans mécanisme interactif.
    for x in (-.77,.77):
        for z in (-.38,.38):m.poutre((x,.025,z),(x,.82,z),.14,BRUN,BOIS)
    m.taille_douce((0,.88,0),(1.96,.18,1.13),BRUN,BOIS,coupe=.04)
    m.taille_douce((0,1.03,0),(1.40,.11,.87),NOIR,BOIS,coupe=.035)
    for x in (-.58,.58):
        m.poutre((x,1.08,-.13),(x,1.93,-.13),.13,ARGENT,FER)
    m.taille_douce((0,1.97,-.13),(1.36,.15,.25),BRUN,BOIS,coupe=.034)
    m.fut((0,1.43,-.13),(0,2.12,-.13),.076,.067,ARGENT,FER,16)
    m.taille_douce((0,1.42,-.13),(.67,.14,.58),PRUNE,BOIS,coupe=.026)
    m.poutre((-.43,2.13,-.13),(.43,2.13,-.13),.07,BRUN,BOIS)
    for x in (-.43,.43):m.boule((x,2.13,-.13),(.08,.08,.08),OR,LAITON,14,7)
    with m.repere(0,1.10,.10,0):carte(m,.62,.48,1)
def banc_gravure(m):
    for x in (-1.10,1.10):
        for z in (-.42,.42):m.poutre((x,.03,z),(x,.82,z),.14,BRUN,BOIS)
    m.taille_douce((0,.89,0),(2.61,.16,1.20),NOIR,BOIS,coupe=.039)
    m.taille_douce((0,.995,0),(2.37,.04,1.01),LIN,ÉTOFFE,coupe=.024)
    for i,x in enumerate((-.75,-.10,.59)):
        with m.repere(x,1.022,-.13,.19*i):plaque(m,.25,i)
    for i in range(5):
        x=-.93+i*.39
        m.poutre((x,1.03,.41),(x+.07,1.04,.10),.027,BRUN,BOIS)
        m.poutre((x+.07,1.04,.10),(x+.095,1.04,.03),.023,ARGENT,FER)
    m.taille_douce((0,.33,0),(2.19,.12,.87),BRUN,BOIS,coupe=.028)
    for i in range(3):
        m.taille_douce(((i-1)*.69,.49,0),(.58,.21,.65),CREME,BOIS,coupe=.036)
def archives(m):
    for x in (-1.29,1.29):m.taille_douce((x,1.17,0),(.16,2.34,.73),NOIR,BOIS,coupe=.03)
    m.bloc((0,1.17,-.34),(2.59,2.28,.074),INDIGO,BOIS)
    for y in (.17,.89,1.62,2.27):m.taille_douce((0,y,0),(2.78,.11,.77),BRUN,BOIS,coupe=.03)
    for j,y in enumerate((.24,.96,1.69)):
        for i in range(4):
            x=(i-1.5)*.64
            if j<2:
                m.taille_douce((x,y+.21,0),(.53,.40,.56),CREME if (i+j)%2 else LIN,BOIS,coupe=.031)
                m.bloc((x,y+.414,0),(.073,.017,.54),PRUNE,ÉTOFFE)
            else:
                with m.repere(x,y,.04,.16*i):encrier(m,i)
def lit(m):
    for x in (-.72,.72):
        for z in (-1.06,1.06):m.fut((x,.025,z),(x,.75,z),.10,.075,BRUN,BOIS,14)
    m.taille_douce((0,.32,0),(1.63,.19,2.19),NOIR,BOIS,coupe=.045)
    m.taille_douce((0,.52,0),(1.55,.22,2.10),CREME,ÉTOFFE,coupe=.07)
    m.taille_douce((0,.66,.27),(1.57,.15,1.47),PRUNE,ÉTOFFE,coupe=.055)
    for x in (-.46,0,.46):
        for z in (-.29,.19,.67):motif(m,x,.744,z,.15,1,LIN)
    for x in (-.35,.35):m.taille_douce((x,.66,-.62),(.61,.19,.41),CREME,ÉTOFFE,coupe=.072)
    m.taille_douce((0,.94,-1.03),(1.56,.65,.11),BRUN,BOIS,coupe=.041)
    for i in range(5):m.taille_douce(((i-2)*.25,.95,-.956),(.18,.37,.027),PRUNE,BOIS,coupe=.022)
def chevet(m):
    m.taille_douce((0,.32,0),(.70,.64,.61),PRUNE,BOIS,coupe=.035)
    m.bloc((0,.36,.321),(.54,.24,.032),BRUN,BOIS);m.disque(0,.36,.345,.033,OR,LAITON,10,.015)
    m.taille_douce((0,.69,0),(.77,.12,.68),BRUN,BOIS,coupe=.03)
    m.fut((-.18,.76,-.06),(-.18,.88,-.06),.08,.06,NOIR,FER,12)
    m.fut((-.18,.88,-.06),(-.18,1.13,-.06),.12,.10,CREME,VITRE,14)
    with m.repere(.16,.76,.10,.08):carte(m,.28,.22,2)
def table_pause(m):
    for x in (-.55,.55):
        for z in (-.31,.31):m.poutre((x,.02,z),(x,.82,z),.13,BRUN,BOIS)
    m.taille_douce((0,.87,0),(1.38,.15,.86),PRUNE,BOIS,coupe=.035)
    m.taille_douce((0,.96,0),(1.10,.021,.34),INDIGO,ÉTOFFE,coupe=.01)
    for x in (-.35,.35):
        m.fut((x,.982,.11),(x,1.02,.11),.15,.14,CREME,GRÈS,16)
        m.fut((x,1.02,-.18),(x,1.22,-.18),.078,.10,VERT,GRÈS,12)
        for dx in (-.18,.18):
            for dz in (-.17,.17):m.poutre((x+dx,.015,.69+dz),(x+dx,.43,.69+dz),.07,BRUN,BOIS)
        m.taille_douce((x,.47,.69),(.46,.13,.43),ROSE,ÉTOFFE,coupe=.04)
def tapis(m,x,y,z,w,l):
    m.taille_douce((x,y+.016,z),(w,.031,l),INDIGO,ÉTOFFE,coupe=.016)
    for i in range(5):
        for j in range(3):
            xx=x+(j-1)*w*.22;zz=z+(i-2)*l*.16
            motif(m,xx,y+.043,zz,.11,(i+j)%3,LIN)

def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c5d0be",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"b5c3b0",VITRE)
class BaieCachets(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Atelier des cachets illustrés","Porte de l atelier de cachets",SEUIL,DEHORS,ambiance="boutique",recul=1.58)
    d.plan.update(superpose=True,court="Cachets",largeur_entree=1.45,largeur_sortie=1.45,portee=3.0,accueil=1.40,eclairage={"fond":"b2b5c3","ambiant":"e1d6c3","energie":.29,"brume":"bac0cb","densite":.002,"lueur":.32})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"d6c3bf",.86),(1,H,U-.19,"c8c8d7",.76)):
        sx=2.276322222/2.26;sz=9.692689683/10.24;fy=H/3.829
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,2.276322222,2.699901681,ferme=True,couleur=BRUN,modele="PorteCachets"));continue
                typ="clos" if (i+0*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieCachets(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Cachets{niveau}{int(j%2)}"+typ.title(),VERT))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,16.760177779,sx),ton=col,lambris=lambris,bois=BOISF)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,16.760177779,sx),ton=col,lambris=lambris,bois=BOISF)
        for s,j in ((-1,3),(1,1)):mur(d,s*B,(F+R)/2,R-F,ht,y=y,a=s*pi/2,baies=baies(j,2,9.692689683,sz),ton=col,lambris=lambris,bois=BOISF)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("a6b0a7","b2b6ab","9aaca3","b4b8a8"),module=(.76,.68),joindre=.011)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.75,3.75,-7.52,1.56),teinte=BOISF,lames=("b2a488","bcaf92","a59477","bda58b"))
    def meuble(n,xyz,a,f,dim,station):
        d.serie(n,xyz,a,f);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    d.plan["vues"]["montee"][0]=-4.686;d.plan["vues"]["descente"][0]=4.716
    meuble("EtalCachets",(-6.48,0,-3.22),-pi/2,etal,(2.86,2.38,.83),("Cachets",-5.48,-3.22))
    meuble("IlotCartes",(-3.36,0,-3.81),0,ilot,(3.03,1.51,1.30),("Estampes",-3.36,-2.42))
    meuble("BureauCommandes",(0,0,-3.03),0,bureau,(2.61,1.62,1.13),("Commande",0,-1.72))
    meuble("PresseCartes",(3.80,0,-3.24),0,presse,(2.01,2.24,1.17),("Presse",3.80,-1.99))
    meuble("BancGravure",(5.97,0,-6.05),pi/2,banc_gravure,(2.66,1.27,1.24),("Matrices",4.56,-6.05))
    meuble("ArchivesCachets",(-6.49,0,-6.29),-pi/2,archives,(2.82,2.38,.83),("Papier",-5.08,-6.29))
    meuble("IlotCartes",(6.43,0,-2.68),pi/2,ilot,(3.03,1.51,1.30),("Nuanciers",5.30,-2.68))
    tapis(d.lot("TapisVente"),0,0,-1.35,2.12,1.75)
    meuble("ArchivesCachets",(-6.42,H,-3.16),-pi/2,archives,(2.82,2.38,.83),("Archives",-5.02,-3.16))
    meuble("BancGravure",(-2.87,H,-3.57),0,banc_gravure,(2.66,1.27,1.24),("Atelier",-2.87,-2.22))
    meuble("EtalCachets",(-6.39,H,-6.28),-pi/2,etal,(2.86,2.38,.83),("Modèles",-5.04,-6.28))
    meuble("IlotCartes",(0,H,-4.59),0,ilot,(3.03,1.51,1.30),("Épreuves",0,-3.27))
    meuble("LitCachets",(5.58,H,-4.38),0,lit,(1.70,1.30,2.25),("Logis",4.11,-4.38))
    meuble("ChevetCachets",(6.77,H,-5.68),0,chevet,(.82,1.19,.71),("Chevet",6.77,-4.41))
    meuble("TablePause",(3.00,H,-2.20),0,table_pause,(1.42,1.27,1.63),("Repas",3.00,-.95))
    meuble("BureauCommandes",(5.57,H,-1.37),pi,bureau,(2.61,1.62,1.13),("Carnet",5.57,-2.60))
    tapis(d.lot("TapisHaut"),4.11,H,-4.38,1.16,2.58)
    for y,ceil,poses in ((0,H-.26,((-4.96,-3.22,1.40),(-3.36,-3.81,1.56),(0,-3.03,1.53),(3.80,-3.24,1.38),(4.56,-5.58,1.46),(-5.08,-6.29,1.28),(5.04,-2.68,1.35))),(H,H+U-.25,((-5.02,-3.16,1.32),(-2.87,-3.57,1.55),(-5.04,-6.28,1.27),(0,-4.59,1.48),(4.7,-4.38,1.25),(2.83,-1.89,1.37),(5.57,-1.37,1.25)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.47,ceil,taille=.38,teinte="fbe5c2",niveau=e,rayon=4.8)
    for nom,pos,target,fov,level in (("entree",(0,1.67,-1.42),(0,1.23,-3.03),65,0),("cachets",(-5.48,1.67,-3.22),(-6.48,1.35,-3.22),65,0),("estampes",(-3.36,1.67,-2.42),(-3.36,1.11,-3.81),65,0),("commande",(0,1.67,-1.72),(0,1.23,-3.03),65,0),("presse",(3.80,1.67,-1.99),(3.80,1.43,-3.24),65,0),("matrices",(4.56,1.67,-6.05),(5.97,1.09,-6.05),65,0),("papier",(-5.08,1.67,-6.29),(-6.49,1.29,-6.29),65,0),("nuanciers",(5.30,1.67,-2.68),(6.43,1.10,-2.68),65,0),("archives",(-5.02,H+1.67,-3.16),(-6.42,H+1.24,-3.16),65,1),("atelier",(-2.87,H+1.67,-2.22),(-2.87,H+1.08,-3.57),65,1),("modeles",(-5.04,H+1.67,-6.28),(-6.39,H+1.30,-6.28),65,1),("epreuves",(0,H+1.67,-3.27),(0,H+1.11,-4.59),65,1),("logis",(4.11,H+1.67,-4.38),(5.58,H+.77,-4.38),65,1),("chevet",(6.77,H+1.67,-4.41),(6.77,H+.83,-5.68),65,1),("repas",(3.00,H+1.67,-.95),(3.00,H+.99,-2.20),65,1),("carnet",(5.57,H+1.67,-2.60),(5.57,H+1.20,-1.37),65,1)):d.vue(nom,pos,target,fov,level)
    d.plan["parcours"]=[[0,-1.72],[-3.36,-2.42],[-5.48,-2.42],[-5.48,-3.22],[-5.08,-6.29],[-4.686,-6.29],[-4.686,-7.52],[-3.75,-7.52],[3.75,-7.52,H],[4.716,-7.52,H],[4.716,-6.20,H],[4.11,-6.20,H],[4.11,-4.38,H],[4.11,-2.60,H],[5.57,-2.60,H],[4.11,-2.60,H],[4.11,-3.56,H],[1.91,-3.56,H],[1.91,-.95,H],[3.00,-.95,H],[1.91,-.95,H],[-2.87,-1.15,H],[-2.87,-2.22,H],[-5.02,-2.22,H],[-5.02,-3.16,H],[-5.04,-6.28,H],[-3.38,-6.28,H],[-1.95,-5.96,H],[1.91,-5.96,H],[1.91,-3.56,H],[0,-3.27,H],[1.91,-3.56,H],[1.91,-6.1,H],[4.716,-6.20,H],[4.716,-7.52,H],[3.75,-7.52,H],[-3.75,-7.52],[-4.686,-7.52],[-4.686,-6.29],[-4.686,-5.09],[2.15,-5.09],[4.56,-6.05],[4.56,-4.27],[5.30,-4.27],[5.30,-2.68],[5.30,-1.99],[3.80,-1.99],[0,-1.40]]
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
