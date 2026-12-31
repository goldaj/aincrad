"""R1217 - Savonnerie des vergers. Invention non canonique.
Savons sculptes, estampes, rayons et bassines decoratives; atelier et logis.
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
CLE="r1217";SCENE="R1217";ID=201217
H=5.214098285;U=4.022784834;B=5.36;F=-7.55;R=-.19
SEUIL=(3195.341267700,2527.516075439);DEHORS=(-.707107118,-.707106445)
CHENE="aa9675";BRUN="745d45";CREME="dbd2b3";LIN="c6bda1";OLIVE="8ba078";VERT="657c61";TERRE="b67860";SAUMON="cb9a83";JAUNE="d3b86e";LAIT="b5a16d";NOIR="4e534b"
COULEURS=(CREME,OLIVE,SAUMON,JAUNE,TERRE)
def savon(m,w=.18,d=.13,h=.065,kind=0):
    col=COULEURS[kind%5]
    if kind%3==0:
        m.taille_douce((0,h*.5,0),(w,h,d),col,ÉMAIL,coupe=min(.022,h*.27))
        # Feuille en estampille peu profonde, pas impression de texte.
        pts=[(-w*.26,h+.003,0),(-w*.04,h+.008,-d*.20),(w*.23,h+.005,0),(w*.04,h+.008,d*.20)]
        m.face(pts,CREME if kind%5 else VERT,ÉMAIL)
        m.poutre((-w*.21,h+.010,0),(w*.20,h+.010,0),.006,VERT,ÉMAIL)
    elif kind%3==1:
        m.fut((0,.005,0),(0,h,0),d*.48,d*.47,col,ÉMAIL,18)
        cercle(m,(0,h+.006,0),(1,0,0),(0,0,1),d*.31,.007,CREME,ÉMAIL,18)
        for i in range(5):
            a=i*tau/5;m.face([(0,h+.007,0),(d*.23*cos(a-.18),h+.007,d*.23*sin(a-.18)),(d*.30*cos(a),h+.007,d*.30*sin(a)),(d*.23*cos(a+.18),h+.007,d*.23*sin(a+.18))],VERT,ÉMAIL)
    else:
        m.taille_douce((0,h*.5,0),(w,h,d),col,ÉMAIL,coupe=min(.025,h*.31))
        for i in range(3):m.bloc(((i-1)*w*.22,h+.003,0),(.016,.006,d*.76),CREME,ÉMAIL)
def panier_savons(m):
    m.taille_douce((0,.052,0),(.66,.10,.46),BRUN,BOIS,coupe=.035)
    for x in (-.31,.31):m.taille_douce((x,.16,0),(.04,.21,.45),CHENE,BOIS,coupe=.013)
    for z in (-.21,.21):m.taille_douce((0,.16,z),(.64,.21,.04),CHENE,BOIS,coupe=.013)
    for y in (.11,.18,.24):
        for s in (-1,1):m.poutre((-.31,y,s*.22),(.31,y,s*.22),.018,BRUN,BOIS)
    for j in range(3):
        for i in range(2):
            with m.repere((j-1)*.19,.12,(i-.5)*.16,.11*(j-i)):savon(m,.15,.13,.071,j+i)
def rayon_savons(m):
    for x in (-1.24,1.24):
        m.taille_douce((x,1.57,0),(.17,3.14,.76),CHENE,BOIS,coupe=.031)
        m.taille_douce((x,.16,0),(.27,.29,.80),BRUN,BOIS,coupe=.03)
    m.bloc((0,1.58,-.34),(2.45,3.0,.07),VERT,BOIS)
    for row,y in enumerate((.22,.92,1.64,2.38,3.08)):
        m.taille_douce((0,y,0),(2.68,.105,.76),CHENE,BOIS,coupe=.03)
        m.bloc((0,y-.045,.385),(2.66,.052,.034),BRUN,BOIS)
        if row<4:
            for i in range(3):
                x=(i-1)*.83
                with m.repere(x,y+.059,0,.10*(i-row)):panier_savons(m)
    for i in range(7):m.disque((i-3)*.33,3.05,.402,.032,LAIT,LAITON,12,.018)
def table_vitrine(m):
    for x in (-.89,.89):
        for z in (-.39,.39):m.poutre((x,.025,z),(x*.95,.83,z),.14,BRUN,BOIS)
        m.poutre((x,.26,-.43),(x,.26,.43),.10,CHENE,BOIS)
    m.taille_douce((0,.86,0),(2.28,.17,1.08),CHENE,BOIS,coupe=.075)
    m.taille_douce((0,.954,0),(2.13,.027,.93),LIN,ÉTOFFE,coupe=.06)
    for i,x in enumerate((-.69,0,.69)):
        with m.repere(x,.975,-.09,.16*i):panier_savons(m)
    for i,x in enumerate((-.64,0,.64)):
        m.taille_douce((x,.988,.35),(.34,.046,.16),CREME,BOIS,coupe=.018)
        m.disque(x,1.014,.425,.025,LAIT,LAITON,10,.011)
    m.bloc((0,.30,0),(1.98,.11,.78),BRUN,BOIS)
    for i in range(3):
        with m.repere((i-1)*.64,.36,0,.08*i):savon(m,.44,.49,.16,i)
def pot_fleurs(m):
    m.fut((0,.015,0),(0,.14,0),.14,.20,TERRE,GRÈS,20)
    m.fut((0,.14,0),(0,.39,0),.20,.17,TERRE,GRÈS,20)
    cercle(m,(0,.39,0),(1,0,0),(0,0,1),.17,.019,BRUN,ÉMAIL,20)
    for j in range(7):
        a=j*2.399963;x=.22*cos(a);z=.22*sin(a);y=.64+.09*(j%3)
        m.poutre((0,.37,0),(x,y,z),.023,VERT,BOIS)
        for i in range(2):
            xx=x*.5*(i+1);zz=z*.5*(i+1);yy=.37+(y-.37)*.5*(i+1)
            m.face([(xx,yy,zz),(xx+.12*cos(a+.75),yy+.06,zz+.12*sin(a+.75)),(xx+.23*cos(a),yy+.025,zz+.23*sin(a)),(xx+.12*cos(a-.75),yy+.06,zz+.12*sin(a-.75))],OLIVE,ÉMAIL)
        m.boule((x,y,z),(.049,.04,.049),JAUNE,ÉMAIL,10,5)
def bassine(m,r=.34):
    n=22
    rings=[(.015,r*.53),(.075,r*.78),(.20,r*.94),(.32,r)]
    P=lambda i,y,rr:(rr*cos(i*tau/n),y,rr*sin(i*tau/n))
    for (y,r0),(yy,r1) in zip(rings,rings[1:]):
        for i in range(n):
            m.face([P(i,y,r0),P(i+1,y,r0),P(i+1,yy,r1),P(i,yy,r1)],TERRE,ÉMAIL)
            m.face([P(i,yy,r1-.029),P(i+1,yy,r1-.029),P(i+1,y,r0-.029),P(i,y,r0-.029)],CREME,ÉMAIL)
    cercle(m,(0,.32,0),(1,0,0),(0,0,1),r,.019,CREME,ÉMAIL,22)
    m.fut((0,.03,0),(0,.065,0),r*.48,r*.57,CREME,ÉMAIL,18)
def bassin_table(m):
    for x in (-.77,.77):
        for z in (-.35,.35):m.poutre((x,.025,z),(x,.79,z),.14,BRUN,BOIS)
    m.taille_douce((0,.80,0),(1.98,.16,1.03),CHENE,BOIS,coupe=.055)
    with m.repere(-.48,.89,-.06):bassine(m,.32)
    with m.repere(.47,.89,.06):pot_fleurs(m)
    for i in range(3):
        with m.repere(-.35+i*.27,.90,.37,.11*i):savon(m,.17,.13,.085,i)
    m.bloc((0,.30,0),(1.73,.11,.75),BRUN,BOIS)
    m.taille_douce((0,.49,0),(1.12,.25,.59),LIN,ÉTOFFE,coupe=.04)
def etabli_estampes(m):
    for x in (-1.05,1.05):
        for z in (-.39,.39):m.poutre((x,.025,z),(x,.83,z),.14,BRUN,BOIS)
    m.taille_douce((0,.86,0),(2.67,.17,1.18),CHENE,BOIS,coupe=.046)
    for j,x in enumerate((-.76,-.22,.31,.85)):
        m.taille_douce((x,1.055,-.19),(.40,.20,.53),BRUN,BOIS,coupe=.035)
        m.taille_douce((x,1.158,-.19),(.32,.08,.42),CREME,BOIS,coupe=.02)
        for i in range(3):m.bloc((x+(i-1)*.09,1.2,-.19),(.024,.012,.27),VERT,BOIS)
        with m.repere(x,.956,.31,.11*j):savon(m,.27,.25,.11,j)
    m.bloc((0,.32,0),(2.34,.10,.82),BRUN,BOIS)
    for x in (-.72,0,.72):m.taille_douce((x,.48,0),(.64,.22,.64),LIN,BOIS,coupe=.035)
def sechoir_savons(m):
    for x in (-1.0,1.0):
        for z in (-.37,.37):m.poutre((x,.025,z),(x,2.64,z),.12,BRUN,BOIS)
    for row,y in enumerate((.36,.98,1.59,2.20)):
        for s in (-1,1):m.poutre((-1.06,y,s*.39),(1.06,y,s*.39),.11,CHENE,BOIS)
        for j in range(8):
            x=(j-3.5)*.27;m.poutre((x,y,-.39),(x,y,.39),.072,CHENE,BOIS)
        for j in range(6):
            x=(j-2.5)*.31
            for i in range(2):
                with m.repere(x,y+.055,(i-.5)*.28,.09*(i+j)):savon(m,.23,.17,.084,row+j+i)
def lit_verger(m):
    for x in (-.64,.64):
        for z in (-1.00,1.00):m.taille_douce((x,.39,z),(.14,.78,.14),BRUN,BOIS,coupe=.027)
    m.taille_douce((0,.35,0),(1.50,.20,2.17),BRUN,BOIS,coupe=.039)
    m.taille_douce((0,.53,0),(1.45,.20,2.11),LIN,ÉTOFFE,coupe=.065)
    m.taille_douce((0,.67,.26),(1.47,.16,1.48),OLIVE,ÉTOFFE,coupe=.056)
    for j in range(7):
        for i in range(3):
            x=(i-1)*.33;z=-.34+j*.20;m.face([(x-.12,.755,z),(x,.755,z-.075),(x+.12,.755,z),(x,.755,z+.075)],CREME,ÉTOFFE)
    for x in (-.30,.30):m.taille_douce((x,.66,-.59),(.55,.18,.40),CREME,ÉTOFFE,coupe=.067)
    m.taille_douce((0,.94,-1.03),(1.40,.64,.12),CHENE,BOIS,coupe=.04)
    for j in range(5):m.taille_douce(((j-2)*.24,.98,-.958),(.17,.37,.025),VERT,BOIS,coupe=.021)
def panneau_verger(m):
    m.taille_douce((0,1.38,0),(1.53,2.0,.13),BRUN,BOIS,coupe=.045)
    m.bloc((0,1.38,.078),(1.36,1.77,.04),LIN,BOIS)
    m.courbe([(0,.60,.115),(-.13,1.02,.115),(.13,1.36,.115),(-.1,1.70,.115),(.1,2.08,.115)],.035,BRUN,BOIS,7)
    for j in range(7):
        s=(-1)**j;y=.80+j*.19;x=s*.28
        m.face([(x*.30,y,.12),(x,y+.12,.145),(x*1.7,y+.19,.12),(x,y+.04,.145)],VERT,BOIS)
        m.boule((x,y-.08,.13),(.057,.062,.025),JAUNE,BOIS,12,6)
def panneau_verger_support(m):
    panneau_verger(m)
    for x in (-.68,.68):
        m.poutre((x,.025,-.18),(x,.48,0),.10,BRUN,BOIS)
        m.poutre((x,.025,.18),(x,.48,0),.10,BRUN,BOIS)
def coffre_linge(m):
    m.taille_douce((0,.30,0),(1.24,.60,.59),BRUN,BOIS,coupe=.035)
    m.taille_douce((0,.65,0),(1.30,.14,.64),CHENE,BOIS,coupe=.036)
    for x in (-.43,.43):m.poutre((x,.60,.33),(x,.31,.33),.047,LAIT,LAITON)
    m.disque(0,.41,.337,.050,LAIT,LAITON,12,.02)
    for j in range(3):m.taille_douce((-.30,.74+j*.057,.02),(.43,.055,.42),LIN if j%2 else OLIVE,ÉTOFFE,coupe=.023)
    with m.repere(.30,.73,-.03,.15):savon(m,.23,.17,.085,2)
def tapis(m,x,y,z,w,l):
    m.taille_douce((x,y+.017,z),(w,.033,l),VERT,ÉTOFFE,coupe=.025)
    for s in (-1,1):m.bloc((x+s*(w*.5-.07),y+.037,z),(.042,.008,l-.09),LIN,ÉTOFFE)
    for i in range(8):
        zz=z+(i-3.5)*l*.10
        for j in range(3):
            xx=x+(j-1)*w*.24;m.face([(xx-.105,y+.041,zz),(xx,y+.041,zz+.08),(xx+.105,y+.041,zz),(xx,y+.041,zz-.08)],JAUNE if i%2 else CREME,ÉTOFFE)
def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c8d0b6",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"b6c4a8",VITRE)
class BaieVerger(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def panier_cadeau(m,k=0):
    for i in range(6):
        r=.22+i*.021
        cercle(m,(0,.07+i*.05,0),(1,0,0),(0,0,1),r,.022,CHENE if i%2 else BRUN,BOIS,18)
    for i in range(14):
        a=i*tau/14;m.poutre((.22*cos(a),.04,.22*sin(a)),(.33*cos(a+.07),.36,.33*sin(a+.07)),.013,BRUN,BOIS)
    m.courbe([(-.27,.33,0),(-.28,.58,0),(0,.70,0),(.28,.58,0),(.27,.33,0)],.024,CHENE,BOIS,8)
    for j in range(3):
        with m.repere((j-1)*.15,.22,0,.09*j):savon(m,.13,.19,.075,k+j)
    m.taille_douce((0,.375,.128),(.27,.046,.16),CREME,ÉTOFFE,coupe=.019)
def rayon_cadeaux(m):
    # Commandes enveloppées, paniers cadeaux et linge, distinct rayon des savons.
    for x in (-1.24,1.24):
        m.taille_douce((x,1.57,0),(.17,3.14,.76),CHENE,BOIS,coupe=.031)
        m.taille_douce((x,.16,.02),(.27,.29,.80),BRUN,BOIS,coupe=.03)
    m.bloc((0,1.58,-.34),(2.45,3.0,.07),OLIVE,BOIS)
    for i in (-1,0,1):
        x=i*.80
        for row in range(2):
            y=.32+row*.36;m.taille_douce((x,y,.36),(.74,.32,.053),CHENE,BOIS,coupe=.025);m.disque(x,y,.398,.036,LAIT,LAITON,10,.017)
    for y in (.16,.94,1.76,2.52,3.08):m.taille_douce((0,y,0),(2.68,.105,.76),CHENE,BOIS,coupe=.03)
    for k,y in enumerate((1.0,1.82)):
        for i in range(3):
            with m.repere((i-1)*.81,y,0,.08*(i-1)):panier_cadeau(m,i+k)
    for i in range(3):
        x=(i-1)*.81
        m.taille_douce((x,2.68,0),(.61,.20,.49),CREME if i%2 else SAUMON,ÉTOFFE,coupe=.031)
        for z in (-.11,.11):m.courbe([(x-.30,2.68,z),(x-.30,2.78,z),(x+.30,2.78,z),(x+.30,2.68,z)],.011,VERT,ÉTOFFE,7)
        m.courbe([(x,2.78,-.24),(x,2.78,.24)],.013,VERT,ÉTOFFE,6)
    for i in range(7):m.disque((i-3)*.33,3.05,.402,.032,LAIT,LAITON,12,.018)
def console_verger(m):
    # Console basse au pied de la couche, deux tiroirs et lampe sculptée.
    for x in (-.35,.35):
        for z in (-.14,.14):m.poutre((x,.025,z),(x,.57,z),.086,BRUN,BOIS)
    m.taille_douce((0,.49,0),(.90,.23,.39),CHENE,BOIS,coupe=.029)
    m.taille_douce((0,.65,0),(.96,.13,.42),BRUN,BOIS,coupe=.039)
    for x in (-.21,.21):
        m.taille_douce((x,.49,.205),(.39,.17,.025),OLIVE,BOIS,coupe=.018)
        m.disque(x,.49,.282,.028,LAIT,LAITON,12,.018)
    m.fut((-.19,.72,0),(-.19,.79,0),.12,.13,VERT,ÉMAIL,16)
    m.poutre((-.19,.79,0),(-.19,1.07,0),.038,LAIT,LAITON)
    m.fut((-.19,1.07,0),(-.19,1.31,0),.16,.11,CREME,ÉTOFFE,18)
    cercle(m,(-.19,1.07,0),(1,0,0),(0,0,1),.16,.012,LAIT,ÉTOFFE,18)
    m.taille_douce((.19,.75,.03),(.29,.06,.22),VERT,BOIS,coupe=.018)
def tablette_repas(m):
    for x in (-.40,.40):
        for z in (-.15,.15):m.poutre((x,.025,z),(x,.71,z),.10,BRUN,BOIS)
    m.taille_douce((0,.76,0),(1.05,.16,.42),CHENE,BOIS,coupe=.043)
    m.taille_douce((0,.85,0),(.65,.022,.35),LIN,ÉTOFFE,coupe=.018)
    for i,x in enumerate((-.30,.30)):
        m.fut((x,.865,0),(x,.89,0),.12,.14,CREME,ÉMAIL,16)
        m.fut((x,.89,0),(x,.99,0),.061,.069,OLIVE if i else TERRE,ÉMAIL,14)
        m.courbe([(x+.06,.91,0),(x+.11,.93,0),(x+.10,.97,0),(x+.059,.98,0)],.012,CREME,ÉMAIL,7)
    m.boule((0,.915,0),(.11,.06,.07),JAUNE,ÉMAIL,12,6)
def tabouret_verger(m):
    for x in (-.19,.19):
        for z in (-.16,.16):m.poutre((x,.024,z),(x,.43,z),.075,BRUN,BOIS)
    m.taille_douce((0,.46,0),(.49,.12,.43),OLIVE,ÉTOFFE,coupe=.050)
    for j in range(3):m.bloc(((j-1)*.13,.524,0),(.029,.013,.32),LIN,ÉTOFFE)
def construire():
    d=Interieur(ID,"Savonnerie des vergers","Porte de la savonnerie",SEUIL,DEHORS,ambiance="boutique",recul=1.36)
    d.plan.update(superpose=True,court="Savonnerie",largeur_entree=1.0,largeur_sortie=1.0,portee=2.58,accueil=1.22,eclairage={"fond":"bdc8aa","ambiant":"ddd6bd","energie":.28,"brume":"bcc5ac","densite":.002,"lueur":.32})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"ded8be",.94),(1,H,U-.19,"d2d7be",.86)):
        sx=1.600583214/2.26;sz=8.274779863/10.24;fy=H/4.031
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,1.600583214,3.546776854,ferme=True,couleur="a13d39",modele="PorteVerger"));continue
                typ="clos" if (i+10*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieVerger(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Verger{niveau}{int(j%2)}"+typ.title(),VERT))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,11.784825081,sx),ton=col,lambris=lambris,bois=BRUN)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,11.784825081,sx),ton=col,lambris=lambris,bois=BRUN)
        for s,j in ((-1,3),(1,1)):mur(d,s*B,(F+R)/2,R-F,ht,y=y,a=s*pi/2,baies=baies(j,2,8.274779863,sz),ton=col,lambris=lambris,bois=BRUN)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("c3c4ad","b7c3ad","c9c4a8","b4bda9"),module=(.64,.64),joindre=.008)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.95,3.95,-5.80,1.50),teinte=BRUN,lames=("b9a789","c4b391","b0a182","aa956d"))
    def meuble(n,xyz,a,f,dim,station):
        d.serie(n,xyz,a,f);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("RayonSavons",(-4.33,0,-2.62),-pi/2,rayon_savons,(2.70,3.16,.82),("Savons",-2.98,-2.62))
    meuble("RayonCadeaux",(4.33,0,-2.62),pi/2,rayon_cadeaux,(2.70,3.16,.82),("Paniers",2.98,-2.62))
    meuble("TableVitrine",(0,0,-2.64),0,table_vitrine,(2.31,1.27,1.11),("Etal",0,-1.44))
    meuble("BassinTable",(0,0,-4.13),0,bassin_table,(2.01,1.70,1.07),("Fleurs",1.62,-4.0))
    d.serie("PanneauVerger",(1.01,1.48,-4.89),0,panneau_verger)
    m=d.lot("TapisVente");tapis(m,0,0,-2.64,2.74,2.04);tapis(m,-2.62,0,-3.14,1.22,2.4);tapis(m,2.62,0,-3.14,1.22,2.4)
    meuble("EtabliEstampes",(-2.39,H,-2.87),0,etabli_estampes,(2.72,1.22,1.23),("Estampes",-2.39,-1.70))
    meuble("SechoirSavons",(-4.26,H,-3.85),-pi/2,sechoir_savons,(2.18,2.68,.84),("Sechoir",-2.94,-4.21))
    meuble("LitVerger",(3.62,H,-2.85),0,lit_verger,(1.54,1.29,2.19),("Logis",2.15,-2.85))
    meuble("BassinTable",(.35,H,-3.62),0,bassin_table,(2.01,1.70,1.07),("Atelier",.35,-2.45))
    d.serie("PanneauVergerSupport",(0,H,-7.02),0,panneau_verger_support)
    meuble("CoffreLinge",(-4.20,H,-1.31),-pi/2,coffre_linge,(1.33,.96,.68),("Linge prive",-3.10,-1.25))
    meuble("ConsoleVerger",(3.62,H,-.87),pi,console_verger,(.99,1.33,.45),("Console",2.57,-.87))
    meuble("TabletteRepas",(.22,H,-.87),0,tablette_repas,(1.08,1.02,.45),("Repas",.22,-1.80))
    for x in (-.56,1.00):
        d.serie("TabouretVerger",(x,H,-.87),0,tabouret_verger)
        d.bloc((x,H+.27,-.87),(.52,.54,.46))
    m=d.lot("TapisHaut");tapis(m,-2.39,H,-2.87,3.11,2.34);tapis(m,2.15,H,-2.85,1.15,2.57)
    for y,ceil,poses in ((0,H-.27,((-3.75,-2.62,1.53),(0,-2.64,1.58),(3.75,-2.62,1.53),(0,-4.13,1.3))), (H,H+U-.25,((-2.39,-2.87,1.53),(-3.3,-4.60,1.22),(.35,-3.62,1.33),(3.62,-2.85,1.17)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.65,ceil,taille=.43,teinte="f8e6bf",niveau=e,rayon=4.9)
    for nom,pos,target,fov,level in (("entree",(0,1.67,-1.32),(-3.3,1.50,-2.62),68,0),("savons",(-2.98,1.67,-2.62),(-4.33,1.63,-2.62),62,0),("paniers",(2.98,1.67,-2.95),(4.33,1.85,-2.62),61,0),("etal",(0,1.67,-1.44),(0,1.02,-2.64),64,0),("bouquet",(1.62,1.67,-4.0),(0,1.13,-4.13),61,0),("estampes",(-2.39,H+1.67,-1.70),(-2.39,H+1.09,-2.87),63,1),("sechoir",(-2.94,H+1.67,-4.21),(-4.26,H+1.41,-3.85),61,1),("logis",(2.15,H+1.67,-2.85),(3.62,H+.82,-2.21),68,1),("atelier",(.35,H+1.67,-2.45),(.35,H+1.13,-3.62),62,1)):
        d.vue(nom,pos,target,fov,level)
    d.vue("linge",(-3.10,H+1.67,-1.25),(-4.20,H+.74,-1.31),62,1)
    d.vue("console",(2.57,H+1.67,-.87),(3.62,H+.72,-.87),66,1)
    d.vue("repas",(.22,H+1.67,-1.80),(.22,H+.85,-.87),66,1)
    d.plan["vues"]["montee"][0]=-4.886;d.plan["vues"]["descente"][0]=4.916
    d.plan["parcours"]=[[0,-1.44],[-2.98,-1.44],[-2.98,-2.62],[-2.98,-4.24],[-4.886,-4.24],[-4.886,-5.80],[-3.95,-5.80],[3.95,-5.80,H],[4.916,-5.80,H],[4.916,-4.38,H],[4.916,-1.36,H],[2.15,-1.36,H],[2.15,-2.85,H],[2.15,-1.36,H],[.35,-1.36,H],[.35,-2.45,H],[.35,-1.36,H],[-3.10,-1.25,H],[-2.39,-1.36,H],[-2.39,-1.70,H],[-2.39,-1.36,H],[2.15,-1.36,H],[2.15,-4.48,H],[0,-4.48,H],[-2.94,-4.21,H],[0,-4.48,H],[2.15,-4.48,H],[4.916,-4.38,H],[4.916,-5.80,H],[3.95,-5.80,H],[-3.95,-5.80],[-4.886,-5.80],[-4.886,-4.24],[-2.98,-4.24],[-1.60,-4.24],[-1.60,-1.44],[0,-1.44],[1.62,-1.44],[1.62,-4.0],[2.98,-4.24],[2.98,-2.62],[2.98,-1.44],[0,-1.22]]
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
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,5.3,5.2),11.8,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
