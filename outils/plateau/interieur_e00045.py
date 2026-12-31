"""E00045 : atelier de maroquinier original, sans attribution canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00045.py -- RACINE
"""
from math import cos,sin,pi,tau,exp
from pathlib import Path
import json,sys,bpy
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
from interieurs_001_blender import Interieur, cercle, cadre, losange, exemplaires
from ensembles_blender import preparer,livrer,SCENES,exporter
from charpente_logis import sol,mur,huis,Baie,poutres,escalier,garde,lanterne
from profils import tour
from surfaces import verifier_surfaces
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,PLEIN,ÉMAIL,melange
from mobilier_variantes import Meuble,Palette,placer
CLE="e00045"; SCENE="MaroquinierE00045"
L,D=19.635199328,10.496000174
H0,H=3.951146031,3.288216258; H2=H0+H
SEUIL=(2796.454870300,1213.030556641)
DEHORS=(.332490379,-.943106647); DOOR_W,DOOR_H=2.666799909,2.899128289
X=L/2-.18; ZF=-.125; ZR=-D+.18
MOUSSE="566c48"; TERRE="a76040"; CUIVRE="a47d4c"; IVOIRE="dac8a3"; BOIS_D="664431"; NOIX="45342c"; LIN="d2b88e"; SAUGE="788667"; PIERRE="aca49a"
PAV=("b36b45","bd8052","b4784c","a96844")
LAMES=("b1906e","bda381","a88760","b9a187")
PALETTE=Palette("76513c","bda17c",MOUSSE,CUIVRE,TERRE,IVOIRE)
LOGIS=Palette("674936","bda186","667b51","ae9369","a9855e","d6c6a9")
TEINTES=("745442","a6693e","633f31","8f7250","514a36","79573c")


def boucle(m,x,y,z,mode=0):
    cadre(m,x,y,z,.095,.105,.018,CUIVRE,profondeur=.019)
    m.fut((x,y-.04,z+.013),(x,y+.035,z+.013),.008,.009,CUIVRE,LAITON,6)

def besace(m,mode):
    # Besace à soufflets, rabat galbé, coutures et deux boucles en volume.
    w=.58+.045*(mode%3);p=.27+.04*(mode%3);h=.43+.045*(mode%3)
    ton=TEINTES[mode%6]
    m.taille_douce((0,h*.5,0),(w,h,p),ton,ÉTOFFE,coupe=.065)
    for x in (-w*.45,w*.45):
        m.courbe([(x,h*.12,-p*.35),(x,h*.17,p*.32),(x,h*.84,p*.32),(x,h*.90,-p*.25)],.015,NOIX,ÉTOFFE,6)
    pts=[(-w*.48,h*.91,-p*.26),(w*.48,h*.91,-p*.26),(w*.50,h*.98,.06),(w*.46,h*.76,p*.56),(w*.27,h*.59,p*.60),(-w*.27,h*.59,p*.60),(-w*.46,h*.76,p*.56),(-w*.50,h*.98,.06)]
    m.face(pts,melange(ton,1.14),ÉTOFFE)
    m.face(list(reversed([(x,y-.012,z-.006) for x,y,z in pts])),NOIX,ÉTOFFE)
    m.courbe(pts[2:7],.012,LIN,ÉTOFFE,6)
    for x in (-w*.23,w*.23):
        m.taille_douce((x,h*.52,p*.565),(.075,h*.50,.025),NOIX,ÉTOFFE,coupe=.012)
        boucle(m,x,h*.43,p*.60)
    # Sangle de transport, fixée aux deux anneaux latéraux.
    m.courbe([(-w*.47,h*.73,0),(-w*.35,h*1.25,-.035),(0,h*1.34,-.06),(w*.35,h*1.25,-.035),(w*.47,h*.73,0)],.029,NOIX,ÉTOFFE,8)
    for x in (-w*.47,w*.47):m.boule((x,h*.73,.015),(.035,.035,.025),CUIVRE,LAITON,8,4)

