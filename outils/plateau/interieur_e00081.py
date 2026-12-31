"""E00081 : chapellerie et logis, invention non canonique."""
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
CLE="e00081";SCENE="E00081";ID=100081
H=4.792118061;U=3.697218350;B=6.01;F=-8.32;R=-.19
SEUIL=(2744.234512634,1237.284445190);DEHORS=(.376385972,-.926462951)
NOIX="715643";BEECH="bc9b70";RUST="a75e42";GREEN="617c63";LILAC="796d8a";GOLD="c4a161";IVORY="e0d1b3";FELT="58656f";LEATHER="855a4e";ASH="a18e76"
PALETTE=(RUST,GREEN,LILAC,FELT,LEATHER)
def chapeau(m,k=0):
    # Trois familles de silhouettes, sans personnage ni reproduction d'un accessoire connu.
    col=PALETTE[k%5];n=28
    if k%3==0:
        r=.29;R=.43
        for i in range(n):
            a=i*tau/n;b=(i+1)*tau/n
            ya=.055+.026*sin(a)**2;yb=.055+.026*sin(b)**2
            m.face([(r*cos(a),.067,r*sin(a)),(R*cos(a),ya,R*.85*sin(a)),(R*cos(b),yb,R*.85*sin(b)),(r*cos(b),.067,r*sin(b))],col,ÉTOFFE)
            m.face([(r*cos(a),.052,r*sin(a)),(r*cos(b),.052,r*sin(b)),(R*cos(b),yb-.02,R*.85*sin(b)),(R*cos(a),ya-.02,R*.85*sin(a))],col,ÉTOFFE)
            m.face([(R*cos(a),ya,R*.85*sin(a)),(R*cos(b),yb,R*.85*sin(b)),(R*cos(b),yb-.02,R*.85*sin(b)),(R*cos(a),ya-.02,R*.85*sin(a))],col,ÉTOFFE)
        m.fut((0,.055,0),(0,.31,0),.285,.23,col,ÉTOFFE,28)
        m.boule((0,.31,0),(.23,.095,.23),col,ÉTOFFE,22,8)
        m.fut((0,.087,0),(0,.156,0),.289,.274,IVORY if k%2 else LEATHER,ÉTOFFE,28)
        m.taille_douce((0,.125,.276),(.11,.072,.020),GOLD,LAITON,coupe=.012)
    elif k%3==1:
        # Coiffe souple plus basse, huit pans rassemblés, visière courte.
        for j in range(8):
            a=j*tau/8;b=(j+1)*tau/8
            for i in range(6):
                aa=a+(b-a)*i/6;bb=a+(b-a)*(i+1)/6
                m.face([(.30*cos(aa),.04,.27*sin(aa)),(.30*cos(bb),.04,.27*sin(bb)),(.25*cos(bb),.167,.22*sin(bb)),(.25*cos(aa),.167,.22*sin(aa))],col,ÉTOFFE)
                m.face([(.25*cos(aa),.167,.22*sin(aa)),(.25*cos(bb),.167,.22*sin(bb)),(0,.27,0)],col,ÉTOFFE)
            m.courbe([(.30*cos(a),.045,.27*sin(a)),(.25*cos(a),.167,.22*sin(a)),(0,.271,0)],.008,GOLD if k%2 else IVORY,ÉTOFFE,6)
        for i in range(16):
            a=.11+i*(pi-.22)/16;b=.11+(i+1)*(pi-.22)/16
            m.face([(.27*cos(a),.045,.25*sin(a)),(.37*cos(a),.029,.44*sin(a)),(.37*cos(b),.029,.44*sin(b)),(.27*cos(b),.045,.25*sin(b))],col,ÉTOFFE)
        m.boule((0,.273,0),(.031,.020,.031),GOLD,ÉTOFFE,10,5)
    else:
        # Bonnet conique arrondi, revers épais et bandeaux tissés
        m.fut((0,.04,0),(0,.24,0),.28,.235,col,ÉTOFFE,24)
        m.boule((0,.25,0),(.235,.16,.235),col,ÉTOFFE,20,10)
        m.fut((0,.035,0),(0,.11,0),.294,.282,IVORY,ÉTOFFE,24)
        for j in range(16):
            a=j*tau/16;m.poutre((.28*cos(a),.111,.28*sin(a)),(.24*cos(a+.07),.215,.24*sin(a+.07)),.009,IVORY,ÉTOFFE)
        m.boule((0,.408,0),(.052,.047,.052),GOLD,ÉTOFFE,10,5)
