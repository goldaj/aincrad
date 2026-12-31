"""E00028 — Joaillerie du trèfle d'argent. Invention non canonique.
Gemmes facettées originales et bijoux géométriques, écrins/bustes et atelier.
Rejouer Blender -- <racine sortie>. Géométrie et plan éditables.
"""
import json,sys,os
from pathlib import Path
from math import sin,cos,pi,tau
from types import SimpleNamespace
from contextlib import contextmanager
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
if os.environ.get("AINCRAD_SOURCE_TOOLS"):
    sys.path.append(os.environ["AINCRAD_SOURCE_TOOLS"])
from interieurs_001_blender import Interieur,exemplaires,cercle
from ensembles_blender import preparer,livrer,SCENES
from maillage import BOIS,FER,LAITON,CHAUX,GRÈS,ÉTOFFE,VITRE,ÉMAIL
from charpente_logis import Baie,huis,mur,sol,suspension,croisee,point
from boutiques import galerie
from surfaces import verifier_surfaces
CLE="e00028";SCENE="E00028";ID=100028
H=4.453786558;U=3.436188587;B=5.13;F=-8.82;R=-.19
SEUIL=(2576.669957886,1210.278143616);DEHORS=(-.349226313,.937038410)
EBENE="514d43";NOIX="715b42";OR="c3a15e";ARGENT="b8bdb8";IVOIRE="dfd7be"
FORET="466e63";SAUGE="abb9a2";BLEU="506978";PRUNE="74545a";FONCE="293f3c";ACIER="48504d"
PALETTES=(("3b8c81","72b8a2","25715f","b1d5bc"),("6089b5","9fc7d6","2e5385","c1dde1"),
          ("a14f58","ce8185","763944","e0b0ad"),("a88a53","d7b97e","846a3f","e9dcb6"))
CONTACTS=[]
@contextmanager
def appui(m,x,y,z,a,haut):
    """Contact du pied réel, dans le repère vertical du support courant."""
    origine=m.base[2][1] if m.base else 0.
    cible=origine+haut
    debut=len(m.sommets)
    with m.repere(x,y,z,a):
        yield
    bas=min(q[2] for q in m.sommets[debut:]);delta=cible-bas
    for i in range(debut,len(m.sommets)):
        q=m.sommets[i];m.sommets[i]=(q[0],q[1],q[2]+delta)
    reste=min(q[2] for q in m.sommets[debut:])-cible
    assert abs(reste)<1e-6
    CONTACTS.append([round(bas-cible,7),round(reste,7),round(haut,5)])

def gemme(m,r,h,palette=0,coupe=0):
    """Taille originale à couronne, table et pavillon triangulés. Aucune texture."""
    colors=PALETTES[palette%4]
    n=8 if coupe in (0,1) else 6
    ax,az=(1.0,1.0) if coupe!=1 else (.76,1.18)
    def p(i,y,k,phase=0):
        a=(i+phase)*tau/n
        return (r*k*ax*cos(a),h*y,r*k*az*sin(a))
    for j in range(n):
        k=j+1
        m.face([(0,0,0),p(j,.43,1),p(k,.43,1)],colors[(j+2)%4],ÉMAIL)
        m.face([p(j,.43,1),p(k,.43,1),p(k,.82,.62,.5)],colors[j%4],ÉMAIL)
        m.face([p(j,.43,1),p(k,.82,.62,.5),p(j,.82,.62,.5)],colors[(j+1)%4],ÉMAIL)
        m.face([(0,h*.84,0),p(j,.82,.62,.5),p(k,.82,.62,.5)],colors[(j+3)%4],ÉMAIL)
def verifier_gemmes():
    class Temoin:
        def __init__(self):self.points=[]
        def face(self,points,*args):self.points.extend(points)
    for r,h in ((.018,.026),(.027,.044),(.063,.078),(.090,.116),(.12,.20)):
        for palette in range(4):
            for coupe in range(3):
                m=Temoin();gemme(m,r,h,palette,coupe)
                assert abs(max(q[1] for q in m.points)-h*.84)<1e-10
                assert min(q[1] for q in m.points)==0
                assert max(abs(q[0]) for q in m.points)<=r+1e-10
                assert max(abs(q[2]) for q in m.points)<=r*1.18+1e-10