def sac_dos(m,mode):
    # Sac haut à armature de bois et poche rapportée, forme et usage différents.
    w=.64+.045*(mode%2);h=.73+.06*(mode%3);p=.34
    ton=TEINTES[(mode+2)%6]
    for x in (-w*.42,w*.42):
        m.poutre((x,.025,-.18),(x,h+.07,-.18),.053,BOIS_D,BOIS)
        m.poutre((x,.08,-.18),(x,.08,.08),.035,BOIS_D,BOIS)
    m.taille_douce((0,h*.48,0),(w,h*.87,p),ton,ÉTOFFE,coupe=.075)
    m.fut((-w*.47,h*.88,0),(w*.47,h*.88,0),.12,.12,LIN,ÉTOFFE,14)
    m.taille_douce((0,h*.28,p*.55),(w*.70,h*.39,.15),melange(ton,1.15),ÉTOFFE,coupe=.045)
    for x in (-w*.27,w*.27):
        m.taille_douce((x,h*.53,p*.54),(.072,h*.80,.035),NOIX,ÉTOFFE,coupe=.012)
        boucle(m,x,h*.46,p*.59)
        m.courbe([(x,.14,-.19),(x,.29,-.28),(x,h*.73,-.28),(x,h*.83,-.18)],.044,NOIX,ÉTOFFE,8)
    m.courbe([(-.15,h*.91,-.02),(-.11,h*1.03,-.02),(.11,h*1.03,-.02),(.15,h*.91,-.02)],.026,NOIX,ÉTOFFE,6)

def etal(m,mode):
    # Une carcasse robuste ; objets exposés indépendants en séries.
    m.taille_douce((0,1.16,-.33),(2.80,2.32,.11),NOIX,BOIS,coupe=.035)
    for x in (-1.34,1.34):
        m.taille_douce((x,1.16,0),(.14,2.32,.78),MOUSSE,BOIS,coupe=.026)
        m.taille_douce((x,.19,.405),(.20,.22,.07),CUIVRE,BOIS,coupe=.024)
    for y in (.12,1.15,2.26):
        m.taille_douce((0,y,0),(2.82,.085,.82),BOIS_D,BOIS,coupe=.025)
        m.taille_douce((0,y,.42),(2.70,.035,.04),CUIVRE,BOIS,coupe=.008)
    m.taille_douce((0,2.33,0),(2.90,.10,.87),MOUSSE,BOIS,coupe=.032)

def cuir_etabli(m,mode):
    for x in (-1.02,1.02):
        for z in (-.43,.43):m.poutre((x,.04,z),(x,.87,z),.14,BOIS_D,BOIS)
        m.taille_douce((x,.39,0),(.16,.12,.87),NOIX,BOIS,coupe=.025)
    m.taille_douce((0,.91,0),(2.65,.16,1.30),BOIS_D,BOIS,coupe=.07)
    m.taille_douce((-.49,1.015,-.05),(1.2,.06,.93),NOIX,BOIS,coupe=.035)
    # Trois pièces de cuir découpées de contours différents, visibles sur le plateau.
    for j in range(3):
        x=-.88+j*.39;z=-.05+.09*(j%2)
        pts=[(x-.17,1.054,z-.29),(x+.15,1.054,z-.25),(x+.18,1.054,z+.11),(x+.10,1.054,z+.25),(x-.15,1.054,z+.19)]
        m.face(pts,TEINTES[(j+mode)%6],ÉTOFFE)
        for k in range(4):m.boule((x-.11+k*.065,1.062,z+.18),(.008,.009,.008),CUIVRE,LAITON,8,4)
    for i in range(3):
        x=.32+i*.24
        m.fut((x,1.02,-.26),(x,1.12,-.05),.042,.035,BOIS_D,BOIS,10)
        m.fut((x,1.12,-.05),(x,1.14,.11),.012,.012,NOIX,FER,6)
    with m.repere(.70,1.00,.24):m.couronne(0,.018,0,.13,.025,LIN,ÉTOFFE,18)
    for x in (-.71,.71):
        m.taille_douce((x,.40,0),(.69,.10,.85),BOIS_D,BOIS,coupe=.028)
        m.taille_douce((x,.58,0),(.57,.25,.57),NOIX,BOIS,coupe=.043)

