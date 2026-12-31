"""E00025 — Lutherie des harmoniques. Invention non canonique.
Instruments d'ornement 3D originaux, muets; aucune musique ou partition.
Source éditable, Blender -- <racine sortie>.
"""
import json,sys,os
from pathlib import Path
from math import sin,cos,pi,tau
from types import SimpleNamespace
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
if os.environ.get("AINCRAD_SOURCE_TOOLS"):
    sys.path.append(os.environ["AINCRAD_SOURCE_TOOLS"])
from interieurs_001_blender import Interieur,exemplaires,cercle
from ensembles_blender import preparer,livrer,SCENES
from maillage import BOIS,FER,LAITON,CHAUX,GRÈS,ÉTOFFE,VITRE
from charpente_logis import Baie,huis,mur,sol,suspension,croisee,point
from boutiques import galerie
from surfaces import verifier_surfaces
CLE="e00025";SCENE="E00025";ID=100025
H=4.578504377;U=3.718764328;B=7.39;F=-7.55;R=-.19
SEUIL=(2969.052976685,1207.103588867);DEHORS=(-.308020886,.951379595)
EPICEA="c9a76e";NOIX="715434";EBENE="473e37";AMBRE="b68a53";LAIT="c2a15f"
BORDEAUX="813e47";NUIT="3c5664";LIN="e2d3b1";LILAS="b4abac";ACIER="434b52"

