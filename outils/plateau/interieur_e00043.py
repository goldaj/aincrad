"""E00043 - Chandellerie des abeilles. Invention non canonique.
Bougies et lampions de cire, moules, rayons et atelier decoratif sur trois niveaux.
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
CLE="e00043";SCENE="E00043";ID=100043
H=3.612603513;U=3.128709810;T=H+U;B=8.12;F=-7.42;R=-.19
SEUIL=(2615.660388947,1221.647876587);DEHORS=(-.366338825,.930481524)
BOISBRUN="88603e";BOISCLAIR="b89b6d";NOIR="54503e";MIEL="dcb05f";CREME="e7d4a0";LIN="d3c4a0";OR="b99552";ROUGE="a56754";VERT="7c8e66";PRUNE="8c6474";CRAIE="d3d1ba";CIRE=(CREME,MIEL,ROUGE,VERT,PRUNE)
def bougie(m,r=.07,h=.38,kind=0):
    n=14;c=CIRE[kind%5]
    if kind%3==0:
        m.fut((0,.006,0),(0,h,0),r,r*.90,c,ÉMAIL,n)
        for j in range(3):
            a=j*tau/3+.31;m.courbe([(r*.96*cos(a),h*.96,r*.96*sin(a)),(r*1.04*cos(a),h*.84,r*1.04*sin(a)),(r*.99*cos(a),h*.72,r*.99*sin(a))],.012,c,ÉMAIL,5)
    elif kind%3==1:
        m.fut((0,.005,0),(0,h,0),r*.78,r*.48,c,ÉMAIL,n)
        for j in range(6):
            a=j*tau/6
            m.courbe([(r*(.78-.30*i/14)*cos(a+i*tau/19),h*i/14,r*(.78-.30*i/14)*sin(a+i*tau/19)) for i in range(15)],.009,CREME,ÉMAIL,4)
    else:
        rings=[(0,r*.75),(h*.16,r),(h*.48,r*.89),(h*.88,r*.69),(h,r*.42)]
        for (y,r0),(yy,r1) in zip(rings,rings[1:]):m.fut((0,y,0),(0,yy,0),r0,r1,c,ÉMAIL,n)
    m.poutre((0,h,0),(.009,h+.028,.003),.011,NOIR,ÉTOFFE)
def chandelier(m,k=0):
    m.fut((0,.004,0),(0,.045,0),.24,.23,NOIR,FER,24)
    m.fut((0,.045,0),(0,.24,0),.047,.042,OR,LAITON,16)
    for i in range(3):
        a=i*tau/3
        m.courbe([(0,.17,0),(.13*cos(a),.22,.13*sin(a)),(.22*cos(a),.31,.22*sin(a))],.026,OR,LAITON,8)
        m.fut((.22*cos(a),.30,.22*sin(a)),(.22*cos(a),.335,.22*sin(a)),.093,.093,NOIR,FER,14)
        with m.repere(.22*cos(a),.337,.22*sin(a),.10*i):bougie(m,.065,.30+.06*(i%2),k+i)
def rayon_bougies(m):
    w=2.86;h=2.44
    for x in (-1.33,1.33):
        m.taille_douce((x,h*.5,0),(.18,h,.75),BOISBRUN,BOIS,coupe=.035)
        m.taille_douce((x,.13,0),(.28,.24,.78),NOIR,BOIS,coupe=.025)
    m.bloc((0,1.23,-.33),(2.65,2.29,.061),VERT,BOIS)
    for row,y in enumerate((.22,.92,1.60,2.40)):
        m.taille_douce((0,y,0),(w,.11,.73),BOISCLAIR,BOIS,coupe=.033)
        m.bloc((0,y-.045,.37),(w-.06,.055,.034),BOISBRUN,BOIS)
        if row<3:
            for j in range(6):
                x=(j-2.5)*.43
                with m.repere(x,y+.059,.01,.17*j):bougie(m,.07+.013*((j+row)%3),.25+.09*((j+row)%4),row+j)
    for j in range(7):
        a=j*tau/6
        m.disque((j-3)*.35,2.37,.392,.035,OR,LAITON,12,.019)
def caisse_cire(m):
    for i,x in enumerate((-.66,0,.66)):
        m.taille_douce((x,.28,0),(.59,.56,.63),BOISBRUN,BOIS,coupe=.032)
        m.taille_douce((x,.56,0),(.64,.10,.65),BOISCLAIR,BOIS,coupe=.026)
        for j in range(4):
            with m.repere(x+(.13 if j%2 else -.13),.603,(-.13 if j<2 else .13)):
                m.fut((0,.006,0),(0,.09,0),.11,.105,CIRE[(i+j)%5],ÉMAIL,12)
        m.disque(x,.31,.334,.051,OR,LAITON,12,.02)
def table_chandeliers(m):
    for x in (-1.05,1.05):
        for z in (-.37,.37):m.poutre((x,.025,z),(x*.95,.83,z),.14,BOISBRUN,BOIS)
        m.poutre((x,.28,-.45),(x,.28,.45),.10,NOIR,BOIS)
    m.taille_douce((0,.85,0),(2.65,.16,1.12),BOISCLAIR,BOIS,coupe=.07)
    m.taille_douce((0,.942,0),(2.50,.032,.98),PRUNE,ÉTOFFE,coupe=.05)
    for i,x in enumerate((-.79,0,.79)):
        with m.repere(x,.953,0,.15*i):chandelier(m,i)
    m.bloc((0,.29,0),(2.31,.10,.80),BOISBRUN,BOIS)
    for j in range(5):
        with m.repere((j-2)*.40,.348,0,.09*j):bougie(m,.095,.34,j)
def modele_ruche(m,r=.26,h=.55):
    rings=[(.006,r*.76),(.10,r),(.36,r*.88),(.67*h,r*.72),(h,r*.27)]
    # Volume stylise de ruche de paille et anneaux reliefs, non fonctionnel.
    for (a,ra),(b,rb) in zip(rings,rings[1:]):m.fut((0,a,0),(0,b,0),ra,rb,MIEL,BOIS,18)
    for j in range(9):
        y=h*(.04+j*.105);rr=r*(1-(y/h)**2*.71)
        cercle(m,(0,y,0),(1,0,0),(0,0,1),rr,.012,OR,BOIS,18)
    m.taille_douce((0,.12,r*.96),(.13,.13,.024),NOIR,BOIS,coupe=.019)
def rayons_ruches(m):
    for x in (-1.32,1.32):m.taille_douce((x,1.16,0),(.17,2.32,.81),BOISBRUN,BOIS,coupe=.027)
    m.bloc((0,1.15,-.37),(2.62,2.18,.06),BOISCLAIR,BOIS)
    for i,y in enumerate((.24,1.29,2.27)):
        m.taille_douce((0,y,0),(2.85,.10,.84),BOISCLAIR,BOIS,coupe=.021)
        if i==0:
            for j in range(4):
                with m.repere((j-1.5)*.60,y+.043,.015,.11*j):modele_ruche(m,.24,.57+.07*(j%2))
        elif i==1:
            for j in range(5):
                x=(j-2)*.51;m.taille_douce((x,y+.20,.02),(.45,.30,.62),LIN,BOIS,coupe=.03)
                for k in range(3):m.bloc((x+(k-1)*.12,y+.35,.02),(.018,.014,.57),OR,BOIS)
def etabli_moules(m):
    for x in (-1.09,1.09):
        for z in (-.39,.39):m.poutre((x,-.001,z),(x,.83,z),.15,BOISBRUN,BOIS)
    m.taille_douce((0,.87,0),(2.78,.17,1.17),BOISCLAIR,BOIS,coupe=.045)
    for j,x in enumerate((-.87,-.33,.23,.79)):
        n=8;r=.13+.022*(j%2);h=.39+.09*(j%3)
        with m.repere(0,-.007,0):
            m.fut((x,.961,-.13),(x,1.005,-.13),r*1.14,r*1.14,NOIR,FER,16)
            for i in range(n):
                a=i*tau/n;b=(i+1)*tau/n
                pt=lambda a,y,rr:(x+rr*cos(a),y,-.13+rr*sin(a))
                m.face([pt(a,1,r),pt(b,1,r),pt(b,1+h,r*.78),pt(a,1+h,r*.78)],OR,LAITON)
                m.face([pt(a,1+h,r*.78),pt(b,1+h,r*.78),pt(b,1+h,r*.78-.025),pt(a,1+h,r*.78-.025)],NOIR,FER)
            cercle(m,(x,1+h,-.13),(1,0,0),(0,0,1),r*.78,.018,NOIR,FER,12)
    for j in range(4):
        x=(j-1.5)*.57
        with m.repere(x,.954-(.006,.005,0)[j%3],.36,.19*j):bougie(m,.09,.19+j*.025,j)
    m.taille_douce((0,.31,0),(2.44,.10,.81),BOISBRUN,BOIS,coupe=.02)
    for j in range(3):m.taille_douce(((j-1)*.70,.52,0),(.62,.27,.68),CIRE[j],ÉMAIL,coupe=.035)
def atelier_matrice(m):
    for x in (-1.09,1.09):
        for z in (-.39,.39):m.poutre((x,-.001,z),(x,.83,z),.14,BOISBRUN,BOIS)
    m.taille_douce((0,.86,0),(2.76,.17,1.12),BOISCLAIR,BOIS,coupe=.045)
    for x in (-.74,.65):
        with m.repere(0,-.013,0):
            m.fut((x,.957,-.02),(x,1.20,-.02),.31,.35,OR,LAITON,20)
            cercle(m,(x,1.21,-.02),(1,0,0),(0,0,1),.35,.034,NOIR,FER,20)
            m.fut((x,1.18,-.02),(x,1.19,-.02),.29,.29,MIEL,ÉMAIL,20)
            for s in (-1,1):m.courbe([(x+s*.28,1.1,-.02),(x+s*.43,1.1,-.02),(x+s*.44,1.03,-.02),(x+s*.30,1.02,-.02)],.018,NOIR,FER,6)
    m.taille_douce((0,.964,.38),(.39,.04,.22),LIN,BOIS,coupe=.018)
    for j in range(5):m.poutre((-.17+j*.079,.994,.31),(-.17+j*.079,.994,.44),.017,OR,LAITON)
    m.bloc((0,.30,0),(2.42,.10,.84),BOISBRUN,BOIS)
    for j in range(4):m.taille_douce(((j-1.5)*.56,.48,.0),(.49,.26,.59),CIRE[j],ÉMAIL,coupe=.03)
def lit_miel(m):
    for x in (-.63,.63):
        for z in (-1.01,1.01):m.taille_douce((x,.39,z),(.14,.78,.14),BOISBRUN,BOIS,coupe=.029)
    m.taille_douce((0,.35,0),(1.49,.20,2.16),BOISBRUN,BOIS,coupe=.04)
    m.taille_douce((0,.53,0),(1.45,.20,2.11),LIN,ÉTOFFE,coupe=.065)
    m.taille_douce((0,.68,.26),(1.44,.16,1.46),MIEL,ÉTOFFE,coupe=.055)
    for j in range(6):
        z=-.33+j*.23
        for i in (-1,0,1):
            x=i*.34;m.face([(x-.11,.765,z),(x-.055,.765,z-.09),(x+.055,.765,z-.09),(x+.11,.765,z),(x+.055,.765,z+.09),(x-.055,.765,z+.09)],CREME,ÉTOFFE)
    for x in (-.30,.30):m.taille_douce((x,.66,-.59),(.54,.18,.40),CRAIE,ÉTOFFE,coupe=.068)
    m.taille_douce((0,.94,-1.03),(1.38,.64,.12),BOISCLAIR,BOIS,coupe=.04)
    for i in range(5):
        a=i*tau/5;m.boule(((i-2)*.21,.99,-.952),(.10,.10,.025),OR,BOIS,12,6)
def tapis_hex(m,x,y,z,w,l):
    m.taille_douce((x,y+.017,z),(w,.033,l),VERT,ÉTOFFE,coupe=.02)
    for s in (-1,1):m.bloc((x+s*(w*.5-.07),y+.037,z),(.042,.008,l-.09),LIN,ÉTOFFE)
    for j in range(8):
        for i in range(4):
            xx=x+(i-1.5)*w*.19;zz=z+(j-3.5)*l*.10;rr=.10
            m.face([(xx+rr*cos(q*tau/6),y+.040,zz+rr*sin(q*tau/6)) for q in range(6)],MIEL if j%2 else CREME,ÉTOFFE)
def vignette_mur(m):
    m.taille_douce((0,1.26,0),(1.63,1.47,.12),BOISBRUN,BOIS,coupe=.035)
    m.bloc((0,1.26,.072),(1.42,1.25,.04),VERT,BOIS)
    for j in range(3):
        for i in range(4):
            x=(i-1.5)*.30+(j%2)*.06;y=.94+j*.30
            cercle(m,(x,y,.11),(1,0,0),(0,1,0),.156,.027,OR,BOIS,6)
    m.boule((0,1.26,.145),(.13,.09,.06),MIEL,BOIS,12,6)
    # Three discreet wall spacers engage the measured stair flank at z=-5.03.
    for x,y in ((0,1.26),(-.50,.86),(.45,.86)):
        m.bloc((x,y,-.105),(.09,.09,.094),BOISBRUN,BOIS)
def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"d6cea9",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"c8bda0",VITRE)
class BaieMiel(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Chandellerie des abeilles","Porte de la chandellerie",SEUIL,DEHORS,ambiance="boutique",recul=1.47)
    d.plan.update(superpose=True,court="Chandellerie",largeur_entree=1.32,largeur_sortie=1.32,portee=3.1,accueil=1.26,eclairage={"fond":"c8be99","ambiant":"ddd2b1","energie":.26,"brume":"c2bc9e","densite":.002,"lueur":.34})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"ded1ad",.83),(1,H,U-.22,"c9c6a9",.76),(2,T,U-.20,"e1d4b8",.75)):
        sx=2.347888939/2.26;sz=8.077241446/10.24;fy=H/3.591
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,2.347888939,2.758495916,ferme=True,couleur=BOISBRUN,modele="PorteAbeilles"));continue
                typ="clos" if (i+11*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieMiel(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Miel{niveau}{int(j%2)}"+typ.title(),VERT))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,17.287111483,sx),ton=col,lambris=lambris,bois=BOISBRUN)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,17.287111483,sx),ton=col,lambris=lambris,bois=BOISBRUN)
        for s,j in ((-1,3),(1,1)):mur(d,s*B,(F+R)/2,R-F,ht,y=y,a=s*pi/2,baies=baies(j,2,8.077241446,sz),ton=col,lambris=lambris,bois=BOISBRUN)
    # Separate finish cap: no collision or original wall panel change.
    m=d.lot("Pans");low=T+U-.202;high=T+U-.147;ep=.244
    for z in (F,R):m.bloc((0,(low+high)*.5,z),(2*B+ep,high-low,ep),"e1d4b8",CHAUX)
    for x in (-B,B):m.bloc((x,(low+high)*.5,(F+R)*.5),(ep,high-low,R-F-ep),"e1d4b8",CHAUX)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("c0aa8c","b6ad93","c5b79e","aba68a"),module=(.67,.67),joindre=.008)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.56,3.56,-5.75,1.51),teinte=BOISBRUN,lames=("b8a47f","c4b391","b0a182","aa956d"),couvrir=False)
    galerie(d,adr,(3.25,-3.25,-1.63,1.51),teinte=BOISBRUN,lames=("b2a081","c4b391","b0a182","bbaa88"),bas_sol=H,face_rue=True)
    # Reposition only the four historical sconces on solid panels, their lights follow.
    for i,(dx,dy,z) in enumerate(((-1.,-.5,-7.233),(-.375,0,-7.233),(0,-.875,-.377),(0,.125,-.377))):
        pose=d.plan["series"]["SerieAppliqueEscalier_0"][i];dz=z-pose[2]
        pose[:3]=[pose[0]+dx,pose[1]+dy,z]
        light=d.plan["lumieres"][i];light[:3]=[light[0]+dx,light[1]+dy,light[2]+dz]
    for nom,x in (("montee",-4.496),("descente",4.426),("monteeHaut",4.186),("descenteHaut",-4.216)):d.plan["vues"][nom][0]=x
    d.plan["vues"]["descente"][2]=-5.65
    d.plan["stations"][1][1:3]=[4.426,-5.65]
    def meuble(n,xyz,a,f,dim,station):
        d.serie(n,xyz,a,f);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("RayonBougies",(-7.09,0,-2.62),-pi/2,rayon_bougies,(2.88,2.46,.79),("Bougies",-5.67,-2.62))
    meuble("RayonsRuches",(7.05,0,-2.55),pi/2,rayons_ruches,(2.89,2.33,.86),("Ruches decoratives",5.62,-2.55))
    meuble("TableChandeliers",(0,0,-2.79),0,table_chandeliers,(2.69,1.67,1.16),("Chandeliers",0,-1.50))
    meuble("CaisseCire",(-3.85,0,-2.53),0,caisse_cire,(2.01,.75,.70),("Cires",-3.85,-1.50))
    meuble("CaisseCire",(3.86,0,-2.54),0,caisse_cire,(2.01,.75,.70),("Teintes",3.86,-1.50))
    d.serie("VignetteMiel",(0.90,.72,-4.88),0,vignette_mur)
    m=d.lot("TapisVente");tapis_hex(m,-3.70,0,-2.50,2.42,2.49);tapis_hex(m,3.65,0,-2.50,2.35,2.49);tapis_hex(m,0,0,-2.79,3.15,1.73)
    meuble("EtabliMoules",(-5.71,H,-3.42),0,etabli_moules,(2.82,1.60,1.21),("Moules",-5.71,-2.29))
    meuble("AtelierMatrice",(5.71,H,-3.45),0,atelier_matrice,(2.80,1.26,1.16),("Cires colorees",5.71,-2.31))
    meuble("CaisseCire",(0,H,-3.78),0,caisse_cire,(2.01,.75,.70),("Echantillons",0,-2.85))
    meuble("RayonBougies",(-6.18,H,-6.38),0,rayon_bougies,(2.88,2.46,.79),("Reserve",-6.18,-5.15))
    meuble("RayonsRuches",(6.18,H,-6.38),0,rayons_ruches,(2.89,2.33,.86),("Boites",6.18,-5.15))
    tapis_hex(d.lot("TapisAtelier"),0,H,-3.77,2.72,1.48)
    meuble("LitMiel",(-5.63,T,-4.52),0,lit_miel,(1.52,1.29,2.19),("Logis",-4.18,-4.52))
    meuble("RayonsRuches",(7.01,T,-4.44),pi/2,rayons_ruches,(2.89,2.33,.86),("Rangements",5.62,-4.44))
    meuble("TableChandeliers",(0,T,-5.19),0,table_chandeliers,(2.69,1.67,1.16),("Finitions",0,-3.89))
    meuble("CaisseCire",(3.51,T,-5.46),0,caisse_cire,(2.01,.75,.70),("Coffres",3.51,-4.48))
    m=d.lot("TapisLogis");tapis_hex(m,-4.17,T,-4.52,1.35,2.61);tapis_hex(m,0,T,-5.19,3.18,1.79)
    for y,ceil,poses in ((0,H-.27,((-5.7,-2.55,1.42),(-3.9,-2.5,1.18),(0,-2.78,1.54),(3.86,-2.54,1.18),(5.62,-2.55,1.44))), (H,T-.27,((-5.71,-3.42,1.45),(5.71,-3.45,1.42),(0,-3.78,1.15))), (T,T+U-.25,((-4.6,-4.35,1.13),(0,-5.19,1.40),(5.5,-4.44,1.26)))):
        for x,z,e in poses:
            if y==T and x==0:x=.35
            suspension(d,x,z,ceil-.43,ceil+(.098 if y==T else 0),taille=.38,teinte="f8dfa8",niveau=e,rayon=4.8)
    for nom,pos,target,fov,level in (("entree",(0,1.67,-1.37),(-4.37,1.1,-2.65),68,0),("bougies",(-5.67,1.67,-2.62),(-7.09,1.35,-2.62),62,0),("ruches",(5.62,1.67,-2.55),(7.05,1.33,-2.55),62,0),("chandeliers",(0,1.67,-1.50),(0,1.24,-2.79),64,0),("cires",(-3.85,1.67,-1.50),(-3.85,.55,-2.53),61,0),("teintes",(3.86,1.67,-1.50),(3.86,.55,-2.54),61,0),("moules",(-5.71,H+1.67,-2.29),(-5.71,H+1.19,-3.42),62,1),("matrice",(5.71,H+1.67,-2.31),(5.71,H+1.12,-3.45),62,1),("echantillons",(0,H+1.67,-2.85),(0,H+.53,-3.78),61,1),("reserve",(-6.18,H+1.67,-5.15),(-6.18,H+1.32,-6.38),61,1),("boites",(6.18,H+1.67,-5.15),(6.18,H+1.31,-6.38),61,1),("logis",(-4.18,T+1.67,-4.52),(-5.63,T+.84,-4.52),61,1),("finitions",(0,T+1.67,-3.89),(0,T+1.22,-5.19),64,1),("rangements",(5.62,T+1.67,-4.44),(7.01,T+1.32,-4.44),61,1),("coffres",(3.51,T+1.67,-4.48),(3.51,T+.58,-5.46),61,1)):
        d.vue(nom,pos,target,fov,level)
    d.plan["parcours"]=[[0,-1.50],[-3.85,-1.50],[-5.67,-1.50],[-5.67,-2.62],[-5.67,-4.16],[-4.496,-4.16],[-4.496,-5.75],[-3.56,-5.75],[3.56,-5.75,H],[4.426,-5.65,H],[4.526,-4.60,H],[6.18,-5.15,H],[3.90,-4.72,H],[3.90,-3.05,H],[3.90,-2.45,H],[4.186,-2.45,H],[4.186,-1.63,H],[3.25,-1.63,H],[-3.25,-1.63,T],[-4.216,-1.63,T],[-4.216,-3.05,T],[-4.18,-4.52,T],[-2.15,-3.89,T],[0,-3.89,T],[3.51,-3.89,T],[3.51,-4.48,T],[5.62,-4.44,T],[5.62,-3.06,T],[2.5,-3.06,T],[-4.216,-3.06,T],[-4.216,-1.63,T],[-3.25,-1.63,T],[3.25,-1.63,H],[4.186,-1.63,H],[4.186,-2.31,H],[5.71,-2.31,H],[4.186,-2.31,H],[3.90,-2.45,H],[3.90,-3.05,H],[0,-2.85,H],[-3.35,-2.85,H],[-4.32,-2.29,H],[-5.71,-2.29,H],[-4.0,-2.29,H],[-3.4,-3.08,H],[-3.4,-4.58,H],[-6.18,-5.15,H],[-4.9,-4.65,H],[0,-4.65,H],[4.526,-4.60,H],[4.426,-5.65,H],[3.56,-5.75,H],[-3.56,-5.75],[-4.496,-5.75],[-4.496,-4.16],[-2.24,-4.16],[0,-4.16],[2.24,-4.16],[5.62,-4.16],[5.62,-2.55],[5.62,-1.50],[3.86,-1.50],[0,-1.26]]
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
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,5.8,5.0),12.8,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