def banc_sangles(m,mode):
    # Long tabouret d'assemblage à pince décorative, structure unique.
    for x in (-.88,.88):
        m.poutre((x,.04,-.35),(x*.95,.66,-.20),.13,BOIS_D,BOIS)
        m.poutre((x,.04,.35),(x*.95,.66,.20),.13,BOIS_D,BOIS)
    m.taille_douce((0,.70,0),(2.20,.16,.76),MOUSSE,BOIS,coupe=.062)
    m.taille_douce((.72,1.04,0),(.18,.58,.44),NOIX,BOIS,coupe=.035)
    m.taille_douce((.49,1.04,0),(.17,.58,.44),BOIS_D,BOIS,coupe=.035)
    m.fut((.42,.97,0),(.84,.97,0),.04,.04,CUIVRE,FER,10)
    m.taille_douce((.59,1.37,0),(.05,.13,.33),TEINTES[mode%6],ÉTOFFE,coupe=.012)
    for i in range(3):
        x=-.78+i*.28
        m.couronne(x,.82,0,.09,.028,TEINTES[(mode+i)%6],ÉTOFFE,16)

def peau(m,mode):
    # Pièce de cuir tanné stylisée à bord irrégulier, cadre avec ligatures.
    for x in (-.98,.98):
        m.poutre((x,0,.20),(x,2.18,-.16),.14,BOIS_D,BOIS)
    for y in (.17,1.98):m.taille_douce((0,y,-.15),(2.05,.11,.14),BOIS_D,BOIS,coupe=.025)
    contour=[(-.65,.33),(-.40,.26),(.0,.30),(.52,.26),(.68,.56),(.51,.84),(.69,1.13),(.65,1.53),(.48,1.8),(.10,1.74),(-.19,1.82),(-.57,1.70),(-.67,1.35),(-.51,1.04),(-.69,.75)]
    pts=[(x,y,.025+.018*sin(i*1.67)) for i,(x,y) in enumerate(contour)]
    col=TEINTES[mode%6]
    m.face(pts,col,ÉTOFFE)
    m.face(list(reversed([(x,y,z-.015) for x,y,z in pts])),col,ÉTOFFE)
    m.courbe(pts+pts[:1],.017,NOIX,ÉTOFFE,6)
    for i in (0,2,4,6,8,10,12,14):
        x,y,z=pts[i];xx=.92 if x>0 else -.92
        m.courbe([(x,y,z),(xx,y,-.10)],.011,LIN,ÉTOFFE,6)
    m.taille_douce((0,.07,0),(2.1,.14,.56),BOIS_D,BOIS,coupe=.035)

def tableau(m,mode):
    # Planche d'échantillons : petits rabats, coutures, boucle et bande de ceinture.
    m.taille_douce((0,0,-.045),(1.80,.81,.11),NOIX,BOIS,coupe=.04)
    cadre(m,0,0,.03,1.70,.73,.065,CUIVRE,profondeur=.035)
    for i in range(3):
        x=(i-1)*.52
        m.taille_douce((x,0,.075),(.42,.52,.06),TEINTES[(i+mode)%6],ÉTOFFE,coupe=.04)
        for j in range(5):m.boule((x-.12+j*.06,-.20,.11),(.010,.010,.009),LIN,ÉTOFFE,8,4)
        boucle(m,x,.10,.115)
        m.bloc((x,.15,.117),(.065,.17,.025),NOIX,ÉTOFFE)

def repas(m,mode):
    # Vie quotidienne : bol, pain stylisé, gobelet et serviette, sans recette.
    with m.repere(-.24,0,.03):
        tour(m,(0,0,0),[(0,.10),(.036,.16),(.12,.19),(.15,.19),(.15,.15),(.075,.12),(.04,.08)],"d5bea0",ÉMAIL,18,boucher=False,nuance=.025)
        m.boule((0,.09,0),(.085,.045,.086),"b3a269",GRÈS,10,5)
    with m.repere(.24,0,-.08):
        tour(m,(0,0,0),[(0,.075),(.025,.092),(.18,.086),(.20,.090),(.20,.071),(.035,.058)],"a6aa86",ÉMAIL,14,boucher=False,nuance=.03)
    m.taille_douce((.13,.027,.29),(.34,.052,.25),IVOIRE,ÉTOFFE,coupe=.035)