def bague(m,palette=0,metal=OR,style=0):
    # Anneau, épaules et serti ; objet réellement tridimensionnel.
    cercle(m,(0,.059,0),(1,0,0),(0,1,0),.050,.011,metal,LAITON,24)
    for s in (-1,1):
        m.poutre((s*.040,.092,0),(s*.019,.117,0),.014,metal,LAITON)
        m.boule((s*.028,.103,.015),(.012,.012,.013),ARGENT,LAITON,9,5)
    m.fut((0,.109,0),(0,.125,0),.027,.023,metal,LAITON,12)
    with m.repere(0,.122,0,.2*style):gemme(m,.027,.044,palette,style)
    for s in (-1,1):
        m.fut((s*.024,.117,0),(s*.021,.147,0),.004,.003,metal,LAITON,6)
def bracelet(m,palette=0,metal=ARGENT,forme=0):
    n=32
    pts=[(.102*cos(k*tau/n),.035,.092*sin(k*tau/n)) for k in range(n)]
    m.courbe(pts+[pts[0]],.014,metal,LAITON,8,cap=False)
    for j in range(7):
        a=j*tau/7
        with m.repere(.105*cos(a),.045,.095*sin(a),a):
            m.fut((0,0,0),(0,.012,0),.021,.020,metal,LAITON,10)
            gemme(m,.018,.026,palette,forme)
def boucle(m,palette=0):
    cercle(m,(0,.102,0),(1,0,0),(0,1,0),.057,.008,OR,LAITON,22)
    m.poutre((0,.049,0),(0,.018,0),.008,OR,LAITON)
    with m.repere(0,-.013,0):gemme(m,.027,.045,palette,1)
def buste(m,c=FORET):
    # Présentoir galbé : base, épaules, col et collier posé sur le devant +z.
    m.taille_douce((0,.066,0),(.38,.132,.30),NOIX,BOIS,coupe=.035)
    p=[(-.25,.16),(-.28,.35),(-.22,.47),(-.10,.55),(-.085,.65),(.085,.65),(.10,.55),(.22,.47),(.28,.35),(.25,.16)]
    zf=.11;zb=-.061
    m.face([(x,y,zf) for x,y in p],c,ÉTOFFE)
    m.face([(x,y,zb) for x,y in p[::-1]],c,ÉTOFFE)
    for i,(x,y) in enumerate(p):
        xx,yy=p[(i+1)%len(p)]
        m.face([(x,y,zf),(x,y,zb),(xx,yy,zb),(xx,yy,zf)],c,ÉTOFFE)
    pts=[(.19*cos(k*pi/24),.47-.20*sin(k*pi/24),.128+.018*sin(k*pi/24)) for k in range(25)]
    m.courbe(pts,.012,OR,LAITON,7)
    for i,(x,y,z) in enumerate(pts[::3]):
        m.boule((x,y,z),(.017,.018,.013),ARGENT if i%2 else OR,LAITON,10,5)
    with m.repere(0,.215,.155,a=.12):gemme(m,.063,.078,0,1)
    cercle(m,(0,.271,.153),(1,0,0),(0,1,0),.029,.008,OR,LAITON,18)
def plateau_bijoux(m,style=0):
    m.taille_douce((0,.063,0),(.98,.126,.61),NOIX,BOIS,coupe=.035)
    m.taille_douce((0,.135,0),(.87,.026,.50),FORET if style%2==0 else PRUNE,ÉTOFFE,coupe=.018)
    for j in range(4):
        x=-.32+j*.205
        m.taille_douce((x,.156,-.12),(.153,.032,.20),FONCE,ÉTOFFE,coupe=.012)
        with appui(m,x,.175,-.12,(j-1)*.12,.172):bague(m,(j+style)%4,ARGENT if j%2 else OR,j%3)
    for j in range(3):
        x=-.30+.30*j
        with appui(m,x,.16,.13,j*.13,.148):bracelet(m,(j+style+1)%4,OR if j%2 else ARGENT,j%2)