def luth(m,type_=0,nu=False):
    """Corps bombé avec rosace ajourée, manche, chevilles; pas d'audio."""
    w=(.22,.19,.25)[type_%3];h=(.34,.30,.32)[type_%3];yc=h+.05
    n=40
    def border(i,z=.095,scale=1):
        a=i*tau/n
        y=yc+h*sin(a)*scale
        shape=(1.03-.34*sin(a)) if type_!=2 else (1.0+.10*cos(3*a))
        return (w*cos(a)*shape*scale,y,z)
    co=(0,yc+.045,.10);r=.061 if type_!=1 else .051
    def rosette(i,z=.101):
        a=i*tau/n
        return (r*cos(a),co[1]+r*sin(a),z)
    # Face annulaire : une véritable ouverture entre pourtour et rosace.
    for i in range(n):
        j=(i+1)%n
        m.face([border(i),border(j),rosette(j),rosette(i)],EPICEA,BOIS)
        m.face([rosette(i),rosette(j),rosette(j,.066),rosette(i,.066)],EBENE,BOIS)
        m.face([(0,co[1],.062),rosette(j,.066),rosette(i,.066)],"372c23",BOIS)
    rings=[(.095,1),(.025,.96),(-.065,.75),(-.115,.42),(-.124,.13)]
    for (z,k),(zz,kk) in zip(rings,rings[1:]):
        for i in range(n):
            col=(NOIX,AMBRE,NOIX,EBENE)[(i//2)%4]
            m.face([border(i,z,k),border(i+1,z,k),border(i+1,zz,kk),border(i,zz,kk)],col,BOIS)
    for i in range(n):m.face([(0,yc,-.126),border(i+1,-.124,.13),border(i,-.124,.13)],NOIX,BOIS)
    edge=[border(i,.101,1) for i in range(n)]
    m.courbe(edge+[edge[0]],.009,EBENE,BOIS,6,cap=False)
    cercle(m,(0,co[1],.103),(1,0,0),(0,1,0),r+.015,.010,AMBRE,BOIS,28)
    for k in range(12):
        a=k*tau/12
        m.poutre((.043*cos(a),co[1]+.043*sin(a),.103),(.062*cos(a+.17),co[1]+.062*sin(a+.17),.103),.006,LAIT,BOIS)
    bridge_y=.20 if type_!=1 else .16
    m.taille_douce((0,bridge_y,.112),(w*1.35,.052,.04),EBENE,BOIS,coupe=.012)
    if nu:return
    top=yc+h+.49
    start=yc+h-.025
    m.taille_douce((0,(start+top)*.5,.047),(.082,top-start+.03,.079),NOIX,BOIS,coupe=.016)
    m.taille_douce((0,(start+top)*.5,.101),(.085,top-start+.03,.024),EBENE,BOIS,coupe=.006)
    for k in range(9):
        y=start+.035+(top-start-.04)*k/9
        m.poutre((-.04,y,.119),(.04,y,.119),.004,LAIT,LAITON)
    with m.repere(0,top+.066,.018):
        m.taille_douce((0,0,0),(.115,.19,.065),NOIX,BOIS,coupe=.019)
        for k in range(3):
            y=(k-1)*.056
            m.fut((-.097,y,0),(.097,y,0),.010,.010,LAIT,LAITON,10)
            for s in (-1,1):
                m.boule((s*.098,y,0),(.022,.019,.016),EBENE,BOIS,10,5)
    for k in range(6):
        x=(k-2.5)*.012
        m.poutre((x*1.7,bridge_y,.139),(x,top+.038,.126),.003 if k<3 else .004,LIN if k<3 else LAIT,FER)
    if type_==2:
        # Gouttes de nacre décoratives autour du bas.
        for k in range(9):
            x=(k-4)*.033;y=.12+.006*(k-4)**2
            m.face([(x-.011,y,.106),(x,y+.025,.106),(x+.011,y,.106),(x,y-.025,.106)],LIN,BOIS)
def presentoir(m):
    # Panneau de présentation à deux niveaux, rail et appuis coussinés.
    for x in (-1.68,1.68):
        m.taille_douce((x,1.55,0),(.15,3.10,.59),EBENE,BOIS,coupe=.025)
        m.taille_douce((x,.22,.02),(.26,.41,.69),AMBRE,BOIS,coupe=.024)
    m.taille_douce((0,.24,.0),(3.48,.13,.67),NOIX,BOIS,coupe=.028)
    m.taille_douce((0,1.65,-.281),(3.38,2.80,.055),NUIT,BOIS,coupe=.010)
    for y in (.39,1.96,2.90):
        m.taille_douce((0,y,.07),(3.4,.11,.62),NOIX,BOIS,coupe=.02)
    for y in (.46,2.03):
        for x in (-1.08,-.36,.36,1.08):
            m.taille_douce((x,y,.27),(.40,.078,.18),BORDEAUX,ÉTOFFE,coupe=.028)
    for x in (-1.15,-.38,.38,1.15):
        m.disque(x,3.02,.333,.032,LAIT,LAITON,12,.022)
    pts=[(-1.72+i*.143,3.10+.15*sin(i*pi/24),.32) for i in range(25)]
    m.courbe(pts,.046,AMBRE,BOIS,8)

def harpe(m):
    """Harpe d'ornement dissymétrique, caisse inclinée et colonne galbée."""
    m.taille_douce((-.06,.085,0),(1.54,.17,.60),NOIX,BOIS,coupe=.045)
    m.taille_douce((-.07,.19,0),(1.28,.13,.46),EBENE,BOIS,coupe=.026)
    m.courbe([(-.58,.20,0),(-.64,.52,0),(-.60,1.06,0),(-.56,1.68,0),(-.45,1.98,0)],.084,NOIX,BOIS,10)
    m.courbe([(-.57,.21,.065),(-.63,.55,.06),(-.58,1.12,.06),(-.53,1.65,.06),(-.44,1.97,.06)],.019,AMBRE,BOIS,6)
    neck=[(-.45,1.98,0),(-.31,1.97,0),(-.12,1.82,0),(.06,1.78,0),(.19,1.58,0),(.36,1.50,0),(.56,1.20,0),(.64,1.12,0)]
    m.courbe(neck,.082,NOIX,BOIS,10)
    m.courbe([(x,y+.026,.052) for x,y,z in neck],.023,AMBRE,BOIS,8)
    # Caisse acoustique oblongue, sections en biseau.
    pts=[(-.33,.16),(-.10,.23),(.64,1.12),(.50,1.19),(-.43,.30)]
    for k,(x,y) in enumerate(pts):
        xx,yy=pts[(k+1)%len(pts)]
        m.face([(x,y,-.15),(xx,yy,-.15),(xx,yy,.15),(x,y,.15)],NOIX,BOIS)
    m.face([(x,y,.15) for x,y in pts],EPICEA,BOIS)
    m.face([(x,y,-.15) for x,y in pts[::-1]],AMBRE,BOIS)
    for k in range(18):
        x=-.40+k*.055
        # Interpolation locale sur le col: longueurs purement graphiques.
        top=1.94-.70*((x+.40)/1.04)**1.48
        bottom=max(.25,.36+(x+.23)*1.13)
        m.poutre((x,bottom,.052),(x,top,.052),.0035,LIN if k%4 else LAIT,ÉTOFFE)
        m.fut((x,top,.063),(x,top,.102),.013,.011,LAIT,LAITON,8)
    for k in range(4):
        y=.43+.19*k;x=-.25+.17*k
        m.disque(x,y,.155,.029,EBENE,BOIS,12,.008)
        cercle(m,(x,y,.156),(1,0,0),(0,1,0),.033,.006,AMBRE,BOIS,16)
def tambour(m,r,h,c):
    # Peau tendue et laçage géométrique autour d'une caisse en fûts.
    n=22
    def p(i,y,t):return (t*cos(i*tau/n),y,t*sin(i*tau/n))
    for j in range(n):
        m.face([p(j,.08,r*.78),p(j+1,.08,r*.78),p(j+1,h-.07,r),p(j,h-.07,r)],c if j%3 else NOIX,BOIS)
        m.poutre(p(j,.08,r*.79),p(j,h-.07,r*1.01),.009,EBENE,BOIS)
    for y,rr in ((.09,r*.8),(h-.075,r),(h-.015,r*1.015)):
        cercle(m,(0,y,0),(1,0,0),(0,0,1),rr,.028,NOIX,BOIS,28)
    m.fut((0,h-.032,0),(0,h-.005,0),r*.975,r*.975,LIN,ÉTOFFE,32)
    for j in range(n//2):
        a=2*j; b=2*j+1
        m.poutre(p(a,.10,r*.84),p(b,h-.09,r*1.025),.012,LIN,ÉTOFFE)
        m.poutre(p(b,h-.09,r*1.025),p(a+2,.10,r*.84),.012,LIN,ÉTOFFE)
def flutes(m):
    # Coffret de présentation; objets décoratifs à longueurs/sections différentes.
    m.taille_douce((0,.11,0),(1.55,.22,.73),NOIX,BOIS,coupe=.04)
    m.taille_douce((0,.23,0),(1.40,.035,.61),BORDEAUX,ÉTOFFE,coupe=.013)
    for j,(l,r,c) in enumerate(((.86,.043,AMBRE),(1.10,.035,EPICEA),(.68,.049,NOIX))):
        with m.repere(0,.27,-.20+.20*j,pi/2):
            m.fut((0,0,-l/2),(0,0,l/2),r,r*.91,c,BOIS,14)
            for z in (-l*.43,l*.42):
                cercle(m,(0,0,z),(1,0,0),(0,1,0),r*1.03,.007,LAIT,LAITON,14)
            for k in range(5):m.boule((0,.98*r,-l*.16+k*l*.085),(.012,.006,.012),EBENE,BOIS,9,5)
def rack_percussion(m):
    for x in (-1.05,1.05):
        m.taille_douce((x,.86,0),(.13,1.72,.66),NOIX,BOIS,coupe=.025)
    for y in (.18,.82,1.72):m.taille_douce((0,y,0),(2.23,.10,.72),AMBRE,BOIS,coupe=.022)
    m.bloc((0,.96,-.33),(2.15,1.71,.045),BORDEAUX,BOIS)
    with m.repere(-.59,.24,0):tambour(m,.29,.49,NOIX)
    with m.repere(.51,.24,0):tambour(m,.32,.54,NUIT)
    with m.repere(-.56,.88,0,.1):tambour(m,.32,.30,AMBRE)
    with m.repere(.46,.88,0,-.17):tambour(m,.24,.49,BORDEAUX)
    # Archet / maillets en rangement au-dessus.
    for k in range(3):
        m.fut((-.75+.27*k,1.78,-.20),(.20+.27*k,1.80,.14),.025,.016,NOIX,BOIS,12)
        m.boule((.20+.27*k,1.80,.14),(.065,.065,.065),LIN,ÉTOFFE,12,6)
def etabli_luth(m):
    # Établi de facture instrumentale : formes, éclisses, corps en construction, outils.
    for x in (-1.31,1.31):
        for z in (-.38,.38):
            m.poutre((x*1.04,.02,z*1.18),(x,.91,z*.88),.119,NOIX,BOIS)
        m.poutre((x,.30,-.45),(x,.30,.45),.10,AMBRE,BOIS)
    m.taille_douce((0,.91,0),(3.48,.17,1.19),EPICEA,BOIS,coupe=.038)
    m.taille_douce((0,.36,0),(2.88,.10,.80),NOIX,BOIS,coupe=.02)
    # Corps inachevé, couché sur coussin. Rotation de coordonnées via maillage repère XZ,
    # donc un luth tronqué présenté en biais contre un petit gabarit.
    m.taille_douce((-.56,1.01,-.12),(.96,.078,.69),BORDEAUX,ÉTOFFE,coupe=.025)
    # Contour d'éclisse réellement courbe posé à plat, sans cordes.
    pts=[(-.56+.36*cos(k*tau/40)*(1-.18*sin(k*tau/40)),1.065,-.11+.28*sin(k*tau/40)) for k in range(40)]
    m.courbe(pts+[pts[0]],.023,NOIX,BOIS,8,cap=False)
    for k in range(40):
        a=k*tau/40;b=(k+1)*tau/40
        m.face([(-.56,1.058,-.11),pts[k],pts[(k+1)%40]],EPICEA if k%5 else AMBRE,BOIS)
    for j in range(8):
        x=-.89+.093*j
        m.poutre((x,1.074,-.20),(x+.042,1.074,.12),.009,NOIX,BOIS)
    m.taille_douce((.45,1.04,-.10),(.63,.095,.16),NOIX,BOIS,coupe=.02)
    for k in range(6):
        x=.19+.09*k
        m.poutre((x,1.09,-.17),(x,1.09,-.03),.005,LAIT,LAITON)
    for i,(x,z,a) in enumerate(((1.04,-.26,.32),(1.29,.21,-.57),(.72,.30,.85))):
        with m.repere(x,1.013,z,a):
            m.fut((0,0,-.13),(0,0,.00),.026,.018,NOIX,BOIS,12)
            m.fut((0,0,.00),(0,0,.18),.011,.005,ACIER,FER,8)
    for i in range(4):
        pts=[(.13*cos(k*tau/26),1.035+i*.013,.13*sin(k*tau/26)) for k in range(26)]
        with m.repere(-1.28,0,.29):m.courbe(pts+[pts[0]],.009,LAIT,FER,5,cap=False)
    for i in range(4):m.taille_douce((-1.14+i*.68,.48,0),(.53,.19,.60),NOIX if i%2 else AMBRE,BOIS,coupe=.028)
def coffre_etui(m):
    # Étui à instrument fermé, profil octogonal allongé et attaches.
    m.taille_douce((0,.21,0),(1.80,.38,.72),EBENE,BOIS,coupe=.078)
    m.taille_douce((0,.43,0),(1.83,.11,.76),NOIX,BOIS,coupe=.05)
    for x in (-.60,.60):
        m.bloc((x,.23,.377),(.08,.38,.025),LAIT,FER)
        m.bloc((x,.48,0),(.08,.021,.71),LAIT,FER)
        m.disque(x,.34,.402,.035,LAIT,LAITON,10,.014)
    m.taille_douce((0,.30,.398),(.18,.15,.043),AMBRE,BOIS,coupe=.018)
    m.courbe([(-.13,.37,.415),(-.11,.48,.434),(.11,.48,.434),(.13,.37,.415)],.022,EBENE,BOIS,8)
def tabouret_rond(m):
    for i in range(3):
        a=i*tau/3
        m.courbe([(.25*cos(a),.02,.25*sin(a)),(.22*cos(a),.27,.22*sin(a)),(.18*cos(a),.51,.18*sin(a))],.066,NOIX,BOIS,8)
    m.fut((0,.50,0),(0,.57,0),.32,.34,AMBRE,BOIS,22)
    m.fut((0,.57,0),(0,.66,0),.34,.31,BORDEAUX,ÉTOFFE,24)
    cercle(m,(0,.61,0),(1,0,0),(0,0,1),.333,.014,LIN,ÉTOFFE,24)
def pupitre(m):
    # Support d'exposition décoratif; pages blanches, aucune partition.
    for i in range(3):
        a=i*tau/3
        m.courbe([(0,.27,0),(.24*cos(a),.11,.24*sin(a)),(.40*cos(a),.045,.40*sin(a))],.048,NOIX,BOIS,8)
    m.fut((0,.10,0),(0,1.07,0),.058,.039,NOIX,BOIS,16)
    m.poutre((0,1.03,0),(0,1.18,-.045),.065,AMBRE,BOIS)
    m.face([(-.34,1.02,.22),(.34,1.02,.22),(.34,1.43,-.10),(-.34,1.43,-.1)],NOIX,BOIS)
    m.face([(-.31,1.04,.225),(.31,1.04,.225),(.31,1.40,-.075),(-.31,1.40,-.075)],LIN,ÉTOFFE)
    m.poutre((-.35,1.025,.23),(.35,1.025,.23),.034,AMBRE,BOIS)
    m.poutre((0,1.047,.236),(0,1.395,-.07),.011,NOIX,BOIS)
def panneau_rosaces(m):
    # Frise de motifs ajourés en relief, ni notes ni texte musical.
    m.taille_douce((0,0,0),(2.44,1.13,.069),EBENE,BOIS,coupe=.035)
    for j in range(3):
        x=(j-1)*.79
        m.disque(x,0,.060,.33,EPICEA,BOIS,28,.035)
        cercle(m,(x,0,.083),(1,0,0),(0,1,0),.273,.015,AMBRE,BOIS,36)
        for i in range(8):
            a=i*tau/8
            u=x+.19*cos(a);v=.19*sin(a)
            m.face([(u-.04,v,.086),(u,v+.061,.086),(u+.04,v,.086),(u,v-.061,.086)],EBENE if j%2==0 else BORDEAUX,BOIS)
            m.poutre((x+.05*cos(a),.05*sin(a),.087),(u,v,.087),.010,NOIX,BOIS)
def lit_harmonie(m):
    for x in (-.68,.68):
        for z in (-1.01,1.01):
            m.taille_douce((x,.40,z),(.15,.80,.15),NOIX,BOIS,coupe=.036)
            m.boule((x,.84,z),(.076,.070,.076),AMBRE,BOIS,12,6)
    m.taille_douce((0,.32,0),(1.55,.18,2.19),EBENE,BOIS,coupe=.04)
    m.taille_douce((0,.47,0),(1.51,.20,2.14),LIN,ÉTOFFE,coupe=.075)
    m.taille_douce((0,.63,.24),(1.55,.14,1.51),NUIT,ÉTOFFE,coupe=.065)
    for j in range(9):
        z=-.43+.164*j;m.bloc((0,.704,z),(1.47,.007,.023),LIN if j%2 else BORDEAUX,ÉTOFFE)
    for x in (-.33,.33):
        m.taille_douce((x,.655,-.59),(.58,.17,.40),LIN,ÉTOFFE,coupe=.074)
    m.taille_douce((0,.84,-1.035),(1.44,.68,.11),NOIX,BOIS,coupe=.035)
    for j in range(7):
        x=(j-3)*.18
        m.courbe([(x,.61,-.972),(x,.87,-.972),(x+.03,1.10,-.972)],.022,AMBRE,BOIS,6)
    m.courbe([((k-10)*.072,1.18+.16*sin(k*pi/20),-1.065) for k in range(21)],.043,EBENE,BOIS,8)
def nattes(m,x,y,z,w,l,base):
    m.taille_douce((x,y+.017,z),(w,.031,l),base,ÉTOFFE,coupe=.012)
    for s in (-1,1):
        m.bloc((x+s*(w*.5-.07),y+.036,z),(.05,.007,l-.08),LIN,ÉTOFFE)
        for i in range(16):
            u=x+(i-7.5)*w/17
            m.poutre((u,y+.021,z+s*l*.5),(u+.018,y+.021,z+s*(l*.5+.08)),.007,LIN,ÉTOFFE)
    for k in range(7):
        v=z+(k-3)*l*.13
        for sign in (-1,1):
            m.poutre((x-.22*w,y+.039,v+sign*.09),(x+.22*w,y+.039,v-sign*.09),.009,AMBRE if k%2 else LIN,ÉTOFFE)
def vitrage_harmonie(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    p=("c2d5d9","aebdc4") if typ=="depoli_bleu" else ("dbd5c2","c9c4b5")
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),p[0],VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),p[1],VITRE)
class BaieHarmonie(Baie):
    def poser(self,d,origine,a,ep):
        if not self.type.startswith("depoli"):return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage_harmonie,self.w,self.h,self.type,self.couleur,ep)