def chevet(m,mode):
    # Petite table de vie en bois ajouré, bol d'eau et linge plié.
    for x in (-.26,.26):
        for z in (-.22,.22):m.poutre((x,.035,z),(x,.66,z),.075,BOIS_D,BOIS)
    m.taille_douce((0,.68,0),(.70,.10,.63),MOUSSE,BOIS,coupe=.044)
    m.taille_douce((0,.27,0),(.59,.072,.53),NOIX,BOIS,coupe=.03)
    m.taille_douce((0,.36,0),(.44,.12,.43),LIN,ÉTOFFE,coupe=.039)
    with m.repere(0,.735,0):
        tour(m,(0,0,0),[(0,.12),(.035,.16),(.13,.21),(.16,.20),(.16,.17),(.07,.12),(.035,.08)],"cebea1",ÉMAIL,18,boucher=False,nuance=.03)
    m.taille_douce((.20,.76,-.19),(.18,.048,.14),IVOIRE,ÉTOFFE,coupe=.025)

def coffre_linge(m,mode):
    # Coffre ouvert, charnières et textiles rangés, pas un bloc fermé.
    m.taille_douce((0,.11,0),(1.72,.22,.78),NOIX,BOIS,coupe=.05)
    for x in (-.80,.80):m.taille_douce((x,.36,0),(.13,.58,.76),BOIS_D,BOIS,coupe=.023)
    for z in (-.32,.32):m.taille_douce((0,.36,z),(1.62,.58,.13),MOUSSE,BOIS,coupe=.028)
    m.taille_douce((0,.65,-.42),(1.72,.14,.12),NOIX,BOIS,coupe=.026)
    m.taille_douce((0,.97,-.38),(1.70,.57,.10),BOIS_D,BOIS,coupe=.03)
    cadre(m,0,.96,-.315,1.56,.46,.045,CUIVRE,profondeur=.026)
    for i in range(3):
        x=(i-1)*.50
        for j in range(3):
            m.taille_douce((x,.25+j*.11,0),(.43,.105,.48),(LIN,IVOIRE,SAUGE)[(i+j)%3],ÉTOFFE,coupe=.025)
    for x in (-.60,.60):m.boule((x,.48,.41),(.041,.032,.021),CUIVRE,LAITON,8,4)

def lavabo(m,mode):
    for x in (-.46,.46):
        for z in (-.21,.21):m.poutre((x,.035,z),(x,.84,z),.095,BOIS_D,BOIS)
    m.taille_douce((0,.82,0),(1.19,.13,.70),MOUSSE,BOIS,coupe=.055)
    m.taille_douce((0,.37,0),(1.05,.075,.57),NOIX,BOIS,coupe=.025)
    with m.repere(-.19,.89,.02):
        tour(m,(0,0,0),[(0,.14),(.025,.19),(.115,.24),(.16,.24),(.16,.20),(.10,.18),(.04,.11)],"c5c6a9",ÉMAIL,20,boucher=False,nuance=.03)
    with m.repere(.35,.89,-.06):
        tour(m,(0,0,0),[(0,.10),(.035,.14),(.18,.13),(.23,.075),(.34,.071),(.36,.09)],"b8a78a",ÉMAIL,16,boucher=True,nuance=.03)
    m.taille_douce((.12,.42,0),(.48,.08,.42),IVOIRE,ÉTOFFE,coupe=.025)