def forme(m,k=0):
    m.fut((0,0,0),(0,.035,0),.24,.24,NOIX,BOIS,24)
    m.fut((0,.035,0),(0,.12,0),.07,.08,BEECH,BOIS,20)
    m.fut((0,.12,0),(0,.29,0),.228,.191,BEECH,BOIS,24)
    m.boule((0,.29,0),(.191,.11,.191),BEECH,BOIS,20,8)
    for i in range(3):cercle(m,(0,.14+i*.055,0),(1,0,0),(0,0,1),.223-i*.015,.006,NOIX,BOIS,24)
def vitrine_chapeaux(m):
    # Trois plateaux, six silhouettes propres et supports en bois.
    for x in (-1.24,1.24):
        m.taille_douce((x,1.40,0),(.15,2.80,.70),NOIX,BOIS,coupe=.043)
        m.taille_douce((x,.13,0),(.24,.23,.78),BEECH,BOIS,coupe=.028)
    m.bloc((0,1.40,-.31),(2.43,2.68,.06),FELT,BOIS)
    for row,y in enumerate((.20,.95,1.76,2.69)):
        m.taille_douce((0,y,0),(2.65,.12,.77),BEECH,BOIS,coupe=.041)
        if row<3:
            for i,x in enumerate((-.83,0,.83)):
                m.fut((x,y+.065,0),(x,y+.11,0),.21,.23,NOIX,BOIS,22)
                m.fut((x,y+.12,0),(x,y+.20,0),.07,.07,NOIX,BOIS,14)
                with m.repere(x,y+.20,0,.12*(i-row)):chapeau(m,(i+row*2)%6)
    for i in range(7):m.disque((i-3)*.33,2.68,.40,.038,GOLD,LAITON,12,.019)
def panier_bandeaux(m):
    for x in (-1.07,1.07):
        m.taille_douce((x,1.16,0),(.13,2.32,.68),NOIX,BOIS,coupe=.029)
    m.bloc((0,1.17,-.30),(2.08,2.25,.06),RUST,BOIS)
    for j,y in enumerate((.14,.72,1.31,1.89,2.28)):
        m.taille_douce((0,y,0),(2.22,.11,.71),BEECH,BOIS,coupe=.025)
        if j<4:
            for i,x in enumerate((-.68,0,.68)):
                if j%2==0:
                    m.taille_douce((x,y+.20,0),(.59,.28,.49),LEATHER,BOIS,coupe=.036)
                    m.taille_douce((x,y+.35,0),(.62,.07,.53),NOIX,BOIS,coupe=.026)
                    m.disque(x,y+.20,.257,.033,GOLD,LAITON,10,.013)
                else:
                    for k in range(3):
                        with m.repere(x,y+.09+k*.06,.02,.1*k):
                            m.courbe([(.20*cos(a*tau/24),0,.19*sin(a*tau/24)) for a in range(25)],.042,PALETTE[(k+i)%5],ÉTOFFE,8)
                            m.taille_douce((0,.005,.19),(.072,.06,.025),GOLD,LAITON,coupe=.012)
def etabli_formes(m):
    for x in (-1.16,1.16):
        for z in (-.41,.41):m.poutre((x,.025,z),(x*.95,.83,z),.14,NOIX,BOIS)
    m.taille_douce((0,.86,0),(2.65,.19,1.24),BEECH,BOIS,coupe=.046)
    m.bloc((0,.34,0),(2.34,.10,.90),NOIX,BOIS)
    for i,x in enumerate((-.87,-.25,.47)):
        with m.repere(x,.96,-.12):forme(m,i)
    m.taille_douce((.82,.972,.31),(.74,.035,.43),LEATHER,ÉTOFFE,coupe=.017)
    for i in range(7):m.poutre((.54+i*.08,.995,.19),(.54+i*.08,.995,.35),.007,IVORY,ÉTOFFE)
    for x in (-.56,.54):
        with m.repere(x,.40,0):forme(m,0)
