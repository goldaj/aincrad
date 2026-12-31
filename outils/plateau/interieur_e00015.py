"""E00015 — Vannerie des saules. Invention non canonique, Cite11, trois niveaux.
Rejouer Blender en arrière-plan avec -- <racine sortie>. Géométrie tressée paramétrique,
sans texture importée, et plan moteur dérivé des dimensions physiques.
"""
import json,sys,os
from pathlib import Path
from math import sin,cos,pi,tau
from types import SimpleNamespace
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
if os.environ.get("AINCRAD_SOURCE_TOOLS"):
    sys.path.append(os.environ["AINCRAD_SOURCE_TOOLS"])
from interieurs_001_blender import Interieur,exemplaires
from ensembles_blender import preparer,livrer,SCENES
from maillage import BOIS,FER,LAITON,CHAUX,GRÈS,ÉTOFFE,VITRE
from charpente_logis import Baie,huis,mur,sol,suspension,croisee,point
from boutiques import galerie
from surfaces import verifier_surfaces
CLE="e00015"; SCENE="E00015"; ID=100015
H=3.897821604; U=3.375724084; T=H+U
B=6.35; F=-7.55; R=-.19
SEUIL=(2950.135880432,1200.146564026)
DEHORS=(-.350697765,.936488696)
SAULE="b2864e"; CLAIR="d3b16d"; MIEL="c99651"; ECORCE="674f30"; BOISGRIS="778077"
VERT="66785d"; CELADON="9cae90"; LIN="e4d7b2"; CHARGNE="7c633f"; BLEU="4d6771"
OR="9e8557"; FERNOIR="41453a"
def panier(m,rx,rz,h,forme=0,anse=False,couleur=SAULE):
    """Tresse réelle: montants ovalisés, fils alternés dessus/dessous, cerclage et fond.
    Le profil et la densité sont indépendants du coloris, modèle éditable.
    """
    n=20 if rx<.5 else 28
    couches=max(5,round(h/.058))
    def profil(t):
        return (.70+.30*t+.11*sin(pi*t)) if forme==0 else ((.90+.10*t+.03*sin(pi*t)) if forme==1 else (.76+.34*sin(pi*t*.68)))
    def point_c(a,t,offset=0):
        r=profil(t)
        return ((rx*r+offset)*cos(a),h*t,(rz*r+offset)*sin(a))
    for k in range(n):
        a=tau*k/n
        m.courbe([point_c(a,t,-.009) for t in (0,.25,.5,.75,1)],.014,ECORCE if k%4==0 else CLAIR,BOIS,6)
    for j in range(couches):
        t=(j+.45)/couches
        col=(couleur,MIEL,CLAIR,couleur)[j%4]
        points=[point_c(tau*k/(n*2),t,(.008 if (k//2+j)%2==0 else -.008)) for k in range(n*2)]
        m.courbe(points+[points[0]],.018,col,BOIS,6)
    # Fond ajouré de bandes croisées, doublé par un disque fin.
    m.fut((0,-.013,0),(0,.018,0),min(rx,rz)*.64,min(rx,rz)*.64,ECORCE,BOIS,24)
    for k in range(1,12):
        f=(k-6)/6
        lim=max(0.0,1-f*f)**.5
        m.poutre((rx*.69*f,.016,-rz*.69*lim),(rx*.69*f,.016,rz*.69*lim),.019,SAULE,BOIS)
        m.poutre((-rx*.69*lim,.031,rz*.69*f),(rx*.69*lim,.031,rz*.69*f),.015,CLAIR,BOIS)
    for y,t,r in ((.035,.035,.025),(h-.022,1,.028),(h+.011,1,.023)):
        points=[((rx*profil(t))*cos(k*tau/40),y,(rz*profil(t))*sin(k*tau/40)) for k in range(40)]
        m.courbe(points+[points[0]],r,ECORCE if y<h else CLAIR,BOIS,8)
    if anse:
        pts=[(0,h+sin(k*pi/24)*rx*1.35,rz*cos(k*pi/24)*.95) for k in range(25)]
        m.courbe(pts,.027,ECORCE,BOIS,8)
        m.courbe([(x+.014,y,z) for x,y,z in pts],.012,CLAIR,BOIS,6)

def corbeilles_rayon(m):
    # Structure asymétrique et casiers, pièces tournées front +Z.
    for x in (-1.47,1.47):
        m.taille_douce((x,1.26,0),(.14,2.52,.64),CHARGNE,BOIS,coupe=.035)
        m.bloc((x,.28,.05),(.22,.31,.71),BOISGRIS,BOIS)
    for j,y in enumerate((.21,.86,1.51,2.10)):
        m.taille_douce((0,y,0),(3.10,.10,.77),CHARGNE,BOIS,coupe=.025)
        m.bloc((0,y-.045,.385),(3.13,.047,.051),CELADON,BOIS)
    m.taille_douce((0,2.51,.02),(3.25,.14,.82),BOISGRIS,BOIS,coupe=.041)
    for j in range(4):
        y=(.27,.92,1.57,2.16)[j]
        for k in range(3):
            rx=(.31,.37,.28)[(j+k)%3];rz=(.26,.27,.25)[k]
            h=(.21,.34,.27)[(j+2*k)%3]
            with m.repere(-1.04+k*1.02,y,0,(k-1)*.16):
                panier(m,rx,rz,h,forme=(k+j)%3,anse=(j%2==1 and k!=1),couleur=(MIEL,SAULE,CLAIR)[k])
    # Bande marqueterie discrète : feuilles de saule en relief.
    for k in range(9):
        x=(k-4)*.31
        m.face([(x-.08,2.515,.44),(x,2.56,.44),(x+.09,2.515,.44),(x,2.495,.44)],VERT,BOIS)

def coffre_osier(m):
    # Grand coffre à fond rectangulaire, mais vannerie courbe sur les côtés.
    m.taille_douce((0,.10,0),(1.54,.20,.71),ECORCE,BOIS,coupe=.045)
    for x in (-.69,.69):
        for z in (-.29,.29):
            m.taille_douce((x,.37,z),(.105,.62,.105),CHARGNE,BOIS)
    for side in (-1,1):
        for j in range(13):
            y=.24+j*.043
            m.courbe([(-.70+k*.0875,y,side*(.35+.029*sin(k*pi+.9*j))) for k in range(17)],.019,(MIEL,SAULE)[j%2],BOIS,6)
        for k in range(18):
            x=-.68+k*.08
            m.poutre((x,.21,.349*side),(x,.79,.349*side),.016,CLAIR,BOIS)
        for j in range(13):
            y=.24+j*.043
            m.courbe([(side*(.75+.019*sin(k*pi+.9*j)),y,-.32+k*.08) for k in range(9)],.019,SAULE,BOIS,6)
    m.taille_douce((0,.81,0),(1.62,.105,.79),CHARGNE,BOIS,coupe=.033)
    m.bloc((0,.76,.41),(.13,.21,.052),OR,LAITON)
    m.fut((0,.76,.44),(0,.76,.465),.038,.036,FERNOIR,FER,12)

def chaise_cannee(m):
    # Cannage de deux trames diagonales et trous; assise et dossier distincts.
    for x in (-.31,.31):
        for z in (-.31,.31):
            m.poutre((x*.97,.015,z),(x,.51,z),.075,CHARGNE,BOIS)
        m.courbe([(x,.45,-.32),(x*.98,.71,-.34),(x*.93,1.04,-.40),(x*.84,1.16,-.44)],.067,CHARGNE,BOIS,8)
        m.poutre((x,.49,-.32),(x,.49,.32),.077,ECORCE,BOIS)
    for z in (-.31,.31):
        m.poutre((-.31,.49,z),(.31,.49,z),.068,CHARGNE,BOIS)
    for i in range(-9,10):
        u=i*.069
        for sign in (-1,1):
            lo=max(-.285,-.285-u); hi=min(.285,.285-u)
            if hi>lo:
                m.poutre((lo,.535+.008*sign,sign*(lo+u)),(hi,.535+.008*sign,sign*(hi+u)),.013,CLAIR if sign>0 else SAULE,BOIS)
    for y in (.60,1.10):
        m.poutre((-.285,y,-.365),(.285,y,-.365),.055,CHARGNE,BOIS)
    for k in range(-6,7):
        u=k*.078
        for sign in (-1,1):
            lo=max(-.272,-.242-u);hi=min(.272,.242-u)
            if hi>lo:
                m.poutre((lo,.853+sign*(lo+u),-.363+.008*sign),(hi,.853+sign*(hi+u),-.363+.008*sign),.014,MIEL if sign>0 else CLAIR,BOIS)
    m.taille_douce((0,1.145,-.413),(.61,.097,.097),BOISGRIS,BOIS,coupe=.036)

def table_tri(m):
    # Exposition basse, pieds tréteau; paniers variés et tissu d'échantillon.
    for x in (-.78,.78):
        for z in (-.38,.38):
            m.poutre((x*.98,.02,z*.93),(x,.68,z*.8),.092,CHARGNE,BOIS)
        m.poutre((x,.30,-.39),(x,.30,.39),.082,BOISGRIS,BOIS)
    m.taille_douce((0,.72,0),(2.28,.13,1.08),CHARGNE,BOIS,coupe=.055)
    m.taille_douce((.10,.795,.12),(1.36,.017,.66),VERT,ÉTOFFE,coupe=.021)
    with m.repere(-.73,.80,-.13,-.25): panier(m,.36,.25,.24,0,True,CLAIR)
    with m.repere(.03,.81,.21,.33): panier(m,.42,.29,.12,1,False,MIEL)
    with m.repere(.73,.80,-.12,-.15): panier(m,.29,.22,.33,2,True,SAULE)

def faisceau(m,h=1.38,angle=0):
    # Brins individuels irréguliers, fagot lié (pas texture plate).
    for k in range(27):
        a=k*2.399963; r=.17*(k/27)**.5
        x=r*cos(a);z=r*sin(a);l=h*(.85+.15*sin(k*2.13)**2)
        m.courbe([(x,0,z),(x*.82+.018,l*.44,z*.75),(x*1.04+.037,l*.83,z*.96),(x+.074,l,z+.023)],.010+.005*(k%3), (MIEL,CLAIR,SAULE)[k%3],BOIS,5)
    for y in (h*.19,h*.65):
        pts=[(.18*cos(k*tau/28),y,.18*sin(k*tau/28)) for k in range(28)]
        m.courbe(pts+[pts[0]],.025,VERT,ÉTOFFE,6)

def rack_matiere(m):
    for x in (-1.1,1.1):
        m.taille_douce((x,1.13,0),(.15,2.26,.17),CHARGNE,BOIS,coupe=.028)
        m.poutre((x,.08,-.32),(x,.08,.32),.11,BOISGRIS,BOIS)
    for y in (.39,1.27,2.16):
        m.poutre((-1.15,y,-.23),(1.15,y,-.23),.10,CHARGNE,BOIS)
    for i in range(5):
        with m.repere(-.88+.43*i,.16,0,.13*(i-2)):
            faisceau(m,1.38+.12*(i%3))
    for i in range(3):
        m.taille_douce((-.72+i*.72,1.70,.22),(.19,.62,.26),ECORCE,BOIS,coupe=.03)

def etabli_tresse(m):
    # Meuble de travail long, outils, gabarits et ébauche de panier fixée sur un moule.
    for x in (-1.12,1.12):
        for z in (-.37,.37):
            m.taille_douce((x,.39,z),(.15,.78,.15),CHARGNE,BOIS,coupe=.026)
        m.poutre((x,.28,-.43),(x,.28,.43),.10,BOISGRIS,BOIS)
    m.taille_douce((0,.82,0),(2.82,.15,1.13),CHARGNE,BOIS,coupe=.035)
    m.taille_douce((.84,.905,-.19),(.72,.02,.55),VERT,ÉTOFFE,coupe=.017)
    with m.repere(-.78,.91,-.14,-.27): panier(m,.39,.29,.25,0,False,MIEL)
    m.taille_douce((-.1,.919,-.02),(.48,.044,.32),ECORCE,BOIS,coupe=.025)
    for k in range(5):
        x=-.30+.13*k
        m.courbe([(x,.96,.20),(x+.12,.97,.11),(x+.17,.96,-.13)],.012,CLAIR,BOIS,6)
    for i,(x,z,a) in enumerate(((.70,.22,.42),(.91,-.02,-.31),(1.12,.28,.81))):
        with m.repere(x,.94,z,a):
            m.fut((0,0,-.13),(0,0,.03),.023,.014,CHARGNE,BOIS,12)
            m.fut((0,0,.03),(0,0,.18),.011,.003,FERNOIR,FER,8)
    # Liens, broches, pelote d'osier.
    for k in range(3):
        pts=[(.17*cos(i*tau/32),.95+.016*k,.18*sin(i*tau/32)) for i in range(32)]
        with m.repere(-.31,0,-.32): m.courbe(pts+[pts[0]],.017,MIEL,BOIS,6)

def lit_lin(m):
    for x in (-.64,.64):
        for z in (-.98,.98):
            m.taille_douce((x,.43,z),(.14,.86,.14),CHARGNE,BOIS,coupe=.028)
    m.taille_douce((0,.30,0),(1.44,.15,2.10),CHARGNE,BOIS,coupe=.033)
    m.taille_douce((0,.44,0),(1.39,.18,2.06),LIN,ÉTOFFE,coupe=.07)
    m.taille_douce((0,.585,.27),(1.44,.12,1.44),VERT,ÉTOFFE,coupe=.045)
    for j in range(9):
        z=-.35+.15*j
        for i in range(5):
            x=(i-2)*.24
            m.face([(x-.09,.647,z),(x,.647,z-.047),(x+.09,.647,z),(x,.647,z+.047)],CELADON,ÉTOFFE)
    for x in (-.30,.30):
        m.taille_douce((x,.58,-.58),(.52,.17,.35),LIN,ÉTOFFE,coupe=.074)
    for y in (.54,.79):
        m.poutre((-.65,y,-.98),(.65,y,-.98),.067,CHARGNE,BOIS)
    # Tête de lit cannée, diagonales entre les rails.
    for k in range(-6,7):
        x=k*.084
        m.poutre((x,.55,-.979),(x+.08,.79,-.979),.015,SAULE,BOIS)
        m.poutre((x,.79,-.967),(x+.08,.55,-.967),.015,CLAIR,BOIS)

def panneau_tresses(m):
    # Meuble de demonstration bas, trois echantillons de trame.
    for x in (-1.02,1.02):
        m.taille_douce((x,.91,0),(.13,1.82,.33),CHARGNE,BOIS,coupe=.022)
        m.taille_douce((x,.11,0),(.23,.22,.33),BOISGRIS,BOIS,coupe=.025)
    m.bloc((0,1.09,-.13),(2.00,1.38,.05),BOISGRIS,BOIS)
    for j in range(3):
        x=(j-1)*.65;m.taille_douce((x,1.17,.02),(.58,.93,.12),CHARGNE,BOIS,coupe=.022)
        for k in range(9):
            yy=.76+k*.087
            m.courbe([(x-.25+i*.06,yy+.018*sin((i+j+k)*pi),.086+.009*(i%2)) for i in range(9)],.012,SAULE if k%2 else CLAIR,BOIS,5)
        for k in range(8):
            xx=x-.23+k*.065;m.poutre((xx,.75,.084),(xx,1.57,.084),.014,ECORCE if j==2 else MIEL,BOIS)
    m.taille_douce((0,.43,0),(2.15,.12,.32),CHARGNE,BOIS,coupe=.025)
def table_repos_vannier(m):
    for x in (-.30,.30):
        for z in (-.27,.27):m.poutre((x,.025,z),(x*.95,.68,z),.083,CHARGNE,BOIS)
    m.taille_douce((0,.68,0),(.84,.13,.78),BOISGRIS,BOIS,coupe=.055)
    m.fut((-.18,.748,.06),(-.18,.79,.06),.122,.13,LIN,BOIS,16)
    m.fut((-.18,.79,.06),(-.18,.94,.06),.077,.083,ECORCE,BOIS,16)
    m.courbe([(-.10,.83,.06),(-.042,.85,.06),(-.045,.90,.06),(-.10,.92,.06)],.015,CLAIR,BOIS,7)
    with m.repere(.17,.749,-.09,.20):panier(m,.15,.13,.13,forme=1,anse=False,couleur=MIEL)
    m.taille_douce((0,.29,0),(.63,.10,.55),CHARGNE,BOIS,coupe=.023)
    m.taille_douce((0,.38,0),(.46,.13,.43),LIN,ÉTOFFE,coupe=.028)
def bac_trempage_decor(m):
    w=1.42;d=.63
    m.taille_douce((0,.10,0),(w,.20,d),CHARGNE,BOIS,coupe=.028)
    for x in (-.66,.66):m.taille_douce((x,.37,0),(.09,.49,d),BOISGRIS,BOIS,coupe=.018)
    for z in (-.28,.28):
        m.taille_douce((0,.37,z),(w,.49,.09),CHARGNE,BOIS,coupe=.022)
        m.poutre((-w*.48,.20,z*1.14),(w*.48,.20,z*1.14),.044,ECORCE,BOIS)
        m.poutre((-w*.48,.55,z*1.14),(w*.48,.55,z*1.14),.041,ECORCE,BOIS)
    m.bloc((0,.22,0),(1.24,.025,.46),BLEU,BOIS)
    for j in range(9):
        z=-.21+j*.052;m.courbe([(-.56+i*.108,.26+.014*sin(i*.27+j),z+.009*sin(i+j)) for i in range(11)],.013,SAULE if j%2 else CLAIR,BOIS,5)
def sechoir_suspendu(m):
    # Different du portique a brins: cadres a trames et anneaux suspendus.
    for x in (-1.04,1.04):
        m.poutre((x,.025,-.30),(x,2.24,0),.13,CHARGNE,BOIS)
        m.poutre((x,.025,.30),(x,2.24,0),.13,CHARGNE,BOIS)
    m.poutre((-1.12,2.23,0),(1.12,2.23,0),.11,BOISGRIS,BOIS)
    for j,x in enumerate((-.71,0,.71)):
        h=.36+.08*(j%2);w=.25+.04*j;c=SAULE if j%2 else CLAIR
        m.poutre((x,2.22,0),(x,1.95,0),.019,ECORCE,BOIS)
        pts=[(x+w*cos(i*tau/32),1.52+h*sin(i*tau/32),.025) for i in range(32)];m.courbe(pts+[pts[0]],.026,ECORCE,BOIS,6)
        for k in range(-4,5):
            xx=k*w/5;lim=h*(1-(xx/w)**2)**.5;m.poutre((x+xx,1.52-lim,.03),(x+xx,1.52+lim,.03),.013,c,BOIS)
            yy=k*h/5;lim2=w*(1-(yy/h)**2)**.5;m.poutre((x-lim2,1.52+yy,.04),(x+lim2,1.52+yy,.04),.013,MIEL,BOIS)
    m.poutre((-1.05,.48,0),(1.05,.48,0),.10,CHARGNE,BOIS)
    for j in range(3):
        x=(j-1)*.65;m.taille_douce((x,.58,0),(.49,.12,.41),LIN,ÉTOFFE,coupe=.025)
def reserve_rouleaux(m):
    for x in (-.88,.88):m.taille_douce((x,.62,0),(.12,1.24,.58),CHARGNE,BOIS,coupe=.028)
    for y in (.22,.64,1.16):m.taille_douce((0,y,0),(1.88,.11,.63),CHARGNE,BOIS,coupe=.025)
    for j in range(3):
        x=(j-1)*.55;m.taille_douce((x,.39,0),(.47,.25,.49),BOISGRIS,BOIS,coupe=.026)
        m.fut((x,.39,.255),(x,.39,.284),.038,.035,OR,LAITON,12)
    for j in range(4):
        x=(j-1.5)*.39;z=.02
        m.fut((x,.77,z-.22),(x,.77,z+.22),.12,.12,LIN if j%2 else CELADON,ÉTOFFE,18)
        m.fut((x,.77,z+.22),(x,.77,z+.237),.035,.035,ECORCE,BOIS,12)
    for j in range(3):
        with m.repere((j-1)*.53,1.22,-.02,.12*j):panier(m,.20,.17,.19,forme=j,anse=False,couleur=CLAIR)

def vitrage_saule(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    p=("b7c9bc","c9d2bc") if typ=="depoli_foret" else ("deccaa","c7bc9d")
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),p[0],VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),p[1],VITRE)
class BaieSaule(Baie):
    def poser(self,d,origine,a,ep):
        if not self.type.startswith("depoli"):
            return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage_saule,
                self.w,self.h,self.type,self.couleur,ep)

def construire():
    d=Interieur(ID,"Vannerie des saules","Porte de la vannerie",SEUIL,DEHORS,ambiance="boutique",recul=1.46)
    d.plan.update(superpose=True,court="Vannerie",largeur_entree=1.04,largeur_sortie=1.04,portee=2.65,accueil=1.24,
                  eclairage={"fond":"bbc8ac","ambiant":"e1d8b8","energie":.26,"brume":"b0bc9f","densite":.002,"lueur":.32})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"dbd0aa",.76),(1,H,U-.22,"c8ceaf",.60),(2,T,U-.20,"d8dac1",.74)):
        sx=1.890866640/2.26;sz=8.236137874/10.24;fy=H/3.591
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,1.890866640,2.976281492,ferme=True,couleur=BOISGRIS,modele="PorteSaule"));continue
                ferme=(i+11*4+j*5+niveau*3)%11==3
                typ="clos" if ferme else ("depoli_miel" if niveau==2 and j in (0,2) else ("depoli_foret" if j%2 else "depoli_miel"))
                res.append(BaieSaule(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,
                  (1.376 if niveau else 1.481)*fy,typ,f"Saule{niveau}{int(j%2)}"+typ.title().replace("_",""),VERT))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,13.922133135,sx),ton=col,lambris=lambris,bois=BOISGRIS)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,13.922133135,sx),ton=col,lambris=lambris,bois=BOISGRIS)
        for signe,j in ((-1,3),(1,1)):
            mur(d,signe*B,(F+R)/2,R-F,ht,y=y,a=signe*pi/2,baies=baies(j,2,8.236137874,sz),ton=col,lambris=lambris,bois=BOISGRIS)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("a29f82","aa9e7a","b3aa8e","9d9c89"),module=(.76,.53),joindre=.008)
    adr=SimpleNamespace(emprise=(B,F,R), front=SimpleNamespace(rez=H), etage=U, nom=d.plan["nom"])
    galerie(d,adr,(-3.7,3.7,-6.20,1.51),teinte=BOISGRIS,lames=("a99267","b8a47f","bcaa87","aa956d"),couvrir=False)
    galerie(d,adr,(3.4,-3.4,-1.73,1.51),teinte=CHARGNE,lames=("b2a081","c4b391","b0a182","bbaa88"),bas_sol=H,face_rue=True)
    for nom,x in (("montee",-4.636),("descente",4.666),("monteeHaut",4.336),("descenteHaut",-4.366)):
        d.plan["vues"][nom][0]=x
    # Salle d'exposition au rez, îlot bas et pièces volumétriques.
    d.serie("RayonCorbeilles",(-5.11,0,-2.62),-pi/2,corbeilles_rayon)
    d.bloc((-5.11,1.34,-2.62),(.83,2.68,3.25));d.repere("Corbeilles et paniers",-3.61,-2.62)
    d.serie("IlotTri",(0,0,-3.52),0,table_tri);d.bloc((0,.63,-3.52),(2.29,1.26,1.14));d.repere("Paniers de marché",0,-2.33)
    d.serie("ChaiseCannee",(4.14,0,-2.74),-.28,chaise_cannee)
    d.bloc((4.14,.60,-2.74),(.99,1.20,.99));d.repere("Sièges cannés",2.70,-2.74)
    d.serie("CoffreOsier",(5.12,0,-4.71),pi/2,coffre_osier)
    d.bloc((5.12,.44,-4.71),(.85,.89,1.69));d.repere("Coffres",3.85,-4.71)
    d.serie("PanneauTresses",(1.47,0,-4.99),0,panneau_tresses)
    d.bloc((1.47,.92,-4.99),(2.18,1.86,.34));d.repere("Trames exposees",1.47,-4.39)
    d.serie("TableReposVannier",(4.79,0,-1.25),0,table_repos_vannier)
    d.bloc((4.79,.49,-1.25),(.86,.99,.80));d.repere("Accueil clients",3.78,-1.25)
    # Atelier médian : établir une circulation libre entre les volées disjointes.
    d.serie("EtabliTresse",(0,H,-3.87),0,etabli_tresse)
    d.bloc((0,H+.68,-3.87),(2.86,1.36,1.19));d.repere("Établi de vannerie",0,-2.91,H)
    d.serie("RackMatiere",(-5.04,H,-3.82),-pi/2,rack_matiere)
    d.bloc((-5.04,H+1.14,-3.82),(.78,2.28,2.40));d.repere("Brins de saule",-3.58,-3.82,H)
    d.serie("ChaiseCannee",(3.17,H,-4.26),.61,chaise_cannee)
    d.bloc((3.17,H+.60,-4.26),(1.06,1.20,1.06));d.repere("Assise de travail",3.17,-3.02,H)
    d.serie("BacTrempageDecor",(5.15,H,-3.50),pi/2,bac_trempage_decor)
    d.bloc((5.15,H+.32,-3.50),(.69,.64,1.46));d.repere("Bac atelier",4.20,-3.50,H)
    # Réserve haute et logis, plans à hauteur réelle.
    d.serie("LitSaule",(-4.83,T,-5.30),0,lit_lin)
    d.bloc((-4.83,T+.48,-5.30),(1.46,.96,2.16));d.repere("Chambre",-3.42,-5.30,T)
    d.serie("RackSechage",(0,T,-6.18),0,sechoir_suspendu)
    d.bloc((0,T+1.14,-6.18),(2.40,2.28,.78));d.repere("Séchage",0,-4.88,T)
    d.serie("CoffreOsier",(4.78,T,-4.79),pi/2,coffre_osier)
    d.bloc((4.78,T+.44,-4.79),(.85,.89,1.69));d.repere("Réserve",3.45,-4.79,T)
    d.serie("ChevetVannier",(-5.24,T,-3.60),0,table_repos_vannier)
    d.bloc((-5.24,T+.49,-3.60),(.86,.99,.80));d.repere("Chevet",-4.14,-3.60,T)
    d.serie("ReserveRouleaux",(3.0,T,-6.06),0,reserve_rouleaux)
    d.bloc((3.0,T+.76,-6.06),(1.92,1.52,.67));d.repere("Rouleaux et paniers",3.0,-4.93,T)
    # Nattes contrastées sans relief d'appui, bandes tressées.
    m=d.lot("Nattes")
    for x,z,y,w,l in ((-2.37,-3.75,0,.83,2.62),(-2.51,-4.31,H,.90,2.34),(-1.91,-4.23,T,1.40,2.48)):
        m.taille_douce((x,y+.016,z),(w,.031,l),LIN,ÉTOFFE,coupe=.011)
        for i in range(17):
            m.bloc((x,y+.035,z-l*.47+i*l*.94/16),(w*.95,.007,.021),VERT if i%3==0 else SAULE,ÉTOFFE)
    # Trois étages, éclairages localisés, pas de lampes dans le vide de volée.
    for y,ceil,poses in ((0,H-.28,((-2.8,-2.46,1.45),(3.25,-3.92,1.68))),(H,T-.28,((-3.05,-4.31,1.65),(2.7,-4.94,1.26))),(T,T+U-.25,((-3.11,-4.53,1.04),(3.42,-4.51,1.36)))):
        for x,z,lum in poses:
            suspension(d,x,z,ceil-.48,ceil,taille=.38,teinte="f4dfb2" if y<T else "ffe1b3",niveau=lum,rayon=4.8)
    d.vue("entree",(0,1.67,-1.42),(-2.09,1.15,-3.31),67)
    d.vue("corbeilles",(-3.20,1.67,-2.45),(-5.11,1.3,-2.62),61)
    d.vue("ilot",(2.22,1.67,-2.05),(0,.90,-3.52),63)
    d.vue("cannage",(2.66,1.67,-2.02),(4.14,.70,-2.74),60)
    d.vue("trames",(1.47,1.67,-4.39),(1.47,1.25,-4.99),63)
    d.vue("accueil",(3.78,1.67,-1.25),(4.79,.82,-1.25),62)
    d.vue("bac",(4.20,H+1.67,-3.50),(5.15,H+.40,-3.50),60,1)
    d.vue("chevet",(-4.14,T+1.67,-3.60),(-5.24,T+.79,-3.60),61,1)
    d.vue("rouleaux",(3.0,T+1.67,-4.93),(3.0,T+.91,-6.06),62,1)
    d.vue("atelier",(0,H+1.67,-5.43),(0,H+.88,-3.87),61,1)
    d.vue("brins",(-3.20,H+1.67,-3.82),(-5.04,H+1.18,-3.82),61,1)
    d.vue("chambre",(-2.85,T+1.67,-5.05),(-4.83,T+.80,-5.30),62,1)
    d.vue("sechage",(0,T+1.67,-4.15),(0,T+1.2,-6.18),59,1)
    d.vue("reserve",(2.64,T+1.67,-4.25),(4.78,T+.75,-4.79),59,1)
    d.plan["parcours"]=[
      [0,-2.02],[-3.61,-2.62],[-3.61,-4.4],[0,-4.39],[1.47,-4.39],[3.85,-4.39],[3.85,-4.71],[2.70,-2.74],[2.70,-1.25],[3.78,-1.25],[2.70,-1.25],[1.75,-1.87],[0,-2.33],[-3.61,-2.62],[-3.61,-4.4],[-4.635,-4.6],[-4.635,-6.20],[-3.7,-6.20],
      [3.7,-6.20,H],[4.666,-6.20,H],[4.666,-4.70,H],[4.20,-3.50,H],[4.336,-3.15,H],[4.336,-1.73,H],
      [3.4,-1.73,H],[-3.4,-1.73,T],[-4.366,-1.73,T],[-4.366,-3.12,T],[-3.42,-3.43,T],[-4.14,-3.60,T],[-3.42,-3.43,T],[-3.42,-5.30,T],[-2.63,-3.58,T],[0,-4.88,T],[3.0,-4.93,T],[3.45,-4.79,T],[2.8,-3.18,T],[-4.366,-3.18,T],[-4.366,-1.73,T],[-3.4,-1.73,T],
      [3.4,-1.73,H],[4.336,-1.73,H],[4.336,-3.15,H],[3.17,-3.02,H],[0,-2.91,H],[-1.80,-2.91,H],[-2.00,-3.55,H],[-3.58,-3.82,H],[-3.65,-5.10,H],[0,-5.10,H],[4.666,-5.10,H],[4.666,-6.20,H],[3.7,-6.20,H],[-3.7,-6.20],[-4.635,-6.20],[-4.635,-4.6],[-3.61,-4.4],[-3.61,-2.62],[0,-1.24]]
    return d

def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    mats=preparer();piece=construire();ident=piece.plan["id"]
    try:
        piece.plan["id"]=1099;piece.verifier()
    finally: piece.plan["id"]=ident
    from tremies import verifier as degagement
    objets=[o.finir(mats) for o in piece.lots.values()]
    exemplaires(objets,piece.plan)
    print("Sondes de volée",degagement(piece.plan["volees"]),flush=True)
    SCENES[SCENE]="interieurs_001"
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,6.0,5.0),11.8,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json")
    fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__": main()