def reserve_eclisses(m):
    # Tiroirs bas, éclisses non montées, rouleaux et gabarits ; pas un clone du rayon de vente.
    for x in (-1.68,1.68):m.taille_douce((x,1.55,0),(.15,3.10,.59),EBENE,BOIS,coupe=.025)
    m.bloc((0,1.60,-.281),(3.38,2.88,.055),NUIT,BOIS)
    for y in (.22,.80,1.62,2.44,3.08):m.taille_douce((0,y,0),(3.39,.11,.62),NOIX,BOIS,coupe=.028)
    for j in range(2):
        for i in range(4):
            x=(i-1.5)*.81;y=.40+j*.21
            m.taille_douce((x,y,.325),(.75,.18,.044),AMBRE if j else EPICEA,BOIS,coupe=.016);m.disque(x,y,.355,.029,LAIT,LAITON,10,.015)
    for i in range(5):
        x=(i-2)*.61
        m.courbe([(x+.235*cos(a*pi/12),.88+.52*sin(a*pi/12),.05+.021*i) for a in range(13)],.042,EPICEA if i%2 else AMBRE,BOIS,8)
        m.poutre((x-.235,.88,.05+.021*i),(x-.235,1.12,.05+.021*i),.040,NOIX,BOIS)
        m.poutre((x+.235,.88,.05+.021*i),(x+.235,1.12,.05+.021*i),.040,NOIX,BOIS)
    for i in range(6):
        x=(i-2.5)*.53
        m.fut((x,1.70,0),(x,2.18,0),.15,.15,LIN,ÉTOFFE,16)
        for y in (1.75,2.11):cercle(m,(x,y,0),(1,0,0),(0,0,1),.15,.014,BORDEAUX,ÉTOFFE,16)
    for i in range(4):
        x=(i-1.5)*.75;m.taille_douce((x,2.66,0),(.60,.28,.49),AMBRE,BOIS,coupe=.036)