def cabinet_ecrins(m):
    # Deux étagères épaisses et présentoirs d'écrins, corniche à coins découpés.
    for x in (-1.32,1.32):
        m.taille_douce((x,1.30,0),(.16,2.60,.55),EBENE,BOIS,coupe=.028)
        m.taille_douce((x,.25,0),(.25,.43,.65),NOIX,BOIS,coupe=.025)
    m.taille_douce((0,1.42,-.266),(2.62,2.21,.055),FORET,BOIS,coupe=.022)
    for y in (.31,1.12,1.96,2.63):
        m.taille_douce((0,y,0),(2.81,.10,.65),NOIX,BOIS,coupe=.025)
        m.bloc((0,y-.045,.336),(2.78,.036,.035),OR,LAITON)
    for x in (-.81,0,.81):
        with appui(m,x,.37,.075,0,.36):buste(m,FORET if x else PRUNE)
    for j,x in enumerate((-.89,0,.89)):
        with appui(m,x,1.18,.03,0,1.17):
            if j==1:
                buste(m,PRUNE)
            else:
                m.taille_douce((0,.12,0),(.59,.24,.46),EBENE,BOIS,coupe=.035)
                m.taille_douce((0,.25,-.13),(.59,.39,.066),FORET,ÉTOFFE,coupe=.026)
                m.taille_douce((0,.248,.055),(.52,.026,.36),PRUNE,ÉTOFFE,coupe=.02)
                for k in range(2):
                    with appui(m,-.13+k*.24,.27,.055,0,.261):bague(m,(j+k+1)%4,OR,k)
    for j in range(4):
        x=-1.05+j*.70
        m.taille_douce((x,2.04,0),(.53,.16,.47),EBENE,BOIS,coupe=.024)
        m.taille_douce((x,2.14,0),(.57,.06,.50),NOIX,BOIS,coupe=.02)
        m.disque(x,2.055,.25,.034,OR,LAITON,12,.02)
    for k in (-1,0,1):
        x=k*.90
        m.disque(x,2.69,.34,.047,OR,LAITON,12,.025)
def comptoir_cercle(m):
    # Îlot à pans coupés, placage et tiroirs, plateau accessible mais pas traversable.
    for x in (-.70,.70):
        for z in (-.34,.34):
            m.taille_douce((x,.35,z),(.16,.70,.16),EBENE,BOIS,coupe=.025)
    m.taille_douce((0,.63,0),(1.72,.59,.78),NOIX,BOIS,coupe=.08)
    for j in (-1,0,1):
        x=j*.51
        m.taille_douce((x,.67,.40),(.45,.40,.048),FORET,BOIS,coupe=.028)
        m.disque(x,.68,.44,.038,OR,LAITON,12,.025)
    m.taille_douce((0,.94,0),(1.91,.16,.98),EBENE,BOIS,coupe=.075)
    m.taille_douce((0,1.028,.00),(1.76,.02,.83),FORET,ÉTOFFE,coupe=.045)
    with appui(m,-.54,1.05,0,.10,1.038):buste(m,PRUNE)
    with appui(m,.38,1.05,0,-.07,1.038):plateau_bijoux(m,1)
def presentoir_gemmes(m):
    # Vitrine ouverte; petits socles, pierres distinctes taillées ou brutes.
    for x in (-1.11,1.11):
        for z in (-.31,.31):
            m.poutre((x,.05,z),(x,.91,z*.90),.105,NOIX,BOIS)
        m.poutre((x,.29,-.39),(x,.29,.39),.082,EBENE,BOIS)
    m.taille_douce((0,.91,0),(2.55,.14,.91),EBENE,BOIS,coupe=.055)
    m.taille_douce((0,.986,0),(2.37,.025,.78),PRUNE,ÉTOFFE,coupe=.027)
    for j in range(5):
        x=-.98+j*.49
        m.taille_douce((x,1.02,-.16),(.38,.060,.30),IVOIRE,ÉTOFFE,coupe=.020)
        for k in range(2):
            with appui(m,x-.082+k*.164,1.06,-.16,.19*(j+k),1.05):
                gemme(m,.066+.010*(j%2),.098+.018*k,(j+k)%4,(j+k)%3)
    for j in range(4):
        x=-.86+j*.57
        m.taille_douce((x,1.017,.19),(.40,.052,.23),FORET,ÉTOFFE,coupe=.018)
        with appui(m,x,1.05,.19,0,1.043):bracelet(m,j,ARGENT if j%2 else OR,j%3)
def panneau_trefles(m):
    m.taille_douce((0,0,0),(2.07,1.06,.062),EBENE,BOIS,coupe=.032)
    m.taille_douce((0,0,.038),(1.91,.90,.026),FORET,BOIS,coupe=.026)
    for k in (-1,0,1):
        x=k*.62
        for j in range(4):
            a=j*pi/2
            m.disque(x+.112*cos(a),.112*sin(a),.063,.118,OR,LAITON,16,.014)
        m.disque(x,0,.081,.069,ARGENT,LAITON,14,.014)
        cercle(m,(x,0,.083),(1,0,0),(0,1,0),.255,.008,IVOIRE,LAITON,28)