def sangles_mur(m,mode):
    # Barrette de cuir de voyage, ceintures suspendues et rouleaux : relief différent.
    m.taille_douce((0,.43,-.045),(1.72,.17,.12),NOIX,BOIS,coupe=.035)
    for i in range(4):
        x=(i-1.5)*.44;h=.78-.075*((i+mode)%3)
        m.fut((x,.43,.01),(x,.43,.16),.024,.024,CUIVRE,BOIS,8)
        m.taille_douce((x,.38-h*.5,.12),(.115,h,.052),TEINTES[(i+mode)%6],ÉTOFFE,coupe=.018)
        boucle(m,x,.39-h+.065,.162)
        for j in range(4):
            m.boule((x,.39-h+.16+j*.07,.15),(.009,.009,.009),NOIX,ÉTOFFE,8,4)
        m.courbe([(x-.055,.35,.15),(x,.47,.16),(x+.055,.35,.15)],.014,LIN,ÉTOFFE,5)

def construit():
    d=Interieur(100045,"Maroquinerie des chemins verts","Porte du maroquinier",SEUIL,DEHORS,ambiance="boutique",recul=2.65)
    d.plan.update(court="Maroquinerie",superpose=True,largeur_entree=1.16,largeur_sortie=1.16,portee=3.5,accueil=1.71,regard=-0.11,orientation_accueil=-1.6,
        eclairage={"fond":"b7bda0","ambiant":"e7dac0","energie":.33,"brume":"b6b99f","densite":.0024,"lueur":.35},
        axe=[[0,0],[0,-1.71],[0,-3.15],[-8.15,-3.15],[-8.15,-4.95]],
        parcours=[[0,-3.15,0],[-8.15,-3.15,0],[-8.15,-4.95,0],[-6.75,-4.95,0],[2.15,-4.95,H0],[3.18,-4.95,H0],
          [3.18,-2.85,H0],[0,-2.85,H0],[-5.65,-2.85,H0],[0,-2.85,H0],[3.18,-2.85,H0],[3.18,-4.95,H0],[7.35,-4.95,H0],
          [7.35,-8.41,H0],[5.54,-8.41,H0],[-3.25,-8.41,H2],[-4.20,-8.41,H2],[-4.20,-5.70,H2],[-6.6,-5.70,H2],[-4.20,-5.70,H2],[2.0,-5.70,H2],[6.3,-5.70,H2],
          [2.0,-5.70,H2],[-4.20,-5.70,H2],[-4.20,-8.41,H2],[-3.25,-8.41,H2],[5.54,-8.41,H0],[7.35,-8.41,H0],
          [7.35,-4.95,H0],[3.18,-4.95,H0],[2.15,-4.95,H0],[-6.75,-4.95,0],[-8.15,-4.95,0],[-8.15,-3.15,0],[0,-3.15,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.76,.68),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15),(2,H2,H-.12)]:
        baies=[Baie(-5.3,1.78,1.78,1.58,"jour","SacF"+str(niveau)+"A",MOUSSE),Baie(5.3,1.78,1.78,1.58,"jour","SacF"+str(niveau)+"B",MOUSSE)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=MOUSSE))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","SacF"+str(niveau)+"C",MOUSSE))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("d3c4a2","c8d1b3","e2d4b8")[niveau],bois=MOUSSE,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("cbb89b","c7c8aa","ded0b5")[niveau],bois=NOIX,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("cfcaac","bfc7a7","ddd5bc")[niveau],bois=MOUSSE,lambris=.80)
    hx0,hx1,hz0,hz1=-7.35,2.15,-6.20,-3.70
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(3.05,.34),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=NOIX,portee=2.10,aisseliers=False)
    escalier(d,-6.75,hx1,-4.95,1.68,H0,n=25,ouvert=False,retour=None,couleur=MOUSSE)
    g=d.lot("GardeBesaces","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=MOUSSE,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=MOUSSE,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    fx0,fx1,fz0,fz1=-3.25,6.20,-9.66,-7.16
    for x0,x1,z0,z1 in [(-f,f,r,fz0),(-f,f,fz1,.025),(-f,fx0,fz0,fz1),(fx1,f,fz0,fz1)]:
        sol(d,x0,x1,z0,z1,y=H2,teintes=("a68b7c","bda58e","ad9781","c5b099"),mat=BOIS,module=(3.05,.33),joindre=.005)
        poutres(d,x0,x1,z0,z1,H2-.26,ton=NOIX,portee=2.10,aisseliers=False)
    escalier(d,5.54,fx0,-8.41,1.65,H2,bas=H0,n=21,ouvert=False,retour=None,couleur=MOUSSE)
    for z in (fz0+.09,fz1-.09):
        with g.repere((fx0+fx1)/2,H2,z):garde(g,fx1-fx0,barre=MOUSSE,ornes=False)
        d.bloc(((fx0+fx1)/2,H2+.53,z),(fx1-fx0,1.06,.12),plan=False)
    with g.repere(fx1,H2,(fz0+fz1)/2,pi/2):garde(g,fz1-fz0,barre=MOUSSE,ornes=False)
    d.bloc((fx1,H2+.53,(fz0+fz1)/2),(.12,1.06,fz1-fz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H2+H-.19,ton=NOIX,portee=2.105,aisseliers=True)



    def serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode)
        c,s=abs(cos(a)),abs(sin(a))
        d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    def etal_pose(x,z,y,a,mode):
        serie("EtalCuir",etal,0,x,z,y,2.94,.90,2.39,a)
        c,s=cos(a),sin(a)
        for j,hy in enumerate((.12,1.15)):
            for i in range(3):
                u=(i-1)*.87;v=.085;k=(i+mode+j)%3
                if (mode+j)%2==0:
                    d.serie("Besace"+str(k),(x+c*u-s*v,y+hy+.046,z+s*u+c*v),a,besace,k)
                else:
                    d.serie("SacDos"+str(k),(x+c*u-s*v,y+hy+.046,z+s*u+c*v),a,sac_dos,k)
    # Reprise du placement sémantique du seed 2, orientation vers le centre.
    for x,z,a,k in [(-4.7,-1.2,pi,0),(5.3,-1.2,pi,1),(-7.3,-9.41,0,1),(5.9,-9.39,0,0)]:
        etal_pose(x,z,0,a,k)
    serie("EtabliCuir0",cuir_etabli,0,5.7,-6.4,0,2.70,1.35,1.30)
    serie("BancSangles0",banc_sangles,0,-3.8,-7.7,0,2.25,1.10,1.42)
    serie("PeauCadre0",peau,0,8.65,-4.3,0,2.15,.66,2.22,pi/2)
    meuble(Meuble("table","treteaux",2.0,1.02,.92,45001,PALETTE),-1.6,-1.23,0)
    d.serie("Besace0",(-1.6,.926,-1.23),pi,besace,0)
    meuble(Meuble("banc","dossier",1.94,.60,1.09,45002,PALETTE),3.12,-3.9,0,pi/2)
    meuble(Meuble("rangement","commode",1.9,.68,1.08,45003,PALETTE),8.65,-8.18,0,pi/2)
    # Etage atelier : peaux tendues et assemblage des sangles, distinct de la vente.
    for x,z,a,k in [(-5.3,-1.46,pi,0),(-2.2,-1.46,pi,1),(5.0,-1.46,pi,2),(-6.3,-9.2,0,1)]:
        serie("PeauCadre"+str(k),peau,k,x,z,H0,2.15,.66,2.22,a)
    serie("EtabliCuir1",cuir_etabli,1,7.95,-3.0,H0,2.70,1.35,1.30,pi/2)
    serie("BancSangles1",banc_sangles,1,-7.0,-7.85,H0,2.25,1.10,1.42,0)
    etal_pose(-8.57,-2.05,H0,-pi/2,1)
    meuble(Meuble("table","etabli",2.4,.95,.94,45004,PALETTE),1.2,-1.25,H0)
    d.serie("Besace1",(1.2,H0+.946,-1.25),pi,besace,1)
    meuble(Meuble("rangement","coffre",1.8,.74,.72,45005,PALETTE),-8.52,-6.65,H0,-pi/2)
    meuble(Meuble("banc","coffre_siege",1.7,.58,.56,45006,PALETTE),8.58,-6.25,H0,pi/2)
    # Logis habité : couchages distincts, lavage/linge, table repas et réserve de voyage.
    meuble(Meuble("lit","alcove",1.62,2.15,1.53,45007,LOGIS),-7.5,-1.52,H2,pi/2)
    meuble(Meuble("lit","montants",1.45,2.08,1.36,45008,LOGIS),6.95,-1.52,H2,-pi/2)
    serie("LavaboCuir",lavabo,0,-8.52,-4.32,H2,1.22,.74,1.26,-pi/2)
    meuble(Meuble("rangement","etagere",2.20,.70,2.19,45010,LOGIS),8.48,-4.0,H2,pi/2)
    meuble(Meuble("table","pied_central",1.64,1.24,.90,45011,LOGIS),2.82,-2.75,H2)
    d.serie("RepasCuir",(2.82,H2+.906,-2.75),.18,repas,0)
    meuble(Meuble("banc","treteaux_banc",1.50,.55,.49,45012,LOGIS),2.82,-3.82,H2)
    serie("CoffreLingeCuir",coffre_linge,0,-7.12,-8.65,H2,1.76,.92,1.26)
    meuble(Meuble("table","treteaux",1.72,.92,.89,45014,LOGIS),-1.85,-2.54,H2)
    d.serie("SacDos0",(-1.85,H2+.896,-2.54),.1,sac_dos,0)
    meuble(Meuble("rangement","commode",1.85,.68,1.11,45015,LOGIS),7.92,-8.9,H2,pi/2)
    meuble(Meuble("banc","coffre_siege",1.64,.58,.59,45016,LOGIS),-8.45,-6.75,H2,-pi/2)
    serie("ChevetCuir",chevet,0,-5.95,-1.30,H2,.74,.67,.91)
    serie("ChevetCuir",chevet,0,8.48,-1.35,H2,.74,.67,.91)
    # Décor du flanc de volée et détails muraux du logis, pas un mur vide.
    for y,x,z,a,k in [(0,-1.65,-3.945,0,0),(0,-3.85,-3.945,0,1),(0,3.8,-9.98,0,1),(0,9.39,-7.0,pi/2,2),(0,-9.39,-6.85,-pi/2,0),
         (H0,-9.39,-4.25,-pi/2,0),(H0,9.39,-7.65,pi/2,1),(H2,-9.39,-2.8,-pi/2,2),(H2,-9.39,-7.7,-pi/2,0),(H2,9.39,-6.20,pi/2,1),(H2,-2.4,-.36,pi,2),(H2,4.0,-10.0,0,0)]:
        haut=y+(1.42 if y else (.55 if z==-3.945 and x<-2 else (1.39 if z==-3.945 else 1.48)))
        d.serie("TableauCuir"+str(k),(x,haut,z),a,tableau,k)
    # Les murs arrière reçoivent des porte-sangles, pas des copies d'enseignes.
    for y,x,k in [(0,-3.0,0),(0,1.0,1),(H0,-2.8,2),(H0,.2,0),(H0,3.8,1),(H2,-4.8,1),(H2,.1,2)]:
        d.serie("SanglesMurales"+str(k),(x,y+1.48,-10.06),0,sangles_mur,k)
    t=d.lot("CheminTerreCuite","Ornements")
    for j in range(12):
        for side in (-1,1):
            with t.repere(side*.88,.018,-1.25-j*.15,side*pi/4):t.bloc((0,0,0),(.12,.016,.24),MOUSSE if j%3 else CUIVRE,GRÈS)
    # Tapis affleurant et bandes tissées du coin privé.
    t.taille_douce((-6.15,H2+.017,-3.15),(2.20,.027,1.30),MOUSSE,ÉTOFFE,coupe=.014)
    for x in (-7.0,-6.7,-6.4,-6.1,-5.8,-5.5,-5.2):
        t.bloc((x,H2+.035,-3.67),(.14,.012,.16),IVOIRE,ÉTOFFE)
    for y,h,locs in [(0,H0,[(-4.7,-1.45),(5.3,-1.45),(5.7,-6.4),(-3.8,-7.7),(8.65,-4.3),(-7.3,-9.0),(5.9,-9.1)]),
      (H0,H,[(-5.3,-1.5),(-2.2,-1.5),(5.0,-1.5),(7.95,-3.0),(-7.0,-7.85),(-6.3,-9.1),(3.8,-5.5)]),
      (H2,H,[(-7.5,-1.52),(6.95,-1.52),(2.82,-2.75),(-1.85,-2.54),(-7.12,-8.65),(7.92,-8.9),(0,-5.70)])]:
        for x,z in locs:
            haut=y+h-.66
            d.serie("LanterneCuirH" if y>=H2 else "LanterneCuirB",(x,haut,z),0,lanterne,.38,.46,teinte="f5dfb9")
            d.lumiere((x,haut-.239,z),"f5dfb9",5.2,2.45,.16)
    for y in (0,H0,H2):
        for x in (-5.3,5.3):d.lumiere((x,y+2.10,-.62),"e9e3ce",4.0,.83)
    stations=[("Seuil",0,-1.71,0),("Besaces",-4.7,-2.15,0),("Sacs",5.3,-2.15,0),("Etabli",5.7,-5.30,0),("Sangles",-3.8,-6.66,0),("Volée basse",-8.15,-4.95,0),("Palier bas",3.18,-4.95,H0),("Peaux",-5.3,-2.65,H0),("Assemblage",6.4,-3.0,H0),("Réserve",-7.0,-6.75,H0),("Volée haute",7.35,-8.41,H0),("Palier haut",-4.20,-8.41,H2),("Alcôve",-7.5,-2.90,H2),("Voyage",-1.85,-3.58,H2),("Lecture",2.82,-1.72,H2),("Lit",6.95,-2.90,H2)]
    targets=[(3.974129,1.230887,-1.593908),(-4.7,1.45,-1.2),(5.3,1.45,-1.2),(5.7,1.11,-6.4),(-3.8,1.14,-7.7),(-1,2.2,-4.95),(5.0,H0+1.4,-1.46),(-5.3,H0+1.35,-1.46),(7.95,H0+1.12,-3.0),(-7.0,H0+1.1,-7.85),(1,H0+2.2,-8.41),(-7.12,H2+.85,-8.65),(-7.5,H2+1.05,-1.52),(-1.85,H2+1.15,-2.54),(2.82,H2+1.05,-2.75),(6.95,H2+1,-1.52)]
    for k,(nom,x,z,y) in enumerate(stations):
        d.repere(nom,x,z,y)
        d.vue(("arrivee","besaces","sacs","etabli","sangles","escalier1","palier1","peaux","assemblage","reserve","escalier2","palier2","alcove","voyage","lecture","lit")[k],(x,y+1.67,z),targets[k],72 if k==0 else 64)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100045 and len(p["volees"])==2 and len(p["vues"])==16
    assert abs(sum(v*v for v in p["dehors"])-1)<1e-4
    for nom,lot in d.lots.items():assert lot.faces and len(lot.uv2)==len(lot.sommets),nom
    assert max(x+w/2 for x,z,w,dep,y in p["pieces"]) <= L/2
    assert min(z-dep/2 for x,z,w,dep,y in p["pieces"]) >= -D
    assert max(y for x,z,w,dep,y in p["pieces"])==H2

def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    SCENES[SCENE]="interieurs_001"
    if "--reexport" in sys.argv[sys.argv.index("--")+2:]:
        bpy.ops.wm.open_mainfile(filepath=str((sortie/"sources/plateau"/f"{SCENE}.blend").resolve()),load_ui=False,use_scripts=False)
        exporter(sortie)
        verifier_surfaces(sortie/"jeu/art/interieurs_001"/f"{CLE}.glb")
        return
    mats=preparer();d=construit();verifier(d)
    objets=[o.finir(mats) for o in d.lots.values()]
    exemplaires(objets,d.plan)
    from tremies import verifier as degagement
    print(CLE,degagement(d.plan["volees"]),"sondes sur volée")
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,D/2,4.2),20,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/f"{CLE}.glb")
    fichier=sortie/"jeu/monde/interieurs_001_additions"/f"{CLE}.json"
    fichier.parent.mkdir(parents=True,exist_ok=True)
    fichier.write_text(json.dumps(d.plan,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
    print(CLE,len(objets),"lots",sum(len(l.faces) for l in d.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
