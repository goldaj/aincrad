"""E00002 – officine inventée, distincte du canon.

Prise de mesure et appuis dans le repère du jeu. Rejouer avec Blender en arrière-plan :
  blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00002.py -- RACINE
  blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00002.py -- RACINE --reexport
"""
from math import cos, sin, tau, pi, sqrt
from random import Random
from pathlib import Path
import json
import sys
import bpy

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
from interieurs_001_blender import Interieur, cercle, cadre, losange
from ensembles_blender import preparer, livrer, SCENES, exporter
from charpente_logis import sol, mur, huis, Baie, poutres, escalier, garde, suspension, place
from profils import tour
from surfaces import verifier_surfaces
from maillage import BOIS, CHAUX, GRÈS, ÉMAIL, LAITON, CUIVRE, FER, ÉTOFFE, PLEIN, LIMBE, PETALE, VITRE, LAMPE, melange

CLE = "e00002"
SCENE = "ApothicaireE00002"
LARGEUR, PROFONDEUR = 19.117511, 8.942345
H1, H2 = 4.430927, 3.418552
SEUIL = (2905.300079, 1174.578969)
DEHORS = (0.288530517, -0.957470700)
FACADE = 2.596489
DOOR_H = 3.014042
BORD = LARGEUR / 2 - .18
FOND = -PROFONDEUR + .18
VERDE = "32645d"
PIN = "426d63"
CHENE = "614131"
NOYER = "4d3025"
DORURE = "c49853"
CUIV = "b27047"
PATINE = "68847a"
MAUVE = "8d698b"
LIN = "e0d4b8"
SABLE = "dbbc8f"
ARDOISE = "667879"
POTIONS = ("439e95","b37b44","9663a2","c66c6e","687fae","739659","9a5146","d0b570")
SOL1 = ("a1a39a","aba793","999f8e","a5aa99","8c948b")
SOL2 = ("976c4e","906246","a37957","8f6749")
RNG = Random(20002)

def profil(m, coupe, ton, mat=ÉMAIL, n=20, *, fermer=False):
    tour(m, (0,0,0), coupe, ton, mat, n, boucher=fermer, nuance=.055)

def bouteille(m, modele, ton, e=1.):
    # Quatre morphologies réellement distinctes, pas de simple recoloration.
    # Les émaux lustrés (opaques au shader) font vitre colorée sans promesse de réfraction.
    coupes = [
        [(0,.12),(.04,.16),(.23,.18),(.30,.135),(.37,.055),(.45,.055)],
        [(0,.095),(.05,.13),(.36,.13),(.43,.079),(.52,.064),(.60,.065)],
        [(0,.09),(.06,.14),(.16,.19),(.25,.21),(.37,.13),(.41,.049),(.53,.049)],
        [(0,.15),(.05,.18),(.25,.17),(.40,.10),(.45,.075)],
    ][modele % 4]
    profil(m, [(y*e,r*e) for y,r in coupes], ton, ÉMAIL, (8,18,24,12)[modele%4], fermer=True)
    y,r=coupes[-1]
    profil(m, [(y*e,r*e*1.12),((y+.025)*e,r*e*1.28),((y+.05)*e,r*e*1.05)], DORURE, LAITON, 12)
    m.fut((0,(y+.04)*e,0),(0,(y+.108)*e,0),r*e*.84,r*e*.7,"8c6b45",BOIS,10)
    # Pendentif étiquette épais en papier/cuir et marque graphique sans texte inventé.
    rmax=max(r for _,r in coupes)*e
    z=rmax*.91
    m.taille_douce((0,.15*e,z),(.16*e,.12*e,.022),LIN,ÉTOFFE,coupe=.012)
    losange(m,0,.153*e,z+.014,.032*e,.037*e,ton,ÉMAIL,.006)
    if modele%2==0:
        cercle(m,(0,.158*e,z+.018),(1,0,0),(0,1,0),.049*e,.005,DORURE,LAITON,13)

def fiole(m, ton):
    profil(m, [(0,.06),(.02,.068),(.28,.067),(.32,.048),(.38,.048)],ton, ÉMAIL,16,fermer=True)
    m.fut((0,.36,0),(0,.43,0),.053,.052,"a98256",BOIS,10)
    cercle(m,(0,.07,0),(1,0,0),(0,0,1),.067,.006,DORURE,LAITON,16)

def flacon_ventru(m, ton, e=1.):
    profil(m,[(0,.16*e),(.055*e,.22*e),(.23*e,.28*e),(.41*e,.21*e),(.51*e,.078*e),(.63*e,.07*e)],ton,ÉMAIL,24,fermer=True)
    profil(m,[(.62*e,.08*e),(.65*e,.105*e),(.70*e,.095*e)],DORURE,LAITON,18)
    m.boule((0,.75*e,0),(.09*e,.065*e,.09*e),"734828",BOIS,10)