def etabli_lapidaire(m):
    # Établi de facture miniature, roue de polissage statique (décor non fonctionnel),
    # pinces, loupe et plateaux de petites pièces.
    for x in (-1.09,1.09):
        for z in (-.35,.35):
            m.taille_douce((x,.43,z),(.17,.86,.17),NOIX,BOIS,coupe=.029)
        m.poutre((x,.27,-.38),(x,.27,.38),.09,EBENE,BOIS)
    m.taille_douce((0,.91,0),(2.70,.14,1.07),NOIX,BOIS,coupe=.034)
    for x in (-.71,.0,.71):
        m.taille_douce((x,.75,.49),(.61,.20,.062),FORET,BOIS,coupe=.022)
        m.disque(x,.75,.54,.035,OR,LAITON,12,.020)
    # Outil d'atelier miniature, roue sur petit socle, entièrement statique.
    m.taille_douce((-.72,1.00,-.17),(.65,.12,.48),EBENE,BOIS,coupe=.028)
    for x in (-.93,-.50):
        m.taille_douce((x,1.19,-.17),(.16,.33,.15),NOIX,BOIS,coupe=.025)
    m.fut((-.91,1.31,-.17),(-.51,1.31,-.17),.034,.034,ACIER,FER,16)
    m.fut((-.77,1.31,-.17),(-.66,1.31,-.17),.215,.214,ACIER,FER,32)
    cercle(m,(-.65,1.31,-.17),(0,1,0),(0,0,1),.192,.012,ARGENT,FER,28)
    with appui(m,.40,.99,0,.15,.98):plateau_bijoux(m,2)
    for i,(x,z,a) in enumerate(((.93,-.36,.1),(1.11,.27,-.5),(-.22,.30,.7))):
        with m.repere(x,1.01,z,a):
            m.fut((0,0,-.115),(0,0,.01),.019,.015,NOIX,BOIS,10)
            m.fut((0,0,.01),(0,0,.15),.009,.004,ACIER,FER,8)
    # Loupe de table, anneau et manche. Transparence feinte par l'ouverture réelle.
    with m.repere(.08,1.03,-.33,.33):
        cercle(m,(0,.03,0),(1,0,0),(0,0,1),.09,.016,ARGENT,LAITON,24)
        m.poutre((0,.03,.095),(0,.03,.24),.024,NOIX,BOIS)
def commode_echantillons(m):
    # Commode à tiroirs petits, étiquettes neutres sans texte.
    for x in (-.97,.97):
        for z in (-.28,.28):
            m.taille_douce((x,.20,z),(.16,.40,.17),EBENE,BOIS,coupe=.025)
    m.taille_douce((0,.84,0),(2.18,1.0,.68),NOIX,BOIS,coupe=.048)
    for i in range(3):
        y=.52+i*.31
        for k in range(3):
            x=(k-1)*.68
            m.taille_douce((x,y,.357),(.63,.25,.06),FORET if i%2 else NOIX,BOIS,coupe=.021)
            m.disque(x,y,.401,.034,ARGENT,LAITON,10,.019)
            m.taille_douce((x,y+.073,.405),(.15,.050,.016),IVOIRE,ÉTOFFE,coupe=.008)
    m.taille_douce((0,1.38,0),(2.26,.10,.76),EBENE,BOIS,coupe=.03)
    with appui(m,-.64,1.44,.02,0,1.43):plateau_bijoux(m,3)
    with appui(m,.65,1.44,0,0,1.43):buste(m,FORET)
def coffre_finition(m):
    # Petit bahut de finition à tiroirs et trois écrins ouverts, différent du cabinet de vente.
    for x in (-.77,.77):
        for z in (-.28,.28):
            m.taille_douce((x,.22,z),(.14,.44,.14),EBENE,BOIS,coupe=.027)
    m.taille_douce((0,.65,0),(1.72,.70,.70),NOIX,BOIS,coupe=.041)
    for k in (-1,1):
        m.taille_douce((k*.42,.63,.374),(.75,.52,.057),FORET,BOIS,coupe=.026)
        m.disque(k*.18,.69,.416,.032,OR,LAITON,10,.020)
    m.taille_douce((0,1.05,0),(1.80,.10,.78),EBENE,BOIS,coupe=.032)
    for k,x in enumerate((-.55,0,.55)):
        m.taille_douce((x,1.14,.02),(.48,.16,.41),NOIX,BOIS,coupe=.024)
        m.taille_douce((x,1.27,-.15),(.47,.27,.055),FORET,ÉTOFFE,coupe=.023)
        m.taille_douce((x,1.225,.03),(.41,.026,.31),PRUNE,ÉTOFFE,coupe=.014)
        with appui(m,x,1.25,.04,0,1.238):bracelet(m,k+1,ARGENT,k)