def comptoir_essayage(m):
    # Socle ovoïde, miroir simulé par verre mat et cadre, porte-chapeau.
    for x in (-.57,.57):
        for z in (-.30,.30):m.poutre((x,.025,z),(x,.74,z),.12,NOIX,BOIS)
    m.taille_douce((0,.78,0),(1.54,.18,.91),BEECH,BOIS,coupe=.055)
    m.taille_douce((0,.90,-.20),(1.05,.06,.30),NOIX,BOIS,coupe=.024)
    cercle(m,(0,1.46,-.20),(1,0,0),(0,1,0),.49,.056,BEECH,BOIS,32)
    for i in range(32):
        a=i*tau/32;b=(i+1)*tau/32
        m.face([(0,1.46,-.173),(.45*cos(a),1.46+.45*sin(a),-.173),(.45*cos(b),1.46+.45*sin(b),-.173)],"b3c5bf",VITRE)
    m.poutre((0,.91,-.20),(0,1.02,-.20),.11,NOIX,BOIS)
    with m.repere(.47,.88,.18):chapeau(m,2)
def panneau_formes(m):
    m.taille_douce((0,1.26,0),(2.29,1.74,.11),NOIX,BOIS,coupe=.033)
    m.bloc((0,1.26,.072),(2.08,1.53,.036),BEECH,BOIS)
    for i in range(3):
        x=(i-1)*.65;m.taille_douce((x,1.52,.092),(.56,.76,.020),IVORY,BOIS,coupe=.019)
        cercle(m,(x,1.57,.118),(1,0,0),(0,1,0),.21,.013,FELT,BOIS,20)
        m.poutre((x-.22,1.40,.12),(x+.22,1.40,.12),.016,RUST,BOIS)
        for j in range(3):m.bloc((x,1.15+j*.045,.120),(.33,.009,.012),ASH,BOIS)
    for i in range(5):m.taille_douce(((i-2)*.37,.64,.105),(.30,.20,.034),PALETTE[i],ÉTOFFE,coupe=.025)
def chaise_essayage(m):
    for x in (-.31,.31):
        for z in (-.30,.30):m.poutre((x,.03,z),(x,.46,z),.09,NOIX,BOIS)
        m.poutre((x,.46,-.30),(x,.99,-.31),.075,NOIX,BOIS)
    m.taille_douce((0,.52,0),(.77,.15,.78),LILAC,ÉTOFFE,coupe=.062)
    m.taille_douce((0,.85,-.29),(.74,.33,.13),RUST,ÉTOFFE,coupe=.047)
    for i in range(3):m.bloc(((i-1)*.23,.85,-.218),(.02,.24,.009),GOLD,ÉTOFFE)
def coffre_prive(m):
    m.taille_douce((0,.33,0),(1.24,.65,.71),NOIX,BOIS,coupe=.037)
    m.taille_douce((0,.69,0),(1.30,.10,.76),BEECH,BOIS,coupe=.039)
    for x in (-.43,.43):m.bloc((x,.34,.367),(.075,.62,.026),LEATHER,ÉTOFFE)
    for j in range(3):m.taille_douce((0,.77+j*.072,0),(.65,.069,.48),IVORY if j%2 else LILAC,ÉTOFFE,coupe=.025)
    m.disque(0,.38,.391,.047,GOLD,LAITON,12,.018)
def lit_chapelier(m):
    for x in (-.65,.65):
        for z in (-.98,.98):m.taille_douce((x,.39,z),(.14,.78,.14),NOIX,BOIS,coupe=.036)
    m.taille_douce((0,.37,0),(1.48,.20,2.15),NOIX,BOIS,coupe=.045)
    m.taille_douce((0,.56,0),(1.44,.21,2.09),IVORY,ÉTOFFE,coupe=.064)
    m.taille_douce((0,.72,.24),(1.43,.16,1.49),LILAC,ÉTOFFE,coupe=.055)
    for i in range(6):
        z=-.34+i*.25;m.face([(-.62,.805,z),(.62,.805,z),(0,.805,z+.13)],GOLD if i%2 else IVORY,ÉTOFFE)
    for x in (-.33,.33):m.taille_douce((x,.71,-.60),(.54,.18,.40),IVORY,ÉTOFFE,coupe=.063)
    m.taille_douce((0,.97,-1.03),(1.38,.67,.13),NOIX,BOIS,coupe=.038)