def branche_herbe(m, teinte, graines, longueur, bas=True):
    # Tige torsadée, paires de feuilles en pans réellement inclinés.
    direction=-1 if bas else 1
    chemin=[(0,0,0),(.035,.31*longueur*direction,.018),(-.052,.68*longueur*direction,.031),(0,longueur*direction,.022)]
    m.courbe(chemin,[.021,.014,.009,.005],"8d7852",LIMBE,5)
    for i in range(7):
        a=i*2.39
        y=(.2+.102*i)*longueur*direction
        l=.21*(1-.055*i)
        x,z=cos(a),sin(a)
        racine=(0,y,0)
        pointe=(x*l,y+direction*.10,z*l)
        mid=(x*.48*l,y+direction*.045,z*.48*l)
        cote1=(mid[0]-z*.038,mid[1],mid[2]+x*.038)
        cote2=(mid[0]+z*.038,mid[1],mid[2]-x*.038)
        sommet=(mid[0],mid[1]+.025,mid[2])
        for p,q in ((racine,cote1),(cote1,pointe),(pointe,cote2),(cote2,racine)):
            m.face([p,q,sommet],teinte,LIMBE)
            m.face([sommet,q,p],melange(teinte,.75),LIMBE)
    if graines:
        for i in range(5):
            a=i*tau/5
            m.boule((.043*sin(a),longueur*direction,.043*cos(a)),(.04,.067,.04),MAUVE,PETALE,7,5)

def botte(m, variante):
    r=Random(1700+variante)
    for j in range(5):
        a=j*2.4
        with m.repere(.057*cos(a),0,.057*sin(a),a):
            branche_herbe(m,("789467","94a06f","839873","9ca87d")[variante%4],variante%2==0,r.uniform(.36,.67))
    m.couronne(0,.02,0,.071,.036,"bca577",ÉTOFFE,10)

def pot_herbes(m, variante):
    profil(m,[(0,.13),(.045,.15),(.22,.19),(.28,.20),(.29,.175),(.075,.112)],("607e76","96595f","b9a472")[variante%3],ÉMAIL,20)
    m.couronne(0,.286,0,.178,.018,"5f4b39",PLEIN,18)
    for i in range(8):
        a=i*2.4
        with m.repere(.07*cos(a),.30,.07*sin(a),a):
            branche_herbe(m,("7a9963","698c63","97a66e")[i%3],variante%3==0,.35+(i%3)*.10,False)

def tiroirs(m,w=3.0,h=2.65):
    # Armoire à petits tiroirs, corniche à double ressaut, compartiment analytique.
    m.taille_douce((0,h/2,-.05),(w,h,.64),NOYER,BOIS,coupe=.045)
    for x in (-w/2+.065,w/2-.065):
        m.taille_douce((x,h/2,.295),(.16,h,.1),VERDE,BOIS,coupe=.022)
        for y in (.16,h-.18):
            m.bloc((x,y,.343),(.186,.13,.06),DORURE,LAITON)
    for y,th in ((.05,.10),(h-.04,.12),(h-.14,.035)):
        m.taille_douce((0,y,.02),(w+.11,th,.77),CHENE,BOIS,coupe=.018)
    rangs=6
    cols=6
    for j in range(rangs):
        for i in range(cols):
            x=(i-(cols-1)/2)*(w-.32)/cols
            y=.24+j*(h-.52)/rangs
            a=(w-.32)/cols-.035
            t=(h-.52)/rangs-.023
            m.taille_douce((x,y,.29),(a,t,.115),melange(VERDE,.88+.13*((i+j)%3)),BOIS,coupe=.016)
            m.taille_douce((x,y,.359),(a*.48,t*.31,.023),LIN,ÉTOFFE,coupe=.012)
            losange(m,x,y,.375,.047,.022,DORURE,LAITON,.008)
            m.boule((x,y-.09,.392),(.041,.032,.029),DORURE,LAITON,10,5)

def etagere(m,w=3.55,h=2.94,mode=0):
    # Vitrine ouverte à montants polygonaux et couronnement incliné.
    m.bloc((0,h*.5,-.285),(w,h,.09),CHENE,BOIS)
    for x in (-w*.5+.08,0,w*.5-.08):
        m.taille_douce((x,h*.5,0),(.145,h,.68),VERDE,BOIS,coupe=.026)
        m.bloc((x,h-.05,0),(.19,.10,.71),DORURE,LAITON)
    for j in range(5):
        y=.13+j*.55
        m.taille_douce((0,y,0),(w,.08,.72),CHENE,BOIS,coupe=.018)
        m.bloc((0,y+.031,.342),(w,.034,.033),DORURE,LAITON)
        for i in range(10):
            if i in (4,5):continue
            u=(i-4.5)*(w-.2)/10
            a=(i+j+mode)%4
            ton=POTIONS[(i+2*j+mode)%len(POTIONS)]
            with m.repere(u,y+.065,.04,.12*sin(i+j)):
                if (i+j+mode)%5==0:
                    fiole(m,ton)
                elif j%2==0:
                    bouteille(m,a,ton,.70+ .045*((i+mode)%3))
                else:
                    profil(m,[(0,.10),(.04,.14),(.26,.133),(.3,.10)],ton,ÉMAIL,16,fermer=True)
                    m.couronne(0,.309,0,.123,.048,"99764d",BOIS,12)
                    m.boule((0,.348,0),(.029,.033,.029),DORURE,LAITON,10,5)
    for x in (-w/4,w/4):
        m.courbe([(x-.47,h-.09,-.01),(x-.32,h+.12,-.01),(x,h+.24,-.01),(x+.32,h+.12,-.01),(x+.47,h-.09,-.01)],.06,NOYER,BOIS,8)
        m.courbe([(x-.32,h-.08,.055),(x,h+.13,.055),(x+.32,h-.08,.055)],.018,DORURE,LAITON,8)