def lit_trefle(m):
    for x in (-.67,.67):
        for z in (-1.0,1.0):
            m.taille_douce((x,.41,z),(.14,.82,.14),EBENE,BOIS,coupe=.026)
            m.boule((x,.85,z),(.075,.067,.075),OR,BOIS,12,6)
    m.taille_douce((0,.36,0),(1.55,.18,2.16),NOIX,BOIS,coupe=.037)
    m.taille_douce((0,.50,0),(1.49,.20,2.12),IVOIRE,ÉTOFFE,coupe=.08)
    m.taille_douce((0,.65,.25),(1.53,.14,1.48),FORET,ÉTOFFE,coupe=.052)
    for i in range(12):
        z=-.43+.132*i
        for k in (-1,0,1):
            x=k*.31
            m.face([(x-.09,.724,z),(x,.724,z+.036),(x+.09,.724,z),(x,.724,z-.036)],SAUGE if i%2 else IVOIRE,ÉTOFFE)
    for x in (-.32,.32):
        m.taille_douce((x,.65,-.59),(.57,.18,.40),IVOIRE,ÉTOFFE,coupe=.075)
        m.poutre((x-.22,.744,-.58),(x+.22,.744,-.58),.009,SAUGE,ÉTOFFE)
    m.taille_douce((0,.92,-1.035),(1.43,.68,.11),EBENE,BOIS,coupe=.04)
    for j in range(3):
        x=(j-1)*.43
        m.disque(x,.94,-.967,.17,NOIX,BOIS,16,.026)
        for k in range(4):
            a=k*pi/2;m.disque(x+.054*cos(a),.94+.054*sin(a),-.943,.055,OR,BOIS,12,.015)
def tapis_trefles(m,x,y,z,w,l,base):
    m.taille_douce((x,y+.016,z),(w,.031,l),base,ÉTOFFE,coupe=.012)
    for s in (-1,1):
        m.bloc((x+s*(w*.5-.07),y+.036,z),(.041,.007,l-.08),IVOIRE,ÉTOFFE)
        for j in range(16):
            u=x+(j-7.5)*w/17
            m.poutre((u,y+.021,z+s*l*.5),(u+.018,y+.021,z+s*(l*.5+.082)),.007,IVOIRE,ÉTOFFE)
    for j in range(6):
        zz=z+(j-2.5)*l*.145
        for k in range(4):
            a=k*pi/2
            xx=x+.083*cos(a);v=zz+.083*sin(a)
            m.face([(xx-.07,y+.039,v),(xx,y+.039,v-.07),(xx+.07,y+.039,v),(xx,y+.039,v+.07)],IVOIRE,ÉTOFFE)
def vitrage_trefle(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    p=("b7c9c4","a8bbaf") if typ=="depoli_vert" else ("dbd5c1","d1c5b0")
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),p[0],VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),p[1],VITRE)
class BaieTrefle(Baie):
    def poser(self,d,origine,a,ep):
        if not self.type.startswith("depoli"):return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage_trefle,self.w,self.h,self.type,self.couleur,ep)
