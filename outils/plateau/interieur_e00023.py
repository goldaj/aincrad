"""E00023, Ébénisterie des arches : invention de jeu non canonique.
Assemblages, placages, courbes et marqueterie modélisés, volumes isolés aux dimensions Cite2.
Rejouer Blender -- <racine sortie>. Aucun actif externe.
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
CLE="e00023";SCENE="E00023";ID=100023
H=4.190846782;U=3.233325104;B=7.44;F=-10.20;R=-.19
SEUIL=(2558.520902405,1205.470266724);DEHORS=(-.368124538,.929776492)
NOIX="68523e";MIEL="b48a56";ERABLE="d5b987";CHENE="8b6a48";FONCE="443e34"
BLEU="475e70";PRUNE="71616f";LIN="e1d3b2";SAB="a6a18b";VERT="77917c"
LAIT="c2a15f";ACIER="414850"

def pied_cambrure(m,x,z,s=1,h=.65):
    # Jambage galbé : sections rectangulaires décalées, non simple cylindre.
    ys=(.025,.10,.26,.45,h)
    coords=[(x+s*.065,z), (x+s*.082,z), (x+s*.025,z), (x-s*.035,z), (x,z)]
    tailles=(.058,.064,.043,.039,.079)
    rs=[]
    for y,(a,b),r in zip(ys,coords,tailles):
        rs.append([(a-r,y,b-r),(a+r,y,b-r),(a+r,y,b+r),(a-r,y,b+r)])
    for i,(a,b) in enumerate(zip(rs,rs[1:])):
        for j in range(4):m.face([a[j],a[(j+1)%4],b[(j+1)%4],b[j]],NOIX if i!=2 else CHENE,BOIS)
    m.face(rs[0][::-1],NOIX,BOIS);m.face(rs[-1],NOIX,BOIS)
    m.taille_douce((x,h-.02,z),(.18,.11,.18),ERABLE,BOIS,coupe=.022)
def losange_boiserie(m,x,y,z,w,h,base=ERABLE,accent=MIEL):
    # Placage en éventail : triangles contrastés, légèrement en relief.
    for i,(a,b) in enumerate((((x-w*.5,y,z),(x,y+h*.5,z)),((x,y+h*.5,z),(x+w*.5,y,z)),
      ((x+w*.5,y,z),(x,y-h*.5,z)),((x,y-h*.5,z),(x-w*.5,y,z)))):
        m.face([(x,y,z),a,b],base if i%2 else accent,BOIS)
    pts=[(x-w*.5,y,z+.004),(x,y+h*.5,z+.004),(x+w*.5,y,z+.004),(x,y-h*.5,z+.004)]
    for a,b in zip(pts,pts[1:]+pts[:1]):m.poutre(a,b,.010,FONCE,BOIS)
def armoire_archee(m):
    # Étagères ouvertes côté droit et panneau marqueté côté gauche.
    for x in (-1.20,1.20):
        for z in (-.34,.34): pied_cambrure(m,x,z,-1 if x<0 else 1,.42)
    m.taille_douce((0,.49,0),(2.62,.18,.84),NOIX,BOIS,coupe=.027)
    m.taille_douce((0,1.53,-.37),(2.54,2.01,.07),CHENE,BOIS,coupe=.025)
    for x in (-1.23,.05,1.23):
        m.taille_douce((x,1.49,0),(.13,2.01,.80),NOIX,BOIS,coupe=.021)
    for y in (.60,1.08,1.56,2.05):
        m.taille_douce((.64,y,0),(1.17,.085,.74),MIEL,BOIS,coupe=.016)
    # Panneau plein avec cadre cintré et placage à losanges.
    m.taille_douce((-.59,1.52,.40),(1.16,1.83,.083),NOIX,BOIS,coupe=.035)
    m.taille_douce((-.59,1.50,.453),(.98,1.54,.037),ERABLE,BOIS,coupe=.024)
    for y in (1.10,1.50,1.90):losange_boiserie(m,-.59,y,.474,.70,.34,MIEL,NOIX)
    for x in (-1.06,-.12):
        m.poutre((x,.68,.481),(x,2.22,.481),.030,NOIX,BOIS)
    m.boule((-.20,1.39,.49),(.039,.039,.034),LAIT,LAITON,14,7)
    for y in (.67,1.18,1.65):
        for k in range(2):
            x=.24+.50*k
            m.taille_douce((x,y+.12,-.05),(.39,.24,.46),ERABLE if k else NOIX,BOIS,coupe=.03)
            m.taille_douce((x,y+.24,-.05),(.42,.055,.49),NOIX if k else MIEL,BOIS,coupe=.024)
            m.disque(x,y+.13,.19,.037,LAIT,LAITON,10,.014)
    # Corniche arquée ; une lame courbe et trois médaillons.
    m.taille_douce((0,2.53,.02),(2.69,.13,.91),NOIX,BOIS,coupe=.04)
    pts=[((i-12)/12*1.25,2.56+.25*sin(i*pi/24),.43) for i in range(25)]
    m.courbe(pts,.055,ERABLE,BOIS,8)
    for k in (-1,0,1):m.disque(k*.42,2.64,.45,.048,LAIT,LAITON,14,.028)

def banc_cintré(m):
    # Méridienne d'ébéniste : pieds courbes, dos asymétrique, assise et galon en relief.
    for x in (-.84,.84):
        for z in (-.36,.36):pied_cambrure(m,x,z,1 if x>0 else -1,.48)
    m.taille_douce((0,.47,0),(2.12,.15,.96),NOIX,BOIS,coupe=.05)
    m.taille_douce((0,.60,0),(2.04,.18,.91),BLEU,ÉTOFFE,coupe=.078)
    m.courbe([(-.94,.69,-.39),(0,.70,-.414),(.96,.69,-.39),(1.01,.655,.03),(.93,.68,.39),(0,.69,.43),(-.94,.68,.39),(-1.01,.655,.02),(-.94,.69,-.39)],.012,LIN,ÉTOFFE,6)
    # dossier sculpté s'élevant à gauche ; montants cintrés et coussins à la forme.
    pts=[(-1.0+i*.083,1.31-.53*(i/24)**1.35,-.43) for i in range(25)]
    m.courbe(pts,.054,ERABLE,BOIS,8)
    for i in range(12):
        x=-.94+i*.167; y=1.28-.52*(i/12)**1.35
        m.courbe([(x,.55,-.42),(x+.018,.80,-.48),(x,y,-.43)],.032,NOIX,BOIS,6)
    for k in range(8):
        x=-.90+.235*k;y=1.24-.50*(k/8)**1.35
        m.taille_douce((x,(.67+y)*.5,-.397),(.24,max(.10,y-.67),.076),BLEU,ÉTOFFE,coupe=.025)
    m.taille_douce((-.66,.75,-.10),(.45,.14,.53),PRUNE,ÉTOFFE,coupe=.055)
    m.poutre((-.84,.80,-.22),(-.49,.80,-.22),.010,LIN,ÉTOFFE)
    m.courbe([(-1.01,.62,.34),(-1.03,.82,.22),(-.97,1.02,-.04),(-.88,1.26,-.37)],.055,NOIX,BOIS,8)

def table_marqueterie(m):
    # Table octogonale à pied central, plateau étoilé.
    for k in range(4):
        a=k*tau/4
        m.courbe([(0,.34,0),(.23*cos(a),.16,.23*sin(a)),(.47*cos(a),.06,.47*sin(a)),(.56*cos(a),.055,.56*sin(a))],.059,NOIX,BOIS,8)
    m.fut((0,.08,0),(0,.69,0),.115,.16,CHENE,BOIS,18)
    m.fut((0,.69,0),(0,.775,0),.59,.66,NOIX,BOIS,8)
    for j in range(16):
        a=j*tau/16;b=(j+1)*tau/16
        r0=.58 if j%2==0 else .30;r1=.58 if (j+1)%2==0 else .30
        m.face([(0,.779,0),(r0*cos(a),.779,r0*sin(a)),(r1*cos(b),.779,r1*sin(b))],ERABLE if j%2 else MIEL,BOIS)
        # anneau de placage autour de l'étoile
        m.face([(r0*cos(a),.780,r0*sin(a)),(.627*cos(a),.780,.627*sin(a)),(.627*cos(b),.780,.627*sin(b)),(r1*cos(b),.780,r1*sin(b))],CHENE,BOIS)
    m.fut((.20,.78,.05),(.20,.83,.05),.09,.08,NOIX,BOIS,12)
    m.fut((.20,.835,.05),(.20,.887,.05),.055,.058,LAIT,LAITON,12)

def etabli_joint(m):
    # Grand travail sur tréteaux assemblés, chevalets/serre-joints/débit et sculpture.
    for x in (-1.25,1.25):
        for z in (-.40,.40):
            m.poutre((x*1.07,.025,z*1.18),(x,.87,z*.75),.126,CHENE,BOIS)
        m.taille_douce((x,.23,0),(.17,.14,1.01),NOIX,BOIS,coupe=.022)
        m.poutre((x,.26,-.47),(x,.71,.40),.08,MIEL,BOIS)
    m.taille_douce((0,.90,0),(3.36,.17,1.24),MIEL,BOIS,coupe=.033)
    m.bloc((0,.36,0),(2.76,.11,.85),CHENE,BOIS)
    for x in (-1.05,1.04):
        # Serre-joints décoratifs visibles, structure rigide.
        m.poutre((x,.78,.66),(x,1.22,.66),.083,ACIER,FER)
        m.poutre((x,1.22,.66),(x,1.22,.29),.076,ACIER,FER)
        m.fut((x,1.19,.30),(x,1.05,.30),.024,.024,ACIER,FER,12)
        m.taille_douce((x,1.038,.30),(.12,.06,.12),NOIX,BOIS,coupe=.012)
        m.poutre((x-.10,1.07,.68),(x+.10,1.07,.68),.022,LAIT,LAITON)
    # Pièce de marqueterie et outils distincts en cours.
    m.taille_douce((.22,1.01,-.11),(1.46,.06,.67),NOIX,BOIS,coupe=.012)
    for k in range(5):
        x=-.35+.26*k
        for sign in (-1,1):
            m.face([(x,1.043,-.10),(x+.11,1.043,-.10+sign*.25),(x+.22,1.043,-.10),(x+.11,1.043,-.1-sign*.08)],ERABLE if sign==1 else CHENE,BOIS)
    for i,(x,z,a) in enumerate(((-1.04,-.26,.1),(-1.31,.10,-.43),(-.70,.31,.52))):
        with m.repere(x,1.006,z,a):
            m.fut((0,0,-.12),(0,0,.03),.029,.018,NOIX,BOIS,12)
            m.fut((0,0,.03),(0,0,.18),.011,.005,ACIER,FER,8)
    with m.repere(1.25,1.013,-.27,.63):
        m.taille_douce((0,0,0),(.30,.09,.16),NOIX,BOIS,coupe=.025)
        m.taille_douce((0,.08,.03),(.12,.13,.14),ERABLE,BOIS,coupe=.04)
    for k in range(4):
        x=-1.05+.28*k
        m.taille_douce((x,.43,-.11),(.22,.055,.51),ERABLE if k%2 else CHENE,BOIS,coupe=.008)
    # Sapin de copeaux de bois à larges rubans visibles sur la table.
    for i in range(8):
        x=.50+.09*cos(i*2.7);z=.23+.19*sin(i*2.7)
        m.courbe([(x,1.02,z),(x+.045,1.08,z+.018),(x+.076,1.07,z+.052),(x+.092,1.03,z+.071)],.012,ERABLE,BOIS,6)

def finition_marque(m):
    # Table supérieure, plateau à placages, tiroirs et rangement distincts de l'établi bas.
    for x in (-1.13,1.13):
        for z in (-.37,.37):pied_cambrure(m,x,z,-1 if x<0 else 1,.68)
    m.taille_douce((0,.83,0),(2.81,.15,1.04),ERABLE,BOIS,coupe=.042)
    m.taille_douce((0,.61,-.04),(2.61,.26,.88),NOIX,BOIS,coupe=.022)
    for k in (-1,0,1):
        cx=k*.87
        m.taille_douce((cx,.63,.424),(.81,.196,.05),MIEL,BOIS,coupe=.02)
        m.disque(cx,.63,.466,.033,LAIT,LAITON,10,.014)
    # Panneaux de placage, motifs en étoile non identiques au plateau de la table d'exposition.
    with m.repere(-.60,.91,-.06,-.12):
        m.taille_douce((0,.025,0),(1.05,.05,.67),NOIX,BOIS,coupe=.016)
        for k in range(12):
            a=k*tau/12;b=(k+1)*tau/12
            m.face([(0,.053,0),(.30*cos(a),.053,.30*sin(a)),(.30*cos(b),.053,.30*sin(b))],ERABLE if k%2 else CHENE,BOIS)
        for k in (-1,1):
            m.poutre((k*.46,.055,-.27),(k*.46,.055,.27),.019,MIEL,BOIS)
    for k,c in enumerate((PRUNE,LIN,BLEU)):
        with m.repere(.78,.93+.046*k,.24,.08*(k-1)):
            m.taille_douce((0,0,0),(.54,.043,.35),c,ÉTOFFE,coupe=.020)
    for i,(x,z) in enumerate(((.30,-.24),)):
        m.fut((x,.91,z),(x,1.05+.013*i,z),.076,.065,VERT if i==0 else MIEL,GRÈS,14)
    with m.repere(.87,.914,-.25):outils_placage(m)
    with m.repere(.17,.921,.25,.24):
        m.taille_douce((0,.033,0),(.21,.066,.094),NOIX,BOIS,coupe=.02)
        for k in range(9):m.poutre((-.09+k*.022,0,0),(-.09+k*.022,-.025,.024),.014,LIN,ÉTOFFE)

def rack_planches(m):
    # Réserve de bois brut et petits quartiers sculptés, hauteur variée.
    for x in (-1.28,1.28):
        m.taille_douce((x,1.19,-.25),(.16,2.38,.14),NOIX,BOIS,coupe=.028)
        m.poutre((x,.075,-.29),(x,.075,.32),.15,CHENE)
    for y in (.30,1.12,2.03):
        m.poutre((-1.37,y,-.26),(1.37,y,-.26),.125,CHENE,BOIS)
    for k in range(8):
        x=-1.08+.31*k;h=1.26+.23*(k%4)
        with m.repere(x,.16,0,.03*(k-3)):
            m.taille_douce((0,h*.5+.02,.02),(.22,.99*h,.13),(MIEL,NOIX,ERABLE,CHENE)[k%4],BOIS,coupe=.015)
            # Une ligne de veinage en relief, distincte du matériau fourni.
            m.courbe([(-.056,.13,.097),(-.037,.42,.099),(-.064,h*.6,.099),(-.028,h*.92,.096)],.009,CHENE,BOIS,6)
    m.poutre((-1.30,1.02,.16),(1.30,1.02,.16),.087,NOIX,BOIS)
    m.taille_douce((0,2.26,.02),(2.72,.10,.56),MIEL,BOIS,coupe=.024)

def panneau_arches(m):
    # Trois panneaux d'essais de sculpture sur le flanc de la volée.
    m.taille_douce((0,0,0),(2.44,1.09,.067),NOIX,BOIS,coupe=.021)
    for k in (-1,0,1):
        cx=k*.77
        m.taille_douce((cx,-.012,.045),(.67,.89,.036),ERABLE,BOIS,coupe=.027)
        pts=[(cx+.24*cos(j*pi/16),.12+.32*sin(j*pi/16),.078) for j in range(17)]
        m.courbe(pts,.029,NOIX,BOIS,8)
        m.poutre((cx-.24,.12,.078),(cx-.24,-.36,.078),.044,NOIX,BOIS)
        m.poutre((cx+.24,.12,.078),(cx+.24,-.36,.078),.044,NOIX,BOIS)
        losange_boiserie(m,cx,-.12,.081,.36,.33,MIEL,CHENE)
def lit_panneaux(m):
    # Lit d'exposition haut, panneaux ajourés et courtes colonnettes.
    for x in (-.77,.77):
        for z in (-1.06,1.06):pied_cambrure(m,x,z,1 if x>0 else -1,.51)
    m.taille_douce((0,.43,0),(1.73,.19,2.26),NOIX,BOIS,coupe=.04)
    m.taille_douce((0,.59,0),(1.68,.22,2.19),LIN,ÉTOFFE,coupe=.077)
    m.taille_douce((0,.74,.24),(1.72,.14,1.62),PRUNE,ÉTOFFE,coupe=.052)
    for i in range(7):
        z=-.40+i*.22
        for j in range(-2,3):
            x=j*.29
            m.face([(x,.812,z-.062),(x+.12,.812,z),(x,.812,z+.062),(x-.12,.812,z)],BLEU if i%2 else LIN,ÉTOFFE)
    for x in (-.38,.38):
        m.taille_douce((x,.75,-.64),(.65,.20,.40),LIN,ÉTOFFE,coupe=.077)
        m.poutre((x-.24,.854,-.61),(x+.24,.854,-.61),.010,MIEL,ÉTOFFE)
    m.taille_douce((0,.92,-1.11),(1.71,.82,.12),NOIX,BOIS,coupe=.044)
    m.taille_douce((0,1.00,-1.026),(1.46,.55,.055),ERABLE,BOIS,coupe=.026)
    for k in (-1,0,1):losange_boiserie(m,k*.43,1.0,-.989,.38,.43,CHENE,MIEL)
    m.courbe([((k-10)*.082,1.34+.20*sin(k*pi/20),-1.10) for k in range(21)],.048,ERABLE,BOIS,8)
def console_finie(m):
    # Console de finition basse, portes, fioles de cire et brosses.
    for x in (-.82,.82):
        for z in (-.32,.32):pied_cambrure(m,x,z,1 if x>0 else -1,.35)
    m.taille_douce((0,.71,0),(1.95,.76,.76),NOIX,BOIS,coupe=.03)
    for k in (-1,1):
        m.taille_douce((k*.47,.69,.405),(.85,.60,.056),ERABLE,BOIS,coupe=.022)
        losange_boiserie(m,k*.47,.69,.444,.61,.43,MIEL,CHENE)
        m.disque(k*.17,.68,.47,.026,LAIT,LAITON,8,.022)
    m.taille_douce((0,1.13,0),(2.04,.12,.84),CHENE,BOIS,coupe=.04)
    for i,(x,z,c) in enumerate(((-.72,-.16,MIEL),(-.43,.02,VERT),(-.08,-.21,NOIX))):
        m.fut((x,1.2,z),(x,1.32+.045*i,z),.095,.071,c,GRÈS,16)
        m.fut((x,1.32+.045*i,z),(x,1.37+.045*i,z),.072,.065,LAIT,LAITON,16)
    for i,(x,z,a) in enumerate(((.30,.16,-.4),(.61,-.08,.8))):
        with m.repere(x,1.20,z,a):
            m.taille_douce((0,.034,0),(.22,.065,.09),CHENE,BOIS,coupe=.025)
            for k in range(8):
                m.fut((-.09+k*.025,0,0),(-.09+k*.025,-.025,.03),.014,.010,LIN,ÉTOFFE,6)
    m.taille_douce((.72,1.21,.25),(.38,.034,.22),PRUNE,ÉTOFFE,coupe=.012)
def casier_essences(m):
    # Stockage haut : tiroirs bas, placages minces verticaux, arcs préformés.
    for x in (-1.20,1.20):
        m.taille_douce((x,1.28,0),(.16,2.56,.82),CHENE,BOIS,coupe=.035)
    m.bloc((0,1.23,-.36),(2.28,2.41,.08),NOIX,BOIS)
    m.taille_douce((0,.10,0),(2.61,.20,.88),FONCE,BOIS,coupe=.036)
    for j in range(2):
        for i in range(3):
            x=(i-1)*.76;y=.30+j*.34
            m.taille_douce((x,y,.39),(.70,.30,.065),(ERABLE,MIEL,CHENE)[i],BOIS,coupe=.023)
            m.bloc((x,y+.055,.427),(.22,.045,.02),FONCE,BOIS)
            m.disque(x,y-.05,.436,.034,LAIT,LAITON,10,.020)
    for y in (.81,1.65,2.46):m.taille_douce((0,y,0),(2.58,.12,.87),MIEL,BOIS,coupe=.024)
    for i in range(12):
        with m.repere(-1.04+i*.181,.88,0,.03*(i%3-1)):
            m.taille_douce((0,.32,0),(.13,.63,.63),(ERABLE,MIEL,CHENE,NOIX)[i%4],BOIS,coupe=.012)
            m.courbe([(-.03,.04,.32),(.03,.32,.32),(-.035,.60,.32)],.006,NOIX,BOIS,5)
    for i in range(4):
        x=(i-1.5)*.51
        m.courbe([(x+.21*cos(a*pi/12),1.73+.43*sin(a*pi/12),.05+.042*i) for a in range(13)],.037,ERABLE if i%2 else CHENE,BOIS,7)
        m.poutre((x-.21,1.73,.05+.042*i),(x-.21,1.97,.05+.042*i),.040,CHENE,BOIS)
        m.poutre((x+.21,1.73,.05+.042*i),(x+.21,1.97,.05+.042*i),.040,CHENE,BOIS)
def tabouret_salon(m):
    for x in (-.34,.34):
        for z in (-.28,.28):pied_cambrure(m,x,z,-1 if x<0 else 1,.42)
    m.taille_douce((0,.44,0),(.91,.13,.78),NOIX,BOIS,coupe=.039)
    m.taille_douce((0,.56,0),(.83,.14,.72),PRUNE,ÉTOFFE,coupe=.054)
    for i in range(3):m.courbe([((i-1)*.22,.63,-.26),((i-1)*.22,.63,0),((i-1)*.22,.63,.26)],.008,LIN,ÉTOFFE,6)
def chevet(m):
    for x in (-.28,.28):
        for z in (-.27,.27):pied_cambrure(m,x,z,1 if x>0 else -1,.34)
    m.taille_douce((0,.49,0),(.76,.38,.72),NOIX,BOIS,coupe=.032)
    m.taille_douce((0,.70,0),(.80,.11,.80),ERABLE,BOIS,coupe=.041)
    m.taille_douce((0,.50,.383),(.65,.24,.046),MIEL,BOIS,coupe=.018)
    losange_boiserie(m,0,.50,.413,.48,.19,ERABLE,CHENE)
    m.disque(0,.50,.432,.03,LAIT,LAITON,12,.022)
    m.fut((-.19,.76,0),(-.19,.81,0),.15,.15,NOIX,BOIS,18)
    m.fut((-.19,.81,0),(-.19,1.11,0),.042,.039,LAIT,LAITON,14)
    m.fut((-.19,1.10,0),(-.19,1.40,0),.19,.105,LIN,ÉTOFFE,18)
    cercle(m,(-.19,1.10,0),(1,0,0),(0,0,1),.19,.014,MIEL,ÉTOFFE,20)
    m.taille_douce((.22,.79,.05),(.28,.055,.25),PRUNE,BOIS,coupe=.013)
    m.bloc((.22,.824,.162),(.20,.012,.017),LIN,BOIS)
def coffre_linge(m):
    m.taille_douce((0,.37,0),(1.38,.71,.79),CHENE,BOIS,coupe=.047)
    m.taille_douce((0,.75,0),(1.42,.09,.83),ERABLE,BOIS,coupe=.039)
    for x in (-.47,.47):
        m.bloc((x,.39,.407),(.085,.65,.028),FONCE,FER)
        m.bloc((x,.807,0),(.08,.025,.79),FONCE,FER)
    for x in (-.2,.2):losange_boiserie(m,x,.39,.423,.30,.31,MIEL,ERABLE)
    for i in range(3):m.taille_douce((-.13,.84+i*.065,0),(.67,.064,.47),LIN if i%2 else BLEU,ÉTOFFE,coupe=.026)
def pupitre_commande(m):
    for x in (-.66,.66):
        for z in (-.32,.32):pied_cambrure(m,x,z,1 if x>0 else -1,.73)
    m.taille_douce((0,.78,0),(1.67,.16,.91),NOIX,BOIS,coupe=.042)
    m.bloc((0,.62,.39),(1.47,.16,.11),CHENE,BOIS)
    m.taille_douce((-.35,.87,.05),(.60,.065,.37),ERABLE,BOIS,coupe=.024)
    for i in range(5):m.bloc((-.35,.91,(i-2)*.056+.05),(.44,.008,.01),NOIX,BOIS)
    for i in range(4):
        with m.repere(.24+i*.15,.863,-.08,.12*(i-1)):
            m.taille_douce((0,.02,0),(.12,.043,.44),(NOIX,ERABLE,MIEL,CHENE)[i],BOIS,coupe=.008)
    m.fut((-.69,.87,-.21),(-.69,.99,-.21),.06,.049,ACIER,FER,12)
    m.poutre((-.69,1.00,-.21),(-.62,1.16,-.02),.012,NOIX,BOIS)
def outils_placage(m):
    # Boîte d'outils distincte, râpes décoratives et chutes ; posée directement sur l'établi.
    m.bloc((0,.026,0),(.60,.052,.32),NOIX,BOIS)
    for s in (-1,1):
        m.taille_douce((s*.285,.11,0),(.055,.18,.33),CHENE,BOIS,coupe=.01)
        m.taille_douce((0,.11,s*.15),(.55,.18,.045),CHENE,BOIS,coupe=.01)
    for i,x in enumerate((-.19,0,.19)):
        m.fut((x,.09,-.10),(x,.09,.013),.028,.024,NOIX,BOIS,12)
        m.bloc((x,.09,.078),(.048,.025,.14),ACIER,FER)
        for j in range(7):m.bloc((x,.107,.026+j*.018),(.041,.009,.006),LAIT,LAITON)
def panneau_echantillons(m):
    m.taille_douce((0,0,0),(1.60,1.35,.10),NOIX,BOIS,coupe=.032)
    for i in range(3):
        for j in range(3):
            x=(i-1)*.43;y=(j-1)*.39
            m.taille_douce((x,y,.067),(.37,.32,.045),(ERABLE,CHENE,MIEL)[(i+j)%3],BOIS,coupe=.018)
            losange_boiserie(m,x,y,.091,.25,.20,MIEL,NOIX)
def panneau_echantillons_haut(m):
    m.taille_douce((0,0,0),(.86,1.35,.10),NOIX,BOIS,coupe=.029)
    for i in range(2):
        for j in range(3):
            x=(i-.5)*.36;y=(j-1)*.39
            m.taille_douce((x,y,.067),(.31,.32,.045),(ERABLE,CHENE,MIEL)[(i+j)%3],BOIS,coupe=.018)
            losange_boiserie(m,x,y,.091,.22,.20,MIEL,NOIX)
def tapis_losanges(m,x,y,z,w,l):
    m.taille_douce((x,y+.017,z),(w,.031,l),BLEU,ÉTOFFE,coupe=.012)
    for s in (-1,1):m.bloc((x+s*(w*.5-.07),y+.036,z),(.045,.007,l-.10),LIN,ÉTOFFE)
    for j in range(7):
        v=z+(j-3)*l*.13
        for k in (-1,0,1):
            a=x+k*w*.28
            m.face([(a-.13,y+.038,v),(a,y+.038,v-.15),(a+.13,y+.038,v),(a,y+.038,v+.15)],LIN if k==0 else PRUNE,ÉTOFFE)
    for s in (-1,1):
        for j in range(17):
            a=x+(j-8)*w/18
            m.poutre((a,y+.021,z+s*l*.5),(a+.017,y+.021,z+s*(l*.5+.09)),.008,LIN,ÉTOFFE)
def vitrage_arche(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    p=("c7d7d0","b6c4bd") if typ=="depoli_froid" else ("dbd5c1","d1c5b0")
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),p[0],VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),p[1],VITRE)
class BaieArche(Baie):
    def poser(self,d,origine,a,ep):
        if not self.type.startswith("depoli"):return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage_arche,
                self.w,self.h,self.type,self.couleur,ep)
def construire():
    d=Interieur(ID,"Ébénisterie des arches","Porte de l'ébénisterie",SEUIL,DEHORS,ambiance="boutique",recul=1.56)
    d.plan.update(superpose=True,court="Ébénisterie",largeur_entree=1.18,largeur_sortie=1.18,portee=2.92,accueil=1.31,
                  eclairage={"fond":"c0c6b7","ambiant":"e1d7bc","energie":.27,"brume":"b4b1a2","densite":.002,"lueur":.32})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"d2d3bb",.84),(1,H,U-.19,"e3d8be",.69)):
        sx=2.197222253/2.26;sz=11.078620590/10.24;fy=H/4.031
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,2.197222253,2.850732294,ferme=True,couleur="a13d39",modele="PorteArches"));continue
                ferme=(i+2*4+j*5+niveau*3)%11==3
                typ="clos" if ferme else ("jour" if niveau and j in (0,2) else ("depoli_froid" if j%2 else "depoli_miel"))
                res.append(BaieArche(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,
                  (1.376 if niveau else 1.481)*fy,typ,f"Arches{niveau}{int(j%2)}"+typ.title().replace("_",""),BLEU))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,16.177778008,sx),ton=col,lambris=lambris,bois=CHENE)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,16.177778008,sx),ton=col,lambris=lambris,bois=CHENE)
        for signe,j in ((-1,3),(1,1)):
            mur(d,signe*B,(F+R)/2,R-F,ht,y=y,a=signe*pi/2,baies=baies(j,2,11.078620590,sz),ton=col,lambris=lambris,bois=CHENE)
    sol(d,-B,B,F,R,mat=BOIS,teintes=("b4a07d","b8a585","bca985","aa9674"),module=(1.61,.39),joindre=.009)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-4.37,4.37,-8.60,1.66),teinte=CHENE,lames=("b2a17e","c0ae8b","ae9b7a","c3ae87"))
    # Réserve bois à gauche, salon exposition à droite, atelier de taille central.
    d.serie("ArmoireArchee",(-6.07,0,-3.11),-pi/2,armoire_archee)
    d.bloc((-6.07,1.44,-3.11),(.96,2.88,2.80));d.repere("Armoire marquetée",-4.65,-3.11)
    d.serie("RackDebits",(-6.17,0,-6.76),-pi/2,rack_planches)
    d.bloc((-6.17,1.20,-6.76),(.75,2.40,2.77));d.repere("Bois bruts",-4.79,-6.76)
    d.serie("EtabliAssemblage",(-1.12,0,-4.23),0,etabli_joint)
    d.bloc((-1.12,.65,-4.23),(3.42,1.30,1.37));d.repere("Assemblage",-1.12,-2.93)
    d.serie("Meridienne",(5.65,0,-3.54),pi/2,banc_cintré)
    d.bloc((5.65,.71,-3.54),(1.09,1.42,2.16));d.repere("Méridienne",3.97,-3.54)
    d.serie("TableEtoilee",(4.22,0,-5.51),.31,table_marqueterie)
    d.bloc((4.22,.46,-5.51),(1.33,.92,1.33));d.repere("Table étoilée",2.89,-5.51)
    d.serie("PanneauArches",(1.59,1.76,-7.65),0,panneau_arches)
    tapis_losanges(d.lot("TapisShowroom"),4.23,0,-3.32,2.10,2.64)
    tapis_losanges(d.lot("TapisAccueil"),0,0,-1.62,1.73,2.02)
    # Deux petites piles de bois près du rayonnage; pas de collision dans l'allée.
    m=d.lot("BoisTries")
    for j in range(4):
        with m.repere(-5.96,.07+j*.11,-1.01,.018*(j-1)):
            m.taille_douce((0,0,0),(.66,.10,.48),ERABLE if j%2 else NOIX,BOIS,coupe=.018)
    d.bloc((-5.96,.27,-1.01),(.69,.54,.51))
    # Commandes clients en façade, coin salon habité, échantillons articulés à la boiserie.
    d.serie("PupitreCommande",(5.97,0,-1.10),0,pupitre_commande)
    d.bloc((5.97,.57,-1.10),(1.72,1.14,.94));d.repere("Commande",4.55,-1.10)
    d.serie("TabouretSalon",(4.03,0,-2.15),0,tabouret_salon)
    d.bloc((4.03,.33,-2.15),(.94,.66,.81))
    d.serie("PanneauEchantillons",(7.23,1.82,-5.57),pi/2,panneau_echantillons)
    # Étage : console de finition, établi, lit et salon discret, sans encombrer les retours de rampe.
    d.serie("ConsoleCires",(-5.97,H,-3.85),-pi/2,console_finie)
    d.bloc((-5.97,H+.70,-3.85),(.90,1.40,2.08));d.repere("Cires et placages",-4.48,-3.85,H)
    d.serie("EtabliFinition",(-1.38,H,-3.29),.10,finition_marque)
    d.bloc((-1.38,H+.65,-3.29),(2.94,1.30,1.35));d.repere("Finition",-1.38,-1.87,H)
    d.serie("LitPanneaux",(5.22,H,-3.12),0,lit_panneaux)
    d.bloc((5.22,H+.76,-3.12),(1.78,1.52,2.37));d.repere("Logis",3.77,-3.12,H)
    d.serie("CasierEssences",(6.02,H,-6.03),pi/2,casier_essences)
    d.bloc((6.02,H+1.44,-6.03),(.96,2.88,2.80));d.repere("Réserve",4.56,-6.03,H)
    d.serie("TableEtoilee",(1.93,H,-5.59),-.18,table_marqueterie)
    d.bloc((1.93,H+.46,-5.59),(1.33,.92,1.33))
    d.serie("Chevet",(6.63,H,-3.98),0,chevet)
    d.bloc((6.63,H+.70,-3.98),(.84,1.40,.84));d.repere("Chevet",6.63,-2.69,H)
    d.serie("CoffreLinge",(-5.84,H,-1.15),0,coffre_linge)
    d.bloc((-5.84,H+.55,-1.15),(1.46,1.10,.88));d.repere("Linge",-4.67,-1.15,H)
    d.serie("TabouretSalon",(.13,H,-5.20),0,tabouret_salon)
    d.bloc((.13,H+.33,-5.20),(.94,.66,.81));d.repere("Pause",.13,-4.25,H)
    d.serie("PanneauEchantillonsHaut",(-1.63,H+1.50,-.40),pi,panneau_echantillons_haut)
    tapis_losanges(d.lot("TapisLogis"),3.64,H,-3.22,1.22,2.56)
    for y,ceil,poses in ((0,H-.27,((-3.9,-2.55,1.32),(-1.0,-4.38,1.88),(4.36,-3.64,1.47),(0,-6.57,1.08))),
                          (H,H+U-.25,((-3.64,-3.12,1.63),(1.63,-3.1,1.17),(4.62,-5.54,1.31)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.52,ceil,taille=.38,teinte="f3dfb5" if y==0 else "ffebc4",niveau=e,rayon=5.0)
    d.vue("entree",(0,1.67,-1.54),(-1.9,1.14,-4.36),67)
    d.vue("armoire",(-4.30,1.67,-3.05),(-6.07,1.50,-3.11),60)
    d.vue("assemblage",(-1.12,1.67,-2.43),(-1.12,1.03,-4.23),60)
    d.vue("reserve_bois",(-4.28,1.67,-6.58),(-6.17,1.28,-6.76),58)
    d.vue("salon",(3.17,1.67,-2.80),(5.65,.90,-3.54),66)
    d.vue("marqueterie",(2.75,1.67,-5.19),(4.22,.79,-5.51),55)
    d.vue("contrechamp",(0,1.67,-6.03),(2.54,1.22,-3.04),70)
    d.vue("cires",(-4.20,H+1.67,-3.77),(-5.97,H+.98,-3.85),58,1)
    d.vue("finition",(-1.38,H+1.67,-5.12),(-1.38,H+1.04,-3.29),58,1)
    d.vue("logis",(2.48,H+1.67,-3.32),(5.22,H+.96,-3.12),62,1)
    d.vue("reserve",(4.08,H+1.67,-5.85),(6.02,H+1.45,-6.03),58,1)
    d.vue("commande",(4.55,1.67,-1.10),(5.97,.96,-1.10),63)
    d.vue("chevet",(6.63,H+1.67,-2.69),(6.63,H+.50,-3.60),61,1)
    d.vue("linge",(-4.67,H+1.67,-1.15),(-5.84,H+.86,-1.15),61,1)
    d.vue("pause",(.13,H+1.67,-4.25),(.98,H+.68,-5.38),68,1)
    d.plan["vues"]["montee"][0]=-4.37-.936;d.plan["vues"]["descente"][0]=4.37+.966
    d.plan["parcours"]=[[0,-2.18],[-1.12,-2.93],[-4.65,-3.11],[-4.45,-5.22],[-4.79,-6.76],[-2.0,-6.43],[2.89,-5.51],[3.97,-3.54],[2.3,-2.03],[.96,-2.25],[.96,-5.65],[0,-7.34],[-5.306,-7.34],[-5.306,-8.60],[-4.37,-8.60],
        [4.37,-8.60,H],[5.336,-8.60,H],[5.336,-7.80,H],[4.56,-7.80,H],[4.56,-6.03,H],[3.77,-3.12,H],[1.0,-3.15,H],[.94,-1.87,H],[-1.38,-1.87,H],[-3.60,-1.87,H],[-3.60,-3.85,H],[-4.48,-3.85,H],[-4.48,-5.56,H],[-2.90,-6.15,H],[-1.40,-6.65,H],[.75,-6.96,H],[2.83,-6.78,H],[4.80,-7.03,H],[4.80,-7.43,H],[5.336,-7.80,H],[5.336,-8.60,H],[4.37,-8.60,H],[-4.37,-8.60],[-5.306,-8.60],[-5.306,-7.34],[-4.79,-6.76],[-4.45,-5.22],[-4.65,-3.11],[-1.12,-2.93],[0,-1.31]]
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
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,4.9,5.4),12.8,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