def pied_tourne(m,x,z,h):
    tour(m,(x,0,z),[(0,.11),(.065,.13),(.135,.09),(h*.4,.075),(h*.65,.10),(h*.89,.055),(h,.092)],CHENE,BOIS,12,boucher=True)
    m.couronne(x,h*.24,z,.095,.044,DORURE,LAITON,12)

def table_potion(m):
    # Ilot à angles abattus, incrustations, vitrines ouvertes et outil de dosage.
    for x in (-1.24,1.24):
        for z in (-.44,.44):pied_tourne(m,x,z,.88)
    m.taille_douce((0,.72,0),(2.86,.19,1.24),VERDE,BOIS,coupe=.07)
    m.taille_douce((0,.89,0),(3.10,.17,1.42),NOYER,BOIS,coupe=.12)
    m.taille_douce((0,.991,0),(2.83,.036,1.19),"6d8b7b",GRÈS,coupe=.09)
    # niches suspendues de petits spécimens.
    for x in (-.97,0,.97):
        m.taille_douce((x,.68,.622),(.89,.14,.12),PIN,BOIS,coupe=.025)
        losange(m,x,.688,.695,.082,.043,DORURE,LAITON,.025)
    for i,(x,z) in enumerate(((-1.07,-.32),(-.7,.1),(-.23,-.27),(.40,-.12),(.96,.24))):
        with m.repere(x,1.015,z,i*.2): bouteille(m,i,POTIONS[i],.78)
    with m.repere(.97,1.012,-.30):
        m.couronne(0,.03,0,.16,.05,NOYER,BOIS,12)
        m.couronne(0,.25,0,.026,.44,DORURE,LAITON,9)
        m.fut((-.31,.37,0),(.31,.37,0),.019,.019,DORURE,LAITON,8)
        for s in (-1,1):
            for z in (-.08,.08):
                m.fut((s*.31,.37,0),(s*.31,.082,z),.008,.008,DORURE,LAITON,6)
            m.fut((s*.31,.082,-.08),(s*.31,.082,.08),.008,.008,DORURE,LAITON,6)
            m.couronne(s*.31,.065,0,.112,.032,CUIV,LAITON,16)

def comptoir(m):
    # Comptoir trapézoïdal avec façade moulurée, comptage et petites fioles.
    m.taille_douce((0,.44,0),(3.8,.88,1.18),VERDE,BOIS,coupe=.10)
    m.taille_douce((0,.95,0),(4,.16,1.36),NOYER,BOIS,coupe=.12)
    for i in range(5):
        x=(i-2)*.69
        cadre(m,x,.46,.596,.54,.56,.052,CHENE,profondeur=.045)
        losange(m,x,.47,.624,.09,.16,DORURE,LAITON,.026)
        cercle(m,(x,.47,.627),(1,0,0),(0,1,0),.19,.014,PATINE,LAITON,20)
    with m.repere(-1.20,1.06,0):
        m.taille_douce((0,.027,0),(.55,.05,.39),CHENE,BOIS,coupe=.016)
        m.bloc((0,.064,0),(.51,.037,.35),LIN,ÉTOFFE)
        for j in range(6):m.bloc((-.036,.087,.113-j*.044),(.29,.002,.008),PATINE,ÉMAIL)
    for i in range(6):
        with m.repere(.12+i*.26,1.04,-.23,i*.13):fiole(m,POTIONS[(i+3)%8])
    with m.repere(-.28,1.04,.18): flacon_ventru(m,"717699",.70)

def grand_mortier(m, ton):
    profil(m,[(0,.15),(.055,.20),(.095,.27),(.32,.29),(.34,.24),(.22,.17),(.13,.12)],ton,GRÈS,24)
    m.couronne(0,.335,0,.284,.037,DORURE,LAITON,24)
    m.courbe([(-.10,.17,.03),(-.06,.30,.09),(.15,.55,.18),(.22,.62,.22)],[.065,.047,.041,.06],CHENE,BOIS,12)
    for s in (-1,1):
        m.boule((s*.285,.26,0),(.07,.047,.07),DORURE,LAITON,10,5)