def casier_lapidaires(m):
    # Tiroirs numérotés par points, échantillons bruts et plateaux de tri distincts du showroom.
    for x in (-1.05,1.05):m.taille_douce((x,1.04,0),(.14,2.08,.72),EBENE,BOIS,coupe=.027)
    m.bloc((0,1.05,-.34),(2.0,2.00,.07),FORET,BOIS)
    m.taille_douce((0,.10,0),(2.24,.20,.80),NOIX,BOIS,coupe=.028)
    for row in range(3):
        for i in range(4):
            x=(i-1.5)*.51;y=.29+row*.27
            m.taille_douce((x,y,.36),(.47,.23,.06),NOIX if row%2 else SAUGE,BOIS,coupe=.018)
            m.disque(x,y,.398,.033,ARGENT,LAITON,10,.015)
            for j in range(i%3+1):m.boule((x-.12+j*.027,y+.06,.395),(.008,.008,.006),FONCE,BOIS,8,4)
    for y in (1.07,1.52,2.05):m.taille_douce((0,y,0),(2.25,.11,.80),NOIX,BOIS,coupe=.024)
    for i in range(4):
        x=(i-1.5)*.49
        m.taille_douce((x,1.15,0),(.43,.11,.59),EBENE,BOIS,coupe=.022)
        for j in range(3):
            with appui(m,x+(j-1)*.12,1.24,.02,.14*i,1.205):gemme(m,.045,.10,i,2)
        m.taille_douce((x,1.61,0),(.39,.075,.53),IVOIRE,ÉTOFFE,coupe=.023)
        for j in range(4):
            a=j*tau/4
            with appui(m,x+.11*cos(a),1.67,.11*sin(a),.3*j,1.6475):gemme(m,.043,.095,(i+2)%4,1)
def chevet_trefle(m):
    for x in (-.31,.31):
        for z in (-.26,.26):m.taille_douce((x,.27,z),(.11,.54,.11),NOIX,BOIS,coupe=.024)
    m.taille_douce((0,.48,0),(.83,.21,.65),EBENE,BOIS,coupe=.03)
    m.taille_douce((0,.66,0),(.90,.13,.74),FORET,BOIS,coupe=.041)
    m.taille_douce((0,.47,.334),(.70,.15,.043),SAUGE,BOIS,coupe=.025)
    cercle(m,(0,.47,.362),(1,0,0),(0,1,0),.059,.019,ARGENT,LAITON,16)
    m.fut((-.18,.73,0),(-.18,.79,0),.12,.12,NOIX,BOIS,16)
    m.poutre((-.18,.79,0),(-.18,1.05,0),.041,ARGENT,LAITON)
    m.fut((-.18,1.05,0),(-.18,1.29,0),.16,.11,IVOIRE,ÉTOFFE,18)
    cercle(m,(-.18,1.05,0),(1,0,0),(0,0,1),.16,.016,ARGENT,LAITON,20)
    m.taille_douce((.19,.76,.06),(.28,.055,.23),PRUNE,BOIS,coupe=.015)
def table_repos(m):
    for x in (-.46,.46):
        for z in (-.30,.30):m.poutre((x,.024,z),(x*.95,.69,z),.088,NOIX,BOIS)
    m.taille_douce((0,.75,0),(1.15,.16,.85),EBENE,BOIS,coupe=.040)
    m.taille_douce((0,.837,0),(.75,.025,.79),SAUGE,ÉTOFFE,coupe=.025)
    m.fut((-.28,.85,.05),(-.28,.884,.05),.14,.16,IVOIRE,ÉMAIL,16)
    m.fut((.20,.85,-.16),(.20,1.01,-.16),.054,.078,FORET,ÉMAIL,16)
    m.courbe([(.276,.876,-.16),(.32,.90,-.16),(.31,.97,-.16),(.275,.98,-.16)],.012,IVOIRE,ÉMAIL,6)
    for j in range(3):m.taille_douce((.20,.85+j*.045,.19),(.30,.041,.22),(IVOIRE,PRUNE,SAUGE)[j],ÉTOFFE,coupe=.016)
def siege_trefle(m):
    for x in (-.27,.27):
        for z in (-.26,.26):m.poutre((x,.025,z),(x,.45,z),.072,NOIX,BOIS)
    m.taille_douce((0,.49,0),(.75,.14,.72),FORET,ÉTOFFE,coupe=.054)
    for j in range(4):
        a=j*tau/4;m.boule((.15*cos(a),.563,.15*sin(a)),(.062,.014,.06),SAUGE,ÉTOFFE,10,5)
    m.boule((0,.566,0),(.036,.015,.036),ARGENT,LAITON,10,5)
def coffre_linge_trefle(m):
    m.taille_douce((0,.30,0),(1.15,.59,.65),NOIX,BOIS,coupe=.040)
    m.taille_douce((0,.62,0),(1.18,.09,.69),FORET,BOIS,coupe=.035)
    for x in (-.42,.42):m.bloc((x,.31,.334),(.075,.56,.026),ARGENT,LAITON)
    for i in range(3):m.taille_douce((-.06,.69+i*.063,.02),(.64,.058,.40),IVOIRE if i%2 else SAUGE,ÉTOFFE,coupe=.021)
