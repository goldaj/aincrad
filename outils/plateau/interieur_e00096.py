"""E00096 - Maison des veilleurs de rue. Invention non canonique.
Rangement entretien quartier, atelier, logis partagé sur trois niveaux.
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
CLE="e00096";SCENE="E00096";ID=100096
H=3.467012459;U=3.002620091;T=H+U;B=7.49;F=-10.89;R=-.19
SEUIL=(3056.016940613,1251.898617249);DEHORS=(.579707902,.814824366)
NOIR="384542";BOISV="667765";BRUN="77533d";PAILLE="d1b07a";LIN="ead8b1";ROUGE="a45446";BLEU="476b7e";GRIS="778587";CREME="c8c0a3"
CENDRE=BRUN;BLANC=LIN;VERT=BOISV
def balai(m,h=1.65,k=0):
    m.poutre((0,.24,0),(.035,h,-.025),.045,BRUN,BOIS)
    m.taille_douce((0,.25,0),(.34,.11,.14),BOISV,BOIS,coupe=.026)
    for i in range(13):
        x=(i-6)*.024
        for j in range(3):
            z=(j-1)*.034
            m.poutre((x,.235,z),(x*1.35,.025,z*1.4),.012,PAILLE if (i+j+k)%3 else BRUN,BOIS)
    m.bloc((0,.18,0),(.315,.045,.15),ROUGE,ÉTOFFE)
def brosse(m,w=.26):
    m.taille_douce((0,.12,0),(w,.10,.20),BRUN,BOIS,coupe=.033)
    for i in range(6):
        for j in range(4):m.poutre(((i-2.5)*w/6,.075,(j-1.5)*.043),((i-2.5)*w/6,.015,(j-1.5)*.043),.013,PAILLE,BOIS)
    m.courbe([(-w*.26,.17,0),(-w*.18,.22,0),(w*.18,.22,0),(w*.26,.17,0)],.029,BOISV,BOIS,8)
def seau(m,k=0,r=.29):
    h=.52
    for i in range(14):
        a=i*tau/14
        m.poutre((r*.72*cos(a),.04,r*.72*sin(a)),(r*.98*cos(a),h,r*.98*sin(a)),.105 if r>.25 else .073,BRUN if (i+k)%3 else "996c49",BOIS)
    for y,rr in ((.09,r*.79),(.39,r*.94),(.52,r)):
        cercle(m,(0,y,0),(1,0,0),(0,0,1),rr,.025,NOIR,FER,20)
    m.fut((0,.015,0),(0,.045,0),r*.76,r*.76,BRUN,BOIS,20)
    m.courbe([(r*cos(i*pi/12),h+r*sin(i*pi/12),0) for i in range(13)],.017,NOIR,FER,6)
def armoire_balais(m,haut=2.73):
    m.taille_douce((0,.14,0),(2.65,.24,.71),NOIR,BOIS,coupe=.04)
    m.bloc((0,(haut+.14)/2,-.33),(2.65,haut-.18,.105),BRUN,BOIS)
    for x in (-1.27,1.27):m.poutre((x,.26,0),(x,haut,0),.14,BOISV,BOIS)
    m.taille_douce((0,haut-.10,0),(2.72,.17,.72),BOISV,BOIS,coupe=.035)
    for i in range(5):
        with m.repere((i-2)*.49,.31,.05,(i-2)*.07):balai(m,1.42+i*.08,i)
        m.courbe([((i-2)*.49,2.16,-.23),((i-2)*.49,2.16,.16),((i-2)*.49,2.24,.17)],.022,NOIR,FER,6)
def banc_equipe(m):
    for x in (-1.05,1.05):
        m.taille_douce((x,.24,0),(.16,.48,.51),BOISV,BOIS,coupe=.025)
        m.poutre((x,.38,.20),(x,.91,.20),.09,BRUN,BOIS)
    m.taille_douce((0,.52,0),(2.36,.15,.64),BRUN,BOIS,coupe=.045)
    m.bloc((0,.82,.21),(2.18,.21,.10),BOISV,BOIS)
    for i in range(3):
        x=(i-1)*.72
        m.taille_douce((x,.66,-.08),(.44,.15,.37),(BLEU,ROUGE,LIN)[i],ÉTOFFE,coupe=.035)
        m.bloc((x,.742,-.08),(.06,.018,.35),PAILLE,ÉTOFFE)
def depot(m):
    for x in (-1.35,1.35):m.poutre((x,.06,-.22),(x,2.22,-.22),.15,BOISV,BOIS)
    for y in (.22,.96,2.18):m.taille_douce((0,y,0),(2.87,.13,.82),BRUN,BOIS,coupe=.03)
    for i in range(3):
        with m.repere((i-1)*.87,.30,.03,i*.18):seau(m,i,.25+i*.018)
    for i in range(4):
        x=(i-1.5)*.68
        m.taille_douce((x,1.20,-.08),(.58,.34,.52),(LIN,BLEU,ROUGE,CREME)[i],ÉTOFFE,coupe=.08)
        m.bloc((x,1.38,-.08),(.065,.015,.48),PAILLE,ÉTOFFE)
    for i in range(3):
        with m.repere((i-1)*.81,2.26,0,i*.25):brosse(m,.32)
def table_service(m):
    for x in (-1.0,1.0):
        for z in (-.39,.39):m.poutre((x,.02,z),(x,.83,z),.14,BOISV,BOIS)
    m.taille_douce((0,.89,0),(2.39,.16,1.13),BRUN,BOIS,coupe=.036)
    m.taille_douce((-.49,1.005,.05),(.78,.075,.65),LIN,BOIS,coupe=.023)
    for i in range(6):m.poutre((-.81,1.049,-.18+i*.068),(-.25,1.049,-.18+i*.068),.012,GRIS,BOIS)
    for i in range(3):
        x=.2+i*.33
        with m.repere(x,.975,-.13+i*.08,.32*i):brosse(m,.22)
    m.taille_douce((.73,1.02,.36),(.44,.12,.19),ROUGE,ÉTOFFE,coupe=.035)
def etabli_reparation(m):
    for x in (-1.0,1.0):
        m.taille_douce((x,.45,0),(.19,.90,.97),BOISV,BOIS,coupe=.035)
    m.taille_douce((0,.91,0),(2.39,.16,1.13),BRUN,BOIS,coupe=.045)
    m.taille_douce((0,.33,0),(2.11,.12,.87),BRUN,BOIS,coupe=.03)
    for i in range(3):
        m.taille_douce(((i-1)*.65,.53,0),(.51,.28,.59),CREME,BOIS,coupe=.04)
    m.taille_douce((-.72,1.08,-.09),(.63,.18,.51),BOISV,BOIS,coupe=.028)
    for z in (-.20,.12):m.poutre((-.93,1.16,z),(-.49,1.16,z),.052,GRIS,FER)
    m.poutre((-.70,1.25,-.14),(.95,1.25,.25),.052,PAILLE,BOIS)
    with m.repere(.49,1.01,-.30,.42):brosse(m,.19)
    for i in range(5):m.poutre((.02+i*.19,1.01,.36),(.11+i*.19,1.02,.08),.035,BRUN,BOIS)
def pieces_detachees(m):
    for x in (-1.35,1.35):m.poutre((x,.05,0),(x,2.38,0),.14,BOISV,BOIS)
    m.bloc((0,1.25,-.39),(2.64,2.39,.09),BRUN,BOIS)
    m.taille_douce((0,.34,0),(2.81,.61,.77),BRUN,BOIS,coupe=.03)
    for i in range(6):
        x=(i-2.5)*.44
        m.bloc((x,.36,.404),(.40,.42,.055),BOISV,BOIS);m.disque(x,.36,.446,.026,PAILLE,LAITON,10,.014)
    for y in (.70,1.46,2.35):m.taille_douce((0,y,0),(2.82,.11,.80),BRUN,BOIS,coupe=.03)
    for i in range(6):
        x=(i-2.5)*.43
        m.fut((x,.77,-.03),(x,1.37,-.03),.08,.085,PAILLE,BOIS,10)
        m.bloc((x,1.10,-.03),(.18,.06,.18),ROUGE,ÉTOFFE)
    for i in range(3):
        with m.repere((i-1)*.85,1.52,0,.25*i):brosse(m,.36)
def casier_sangles(m):
    m.taille_douce((0,.48,0),(2.14,.91,.64),BOISV,BOIS,coupe=.035)
    for i in range(3):
        x=(i-1)*.68
        m.bloc((x,.51,.334),(.61,.72,.041),BRUN,BOIS)
        m.disque(x,.51,.366,.032,PAILLE,LAITON,10,.017)
        m.courbe([(x+.14*cos(a*tau/16),1.01,.14*sin(a*tau/16)) for a in range(17)],.052,(ROUGE,BLEU,PAILLE)[i],ÉTOFFE,8)
    m.taille_douce((0,.95,0),(2.21,.11,.73),BRUN,BOIS,coupe=.027)
def rives_linge(m):
    for x in (-.96,.96):m.poutre((x,.02,0),(x,1.64,0),.105,BRUN,BOIS)
    for y in (.70,1.22,1.64):m.poutre((-.96,y,0),(.96,y,0),.072,BOISV,BOIS)
    for i in range(3):
        x=(i-1)*.62
        h=.53+i*.06
        m.taille_douce((x,1.64-h/2,0),(.51,h,.092),(LIN,CREME,BLEU)[i],ÉTOFFE,coupe=.035)
        m.bloc((x,1.64-h+.09,.050),(.46,.036,.008),PAILLE,ÉTOFFE)
def chevet(m,k=0):
    m.taille_douce((0,.33,0),(.62,.65,.56),BRUN,BOIS,coupe=.04)
    m.bloc((0,.39,.286),(.46,.22,.025),BOISV,BOIS)
    m.disque(0,.39,.308,.038,PAILLE,LAITON,10,.018)
    m.taille_douce((0,.70,0),(.67,.11,.62),BRUN,BOIS,coupe=.032)
    m.fut((-.14,.78,-.08),(-.14,.90,-.08),.09,.06,NOIR,FER,12)
    m.fut((-.14,.90,-.08),(-.14,1.10,-.08),.12,.10,LIN,VITRE,12)
    m.taille_douce((.13,.77,.13),(.23,.05,.18),(BLEU,ROUGE,LIN)[k],BOIS,coupe=.015)
def lit(m,k=0):
    c=(BLEU,ROUGE,BOISV)[k]
    for x in (-.55,.55):
        for z in (-1.04,1.04):m.taille_douce((x,.32,z),(.14,.64,.14),BRUN,BOIS,coupe=.035)
    m.taille_douce((0,.30,0),(1.24,.20,2.20),BRUN,BOIS,coupe=.035)
    m.taille_douce((0,.46,0),(1.18,.19,2.1),LIN,ÉTOFFE,coupe=.06)
    m.taille_douce((0,.59,.22),(1.20,.12,1.49),c,ÉTOFFE,coupe=.055)
    for i in range(5):m.bloc((0,.66,-.36+i*.26),(1.04,.008,.036),PAILLE,ÉTOFFE)
    m.taille_douce((0,.61,-.62),(.83,.20,.43),LIN,ÉTOFFE,coupe=.083)
    m.taille_douce((0,.79,-1.04),(1.16,.54,.11),BOISV,BOIS,coupe=.043)
    m.taille_douce((0,.72,1.04),(1.16,.40,.11),BRUN,BOIS,coupe=.033)
def repas(m):
    for x in (-.88,.88):
        for z in (-.58,.58):m.poutre((x,.03,z),(x,.82,z),.13,BRUN,BOIS)
    m.taille_douce((0,.88,0),(2.20,.14,1.43),BOISV,BOIS,coupe=.044)
    m.taille_douce((0,.967,0),(1.91,.035,.43),ROUGE,ÉTOFFE,coupe=.016)
    for i,(x,z) in enumerate(((-.64,.35),(.64,.35),(0,-.37))):
        m.fut((x,.957,z),(x,.99,z),.18,.16,LIN,GRÈS,16)
        m.fut((x+.26,.958,z),(x+.26,1.18,z),.085,.11,CREME,GRÈS,12)
    for x,z in ((-.63,.97),(.63,.97),(0,-.97)):
        for dx in (-.19,.19):
            for dz in (-.18,.18):m.poutre((x+dx,.015,z+dz),(x+dx,.44,z+dz),.07,BRUN,BOIS)
        m.taille_douce((x,.47,z),(.53,.12,.49),BRUN,BOIS,coupe=.035)
def panneau(m):
    m.taille_douce((0,1.30,0),(2.22,1.65,.095),BOISV,BOIS,coupe=.023)
    for i in range(3):
        x=(i-1)*.64
        m.taille_douce((x,1.40,.07),(.45,.76,.045),LIN,BOIS,coupe=.018)
        for j in range(6):m.poutre((x-.14,1.68-j*.105,.098),(x+.115,1.68-j*.105,.098),.009,GRIS,BOIS)
        m.bloc((x,1.82,.095),(.24,.055,.042),(BLEU,ROUGE,PAILLE)[i],BOIS)
def tapis(m,x,y,z,w,l):
    m.taille_douce((x,y+.018,z),(w,.035,l),BLEU,ÉTOFFE,coupe=.019)
    for i in range(8):
        zz=z+(i-3.5)*l*.105
        m.bloc((x,y+.040,zz),(w*.87,.009,.045),LIN,ÉTOFFE)

def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c8d1d0",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"b6c4bd",VITRE)
class BaieJardin(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Maison des veilleurs de rue","Porte des veilleurs",SEUIL,DEHORS,ambiance="boutique",recul=1.60)
    d.plan.update(superpose=True,court="Veilleurs",largeur_entree=1.45,largeur_sortie=1.45,portee=3.12,accueil=1.43,eclairage={"fond":"a4b7b0","ambiant":"cdd9d0","energie":.33,"brume":"a6b8aa","densite":.002,"lueur":.27})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"bdc8b7",.72),(1,H,U-.22,"d3cbbb",.71),(2,T,U-.20,"d0cfc4",.67)):
        sx=2.17336664/2.26;sz=11.581792993/10.24;fy=H/3.591
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,2.17336664,2.647326138,ferme=True,couleur="a13d39",modele="PorteVeilleurs"));continue
                typ="clos" if (i+3*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieJardin(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Veilleurs{niveau}{int(j%2)}"+typ.title(),BOISV))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,16.002133138,sx),ton=col,lambris=lambris,bois=BOISV)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,16.002133138,sx),ton=col,lambris=lambris,bois=BOISV)
        for side,j in ((-1,3),(1,1)):mur(d,side*B,(F+R)/2,R-F,ht,y=y,a=side*pi/2,baies=baies(j,2,11.581792993,sz),ton=col,lambris=lambris,bois=BOISV)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("a7aaa0","b9b5a2","a7b3a5","b2b8a9"),module=(.67,.66),joindre=.008)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.65,3.65,-9.18,1.52),teinte=BOISV,lames=("b5a68d","a99579","c1ad90","968d75"),couvrir=False)
    galerie(d,adr,(3.65,-3.65,-1.94,1.52),teinte=BOISV,lames=("b5a68d","a99579","c1ad90","968d75"),bas_sol=H,face_rue=True)
    for nom,x in (("montee",-4.586),("descente",4.616),("monteeHaut",4.586),("descenteHaut",-4.616)):d.plan["vues"][nom][0]=x
    def meuble(n,xyz,a,f,dim,station,*args):
        d.serie(n,xyz,a,f,*args);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("RatelierBalais",(-6.40,0,-4.18),-pi/2,armoire_balais,(2.75,2.75,.74),("Balais",-5.10,-4.18))
    meuble("DepotSeaux",(6.43,0,-4.15),pi/2,depot,(2.92,2.43,.88),("Seaux",5.06,-4.15))
    meuble("Vestiaire",(-4.15,0,-.94),pi,banc_equipe,(2.40,.95,.65),("Vestiaire",-4.15,-2.16))
    meuble("Registre",(0,0,-3.75),0,table_service,(2.42,1.20,1.17),("Registre",0,-2.50))
    meuble("TableEssuyage",(3.43,0,-6.52),0,table_service,(2.42,1.20,1.17),("Linge",3.43,-5.24))
    meuble("BancRetour",(-3.45,0,-6.75),0,banc_equipe,(2.4,.95,.65),("Retour",-3.45,-5.70))
    meuble("PanneauEntretien",(0,0,-7.76),0,panneau,(2.27,2.14,.20),("Tournees",0,-6.70))
    tapis(d.lot("TapisEntree"),0,0,-1.60,1.74,2.05)
    meuble("AtelierBrosses",(-3.70,H,-5.50),0,etabli_reparation,(2.42,1.31,1.17),("Brosses",-3.70,-4.23))
    meuble("PiecesDetachees",(-6.43,H,-6.78),-pi/2,pieces_detachees,(2.92,2.43,.90),("Pieces",-5.06,-6.78))
    meuble("RatelierCourt",(6.42,H,-6.74),pi/2,armoire_balais,(2.75,2.46,.74),("Reparations",5.08,-6.74),2.44)
    meuble("BancRetour",(3.40,H,-5.43),0,banc_equipe,(2.4,.95,.65),("Pause",3.40,-4.35))
    meuble("PanneauEntretien",(0,H,-7.70),0,panneau,(2.27,2.14,.20),("Planning",0,-6.64))
    meuble("TableEssuyage",(0,H,-4.84),0,table_service,(2.42,1.20,1.17),("Outils",0,-3.60))
    meuble("CasierSangles",(-6.35,H,-3.15),-pi/2,casier_sangles,(2.25,1.12,.78),("Sangles",-5.05,-3.15))
    meuble("SechoirLinges",(6.43,H,-3.22),pi/2,rives_linge,(2.06,1.68,.22),("Abri linge",5.10,-3.22))
    tapis(d.lot("TapisAtelier"),0,H,-6.43,2.02,1.63)
    meuble("LitBleu",(-5.65,T,-5.82),0,lit,(1.28,1.22,2.23),("Couchage bleu",-4.25,-5.82),0)
    meuble("LitRouge",(-2.87,T,-8.70),0,lit,(1.28,1.22,2.23),("Couchage rouge",-1.56,-8.70),1)
    meuble("LitVert",(5.67,T,-7.80),0,lit,(1.28,1.22,2.23),("Couchage vert",4.30,-7.8),2)
    meuble("ChevetBleu",(-6.72,T,-6.71),0,chevet,(.70,1.14,.66),("Chevet bleu",-6.72,-5.63),0)
    meuble("ChevetRouge",(-4.03,T,-9.68),0,chevet,(.70,1.14,.66),("Chevet rouge",-4.03,-8.55),1)
    meuble("ChevetVert",(6.72,T,-8.76),0,chevet,(.70,1.14,.66),("Chevet vert",6.72,-7.70),2)
    meuble("RepasVeilleurs",(1.50,T,-5.20),0,repas,(2.24,1.23,2.46),("Repas",1.50,-3.46))
    meuble("Vestiaire",(6.35,T,-3.20),pi/2,banc_equipe,(2.40,.95,.65),("Effets",5.0,-3.20))
    meuble("PanneauEntretien",(0,T,-10.03),0,panneau,(2.27,2.14,.20),("Tableau",0,-8.90))
    tapis(d.lot("TapisLogis"),1.50,T,-5.2,2.71,2.77)
    for y,ceil,poses in ((0,H-.27,((-5.1,-4.15,1.4),(5.1,-4.15,1.38),(0,-3.75,1.6),(3.43,-6.52,1.28),(-3.45,-6.75,1.25))),(H,T-.27,((-3.70,-5.50,1.55),(5.4,-6.74,1.30),(-5.4,-6.78,1.32),(0,-4.84,1.48))),(T,T+U-.25,((-4.75,-5.82,1.18),(1.50,-5.20,1.45),(5.67,-7.80,1.14),(-2.87,-8.70,1.22)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.48,ceil,taille=.38,teinte="f1dba8",niveau=e,rayon=4.8)
    for nom,pos,target,fov,level in (("entree",(0,1.67,-1.53),(-5.30,1.25,-4.18),58,0),("balais",(-5.10,1.67,-4.18),(-6.40,1.36,-4.18),69,0),("seaux",(5.06,1.67,-4.15),(6.43,1.18,-4.15),66,0),("registre",(0,1.67,-2.50),(0,.99,-3.75),61,0),("retour",(-3.45,1.67,-5.70),(-3.45,.65,-6.75),63,0),("tournees",(0,1.67,-6.70),(0,1.40,-7.76),64,0),("brosses",(-3.70,H+1.67,-4.23),(-3.70,H+1.01,-5.50),65,1),("pieces",(-5.06,H+1.67,-6.78),(-6.43,H+1.12,-6.78),65,1),("reparations",(5.08,H+1.67,-6.74),(6.42,H+1.33,-6.74),68,1),("outils",(0,H+1.67,-3.60),(0,H+.98,-4.84),64,1),("bleu",(-4.25,T+1.67,-5.82),(-5.65,T+.62,-5.82),66,1),("rouge",(-1.56,T+1.67,-8.70),(-2.87,T+.65,-8.70),65,1),("vert",(4.30,T+1.67,-7.8),(5.67,T+.65,-7.8),65,1),("repas",(1.50,T+1.67,-3.46),(1.50,T+.90,-5.20),65,1),("tableau",(0,T+1.67,-8.90),(0,T+1.3,-10.03),63,1)):d.vue(nom,pos,target,fov,level)
    d.plan["parcours"]=[[0,-2.5],[-4.15,-2.5],[-5.10,-4.18],[-5.10,-5.70],[-3.45,-5.70],[-1.85,-5.70],[-1.85,-7.85],[-4.586,-7.85],[-4.586,-9.18],[-3.65,-9.18],[3.65,-9.18,H],[4.616,-9.18,H],[4.616,-7.85,H],[5.08,-6.74,H],[5.08,-4.35,H],[4.586,-4.35,H],[4.586,-1.94,H],[3.65,-1.94,H],[-3.65,-1.94,T],[-4.616,-1.94,T],[-4.616,-4.0,T],[-4.25,-5.82,T],[-4.25,-7.15,T],[-1.56,-7.15,T],[-1.56,-8.70,T],[0,-8.90,T],[2.65,-8.90,T],[4.3,-7.8,T],[4.30,-6.75,T],[3.03,-6.75,T],[3.03,-3.46,T],[1.50,-3.46,T],[-2.25,-3.46,T],[-4.616,-4.0,T],[-4.616,-1.94,T],[-3.65,-1.94,T],[3.65,-1.94,H],[4.586,-1.94,H],[4.586,-3.60,H],[0,-3.60,H],[-3.7,-4.23,H],[-5.36,-4.23,H],[-5.36,-6.78,H],[-5.06,-6.78,H],[-4.586,-7.10,H],[4.616,-7.10,H],[4.616,-9.18,H],[3.65,-9.18,H],[-3.65,-9.18],[-4.586,-9.18],[-4.586,-7.85],[-1.85,-7.85],[-1.85,-5.70],[-1.65,-5.70],[0,-6.70],[2.0,-5.24],[3.43,-5.24],[5.06,-4.15],[5.06,-2.5],[0,-2.5],[0,-1.43]]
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