def établi(m,w=3.0):
    # Tréteaux robustes, plateau usé et entretoise basse.
    for x in (-w*.39,w*.39):
        for z in (-.42,.42):
            m.poutre((x,0,z*1.11),(x*.95,.83,z*.86),.13,CHENE,BOIS)
        m.bloc((x,.46,0),(.12,.115,.96),NOYER,BOIS)
    m.bloc((0,.32,0),(w*.9,.12,.17),NOYER,BOIS)
    m.taille_douce((0,.86,0),(w,.105,1.17),CHENE,BOIS,coupe=.045)
    m.taille_douce((0,.932,0),(w-.12,.039,1.04),"b3ad97",GRÈS,coupe=.032)

def alembic(m):
    # Chaudron bulbeux, culée maçonnée, collier d'étanchéité et col de cygne.
    m.taille_douce((-.72,.25,0),(1.60,.50,1.70),"9b8a71",GRÈS,coupe=.13)
    for x in (-1.29,-.16):
        for z in (-.55,.55):
            m.taille_douce((x,.63,z),(.19,.56,.23),"a59383",GRÈS,coupe=.025)
    with m.repere(-.72,.44,0):
        profil(m,[(0,.39),(.09,.54),(.24,.62),(.53,.65),(.76,.55),(.92,.39),(1.07,.26)],CUIV,CUIVRE,32,fermer=True)
        for y,r in ((.22,.61),(.54,.65),(.96,.34)):
            cercle(m,(0,y,0),(1,0,0),(0,0,1),r,.022,PATINE,LAITON,32)
        profil(m,[(1.07,.28),(1.17,.30),(1.27,.37),(1.4,.285),(1.53,.145),(1.67,.09)],"d69257",CUIVRE,28,fermer=True)
        cercle(m,(0,1.12,0),(1,0,0),(0,0,1),.30,.031,DORURE,LAITON,24)
        for k in range(12):
            a=k*tau/12
            m.boule((.292*cos(a),1.10,.292*sin(a)),(.028,.025,.028),DORURE,LAITON,8,4)

    with m.repere(1.13,.14,0):
        # Cuvette de condensation ouverte, douelles dessinées et tube en spirale.
        profil(m,[(0,.45),(.06,.48),(.82,.51),(.85,.45),(.10,.39)],VERDE,BOIS,24)
        for y,r in ((.08,.48),(.49,.50),(.78,.51)):
            cercle(m,(0,y,0),(1,0,0),(0,0,1),r,.035,DORURE,LAITON,24)
        for i in range(18):
            a=i*tau/18
            m.courbe([(.451*cos(a),.07,.451*sin(a)),(.507*cos(a),.81,.507*sin(a))],.012,NOYER,BOIS,5)
        with m.repere(.10,0,.86):
            profil(m,[(0,.075),(.025,.105),(.115,.122),(.12,.106),(.035,.078)],"ad844e",ÉMAIL,16)
    # Une seule topologie de conduite relie le chapiteau, le coude haut, la
    # spirale et la sortie. Les points sont tous dans le repere de l'ensemble :
    # pas de discontinuites entre deux reperes de chaudron/bac.
    tete=[(-.72,2.08,0),(-.57,2.38,0),(-.19,2.45,0),(0,2.28,0),
          (.48,1.84,0),(1.15,1.72,0),(1.39,1.58,.04),(1.36,1.43,.16)]
    spire=[(1.13+.23*sin(tau*i/32),1.26-.007*i,.23*cos(tau*i/32)) for i in range(125)]
    retour=[(.91,.37,.34),(.92,.34,.57),(1.07,.32,.68),(1.23,.30,.78),(1.23,.29,.86)]
    points=tete+spire+retour
    rayons=[.085,.073,.065,.060,.055,.050,.043,.036]+[.032]*len(spire)+[.032]*len(retour)
    m.courbe(points,rayons,CUIV,CUIVRE,12,lisser=True)
    m.taille_douce((1.23,.07,.86),(.26,.14,.23),CHENE,BOIS,coupe=.022)
    # Trappe de chauffe fer, joint et verrou sur le parement de maçonnerie.
    with m.repere(-.72,.25,-.854,pi):
        m.taille_douce((0,0,.013),(.80,.35,.052),"403d36",FER,coupe=.07)
        m.taille_douce((0,0,.044),(.65,.27,.046),"5c5145",FER,coupe=.045)
        for x in (-.20,-.10,0,.10,.20):
            m.taille_douce((x,-.018,.071),(.024,.135,.020),"292626",FER,coupe=.005)
        for x in (-.30,.30):
            for y in (-.101,.101):
                m.boule((x,y,.073),(.023,.023,.014),DORURE,LAITON,8,4)
        m.courbe([(-.09,.066,.079),(-.09,.066,.105),(.09,.066,.105),(.09,.066,.079)],.016,CUIV,LAITON,8)
    # Conduite et panneau des outils, fonction visuelle seulement, pas une recette de chimie.