def construire():
    d=Interieur(ID,"Joaillerie du trèfle d'argent","Porte de la joaillerie",SEUIL,DEHORS,ambiance="boutique",recul=1.28)
    d.plan.update(superpose=True,court="Joaillerie",largeur_entree=.88,largeur_sortie=.88,portee=2.49,accueil=1.10,
                  eclairage={"fond":"b7c3bb","ambiant":"e1ded1","energie":.256,"brume":"b2b9ae","densite":.002,"lueur":.33})
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"ddd9ca",.87),(1,H,U-.19,"e3d8c3",.74)):
        sx=1.528011063/2.26;sz=9.622068886/10.24;fy=H/4.031
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,1.528011063,3.029591352,ferme=True,couleur="a13d39",modele="PorteTrefle"));continue
                ferme=(i+2*4+j*5+niveau*3)%11==3
                typ="clos" if ferme else ("jour" if niveau and j in (0,2) else ("depoli_vert" if j%2 else "depoli_miel"))
                res.append(BaieTrefle(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*fy,
                  (1.376 if niveau else 1.481)*fy,typ,f"Trefle{niveau}{int(j%2)}"+typ.title().replace("_",""),FORET))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,11.250488538,sx),ton=col,lambris=lambris,bois=EBENE)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,11.250488538,sx),ton=col,lambris=lambris,bois=EBENE)
        for signe,j in ((-1,3),(1,1)):
            mur(d,signe*B,(F+R)/2,R-F,ht,y=y,a=signe*pi/2,baies=baies(j,2,9.622068886,sz),ton=col,lambris=lambris,bois=EBENE)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("a4a8a1","b3b0a7","999e99","a2a3a0"),module=(.66,.66),joindre=.008)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.48,3.48,-7.39,1.50),teinte=NOIX,lames=("9d876f","b8a283","a18c74","b09a7d"))
    d.serie("CabinetEcrins",(-4.11,0,-3.28),-pi/2,cabinet_ecrins)
    d.bloc((-4.11,1.37,-3.28),(.72,2.74,2.87));d.repere("Colliers et écrins",-2.77,-3.28)
    d.serie("IlotTrefle",(.0,0,-3.24),0,comptoir_cercle)
    d.bloc((0,.90,-3.24),(1.95,1.80,1.02));d.repere("Bijoux",0,-2.36)
    d.serie("VitrineGemmes",(3.98,0,-3.51),pi/2,presentoir_gemmes)
    d.bloc((3.98,.63,-3.51),(.96,1.26,2.58));d.repere("Pierres",2.57,-3.51)
    d.serie("PanneauTrefles",(1.13,1.74,-6.56),0,panneau_trefles)
    d.serie("CommodeEchantillons",(-2.31,0,-5.81),0,commode_echantillons)
    d.bloc((-2.31,1.04,-5.81),(2.30,2.08,.83));d.repere("Collection",-2.31,-4.91)
    tapis_trefles(d.lot("TapisVente"),0,0,-1.43,1.24,1.82,FORET)
    tapis_trefles(d.lot("TapisPierres"),2.08,0,-4.88,.96,2.16,PRUNE)
    # Atelier haut et logis, pas d'autre façade modifiée.
    d.serie("EtabliLapidaire",(-3.73,H,-3.55),-pi/2,etabli_lapidaire)
    d.bloc((-3.73,H+.80,-3.55),(1.12,1.60,2.72));d.repere("Établi lapidaire",-2.20,-3.55,H)
    d.serie("CasierLapidaire",(-.48,H,-5.48),0,casier_lapidaires)
    d.bloc((-.48,H+1.04,-5.48),(2.30,2.08,.83));d.repere("Pierres en réserve",-.48,-4.42,H)
    d.serie("LitTrefle",(3.37,H,-2.70),0,lit_trefle)
    d.bloc((3.37,H+.65,-2.70),(1.58,1.30,2.20));d.repere("Logis",1.94,-2.70,H)
    d.serie("CoffreFinition",(3.94,H,-5.04),pi/2,coffre_finition)
    d.bloc((3.94,H+.74,-5.04),(.80,1.48,1.83));d.repere("Écrins finis",2.56,-5.04,H)
    d.serie("ChevetTrefle",(3.37,H,-1.08),pi,chevet_trefle)
    d.bloc((3.37,H+.66,-1.08),(.94,1.32,.78));d.repere("Chevet",2.47,-1.08,H)
    d.serie("TableRepos",(-1.06,H,-1.28),0,table_repos)
    d.bloc((-1.06,H+.51,-1.28),(1.18,1.02,.87));d.repere("Repas",-.10,-1.28,H)
    d.serie("SiegeTrefle",(-2.16,H,-1.28),0,siege_trefle)
    d.bloc((-2.16,H+.29,-1.28),(.78,.58,.75))
    d.serie("CoffreLingeTrefle",(1.41,H,-1.05),0,coffre_linge_trefle)
    d.bloc((1.41,H+.43,-1.05),(1.22,.86,.72));d.repere("Linge",1.41,-2.05,H)
    tapis_trefles(d.lot("TapisHaut"),.19,H,-3.80,1.73,3.32,FORET)
    # Lumière plus froide sur gemmes, chaude sur l'établi et le logis.
    for y,ceil,poses in ((0,H-.27,((-2.2,-2.88,1.65),(2.1,-3.63,1.73),(0,-5.2,1.04))),
                          (H,H+U-.25,((-1.94,-3.32,1.70),(2.04,-3.80,1.24)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.67,ceil,taille=.38,teinte="fbe5c2" if y==0 else "ffebbb",niveau=e,rayon=4.6)
    d.vue("entree",(0,1.67,-1.34),(-1.32,1.20,-3.52),67)
    d.vue("colliers",(-2.39,1.67,-3.28),(-4.11,1.28,-3.28),62)
    d.vue("bijoux",(1.79,1.67,-2.39),(0,1.28,-3.24),60)
    d.vue("pierres",(2.22,1.67,-3.51),(3.98,1.08,-3.51),56)
    d.vue("collection",(-2.31,1.67,-4.00),(-2.31,1.33,-5.81),61)
    d.vue("contrechamp",(0,1.67,-5.40),(1.10,1.21,-2.70),67)
    d.vue("lapidaire",(-1.86,H+1.67,-3.55),(-3.73,H+1.20,-3.55),58,1)
    d.vue("reserve",(-.48,H+1.67,-3.69),(-.48,H+1.42,-5.48),57,1)
    d.vue("logis",(.93,H+1.67,-2.70),(3.37,H+.94,-2.70),62,1)
    d.vue("ecrins",(2.0,H+1.67,-5.04),(3.94,H+1.13,-5.04),58,1)
    d.vue("chevet",(2.47,H+1.67,-1.08),(3.37,H+.74,-1.08),63,1)
    d.vue("repas",(-.10,H+1.67,-1.28),(-1.06,H+.85,-1.28),63,1)
    d.vue("linge",(1.41,H+1.67,-2.05),(1.41,H+.70,-1.05),63,1)
    d.plan["vues"]["montee"][0]=-3.48-.936;d.plan["vues"]["descente"][0]=3.48+.966
    d.plan["parcours"]=[[0,-2.36],[-1.88,-2.14],[-2.77,-3.28],[-2.31,-4.91],[-1.0,-4.74],[2.57,-4.74],[2.57,-3.51],[2.0,-2.12],[1.68,-4.60],[0,-4.74],[-2.31,-4.91],[-4.416,-5.00],[-4.416,-7.39],[-3.48,-7.39],
      [3.48,-7.39,H],[4.446,-7.39,H],[4.446,-6.24,H],[2.56,-6.24,H],[2.56,-5.04,H],[1.94,-2.70,H],[-1.25,-2.62,H],[-2.20,-3.55,H],[-2.20,-4.42,H],[-.48,-4.42,H],[1.32,-4.42,H],[1.32,-6.15,H],[2.56,-6.24,H],[4.446,-6.24,H],[4.446,-7.39,H],[3.48,-7.39,H],[-3.48,-7.39],[-4.416,-7.39],[-4.416,-5.00],[-2.31,-4.91],[-2.77,-3.28],[-1.88,-2.14],[0,-1.10]]
    return d
def main():
    verifier_gemmes()
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    mats=preparer();piece=construire();ident=piece.plan["id"]
    try:piece.plan["id"]=1099;piece.verifier()
    finally:piece.plan["id"]=ident
    from tremies import verifier as degagement
    objets=[o.finir(mats) for o in piece.lots.values()]
    exemplaires(objets,piece.plan)
    print("Sondes de volée",degagement(piece.plan["volees"]),flush=True)
    SCENES[SCENE]="interieurs_001"
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,5.1,4.0),9.9,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print("CONTACTS",json.dumps(CONTACTS),flush=True)
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