def chevet(m):
    for x in (-.27,.27):
        for z in (-.27,.27):m.poutre((x,.025,z),(x,.57,z),.084,NOIX,BOIS)
    m.taille_douce((0,.48,0),(.72,.24,.66),BEECH,BOIS,coupe=.029)
    m.taille_douce((0,.65,0),(.80,.12,.73),NOIX,BOIS,coupe=.039)
    m.disque(0,.48,.347,.035,GOLD,LAITON,12,.02)
    m.fut((-.18,.72,0),(-.18,.79,0),.12,.13,NOIX,BOIS,16)
    m.poutre((-.18,.79,0),(-.18,1.08,0),.038,GOLD,LAITON)
    m.fut((-.18,1.08,0),(-.18,1.31,0),.16,.11,IVORY,ÉTOFFE,18)
    cercle(m,(-.18,1.08,0),(1,0,0),(0,0,1),.16,.013,GOLD,ÉTOFFE,18)
    m.taille_douce((.18,.75,.03),(.28,.055,.22),RUST,BOIS,coupe=.018)
def table_pause(m):
    for x in (-.44,.44):
        for z in (-.29,.29):m.poutre((x,.03,z),(x,.72,z),.10,NOIX,BOIS)
    m.taille_douce((0,.77,0),(1.16,.16,.86),BEECH,BOIS,coupe=.049)
    m.taille_douce((0,.86,0),(.70,.022,.79),RUST,ÉTOFFE,coupe=.021)
    for x in (-.28,.28):
        m.fut((x,.87,0),(x,.897,0),.12,.14,IVORY,GRÈS,16)
        m.fut((x,.897,0),(x,.99,0),.058,.064,GREEN,GRÈS,14)
def tapis(m,x,y,z,w,l,col):
    m.taille_douce((x,y+.015,z),(w,.029,l),col,ÉTOFFE,coupe=.024)
    for i in range(5):
        zz=z+(i-2)*l*.18;m.bloc((x,y+.034,zz),(w*.92,.012,.05),GOLD,ÉTOFFE)
