"""E01624 : Reliure du feuillet d'or, invention non canonique."""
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
CLE="e01624";SCENE="E01624";ID=101624
H=4.428885266;U=3.482637972;B=9.37;F=-7.76;R=-.19
SEUIL=(2000.233581238,1682.240992737);DEHORS=(-.496973973,.867765447)
NOYER="654037";BRUN="82604b";CUIR="743d3b";PIN="47685e";OR="c3a063";CREME="e5d8ba";LIN="b6afa0";BLEU="47576c";PAPIER="d9caab";FERF="3d4545"
def volume(m,w=.26,h=.36,d=.08,k=0):
    c=(CUIR,PIN,BLEU,BRUN)[k%4]
    # Reliure debout, dos arrondi visible, cahiers et plats dépassants.
    m.taille_douce((0,h*.5,0),(d,h,w),PAPIER,ÉTOFFE,coupe=.008)
    for s in (-1,1):
        m.taille_douce((s*(d*.5+.009),h*.5,0),(.018,h+.028,w+.036),c,BOIS,coupe=.006)
    m.taille_douce((0,h*.5,w*.5),(d+.036,h+.03,.045),c,BOIS,coupe=.011)
    for y in (h*.19,h*.83):
        m.bloc((0,y,w*.5+.024),(d*.91,.014,.006),OR,LAITON)
    for i in range(3):
        m.bloc((0,h*(.40+i*.063),w*.5+.024),(d*.38,.004,.006),OR,LAITON)
def cahier(m,w=.42,l=.32,k=0):
    c=(CUIR,PIN,BLEU)[k%3]
    m.taille_douce((0,.014,0),(w,.026,l),c,BOIS,coupe=.006)
    for s in (-1,1):
        for i in range(5):
            y=.025+i*.006;d=.105-i*.002
            m.taille_douce((s*w*.235,y,0),(w*.459,.006,l-.025),PAPIER,ÉTOFFE,coupe=.004)
        for j in range(6):
            zz=(j-2.5)*l*.113
            m.bloc((s*w*.24,.057,zz),(w*.22,.002,.003),BRUN,BOIS)
        for j in range(2):
            xx=s*w*(.23+j*.025)
            m.bloc((xx,.058,-l*.34),(.003,.002,.036),OR,LAITON)
    m.courbe([(0,.055,z) for z in (-l*.42,0,l*.42)],.009,BRUN,BOIS,5)
def bibliotheque(m):
    for x in (-1.53,1.53):
        m.taille_douce((x,1.32,0),(.17,2.64,.72),NOYER,BOIS,coupe=.028)
        m.taille_douce((x,2.49,.14),(.21,.29,.80),BRUN,BOIS,coupe=.023)
    m.bloc((0,1.32,-.32),(3.10,2.61,.055),PIN,BOIS)
    for y in (.22,.84,1.46,2.06,2.59):m.taille_douce((0,y,0),(3.25,.12,.76),BRUN,BOIS,coupe=.028)
    for j,y in enumerate((.29,.91,1.53,2.13)):
        for i in range(15):
            x=(i-7)*.194
            with m.repere(x,y+.014,.08,.04*sin(i*1.6+j)):
                volume(m,.27+.028*(i%4),.30+.038*((i+j)%5),.09+.014*(i%3),i+j)
    m.taille_douce((0,2.68,0),(3.35,.13,.82),NOYER,BOIS,coupe=.027)
def pupitre(m):
    # Table de consultation, plateaux à pente légère et livres ouverts.
    for x in (-1.19,1.19):
        for z in (-.43,.43):m.poutre((x,.025,z),(x,.83,z),.14,NOYER,BOIS)
    m.taille_douce((0,.92,0),(2.76,.17,1.15),BRUN,BOIS,coupe=.045)
    for x,k in ((-.79,0),(0,1),(.78,2)):
        m.taille_douce((x,1.03,-.05),(.71,.055,.82),PIN,ÉTOFFE,coupe=.018)
        with m.repere(x,1.064,.04,.12*sin(k)):cahier(m,.66,.48,k)
        with m.repere(x+.22,1.06,-.34,.08*k):volume(m,.19,.25,.06,k)
    for x in (-1.09,1.09):
        m.taille_douce((x,.34,0),(.15,.16,.91),BRUN,BOIS,coupe=.022)