def panneau_herbier(m):
    m.taille_douce((0,0,0),(2.3,1.65,.11),VERDE,BOIS,coupe=.06)
    cadre(m,0,0,.061,2.2,1.54,.065,DORURE,profondeur=.037)
    for j in range(2):
        for i in range(3):
            x=(i-1)*.674
            y=(j-.5)*.695
            m.bloc((x,y,.075),(.58,.60,.028),LIN,ÉTOFFE)
            m.courbe([(x,y-.25,.104),(x-.06,y-.09,.105),(x+.028,y+.23,.104)],.014,"5a704b",LIMBE,6)
            specimen=i+3*j
            tons=("7b945b","9b9e53","537855","7c8571","9c7951","718c63")
            for k in range(3+specimen%3):
                dy=y-.17+k*.34/(3+specimen%3)
                s=(-1)**(k+specimen)
                long=.095+.028*(specimen%3)+.014*(k%2)
                leve=.065+.018*((specimen+k)%3)
                m.face([(x,dy,.112),(x+long*s,dy+.049,.114),(x+long*.57*s,dy+leve,.111)],tons[specimen],LIMBE)
                m.face([(x+long*.57*s,dy+leve,.109),(x+long*s,dy+.049,.109),(x,dy,.11)],"6e844f",LIMBE)
            if specimen%3==0:
                m.boule((x+.028,y+.21,.12),(.044,.045,.02),MAUVE,PETALE,8,5)
            elif specimen%3==1:
                for a in range(3):
                    m.boule((x-.017+a*.044,y+.22-.022*(a%2),.12),(.023,.026,.016),DORURE,PETALE,7,5)
            else:
                m.taille_douce((x+.028,y+.22,.118),(.040,.080,.027),"758e66",LIMBE,coupe=.008)

def rosace(m, cx,cz,y,r):
    # Incrustation affleurante : étoile à six branches avec pétales en pierre mate.
    m.couronne(cx,y-.008,cz,r,.022,VERDE,GRÈS,50)
    for rr in (r*.91,r*.71):
        cercle(m,(cx,y+.006,cz),(1,0,0),(0,0,1),rr,.014,DORURE,LAITON,48)
    for i in range(12):
        a=i*tau/12
        u=(cx+r*.85*cos(a),y+.009,cz+r*.85*sin(a))
        v=(cx+r*.42*cos(a+.27),y+.009,cz+r*.42*sin(a+.27))
        w=(cx+r*.16*cos(a),y+.009,cz+r*.16*sin(a))
        q=(cx+r*.42*cos(a-.27),y+.009,cz+r*.42*sin(a-.27))
        m.face([u,q,w,v],LIN if i%2 else MAUVE,GRÈS)
    m.couronne(cx,y+.009,cz,r*.13,.012,DORURE,LAITON,24)

def lustre_six_feuilles(m):
    # Anneau de cuivre et six globes ambrés, point focal original de l'officine.
    m.couronne(0,.01,0,.115,.096,NOYER,BOIS,14)
    m.fut((0,.07,0),(0,.57,0),.032,.032,DORURE,LAITON,10)
    for i in range(6):
        a=i*tau/6
        with m.repere(a=a):
            m.courbe([(0,.08,0),(.28,.11,0),(.51,-.08,0),(.73,-.12,0)],.036,CUIV,CUIVRE,10,lisser=True)
            m.courbe([(.04,.44,0),(.36,.22,0),(.72,.04,0)],.018,DORURE,LAITON,8)
            m.boule((.73,-.225,0),(.104,.145,.104),"f6d59e",LAMPE,16,8)
            m.couronne(.73,-.096,0,.118,.039,PATINE,LAITON,16)
            m.couronne(.73,-.35,0,.081,.037,DORURE,LAITON,14)
            # Pétales métalliques enveloppant la lampe, en trois dimensions.
            for s in (-1,1):
                m.courbe([(.73,-.10,.10*s),(.68,-.21,.145*s),(.73,-.34,.073*s)],.014,DORURE,LAITON,7)
            m.boule((.73,-.408,0),(.035,.06,.035),VERDE,ÉMAIL,10,5)
    cercle(m,(0,-.08,0),(1,0,0),(0,0,1),.70,.022,PATINE,LAITON,48)
    m.boule((0,-.107,0),(.095,.12,.095),MAUVE,ÉMAIL,14,7)