def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"d4c6bc",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"c3b4ba",VITRE)
class BaieChapeau(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def reserve_feutres(m):
    # Stockage privé de matières premières : tiroirs bas, rouleaux, formes empilées.
    for x in (-1.07,1.07):m.taille_douce((x,1.16,0),(.13,2.32,.68),NOIX,BOIS,coupe=.029)
    m.bloc((0,1.17,-.30),(2.08,2.25,.06),FELT,BOIS)
    for i,x in enumerate((-.68,0,.68)):
        m.taille_douce((x,.31,.32),(.62,.27,.055),BEECH,BOIS,coupe=.021)
        m.disque(x,.31,.36,.038,GOLD,LAITON,10,.018)
    for y in (.16,.54,1.13,1.76,2.28):m.taille_douce((0,y,0),(2.22,.11,.71),BEECH,BOIS,coupe=.025)
    for i,x in enumerate((-.76,-.38,0,.38,.76)):
        m.fut((x,.60,0),(x,1.05,0),.145,.145,PALETTE[i],ÉTOFFE,18)
        for y in (.66,1.0):cercle(m,(x,y,0),(1,0,0),(0,0,1),.145,.014,IVORY,ÉTOFFE,18)
    for i,x in enumerate((-.68,0,.68)):
        for j in range(3):m.taille_douce((x,1.21+j*.1,.02),(.58,.095,.46),PALETTE[(i+j)%5],ÉTOFFE,coupe=.028)
        with m.repere(x,1.82,0):forme(m,i)
def atelier_bandes(m):
    for x in (-1.16,1.16):
        for z in (-.41,.41):m.poutre((x,.025,z),(x*.95,.83,z),.14,NOIX,BOIS)
    m.taille_douce((0,.86,0),(2.65,.19,1.24),BEECH,BOIS,coupe=.046)
    m.taille_douce((-.37,.967,-.02),(1.54,.035,.92),GREEN,ÉTOFFE,coupe=.030)
    for i in range(6):
        x=-.90+i*.22;m.taille_douce((x,1.00,.24),(.15,.024,.52),PALETTE[i%5],ÉTOFFE,coupe=.011)
        m.poutre((x-.06,1.02,.08),(x+.06,1.02,.08),.006,IVORY,ÉTOFFE)
    with m.repere(.92,.97,-.19):forme(m,2)
    with m.repere(.92,1.11,-.19):chapeau(m,2)
    for j in range(3):
        x=.50+j*.24;m.fut((x,.968,.31),(x,1.10,.31),.042,.042,PALETTE[j],ÉTOFFE,14)
    m.bloc((0,.34,0),(2.34,.10,.90),NOIX,BOIS)
    for i,x in enumerate((-.65,.0,.65)):
        m.taille_douce((x,.48,0),(.57,.17,.59),PALETTE[i],ÉTOFFE,coupe=.033)
def construire():
    d=Interieur(ID,"Chapellerie des trois saisons","Porte du chapelier",SEUIL,DEHORS,ambiance="boutique",recul=1.41)
    d.plan.update(superpose=True,court="Chapellerie",largeur_entree=1.10,largeur_sortie=1.10,portee=2.65,accueil=1.25,eclairage={"fond":"c9b8ad","ambiant":"e0cbbb","energie":.29,"brume":"c6b8af","densite":.002,"lueur":.32})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"dccab8",.86),(1,H,U-.19,"d2c3bd",.76)):
        sx=1.781633367/2.26;sz=9.057103228/10.24;fy=H/4.031
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,1.781633367,3.259733992,ferme=True,couleur="a13d39",modele="PorteChapeau"));continue
                typ="clos" if (i+10*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieChapeau(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Chapeau{niveau}{int(j%2)}"+typ.title(),NOIX))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,13.117866918,sx),ton=col,lambris=lambris,bois=NOIX)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,13.117866918,sx),ton=col,lambris=lambris,bois=NOIX)
        for s,j in ((-1,3),(1,1)):mur(d,s*B,(F+R)/2,R-F,ht,y=y,a=s*pi/2,baies=baies(j,2,9.057103228,sz),ton=col,lambris=lambris,bois=NOIX)
    sol(d,-B,B,F,R,mat=BOIS,teintes=("a98d72","ba9f81","aa947e","b6a08b"),module=(1.61,.39),joindre=.009)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-4.15,4.15,-6.84,1.48),teinte=NOIX,lames=("ad997e","bfab8c","a9957b","bea486"))
    def meuble(n,xyz,a,f,dim,station):
        d.serie(n,xyz,a,f);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("VitrineChapeaux",(-4.85,0,-2.62),-pi/2,vitrine_chapeaux,(2.70,2.83,.81),("Chapeaux",-3.52,-2.62))
    meuble("PanierBandeaux",(4.85,0,-2.62),pi/2,panier_bandeaux,(2.27,2.35,.76),("Rubans",3.52,-2.62))
    meuble("EtabliFormes",(-.80,0,-3.04),0,etabli_formes,(2.72,1.42,1.28),("Patrons",-.80,-1.91))
    meuble("ComptoirEssayage",(2.83,0,-4.43),-.8,comptoir_essayage,(1.66,2.01,1.50),("Miroir",1.56,-4.43))
    meuble("ChaiseEssayage",(4.70,0,-.82),0,chaise_essayage,(.81,1.04,.81),("Attente",3.56,-.82))
    d.serie("PanneauFormes",(-.84,.12,-6.00),0,panneau_formes)
    m=d.lot("TapisVente");tapis(m,0,0,-2.88,2.93,2.16,RUST);tapis(m,2.66,0,-4.44,1.55,1.58,LILAC)
    meuble("ReserveFeutres",(-4.83,H,-2.72),-pi/2,reserve_feutres,(2.27,2.35,.76),("Réserve",-3.51,-2.72))
    meuble("AtelierBandes",(-1.04,H,-3.25),0,atelier_bandes,(2.72,1.42,1.28),("Garnitures",-1.04,-2.10))
    meuble("LitChapelier",(3.96,H,-2.85),0,lit_chapelier,(1.52,1.32,2.19),("Logis",2.72,-2.85))
    meuble("Chevet",(5.21,H,-3.73),0,chevet,(.84,1.35,.77),("Chevet",5.21,-2.30))
    meuble("CoffrePrive",(-4.85,H,-1.10),0,coffre_prive,(1.34,.95,.79),("Linge",-3.55,-1.10))
    meuble("TablePause",(1.73,H,-4.78),0,table_pause,(1.20,1.02,.90),("Pause",1.73,-3.72))
    meuble("ChaiseEssayage",(-.70,H,-4.88),0,chaise_essayage,(.81,1.04,.81),("Assise",-.70,-5.68))
    m=d.lot("TapisHaut");tapis(m,3.0,H,-2.85,1.07,2.44,LILAC);tapis(m,1.0,H,-4.65,2.24,1.72,RUST)
    for y,ceil,poses in ((0,H-.27,((-4.03,-2.62,1.45),(3.75,-2.62,1.43),(-.80,-3.04,1.60),(2.83,-4.43,1.40),(-1.95,-5.27,1.22))), (H,H+U-.25,((-4.02,-2.72,1.4),(-1.04,-3.25,1.58),(3.96,-2.85,1.15),(1.73,-4.78,1.27),(-4.85,-1.10,1.13)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.52,ceil,taille=.38,teinte="f4dfc1",niveau=e,rayon=4.9)
    for n,pos,target,fov,level in (("entree",(0,1.67,-1.4),(-4,1.5,-2.62),68,0),("chapeaux",(-3.52,1.67,-2.62),(-4.85,1.45,-2.62),62,0),("rubans",(3.52,1.67,-2.62),(4.85,1.32,-2.62),61,0),("patrons",(-.8,1.67,-1.91),(-.8,1.13,-3.04),62,0),("miroir",(1.56,1.67,-4.43),(2.83,1.38,-4.43),63,0),("attente",(3.56,1.67,-.82),(4.70,.80,-.82),61,0),("panneau",(-.84,1.67,-4.92),(-.84,1.38,-6.00),64,0),("reserve",(-3.51,H+1.67,-2.72),(-4.83,H+1.28,-2.72),61,1),("formes",(-1.04,H+1.67,-2.10),(-1.04,H+1.14,-3.25),62,1),("logis",(2.72,H+1.67,-2.85),(3.96,H+.83,-2.85),64,1),("chevet",(5.21,H+1.67,-2.30),(5.21,H+.66,-3.37),62,1),("linge",(-3.55,H+1.67,-1.10),(-4.85,H+.82,-1.10),62,1),("pause",(1.73,H+1.67,-3.72),(1.73,H+.83,-4.78),62,1)):
        d.vue(n,pos,target,fov,level)
    d.plan["vues"]["montee"][0]=-5.086;d.plan["vues"]["descente"][0]=5.116
    d.plan["parcours"]=[[0,-1.91],[-3.52,-1.91],[-3.52,-2.62],[-3.52,-3.85],[-3.52,-5.67],[-5.086,-5.67],[-5.086,-6.84],[-4.15,-6.84],[4.15,-6.84,H],[5.116,-6.84,H],[5.116,-5.75,H],[2.72,-5.75,H],[2.72,-2.85,H],[2.72,-1.70,H],[-1.04,-1.70,H],[-1.04,-2.10,H],[-1.04,-1.70,H],[-3.51,-1.70,H],[-3.51,-2.72,H],[-3.51,-1.70,H],[-1.04,-1.70,H],[2.72,-1.70,H],[2.72,-3.72,H],[1.73,-3.72,H],[2.72,-3.72,H],[2.72,-5.68,H],[-.70,-5.68,H],[2.72,-5.68,H],[2.72,-5.75,H],[5.116,-5.75,H],[5.116,-6.84,H],[4.15,-6.84,H],[-4.15,-6.84],[-5.086,-6.84],[-5.086,-5.67],[-3.52,-5.67],[-3.52,-4.92],[-.84,-4.92],[1.56,-4.43],[1.56,-2.62],[3.52,-2.62],[3.52,-1.91],[0,-1.25]]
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