def presse_livre(m):
    for x in (-.93,.93):
        for z in (-.43,.43):m.poutre((x,.02,z),(x,.82,z),.18,NOYER,BOIS)
    m.taille_douce((0,.91,0),(2.18,.18,1.17),BRUN,BOIS,coupe=.04)
    for x in (-.57,.57):
        m.taille_douce((x,1.50,-.08),(.20,1.02,.35),NOYER,BOIS,coupe=.022)
        m.disque(x,1.82,.112,.053,OR,LAITON,14,.019)
    m.taille_douce((0,1.99,-.08),(1.44,.24,.46),BRUN,BOIS,coupe=.026)
    m.fut((0,1.39,-.08),(0,2.20,-.08),.068,.068,FERF,FER,18)
    m.poutre((-.46,2.21,-.08),(.46,2.21,-.08),.08,BRUN,BOIS)
    for x in (-.46,.46):m.boule((x,2.21,-.08),(.075,.075,.075),OR,LAITON,12,6)
    for i in range(8):
        m.taille_douce((0,1.06+i*.022,-.05),(.68,.021,.47),PAPIER,ÉTOFFE,coupe=.004)
    m.taille_douce((0,1.29,-.05),(.81,.09,.59),NOYER,BOIS,coupe=.024)
    with m.repere(.65,1.015,.25,.1):volume(m,.19,.28,.09,2)
def couture(m):
    for x in (-1.21,1.21):
        for z in (-.43,.43):m.poutre((x,.02,z),(x,.80,z),.14,NOYER,BOIS)
    m.taille_douce((0,.89,0),(2.76,.17,1.18),BRUN,BOIS,coupe=.033)
    for x in (-.51,.51):m.fut((x,.98,-.10),(x,1.65,-.10),.063,.052,NOYER,BOIS,14)
    m.poutre((-.61,1.65,-.1),(.61,1.65,-.1),.093,NOYER,BOIS)
    for x in (-.34,-.16,.16,.34):
        m.courbe([(x,1.64,-.10),(x,1.10,-.10),(x,1.02,.16)],.012,LIN,ÉTOFFE,6)
    for i in range(5):m.taille_douce((0,1.02+i*.019,.08),(.77,.018,.49),PAPIER,ÉTOFFE,coupe=.004)
    for i,x in enumerate((-.96,.93)):
        with m.repere(x,.99,.14,.12):cahier(m,.47,.35,i)
    m.taille_douce((0,.34,0),(2.38,.13,.91),PIN,BOIS,coupe=.021)
def reserve(m):
    for x in (-1.43,1.43):m.taille_douce((x,1.17,0),(.17,2.34,.77),NOYER,BOIS,coupe=.03)
    m.bloc((0,1.17,-.35),(2.86,2.30,.06),PIN,BOIS)
    for y in (.23,.97,1.70,2.30):m.taille_douce((0,y,0),(3.00,.12,.82),BRUN,BOIS,coupe=.027)
    for x in (-.91,0,.91):
        for j in range(7):
            m.taille_douce((x,.30+j*.041,.03),(.79,.04,.62),PAPIER,ÉTOFFE,coupe=.009)
        m.bloc((x,.57,.03),(.04,.04,.63),CUIR,ÉTOFFE)
        for k in range(2):
            with m.repere(x+(k-.5)*.24,1.04,.01,.03*k):volume(m,.37,.45,.18,k)
        m.taille_douce((x,1.93,0),(.80,.31,.59),CUIR if x else PIN,BOIS,coupe=.03)