def constructeur():
    d=Interieur(100002,"Officine des six feuilles","Porte de l'officine",SEUIL,DEHORS,ambiance="boutique",recul=2.65)
    d.plan.update(court="Officine",superpose=True,largeur_entree=1.14,largeur_sortie=1.13,portee=3.50,accueil=1.76,regard=-.02,
        axe=[[0,0],[0,-1.76],[0,-4.1],[-1.2,-4.8],[-7.55,-4.8],[-7.55,-7.12]],
        parcours=[[0,-3.68,0],[-1.4,-5.15,0],[-7.13,-5.15,0],[-7.13,-7.38,0],[-6.2,-7.38,0],[1.65,-7.38,H1],[2.5,-7.38,H1],[6.6,-5.62,H1],[3.5,-5.62,H1],[3.5,-4.9,H1],[-2.62,-4.45,H1],[2.5,-4.75,H1],[2.5,-7.38,H1],[1.65,-7.38,H1],[-6.2,-7.38,0],[-7.13,-7.38,0],[-7.13,-5.15,0],[-1.4,-5.15,0],[0,-3.68,0],[0,-1.45,0]],
        eclairage={"fond":"a4aa91","ambiant":"e0e5c4","energie":.29,"brume":"969a82","densite":.0024,"lueur":.41})
    # Coque métrique : référence à la maison extérieure, seuil intérieur à (0,0,0).
    # Dégagements mesurables, trémie rectangulaire le long du mur arrière.
    zf=-.125; zr=FOND+.04; prof=-zr+zf; mid=(zr+zf)/2
    floor_x=BORD-.13
    high=H1-.20
    sol(d,-floor_x,floor_x,zr+.12,.025,teintes=SOL1,mat=GRÈS,module=(.68,.64),joindre=.009)
    # Façade fermée en jeu : E rejoint la rue. Pas de représentation fictive d'une traversée.
    mur(d,0,zf,2*BORD,high,a=pi,ep=.24,baies=[huis(0,FACADE,DOOR_H,ferme=True,couleur=VERDE),
         Baie(-5.65,1.72,2.13,1.82,"jour","ApothAvantR",PIN),Baie(5.65,1.72,2.13,1.82,"jour","ApothAvantL",PIN)],ton=SABLE,bois=VERDE,lambris=1.09)
    mur(d,0,zr,2*BORD,high,ep=.25,ton="d0c9ad",bois=NOYER,lambris=1.00)
    for s in (-1,1):
        mur(d,s*BORD,mid,prof,high,a=s*pi/2,ep=.245,ton="c8c9b0",bois=VERDE,lambris=1.13)
    # Réserve haute et atelier : trois dalles entourent une trémie généreuse.
    hx0,hx1=-6.93,1.65
    hz=-6.20
    for x0,x1,z0,z1 in ((-floor_x,floor_x,hz,.025),(-floor_x,hx0,zr+.12,hz),(hx1,floor_x,zr+.12,hz)):
        sol(d,x0,x1,z0,z1,y=H1,teintes=SOL2,mat=BOIS,module=(2.18,.217),joindre=.005)
        poutres(d,x0,x1,z0,z1,H1-.26,ton=NOYER,portee=1.93,fermer=True,aisseliers=False)
    # La trémie commence 0.73 m avant le nez de départ, et finit au palier haut.
    escalier(d,-6.20,hx1,-7.38,1.63,H1,n=25,ouvert=False,retour=None,couleur=VERDE)
    m=d.lot("GardeApoth","Charpente")
    with m.repere((hx0+hx1)/2,H1,hz-.09):garde(m,hx1-hx0,barre=VERDE)
    d.bloc(((hx0+hx1)/2,H1+.53,hz-.09),(hx1-hx0,1.06,.12),plan=False)
    with m.repere(hx0,H1,(zr+.12+hz)/2,pi/2):garde(m,hz-zr-.12,barre=VERDE)
    d.bloc((hx0,H1+.53,(zr+.12+hz)/2),(.12,1.06,hz-zr-.12),plan=False)
    haute=H2-.11
    mur(d,0,zf,2*BORD,haute,y=H1,a=pi,ep=.24,baies=[Baie(-5.75,1.66,1.84,1.64,"jour","ApothHautA",PIN),
         Baie(0,1.55,1.83,1.64,"jour","ApothHautB",PIN),Baie(5.75,1.66,1.84,1.64,"jour","ApothHautC",PIN)],ton="c8d0bb",bois=NOYER,lambris=.67)
    mur(d,0,zr,2*BORD,haute,y=H1,ep=.24,ton="c4c6b2",bois=VERDE,lambris=.72)
    for s in (-1,1):
        mur(d,s*BORD,mid,prof,haute,y=H1,a=s*pi/2,ep=.24,ton=SABLE,bois=NOYER,lambris=.66)
    poutres(d,-floor_x,floor_x,zr+.11,zf-.12,H1+H2-.16,ton=NOYER,portee=1.66,aisseliers=True)

    # Visuels proches, lots nommés éditables. Mobilier placé hors de l'axe de circulation.
    m=d.lot("MobilierOfficine","Mobilier")
    for x,z,w,h,ang in [(-8.98,-3.78,3.8,2.94,-pi/2),(-5.24,-.55,3.48,2.94,pi),(8.97,-3.85,3.85,2.94,pi/2),(6.35,-8.13,3.35,2.86,0)]:
        with place(d,m,x,z,0,w,.74,h+.28,ang): etagere(m,w,h,mode=round(x)%4)
    for x,z,w,h,ang in [(5.43,-.54,3.54,2.63,pi),(8.94,-6.78,2.15,2.55,pi/2),(-8.97,-1.35,1.7,2.43,-pi/2)]:
        with place(d,m,x,z,0,w,.74,h,ang): tiroirs(m,w,h)
    with place(d,m,-4.30,-3.25,0,3.17,1.44,1.02):table_potion(m)
    with place(d,m,4.35,-4.77,0,4.02,1.38,1.03):comptoir(m)
    with place(d,m,4.93,-1.97,0,2.82,1.22,.96):
        établi(m,2.80)
        with m.repere(-.67,.954,0):grand_mortier(m,"778c88")
        with m.repere(.49,.955,.01):bouteille(m,2,MAUVE,1.1)
        with m.repere(.94,.954,-.23):flacon_ventru(m,"6a9681",.75)
    with place(d,m,7.57,-1.70,0,.68,.67,.91):
        pied_tourne(m,0,0,.56)
        m.couronne(0,.59,0,.32,.067,NOYER,BOIS,16)
        with m.repere(0,.64,0):pot_herbes(m,1)
    decor=d.lot("HerbiersEtIncrustations","Ornements")
    rosace(decor,0,-3.68,.006,1.43)
    with decor.repere(3.35,2.36,zr+.165):panneau_herbier(decor)
    with decor.repere(-2.87,3.03,-.31,pi):panneau_herbier(decor)
    for i in range(7):
        with decor.repere(-3.23+i*.51,3.83,-5.27,i*.31):botte(decor,i)
    decor.fut((-3.53,3.89,-5.27),(.10,3.89,-5.27),.032,.032,NOYER,BOIS,10)
    for x in (-3.54,.10):
        decor.fut((x,3.89,-5.27),(x,high,-5.27),.02,.02,DORURE,LAITON,6)

    a=d.lot("AtelierDesSixFeuilles","Mobilier")
    # Distillation sur l'étage côté droit, réserve à gauche.
    with place(d,a,6.63,-3.91,H1,3.9,1.95,2.55):alembic(a)
    for x,z,w,ang in [(-6.02,-1.66,3.64,0),(-8.95,-3.9,3.5,-pi/2),(8.97,-1.65,2.91,pi/2)]:
        with place(d,a,x,z,H1,w,1.22,.96,ang):
            établi(a,w)
            for i in range(4):
                u=(i-1.5)*(w-.47)/4
                with a.repere(u,.95, .19*cos(i),i*.25):
                    if i%2:grand_mortier(a,ARDOISE)
                    else:flacon_ventru(a,POTIONS[(i+int(x))%8],.86)
    for x,z,w,h,ang in [(-8.96,-6.16,2.40,2.55,-pi/2),(5.8,-8.11,4.4,2.49,0),(2.75,-.53,2.92,2.47,pi)]:
        with place(d,a,x,z,H1,w,.75,h,ang):tiroirs(a,w,h)
    # Pan visible derrière le bec : deux consoles avec herbier d'outillage,
    # flacons et gerbes suspendues, sans toucher ni les baies ni le parcours.
    with decor.repere(BORD-.25,H1,-5.60,pi/2):
        decor.taille_douce((0,1.825,-.045),(2.70,1.10,.12),NOYER,BOIS,coupe=.045)
        for x in (-1.24,1.24):
            decor.taille_douce((x,1.825,.045),(.13,1.10,.18),VERDE,BOIS,coupe=.026)
        for y in (1.28,1.91):
            decor.taille_douce((0,y,.10),(2.62,.085,.36),CHENE,BOIS,coupe=.022)
        for j in range(6):
            with decor.repere(-1.06+j*.40,1.33,.12):bouteille(decor,(j+1)%4,POTIONS[(j+3)%8],.72)
        for j in range(5):
            with decor.repere(-.96+j*.48,1.96,.12):fiole(decor,POTIONS[(j+1)%8])
        for x in (-1.08,-.50,.65,1.08):
            decor.courbe([(x,1.28,.08),(x,1.16,.08),(x,1.16,.18)],.020,DORURE,LAITON,6)
        for j,x in enumerate((-.96,-.44,.68,1.12)):
            with decor.repere(x,1.15,.19,.3*j):
                for k in range(3):
                    with decor.repere(.025*cos(k*2.39),0,.025*sin(k*2.39),k*2.39):
                        branche_herbe(decor,("789467","94a06f","839873")[k],False,.28+.035*((j+k)%3))
    d.bloc((BORD-.30,H1+1.56,-5.60),(.54,1.72,2.74),plan=False)
    # Table à séchage haute, gerbes, outils déjà déposés.
    with place(d,a,-2.62,-3.13,H1,2.90,1.45,0.96):
        établi(a,2.82)
        for i in range(3):
            with a.repere(-.84+i*.84,.97,-.13):pot_herbes(a,i)
        for i in range(4):
            with a.repere(-.98+i*.61,1.0,.38):fiole(a,POTIONS[i+3])
    with decor.repere(-3.1,H1+1.79,-.29,pi):panneau_herbier(decor)
    for i in range(7):
        x=-5.4+i*.52
        with decor.repere(x,H1+2.85,-.54,i*.43):botte(decor,10+i)
    decor.fut((-5.7,H1+2.91,-.54),(-1.97,H1+2.91,-.54),.028,.028,NOYER,BOIS,9)
    for x,z in [(-5.75,-2.4),(0,-2.55),(5.75,-2.8),(-7.65,-5.7),(1.2,-4.9),(5.7,-6.7)]:
        suspension(d,x,z,3.56,H1-.29,taille=.43,teinte="ffe4b2",niveau=2.65,rayon=5.8,mouvement=.28)
    for x,z in [(-5.3,-4.73),(0,-3.41),(4.1,-1.9),(6.8,-6.28)]:
        suspension(d,x,z,H1+2.66,H1+H2-.29,taille=.36,teinte="edd3ae",niveau=2.4,rayon=5.4,mouvement=.19)
    with decor.repere(0,3.51,-3.68):lustre_six_feuilles(decor)
    d.lumiere((0,3.24,-3.68),"ffe3b5",5.5,2.4,.08)
    d.lumiere((0.3,3.0,-.7),"e8d2a4",4.4,1.15)
    for x in (-5.75,5.75):d.lumiere((x,H1+2.0,-.54),"dedba4",3.9,1.01)
    d.lumiere((6.4,H1+1.3,-3.91),"d79754",2.4,1.08)
    # Tous les repères et points de vue sont des positions de visite à pied.
    for nom,x,z,y in [("Seuil",0,-1.76,0),("Incrustation",0,-3.68,0),("Fioles",-3.9,-1.92,0),("Tiroirs",6.86,-1.45,0),
        ("Comptoir",4.35,-3.47,0),("Mortier",3.05,-2.3,0),("Herbier",2.28,-7.36,0),
        ("Départ volée",-7.13,-7.38,0),("Palier",2.3,-7.38,H1),("Alambic",6.6,-5.62,H1),
        ("Séchage",-2.62,-4.45,H1),("Réserve",-6.8,-4.82,H1),("Atelier",3.53,-3.75,H1)]:
        d.repere(nom,x,z,y)
    vues=[("arrivee",(0,1.67,-1.76),(0,1.5,-6.02),66),
          ("ilot",(-3.9,1.67,-1.92),(-4.3,.99,-3.25),62),
          ("collecteur",(2.29,1.67,-2.32),(4.68,1.3,-4.75),59),
          ("tiroirs",(6.86,1.67,-1.45),(5.48,1.72,-.55),60),
          ("herbier",(2.28,1.67,-7.36),(3.35,2.35,zr+.16),58),
          ("bas_escaliers",(-7.13,1.67,-7.38),(-2.2,2.52,-7.38),63),
          ("retour_rue",(0,1.67,-4.8),(0,1.5,-.12),66),
          ("palier",(2.3,H1+1.67,-7.38),(6.2,H1+1.48,-4.2),65),
          ("alambic",(6.6,H1+1.67,-5.62),(6.63,H1+1.33,-3.91),65),
          ("atelier_detail",(3.53,H1+1.67,-3.75),(6.2,H1+1.4,-3.9),58),
          ("sechage",(-2.62,H1+1.67,-4.45),(-2.62,H1+1.1,-3.13),64),
          ("reserve",(-6.8,H1+1.67,-4.82),(-8.97,H1+1.35,-6.17),62)]
    for nom,ici,but,fov in vues:d.vue(nom,ici,but,fov)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100002 and p["pieces"] and p["vues"] and p["volees"]
    assert abs(sum(i*i for i in p["dehors"])-1)<1e-4
    for famille in ("pieces","murs"):
        for x,z,w,h,*_ in p[famille]:assert min(w,h)>0
    for nom,lot in d.lots.items():
        assert lot.faces and len(lot.uv2)==len(lot.sommets),nom
    assert max(x+w/2 for x,z,w,dep,y in p["pieces"]) <= LARGEUR/2
    assert min(z-dep/2 for x,z,w,dep,y in p["pieces"]) >= -PROFONDEUR

