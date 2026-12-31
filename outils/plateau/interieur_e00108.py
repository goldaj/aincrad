"""E00108 - Atelier des sabliers d azur. Invention non canonique.
Sabliers et cadrans décoratifs, assemblage, logis sur trois niveaux.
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
CLE="e00108";SCENE="E00108";ID=100108
H=3.651989921;U=3.162820567;T=H+U;B=6.36;F=-8.99;R=-.19
SEUIL=(3502.628569946,1248.370932312);DEHORS=(.405779735,-.913970901)
NOCHE="51443e";BRUN="8b6c4a";OR="c99d59";AZUR="4b778c";CIEL="adc6c7";LIN="e4d7b6";SABLE="cbb783";CRAIE="c6bda8";NOIR="49514e";ROSE="946651"
CENDRE=BRUN;BLANC=LIN;VERT=AZUR
def sablier(m,r=.24,h=.92,k=0):
    c=(BRUN,AZUR,NOCHE)[k%3]
    for y in (.04,h-.04):
        if k%2:m.taille_douce((0,y,0),(2*r,.08,2*r),c,BOIS,coupe=.035)
        else:m.fut((0,y-.04,0),(0,y+.04,0),r,r,c,BOIS,24)
        cercle(m,(0,y+.043 if y<.1 else y-.043,0),(1,0,0),(0,0,1),r*.92,.012,OR,LAITON,24)
    for i in range(3+(k%2)):
        a=i*tau/(3+k%2)+.32
        x=r*.85*cos(a);z=r*.85*sin(a)
        m.poutre((x,.084,z),(x,h-.084,z),.038,c,BOIS)
        for y in (.135,h-.135):m.boule((x,y,z),(.041,.041,.041),OR,LAITON,10,5)
    # Deux enveloppes translucides à col fin, grain stylisé en volume intérieur.
    for sign in (-1,1):
        for i in range(5):
            f=(i+.0)/5;ff=(i+1.0)/5
            y=h/2+sign*f*(h*.40);yy=h/2+sign*ff*(h*.40)
            r1=r*(.14+.52*sin(f*pi/2));r2=r*(.14+.52*sin(ff*pi/2))
            if y>yy:y,yy,r1,r2=yy,y,r2,r1
            m.fut((0,y,0),(0,yy,0),r1,r2,CIEL,VITRE,18)
    m.fut((0,.13,0),(0,h*.30,0),r*.54,r*.17,SABLE,GRÈS,18)
    m.fut((0,h*.70,0),(0,h*.79,0),r*.12,r*.49,LIN,GRÈS,18)
def cadran(m,r=.43,k=0):
    c=(CRAIE,LIN,AZUR)[k%3]
    m.fut((0,.028,0),(0,.105,0),r*1.05,r*1.05,BRUN,BOIS,28)
    m.fut((0,.105,0),(0,.142,0),r,r,c,GRÈS,28)
    for i in range(12):
        a=i*tau/12
        m.poutre((r*.73*cos(a),.145,r*.73*sin(a)),(r*.89*cos(a),.145,r*.89*sin(a)),.018,OR if i%3==0 else NOIR,GRÈS)
    cercle(m,(0,.146,0),(1,0,0),(0,0,1),r*.96,.014,OR,LAITON,24)
    # Gnomon sculpté, aucune fonction simulée.
    m.face([(-.025,.148,-r*.55),(-.025,.148,r*.52),(-.025,.49,-r*.20)],OR,LAITON)
    m.face([(.025,.148,r*.52),(.025,.148,-r*.55),(.025,.49,-r*.20)],OR,LAITON)
    m.face([(-.025,.49,-r*.20),(.025,.49,-r*.20),(.025,.148,r*.52),(-.025,.148,r*.52)],OR,LAITON)
def etal_sabliers(m):
    for x in (-1.24,1.24):
        m.taille_douce((x,.68,0),(.16,1.36,.87),NOCHE,BOIS,coupe=.03)
    m.taille_douce((0,.25,0),(2.65,.12,.87),BRUN,BOIS,coupe=.03)
    m.taille_douce((0,1.43,0),(2.75,.15,.91),AZUR,BOIS,coupe=.045)
    for i in range(4):
        x=(i-1.5)*.62
        with m.repere(x,.33,0,pi/8*i):sablier(m,.22,.79+.09*(i%2),i)
    for i in range(3):
        x=(i-1)*.86
        with m.repere(x,1.51,0,pi/8*i):sablier(m,.25,.71+.09*i,i+1)
def table_cadrans(m):
    for x in (-.96,.96):
        for z in (-.43,.43):m.poutre((x,.04,z),(x,.82,z),.14,BRUN,BOIS)
    m.taille_douce((0,.88,0),(2.48,.16,1.22),AZUR,BOIS,coupe=.039)
    for i in range(3):
        with m.repere((i-1)*.77,.97,0,i*.22):cadran(m,.32+.025*i,i)
    m.taille_douce((0,.32,0),(2.15,.10,.95),BRUN,BOIS,coupe=.025)
    for i in range(3):
        m.taille_douce(((i-1)*.68,.49,0),(.56,.23,.64),LIN,BOIS,coupe=.033)
def grand_sablier(m):
    m.taille_douce((0,.19,0),(1.38,.38,1.34),NOCHE,BOIS,coupe=.06)
    m.taille_douce((0,.46,0),(1.26,.17,1.23),AZUR,BOIS,coupe=.05)
    with m.repere(0,.55,0,.4):sablier(m,.53,1.70,2)
def comptoir(m):
    m.taille_douce((0,.47,0),(2.35,.93,.89),BRUN,BOIS,coupe=.04)
    for i in range(3):
        x=(i-1)*.74
        m.taille_douce((x,.45,.47),(.67,.65,.06),AZUR,BOIS,coupe=.035)
        cercle(m,(x,.46,.509),(1,0,0),(0,1,0),.21,.012,OR,LAITON,20)
        m.poutre((x,.31,.52),(x,.61,.52),.013,OR,LAITON)
    m.taille_douce((0,.99,0),(2.48,.15,1.03),NOCHE,BOIS,coupe=.04)
    with m.repere(-.69,1.08,-.06,.3):sablier(m,.23,.76,1)
    m.taille_douce((.45,1.125,.10),(.62,.08,.42),LIN,BOIS,coupe=.022)
    for j in range(6):m.poutre((.19,1.168,-.06+j*.056),(.69,1.168,-.06+j*.056),.011,NOIR,BOIS)
def banc_montage(m):
    for x in (-1.07,1.07):
        m.taille_douce((x,.43,0),(.16,.86,.95),BRUN,BOIS,coupe=.03)
    m.taille_douce((0,.89,0),(2.52,.16,1.19),BRUN,BOIS,coupe=.038)
    m.taille_douce((-.72,1.02,0),(.64,.10,.92),AZUR,ÉTOFFE,coupe=.027)
    with m.repere(-.73,1.09,-.02,0):sablier(m,.25,.86,0)
    for i in range(3):
        x=.07+i*.29
        m.fut((x,.98,-.19),(x,1.055,-.19),.17,.17,OR,LAITON,18)
        m.poutre((x-.13,1.014,.29),(x+.10,1.02,.06),.025,NOIR,FER)
    m.taille_douce((.78,1.12,-.28),(.54,.24,.45),NOCHE,BOIS,coupe=.034)
    for j in range(4):m.poutre((.61+j*.10,1.24,-.26),(.60+j*.10,1.56,-.30),.022,BRUN,BOIS)
def casier(m):
    for x in (-1.21,1.21):m.taille_douce((x,1.20,0),(.16,2.4,.74),NOCHE,BOIS,coupe=.025)
    m.bloc((0,1.20,-.35),(2.42,2.35,.08),AZUR,BOIS)
    for y in (.21,1.10,2.36):m.taille_douce((0,y,0),(2.62,.12,.78),BRUN,BOIS,coupe=.03)
    for y,j in ((.27,0),(1.17,1)):
        for i in range(3):
            x=(i-1)*.80
            if j:
                with m.repere(x,y,0,.30*i):sablier(m,.23,.62+.09*i,i)
            else:
                m.taille_douce((x,y+.24,0),(.71,.46,.62),LIN,BOIS,coupe=.04)
                m.bloc((x,y+.48,0),(.065,.017,.60),OR,ÉTOFFE)
def bureau_carnet(m):
    m.taille_douce((0,.41,0),(1.05,.82,.59),AZUR,BOIS,coupe=.035)
    for i in range(3):
        m.bloc((0,.20+i*.23,.305),(.91,.18,.035),BRUN,BOIS);m.disque(0,.20+i*.23,.331,.033,OR,LAITON,10,.014)
    m.taille_douce((0,.87,0),(1.15,.12,.65),NOCHE,BOIS,coupe=.029)
    m.taille_douce((-.13,.97,.06),(.62,.06,.37),LIN,BOIS,coupe=.013)
    for i in range(6):m.poutre((-.37,1.005,-.05+i*.042),(.10,1.005,-.05+i*.042),.011,NOIR,BOIS)
    with m.repere(.36,.94,-.09,.12):sablier(m,.12,.43,0)
def rangement_sable(m):
    m.taille_douce((0,.40,0),(1.85,.78,.70),BRUN,BOIS,coupe=.035)
    for i in range(3):
        x=(i-1)*.58
        m.bloc((x,.42,.365),(.52,.61,.039),AZUR,BOIS);m.disque(x,.42,.394,.033,OR,LAITON,10,.014)
    m.taille_douce((0,.84,0),(1.93,.12,.76),NOCHE,BOIS,coupe=.03)
    for i in range(3):
        x=(i-1)*.57;c=(SABLE,CRAIE,ROSE)[i]
        m.fut((x,.905,0),(x,1.30,0),.19,.15,CIEL,VITRE,18)
        m.fut((x,1.30,0),(x,1.43,0),.15,.095,c,GRÈS,18)
        cercle(m,(x,1.21,0),(1,0,0),(0,0,1),.16,.018,OR,LAITON,18)
        m.bloc((x,1.05,.17),(.15,.16,.018),c,ÉTOFFE)
def lit(m):
    for x in (-.74,.74):
        for z in (-1.06,1.06):m.taille_douce((x,.36,z),(.15,.72,.15),BRUN,BOIS,coupe=.035)
    m.taille_douce((0,.30,0),(1.66,.20,2.18),BRUN,BOIS,coupe=.035)
    m.taille_douce((0,.49,0),(1.59,.23,2.10),LIN,ÉTOFFE,coupe=.065)
    m.taille_douce((0,.64,.27),(1.60,.14,1.46),AZUR,ÉTOFFE,coupe=.055)
    for z in (-.23,.05,.33,.61):
        for i in range(3):
            x=(i-1)*.4;m.face([(x-.04,.719,z),(x,.719,z+.05),(x+.04,.719,z),(x,.719,z-.05)],OR,ÉTOFFE)
    for x in (-.35,.35):m.taille_douce((x,.63,-.62),(.62,.19,.41),LIN,ÉTOFFE,coupe=.07)
    m.taille_douce((0,.92,-1.03),(1.58,.63,.12),NOCHE,BOIS,coupe=.045)
    for i in range(5):m.taille_douce(((i-2)*.27,.91,-.956),(.19,.36,.027),AZUR,BOIS,coupe=.021)
def chevet(m):
    m.taille_douce((0,.32,0),(.70,.64,.62),BRUN,BOIS,coupe=.04)
    m.bloc((0,.37,.325),(.56,.28,.036),AZUR,BOIS);m.disque(0,.37,.347,.037,OR,LAITON,12,.02)
    m.taille_douce((0,.69,0),(.75,.11,.67),NOCHE,BOIS,coupe=.031)
    with m.repere(-.13,.77,-.06,.3):sablier(m,.12,.42,2)
    m.taille_douce((.16,.78,.13),(.23,.05,.20),LIN,BOIS,coupe=.014)
def table_repas(m):
    for x in (-.55,.55):
        for z in (-.34,.34):m.poutre((x,.03,z),(x,.82,z),.12,BRUN,BOIS)
    m.taille_douce((0,.88,0),(1.42,.15,.89),AZUR,BOIS,coupe=.035)
    for i,x in enumerate((-.38,.38)):
        m.fut((x,.965,.05),(x,1.005,.05),.15,.14,LIN,GRÈS,18)
        m.fut((x,1.005,-.20),(x,1.21,-.20),.073,.10,CRAIE,GRÈS,12)
        for dx in (-.18,.18):
            for dz in (-.17,.17):m.poutre((x+dx,.015,.71+dz),(x+dx,.43,.71+dz),.07,BRUN,BOIS)
        m.taille_douce((x,.47,.71),(.46,.13,.43),ROSE,ÉTOFFE,coupe=.04)
def tapis(m,x,y,z,w,l):
    m.taille_douce((x,y+.016,z),(w,.031,l),AZUR,ÉTOFFE,coupe=.016)
    for i in range(4):
        r=.23+i*.135;cercle(m,(x,y+.036,z),(1,0,0),(0,0,1),r,.008,LIN,ÉTOFFE,36)
    for a in range(12):
        z2=cos(a*tau/12)*.78;x2=sin(a*tau/12)*.78
        m.poutre((x+x2*.92,y+.039,z+z2*.92),(x+x2,y+.039,z+z2),.012,OR,ÉTOFFE)

def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c8d1d0",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"b6c4bd",VITRE)
class BaieJardin(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Atelier des sabliers d azur","Porte des sabliers",SEUIL,DEHORS,ambiance="boutique",recul=1.48)
    d.plan.update(superpose=True,court="Sabliers",largeur_entree=1.25,largeur_sortie=1.25,portee=2.84,accueil=1.38,eclairage={"fond":"aeaeb0","ambiant":"ddd7ca","energie":.33,"brume":"b9b8bd","densite":.002,"lueur":.27})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"c4d2d3",.72),(1,H,U-.22,"d8cbb3",.71),(2,T,U-.20,"d0c9bd",.67)):
        sx=1.865755588/2.26;sz=9.604414014/10.24;fy=H/3.591
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,1.865755588,2.788570416,ferme=True,couleur="a13d39",modele="PorteSabliers"));continue
                typ="clos" if (i+7*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieJardin(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,(1.376 if niveau else 1.481)*fy,typ,f"Sablier{niveau}{int(j%2)}"+typ.title(),BRUN))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,13.737244684,sx),ton=col,lambris=lambris,bois=BRUN)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,13.737244684,sx),ton=col,lambris=lambris,bois=BRUN)
        for side,j in ((-1,3),(1,1)):mur(d,side*B,(F+R)/2,R-F,ht,y=y,a=side*pi/2,baies=baies(j,2,9.604414014,sz),ton=col,lambris=lambris,bois=BRUN)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("a7aaa0","b9b5a2","a7b3a5","b2b8a9"),module=(.67,.66),joindre=.008)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.55,3.55,-7.42,1.48),teinte=BRUN,lames=("b5a68d","a99579","c1ad90","968d75"),couvrir=False)
    galerie(d,adr,(3.55,-3.55,-1.88,1.48),teinte=BRUN,lames=("b5a68d","a99579","c1ad90","968d75"),bas_sol=H,face_rue=True)
    for nom,x in (("montee",-4.486),("descente",4.516),("monteeHaut",4.486),("descenteHaut",-4.516)):d.plan["vues"][nom][0]=x
    def meuble(n,xyz,a,f,dim,station,*args):
        d.serie(n,xyz,a,f,*args);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("GrandSablier",(-3.05,0,-2.62),0,grand_sablier,(1.40,2.29,1.36),("Sablier monumental",-3.05,-1.39))
    meuble("EtalSabliers",(-5.18,0,-4.58),-pi/2,etal_sabliers,(2.81,2.40,.95),("Sabliers",-3.84,-4.58))
    meuble("ComptoirSabliers",(0,0,-2.63),0,comptoir,(2.53,1.89,1.07),("Commande",0,-1.47))
    meuble("TableCadrans",(4.73,0,-2.62),pi/2,table_cadrans,(2.52,1.52,1.26),("Cadrans",3.41,-2.62))
    meuble("CasierOuvrages",(4.88,0,-5.52),pi/2,casier,(2.66,2.44,.81),("Ouvrages",3.55,-5.52))
    tapis(d.lot("TapisVente"),0,0,-4.46,2.16,2.37)
    meuble("BancMontage",(-2.20,H,-4.52),0,banc_montage,(2.55,2.01,1.24),("Assemblage",-2.20,-3.24))
    meuble("CasierOuvrages",(-5.08,H,-4.71),-pi/2,casier,(2.66,2.44,.81),("Composants",-3.98,-4.71))
    meuble("TableCadrans",(2.05,H,-4.58),0,table_cadrans,(2.52,1.52,1.26),("Cadrans en cours",2.05,-3.27))
    meuble("GrandSablier",(5.06,H,-4.55),0,grand_sablier,(1.40,2.29,1.36),("Essai",5.06,-3.25))
    meuble("BureauCarnet",(0,H,-5.48),0,bureau_carnet,(1.18,1.40,.68),("Carnet",0,-4.18))
    meuble("SablesTries",(-5.18,H,-1.80),-pi/2,rangement_sable,(1.98,1.46,.80),("Sables",-3.89,-1.80))
    tapis(d.lot("TapisAtelier"),0,H,-3.77,1.96,2.02)
    meuble("LitSablier",(-4.43,T,-4.89),0,lit,(1.70,1.27,2.23),("Logis",-2.90,-4.89))
    meuble("ChevetSabliers",(-5.45,T,-6.46),0,chevet,(.79,1.23,.71),("Chevet",-5.70,-5.10))
    meuble("TableRepas",(0,T,-4.78),0,table_repas,(1.48,1.27,1.91),("Repas",0,-3.22))
    meuble("CasierOuvrages",(5.13,T,-5.39),pi/2,casier,(2.66,2.44,.81),("Coffrets",3.82,-5.39))
    meuble("TableCadrans",(2.98,T,-6.76),0,table_cadrans,(2.52,1.52,1.26),("Collection",2.98,-5.47))
    meuble("GrandSablier",(5.17,T,-2.62),0,grand_sablier,(1.40,2.29,1.36),("Sablier privé",5.17,-1.49))
    tapis(d.lot("TapisLogis"),0,T,-4.70,2.00,2.37)
    for y,ceil,poses in ((0,H-.27,((-3.05,-2.62,1.47),(-3.8,-4.58,1.45),(0,-2.63,1.55),(3.3,-3.20,1.45),(3.55,-5.52,1.26))),(H,T-.27,((-2.87,-4.52,1.48),(-3.78,-4.71,1.32),(2.87,-4.58,1.45),(4.03,-5.45,1.22),(0,-5.48,1.35))),(T,T+U-.25,((-4.43,-4.89,1.25),(0,-4.78,1.42),(3.82,-5.39,1.24),(2.98,-6.76,1.36),(5.17,-2.62,1.22)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.47,ceil,taille=.38,teinte="fbe5c2",niveau=e,rayon=4.8)
    for nom,pos,target,fov,level in (("entree",(0,1.67,-1.39),(-1.6,1.25,-2.62),67,0),("monumental",(-3.05,1.67,-1.39),(-3.05,1.43,-2.62),65,0),("sabliers",(-3.84,1.67,-4.58),(-5.18,1.42,-4.58),66,0),("commande",(0,1.67,-1.47),(0,1.19,-2.63),65,0),("cadrans",(3.41,1.67,-2.62),(4.73,1.11,-2.62),65,0),("ouvrages",(3.55,1.67,-5.52),(4.88,1.28,-5.52),65,0),("assemblage",(-2.20,H+1.67,-3.24),(-2.20,H+1.16,-4.52),65,1),("composants",(-3.98,H+1.67,-4.71),(-5.08,H+1.24,-4.71),65,1),("cadrans_en_cours",(2.05,H+1.67,-3.27),(2.05,H+1.10,-4.58),65,1),("essai",(5.06,H+1.67,-3.25),(5.06,H+1.43,-4.55),65,1),("carnet",(0,H+1.67,-4.18),(0,H+.95,-5.48),65,1),("logis",(-2.90,T+1.67,-4.89),(-4.43,T+.77,-4.89),65,1),("chevet",(-5.70,T+1.67,-5.10),(-5.45,T+.87,-6.46),63,1),("repas",(0,T+1.67,-3.22),(0,T+.98,-4.78),65,1),("coffrets",(3.82,T+1.67,-5.39),(5.13,T+1.23,-5.39),65,1),("collection",(2.98,T+1.67,-5.47),(2.98,T+1.1,-6.76),65,1),("sablier_prive",(5.17,T+1.67,-1.49),(5.17,T+1.42,-2.62),65,1)):d.vue(nom,pos,target,fov,level)
    d.plan["parcours"]=[[0,-1.47],[-3.05,-1.39],[-1.85,-1.39],[-1.85,-3.73],[-3.84,-4.58],[-3.84,-6.35],[-4.486,-6.35],[-4.486,-7.42],[-3.55,-7.42],[3.55,-7.42,H],[4.516,-7.42,H],[4.516,-6.72,H],[3.98,-6.28,H],[3.98,-3.27,H],[4.486,-3.27,H],[4.486,-1.88,H],[3.55,-1.88,H],[-3.55,-1.88,T],[-4.516,-1.88,T],[-4.516,-3.18,T],[-2.90,-3.18,T],[-2.90,-4.89,T],[-2.90,-6.46,T],[-1.28,-6.46,T],[-1.28,-3.22,T],[0,-3.22,T],[2.98,-3.22,T],[3.82,-5.39,T],[2.98,-5.47,T],[2.98,-3.22,T],[-2.90,-3.22,T],[-4.516,-3.18,T],[-4.516,-1.88,T],[-3.55,-1.88,T],[3.55,-1.88,H],[4.486,-1.88,H],[4.486,-3.27,H],[2.05,-3.27,H],[0,-3.27,H],[0,-4.18,H],[0,-3.24,H],[-1.36,-3.24,H],[-2.20,-3.24,H],[-3.98,-3.24,H],[-3.98,-4.71,H],[-3.98,-6.05,H],[-2.60,-6.05,H],[-1.50,-6.36,H],[4.516,-6.36,H],[4.516,-7.42,H],[3.55,-7.42,H],[-3.55,-7.42],[-4.486,-7.42],[-4.486,-6.35],[-3.84,-6.35],[-2.8,-5.52],[3.55,-5.52],[3.41,-2.62],[2.0,-1.47],[0,-1.38]]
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