def commande(m):
    m.taille_douce((0,.46,0),(2.27,.92,.89),NOYER,BOIS,coupe=.046)
    for x in (-.74,0,.74):
        m.taille_douce((x,.45,.46),(.65,.62,.042),CUIR,BOIS,coupe=.032)
        m.disque(x,.48,.485,.036,OR,LAITON,12,.022)
    m.taille_douce((0,.98,0),(2.40,.15,1.06),BRUN,BOIS,coupe=.04)
    with m.repere(-.58,1.06,.02,.08):cahier(m,.62,.44,1)
    for i in range(3):
        with m.repere(.24+i*.20,1.06,-.17,.06*i):volume(m,.23,.33,.13,i)
    m.fut((.92,1.06,.22),(.92,1.21,.22),.063,.079,PIN,GRÈS,14)
def lit(m):
    for x in (-.72,.72):
        for z in (-1.06,1.06):m.fut((x,.025,z),(x,.75,z),.10,.075,BRUN,BOIS,14)
    m.taille_douce((0,.32,0),(1.63,.19,2.19),NOYER,BOIS,coupe=.045)
    m.taille_douce((0,.52,0),(1.55,.22,2.10),CREME,ÉTOFFE,coupe=.07)
    m.taille_douce((0,.66,.27),(1.57,.15,1.47),CUIR,ÉTOFFE,coupe=.055)
    for x in (-.46,0,.46):
        for z in (-.29,.19,.67):m.taille_douce((x,.745,z),(.20,.014,.12),LIN,ÉTOFFE,coupe=.006)
    for x in (-.35,.35):m.taille_douce((x,.66,-.62),(.61,.19,.41),CREME,ÉTOFFE,coupe=.072)
    m.taille_douce((0,.94,-1.03),(1.56,.65,.11),BRUN,BOIS,coupe=.041)
    for i in range(5):m.taille_douce(((i-2)*.25,.95,-.956),(.18,.37,.027),CUIR,BOIS,coupe=.022)
def chevet(m):
    m.taille_douce((0,.32,0),(.70,.64,.61),CUIR,BOIS,coupe=.035)
    m.bloc((0,.36,.321),(.54,.24,.032),BRUN,BOIS);m.disque(0,.36,.345,.033,OR,LAITON,10,.015)
    m.taille_douce((0,.69,0),(.77,.12,.68),BRUN,BOIS,coupe=.03)
    m.fut((-.18,.76,-.06),(-.18,.88,-.06),.08,.06,NOYER,FER,12)
    m.fut((-.18,.88,-.06),(-.18,1.13,-.06),.12,.10,CREME,VITRE,14)
    with m.repere(.16,.76,.10,.08):cahier(m,.28,.22,2)
def table_pause(m):
    for x in (-.55,.55):
        for z in (-.31,.31):m.poutre((x,.02,z),(x,.82,z),.13,BRUN,BOIS)
    m.taille_douce((0,.87,0),(1.38,.15,.86),CUIR,BOIS,coupe=.035)
    m.taille_douce((0,.96,0),(1.10,.021,.34),BLEU,ÉTOFFE,coupe=.01)
    for x in (-.35,.35):
        m.fut((x,.982,.11),(x,1.02,.11),.15,.14,CREME,GRÈS,16)
        m.fut((x,1.02,-.18),(x,1.22,-.18),.078,.10,PIN,GRÈS,12)
        for dx in (-.18,.18):
            for dz in (-.17,.17):m.poutre((x+dx,.015,.69+dz),(x+dx,.43,.69+dz),.07,BRUN,BOIS)
        m.taille_douce((x,.47,.69),(.46,.13,.43),LIN,ÉTOFFE,coupe=.04)
def tapis(m,x,y,z,w,l):
    m.taille_douce((x,y+.016,z),(w,.031,l),BLEU,ÉTOFFE,coupe=.016)
    for xi in (-1,1):
        m.bloc((x+xi*w*.42,y+.034,z),(.028,.006,l*.88),OR,ÉTOFFE)
    for zi in (-1,1):
        m.bloc((x,y+.034,z+zi*l*.42),(w*.84,.006,.028),OR,ÉTOFFE)
    for j in range(6):
        xx=x+(j-2.5)*w*.116
        m.taille_douce((xx,y+.037,z),(.13,.009,l*.34),LIN,ÉTOFFE,coupe=.004)