def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    SCENES[SCENE]="interieurs_001"
    if "--reexport" in sys.argv[sys.argv.index("--")+2:]:
        bpy.ops.wm.open_mainfile(filepath=str((sortie/"sources/plateau"/f"{SCENE}.blend").resolve()),load_ui=False,use_scripts=False)
        exporter(sortie)
        verifier_surfaces(sortie/"jeu/art/interieurs_001"/f"{CLE}.glb")
        return
    mats=preparer()
    d=constructeur()
    verifier(d)
    objets=[o.finir(mats) for o in d.lots.values()]
    # Instances décoratives/fenêtres, comme pour les recettes existantes.
    from interieurs_001_blender import exemplaires
    exemplaires(objets,d.plan)
    from tremies import verifier as degagement
    print(CLE,degagement(d.plan["volees"]),"sondes sur volée")
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,PROFONDEUR/2,3.4),20,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/f"{CLE}.glb")
    fichier=sortie/"jeu/monde/interieurs_001_additions"/f"{CLE}.json"
    fichier.parent.mkdir(parents=True,exist_ok=True)
    fichier.write_text(json.dumps(d.plan,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(",",":"))+"\n",encoding="utf-8")
    print(CLE,len(objets),"lots",sum(len(l.faces) for l in d.lots.values()),"faces",flush=True)

if __name__=="__main__":
    main()