def chevet_lyre(m):
    for x in (-.26,.26):
        for z in (-.26,.26):m.courbe([(x,.025,z),(x*1.1,.19,z),(x*.85,.45,z)],.048,NOIX,BOIS,7)
    m.taille_douce((0,.48,0),(.70,.21,.65),EBENE,BOIS,coupe=.028)
    m.taille_douce((0,.64,0),(.77,.12,.75),EPICEA,BOIS,coupe=.044)
    m.taille_douce((0,.48,.34),(.57,.16,.03),AMBRE,BOIS,coupe=.016)
    m.disque(0,.48,.363,.042,LAIT,LAITON,12,.020)
    m.fut((-.15,.705,-.08),(-.15,.76,-.08),.11,.12,NOIX,BOIS,16)
    m.poutre((-.15,.76,-.08),(-.15,1.08,-.08),.040,LAIT,LAITON)
    m.fut((-.15,1.06,-.08),(-.15,1.29,-.08),.155,.10,LIN,ÉTOFFE,18)
    cercle(m,(-.15,1.06,-.08),(1,0,0),(0,0,1),.155,.012,AMBRE,BOIS,18)
    m.taille_douce((.19,.735,.12),(.25,.05,.22),BORDEAUX,BOIS,coupe=.025)
def coffre_prive(m):
    m.taille_douce((0,.35,0),(1.21,.69,.78),NOIX,BOIS,coupe=.043)
    m.taille_douce((0,.73,0),(1.26,.11,.84),EPICEA,BOIS,coupe=.038)
    for x in (-.42,.42):
        m.bloc((x,.36,.404),(.065,.64,.029),EBENE,BOIS)
        m.bloc((x,.79,0),(.065,.027,.79),EBENE,BOIS)
    m.disque(0,.42,.421,.048,LAIT,LAITON,12,.022)
    for j in range(3):m.taille_douce((-.10,.82+j*.066,0),(.73,.065,.51),LIN if j%2 else NUIT,ÉTOFFE,coupe=.022)