def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c5d0be",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"b5c3b0",VITRE)
class BaieReliure(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Reliure du feuillet d'or","Porte de la reliure",SEUIL,DEHORS,ambiance="boutique",recul=1.58)
    d.plan.update(superpose=True,court="Reliure",largeur_entree=1.42,largeur_sortie=1.42,portee=3.0,accueil=1.38,eclairage={"fond":"acb8bb","ambiant":"e7d8b8","energie":.28,"brume":"b9b6ad","densite":.002,"lueur":.32})
    sx=1.151666662;sy=1.119819283;sz=.776724146
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"dcc4a1",.94),(1,H,U-.19,"d2c5ad",.79)):
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0:
                    if i==n//2:res.append(huis(0,2.139796658,2.988797668,ferme=True,couleur=CUIR,modele="PorteReliure"));continue
                    if i in (1,3,4):continue
                typ="clos" if (i+4*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieReliure(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*sy,(1.376 if niveau else 1.481)*sy,typ,f"Reliure{niveau}{int(j%2)}"+typ.title(),CUIR))
            if j==0 and niveau==0:
                pas=19.163733256/n
                for a,cant in ((-1,1),(1.5,2)):
                    # Recessed street sales stands: frosted display return, not an external opening.
                    res.append(BaieReliure(-a*pas,cant*pas-.498*sx,2.03*sy,1.76*sy,"depoli",f"VenteReliure{cant}",CUIR))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,19.163733256,sx),ton=col,lambris=lambris,bois=NOYER)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,19.163733256,sx),ton=col,lambris=lambris,bois=NOYER)
        for s,j in ((-1,3),(1,1)):mur(d,s*B,(F+R)/2,R-F,ht,y=y,a=s*pi/2,baies=baies(j,2,7.953655255,sz),ton=col,lambris=lambris,bois=NOYER)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("b3a995","c1b19b","b4a38c","afa58d"),module=(.66,.58),joindre=.011)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-4.05,4.05,-6.18,1.50),teinte=NOYER,lames=("aa896c","b69879","a4866b","b49b7c"))
    d.plan["vues"]["montee"][0]=-4.986;d.plan["vues"]["descente"][0]=5.016
    def meuble(n,xyz,a,f,dim,station):
        d.serie(n,xyz,a,f);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("BibliothequeLivres",(-8.10,0,-3.22),-pi/2,bibliotheque,(3.39,2.77,.85),("Reliures", -6.86,-3.22))
    meuble("PupitreLivres",(-3.55,0,-2.62),0,pupitre,(2.81,1.42,1.20),("Consultation",-3.55,-1.34))
    meuble("CommandeReliure",(0,0,-3.05),0,commande,(2.43,1.44,1.10),("Commande",0,-1.78))
    meuble("PresseLivres",(4.02,0,-3.06),0,presse_livre,(2.23,2.31,1.21),("Presse",4.02,-1.75))
    meuble("CoutureReliure",(7.62,0,-4.12),pi/2,couture,(2.81,1.76,1.22),("Couture",6.18,-4.12))
    meuble("ReserveCahiers",(-7.23,0,-6.46),0,reserve,(3.05,2.37,.87),("Cahiers",-7.23,-5.24))
    tapis(d.lot("TapisVente"),0,0,-1.42,1.70,1.45)
    meuble("ReserveCahiers",(-8.02,H,-2.86),-pi/2,reserve,(3.05,2.37,.87),("Stock",-6.81,-2.86))
    meuble("CoutureReliure",(-4.35,H,-3.12),0,couture,(2.81,1.76,1.22),("Atelier",-4.35,-1.77))
    meuble("PupitreLivres",(-.75,H,-3.14),0,pupitre,(2.81,1.42,1.20),("Finition",-.75,-1.82))
    meuble("LitReliure",(7.31,H,-4.40),0,lit,(1.70,1.30,2.25),("Logis",5.96,-4.40))
    meuble("ChevetReliure",(8.52,H,-5.86),0,chevet,(.82,1.19,.71),("Chevet",8.52,-4.62))
    meuble("TablePause",(4.07,H,-2.18),0,table_pause,(1.42,1.27,1.63),("Repas",4.07,-.93))
    meuble("CommandeReliure",(7.45,H,-1.29),pi,commande,(2.43,1.44,1.10),("Carnet",7.45,-2.58))
    tapis(d.lot("TapisHaut"),5.90,H,-4.47,1.30,2.28)
    for y,ceil,poses in ((0,H-.26,((-6.86,-3.22,1.35),(-3.55,-2.62,1.52),(0,-3.05,1.48),(4.02,-3.06,1.42),(6.18,-4.12,1.55),(-7.23,-5.24,1.24))),(H,H+U-.25,((-6.81,-2.86,1.32),(-4.35,-3.12,1.52),(-.75,-3.14,1.50),(5.96,-4.40,1.25),(4.07,-2.18,1.35),(7.45,-1.29,1.24)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.47,ceil,taille=.38,teinte="fbe5c2",niveau=e,rayon=4.8)
    for nom,pos,target,fov,level in (("arrivee",(0,1.67,-1.40),(-3.55,1.20,-2.62),68,0),("reliures",(-6.86,1.67,-3.22),(-8.10,1.36,-3.22),65,0),("consultation",(-3.55,1.67,-1.34),(-3.55,1.12,-2.62),65,0),("commande",(0,1.67,-1.78),(0,1.22,-3.05),65,0),("presse",(4.02,1.67,-1.75),(4.02,1.43,-3.06),65,0),("couture",(6.18,1.67,-4.12),(7.62,1.17,-4.12),65,0),("cahiers",(-7.23,1.67,-5.24),(-7.23,1.25,-6.46),65,0),("stock",(-6.81,H+1.67,-2.86),(-8.02,H+1.24,-2.86),65,1),("atelier",(-4.35,H+1.67,-1.77),(-4.35,H+1.17,-3.12),65,1),("finition",(-.75,H+1.67,-1.82),(-.75,H+1.11,-3.14),65,1),("logis",(5.96,H+1.67,-4.40),(7.31,H+.77,-4.40),65,1),("chevet",(8.52,H+1.67,-4.62),(8.52,H+.83,-5.86),65,1),("repas",(4.07,H+1.67,-.93),(4.07,H+.99,-2.18),65,1),("carnet",(7.45,H+1.67,-2.58),(7.45,H+1.20,-1.29),65,1)):d.vue(nom,pos,target,fov,level)
    d.plan["parcours"]=[[0,-1.78],[-3.55,-1.34],[-6.86,-1.34],[-6.86,-3.22],[-6.86,-5.24],[-7.23,-5.24],[-4.986,-5.24],[-4.986,-6.18],[-4.05,-6.18],[4.05,-6.18,H],[5.016,-6.18,H],[5.016,-4.40,H],[5.96,-4.40,H],[5.96,-2.58,H],[7.45,-2.58,H],[8.52,-2.58,H],[8.52,-4.62,H],[8.52,-2.58,H],[5.96,-2.58,H],[5.76,-2.58,H],[5.76,-.93,H],[4.07,-.93,H],[1.45,-.93,H],[-.75,-1.82,H],[-4.35,-1.77,H],[-6.81,-1.77,H],[-6.81,-2.86,H],[-6.81,-4.72,H],[5.016,-4.72,H],[5.016,-6.18,H],[4.05,-6.18,H],[-4.05,-6.18],[-4.986,-6.18],[-4.986,-5.24],[-4.986,-4.90],[4.02,-4.90],[6.18,-4.90],[6.18,-4.12],[6.18,-1.75],[4.02,-1.75],[0,-1.38]]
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
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,4.7,4.9),11.8,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