def table_pause(m):
    for x in (-.43,.43):
        for z in (-.29,.29):m.courbe([(x,.025,z),(x*1.1,.24,z),(x*.9,.68,z)],.054,NOIX,BOIS,7)
    m.taille_douce((0,.73,0),(1.13,.14,.81),EPICEA,BOIS,coupe=.053)
    m.taille_douce((-.15,.806,0),(.61,.024,.72),BORDEAUX,ÉTOFFE,coupe=.018)
    # Deux tasses et un carnet vierge, aucun document musical ni logo.
    for x,z in ((-.37,.12),(.31,-.18)):
        m.fut((x,.807,z),(x,.938,z),.059,.071,LIN,GRÈS,14)
        cercle(m,(x,.942,z),(1,0,0),(0,0,1),.071,.009,AMBRE,GRÈS,14)
        m.courbe([(x+.061,.837,z),(x+.108,.86,z),(x+.102,.913,z),(x+.062,.917,z)],.011,LIN,GRÈS,6)
    m.taille_douce((.31,.831,.15),(.28,.047,.22),NUIT,BOIS,coupe=.011)
def panneau_formes(m):
    m.taille_douce((0,0,0),(2.18,1.29,.11),NOIX,BOIS,coupe=.033)
    for x in (-.96,.96):
        m.poutre((x,-1.44,.03),(x,-.55,.03),.088,NOIX,BOIS)
        m.taille_douce((x,-1.41,.10),(.19,.10,.27),AMBRE,BOIS,coupe=.02)
    for i in range(3):
        x=(i-1)*.70
        m.taille_douce((x,0,.063),(.61,1.13,.036),EPICEA,BOIS,coupe=.023)
        pts=[(x+.23*cos(a*tau/24),.03+.43*sin(a*tau/24),.089) for a in range(25)]
        m.courbe(pts,.017,EBENE,BOIS,6)
        for j in range(3):m.poutre((x-.18,-.21+j*.22,.091),(x+.18,-.21+j*.22,.091),.012,AMBRE,BOIS)
def construire():
    d=Interieur(ID,"Lutherie des harmoniques","Porte de la lutherie",SEUIL,DEHORS,ambiance="boutique",recul=1.54)
    d.plan.update(superpose=True,court="Lutherie",largeur_entree=1.18,largeur_sortie=1.18,portee=2.92,accueil=1.29,
                  eclairage={"fond":"aebdcb","ambiant":"d4d8dc","energie":.255,"brume":"a6b0bd","densite":.002,"lueur":.37})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"cfcbce",.92),(1,H,U-.19,"e3d6c6",.72)):
        sx=2.174622233/2.26;sz=8.227310073/10.24;fy=H/3.829
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,2.174622233,3.278730478,ferme=True,couleur="a13d39",modele="PorteHarmonie"));continue
                ferme=(i+8*4+j*5+niveau*3)%11==3
                typ="clos" if ferme else ("jour" if niveau and j in (0,2) else ("depoli_bleu" if j%2 else "depoli_miel"))
                res.append(BaieHarmonie(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,
                  (1.376 if niveau else 1.481)*fy,typ,f"Harmonie{niveau}{int(j%2)}"+typ.title().replace("_",""),BORDEAUX))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,16.011377856,sx),ton=col,lambris=lambris,bois=NOIX)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,16.011377856,sx),ton=col,lambris=lambris,bois=NOIX)
        for signe,j in ((-1,3),(1,1)):
            mur(d,signe*B,(F+R)/2,R-F,ht,y=y,a=signe*pi/2,baies=baies(j,2,8.227310073,sz),ton=col,lambris=lambris,bois=NOIX)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("888b8e","999999","95918d","a1a1a0"),module=(.88,.49),joindre=.008)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-4.43,4.43,-6.14,1.54),teinte=NOIX,lames=("9a7a5c","b69872","a58765","a68a69"))
    # Instrument models are separate shared meshes whose poses are indexed, not copied geometry.
    d.serie("PresentoirCordes",(-6.15,0,-3.11),-pi/2,presentoir)
    d.bloc((-6.15,1.65,-3.11),(.70,3.30,3.53));d.repere("Luths et éclisses",-4.63,-3.11)
    for j in range(4):
        z=-3.11-(-1.08+j*.72)
        d.serie("Luth"+str(j%3),(-5.84,.45,z),-pi/2,luth,j%3)
        d.serie("LuthNu"+str(j%3),(-5.84,2.02,z),-pi/2,luth,j%3,True)
    d.serie("HarpeArquee",(5.43,0,-2.14),pi/2,harpe)
    d.bloc((5.43,1.08,-2.14),(.64,2.16,1.58));d.repere("Harpe",4.0,-2.14)
    d.serie("Percussions",(6.22,0,-4.75),pi/2,rack_percussion)
    d.bloc((6.22,1.0,-4.75),(.75,2.0,2.27));d.repere("Tambours",4.83,-4.75)
    d.serie("EtabliLuthier",(-1.17,0,-3.20),0,etabli_luth)
    d.bloc((-1.17,.65,-3.20),(3.50,1.3,1.28));d.repere("Facture",-.98,-2.05)
    d.serie("TabouretVelours",(1.38,0,-4.32),0,tabouret_rond)
    d.bloc((1.38,.34,-4.32),(.69,.68,.69));d.repere("Assise",2.32,-4.32)
    d.serie("PanneauRosaces",(1.69,1.72,-5.27),0,panneau_rosaces)
    d.serie("Etui",(-6.62,0,-5.92),-pi/2,coffre_etui)
    d.bloc((-6.62,.25,-5.92),(.81,.50,1.85));d.serie("Flutes",(-6.62,.495,-5.92),-pi/2,flutes)
    nattes(d.lot("TapisVente"),3.65,0,-2.40,2.18,2.65,BORDEAUX)
    nattes(d.lot("TapisAccueil"),0,0,-1.25,1.42,1.64,NUIT)
    # Niveau de détente et rangement, luths sur une autre rangée (réutilisation des meshes).
    d.serie("ReserveEclisses",(-6.12,H,-3.56),-pi/2,reserve_eclisses)
    d.bloc((-6.12,H+1.65,-3.56),(.70,3.30,3.53));d.repere("Réserve des cordes",-4.66,-3.56,H)
    d.serie("Pupitre",(-2.70,H,-3.38),-.26,pupitre)
    d.bloc((-2.70,H+.74,-3.38),(.82,1.48,.82));d.repere("Salon d'essai",-1.56,-3.38,H)
    d.serie("TabouretVelours",(-2.56,H,-1.83),0,tabouret_rond)
    d.bloc((-2.56,H+.34,-1.83),(.69,.68,.69))
    d.serie("LitHarmonie",(5.41,H,-2.70),0,lit_harmonie)
    d.bloc((5.41,H+.70,-2.70),(1.58,1.40,2.20));d.repere("Logis",3.95,-2.70,H)
    d.serie("Etui",(5.84,H,-4.89),pi/2,coffre_etui)
    d.bloc((5.84,H+.25,-4.89),(.81,.50,1.85));d.repere("Étuis",4.40,-4.89,H)
    d.serie("Flutes",(5.84,H+.495,-4.89),pi/2,flutes)
    d.serie("ChevetLyre",(6.66,H,-2.95),0,chevet_lyre)
    d.bloc((6.66,H+.66,-2.95),(.80,1.32,.78));d.repere("Chevet",6.66,-1.89,H)
    d.serie("CoffrePrive",(-4.65,H,-1.16),0,coffre_prive)
    d.bloc((-4.65,H+.50,-1.16),(1.29,1.00,.87));d.repere("Linge",-3.61,-1.16,H)
    d.serie("TablePause",(1.86,H,-1.07),0,table_pause)
    d.bloc((1.86,H+.49,-1.07),(1.17,.98,.85));d.repere("Pause",1.86,-2.08,H)
    d.serie("TabouretVelours",(.81,H,-1.07),0,tabouret_rond)
    d.bloc((.81,H+.34,-1.07),(.69,.68,.69))
    d.serie("PanneauFormes",(.25,H+1.46,-5.27),0,panneau_formes)
    d.bloc((.25,H+1.05,-5.18),(2.20,2.1,.30))
    nattes(d.lot("TapisEssai"),-.84,H,-3.52,2.24,2.42,NUIT)
    nattes(d.lot("TapisLogis"),3.81,H,-2.60,.98,2.42,BORDEAUX)
    # Ambiance distincte, lanternes concentrées dans les zones de travail.
    for y,ceil,poses in ((0,H-.28,((-4.33,-2.87,1.52),(-.91,-3.20,1.90),(4.20,-2.80,1.44),(3.88,-4.83,1.06))),
                          (H,H+U-.25,((-4.14,-3.36,1.32),(-.26,-3.56,1.27),(4.16,-3.46,1.05)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.60,ceil,taille=.43,teinte="fce0ac" if y==0 else "ffebc5",niveau=e,rayon=4.8)
    d.vue("entree",(0,1.67,-1.49),(-2.05,1.15,-3.36),68)
    d.vue("luths",(-4.12,1.67,-3.11),(-6.15,1.52,-3.11),62)
    d.vue("facture",(-.98,1.67,-1.88),(-1.17,1.04,-3.20),64)
    d.vue("harpe",(3.53,1.67,-2.14),(5.43,1.15,-2.14),61)
    d.vue("tambours",(4.10,1.67,-4.72),(6.22,1.10,-4.75),60)
    d.vue("flutes",(-4.7,1.67,-4.89),(-6.62,.68,-5.92),57)
    d.vue("contrechamp",(0,1.67,-4.87),(3.35,1.3,-1.83),68)
    d.vue("reserve",(-4.08,H+1.67,-3.56),(-6.12,H+1.45,-3.56),60,1)
    d.vue("essai",(-.84,H+1.67,-3.26),(-2.70,H+1.03,-3.38),60,1)
    d.vue("logis",(2.86,H+1.67,-2.64),(5.41,H+.86,-2.70),62,1)
    d.vue("etuis",(3.88,H+1.67,-4.70),(5.84,H+.65,-4.89),56,1)
    d.vue("chevet",(6.66,H+1.67,-1.89),(6.66,H+.48,-2.59),63,1)
    d.vue("linge",(-3.61,H+1.67,-1.16),(-4.65,H+.86,-1.16),63,1)
    d.vue("pause",(1.86,H+1.67,-2.08),(1.86,H+.82,-1.07),63,1)
    d.plan["vues"]["montee"][0]=-4.43-.936;d.plan["vues"]["descente"][0]=4.43+.966
    d.plan["parcours"]=[[0,-1.79],[-.98,-2.05],[-3.35,-2.05],[-4.63,-3.11],[-4.54,-4.65],[-4.14,-4.9],[0,-4.96],[2.32,-4.96],[2.32,-4.32],[4.83,-4.75],[4.0,-2.14],[2.56,-1.76],[2.32,-1.88],[2.32,-4.96],[0,-4.96],[-4.16,-4.96],[-5.366,-4.87],[-5.366,-6.14],[-4.43,-6.14],
      [4.43,-6.14,H],[5.396,-6.14,H],[5.10,-6.14,H],[5.10,-4.99,H],[4.40,-4.89,H],[3.95,-2.70,H],[1.0,-2.77,H],[-1.56,-3.38,H],[-1.32,-4.8,H],[-4.66,-4.8,H],[-4.66,-3.56,H],[-4.66,-4.80,H],[-.72,-4.80,H],[4.40,-4.80,H],[5.10,-4.99,H],[5.10,-6.14,H],[5.396,-6.14,H],[4.43,-6.14,H],[-4.43,-6.14],[-5.366,-6.14],[-5.366,-4.87],[-4.63,-3.11],[-3.35,-2.05],[-.98,-2.05],[0,-1.29]]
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
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,5.1,5.0),12.4,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
