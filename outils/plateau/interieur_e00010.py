"""E00010 – Atelier des Éclisses (invention, uniquement visuelle).
Blender 4.5 --background --threads 1 --python-exit-code 1 --python interieur_e00010.py -- RACINE
Option --reexport : source Blender éditable.
"""
from math import cos,sin,pi,tau,sqrt
from pathlib import Path
import sys,json,bpy
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
from interieurs_001_blender import Interieur, cadre,cercle,losange
from ensembles_blender import preparer,livrer,SCENES,exporter
from charpente_logis import sol,mur,huis,Baie,poutres,escalier,garde,suspension,place
from profils import tour
from surfaces import verifier_surfaces
from maillage import BOIS,CHAUX,GRÈS,ÉMAIL,LAITON,FER,CUIVRE,ÉTOFFE,PLEIN,LAMPE,melange

CLE="e00010";SCENE="LuthierE00010"
L,D=16.316444702,11.343447862
H0,H=3.865014157,3.216535732
H2=H0+H
SEUIL=(2533.811536102,1194.512577515)
DEHORS=(.056692787,.998391671)
DOOR_W,DOOR_H=2.216055591,2.835929574
X=L/2-.20;ZF=-.12;ZR=-D+.20
ERABLE="c9a77d";EPICEA="dbc198";ACAJOU="8f503d";NOYER="644735"
DORURE="bda16a";ARDOISE="66707f";PRUNE="77657f";LIN="e4d9c0";OMBRE="4e4442";CORDES="ddd0b1"
PARQUET=("c2a073","cbaa7d","b9976b","d1b58d")

def profil(m,coupe,ton,mat=ÉMAIL,n=20,boucher=True):
    tour(m,(0,0,0),coupe,ton,mat,n,boucher=boucher,nuance=.036)

def contour_luth(m,e=1.):
    return [(.27*sin(a)*(1-.20*cos(a))*e,(.35+.325*cos(a))*e) for a in (tau*i/36 for i in range(36))][::-1]

def contour_viole(e=1.):
    # Profil continu à taille étranglée ; bouts arrondis et épaules différentes du luth.
    demi=[(.045,.018),(.113,.041),(.177,.083),(.219,.145),(.214,.202),(.172,.252),(.125,.295),
          (.12,.346),(.153,.387),(.187,.432),(.196,.482),(.163,.528),(.106,.566),(.046,.586)]
    # orientation CCW vue +Z : droit du bas au haut puis gauche du haut au bas.
    return [(x*e,y*e) for x,y in demi]+[(-x*e,y*e) for x,y in demi[::-1]]

def coque(m, contour, ep, ton_table, ton_eclisse, *, dos=True, face=True):
    """Table, éclisses et dos légèrement bombé, sans UV de texture externe."""
    n=len(contour);cy=sum(y for x,y in contour)/n
    f=[(x,y,ep*.5) for x,y in contour];b=[(x*.975,cy+(y-cy)*.975,-ep*.5) for x,y in contour]
    for i in range(n):
        j=(i+1)%n
        m.face([f[i],b[i],b[j],f[j]],melange(ton_eclisse,.92+.09*sin(i*2.83)),BOIS)
        if face:m.face([f[i],f[j],(0,cy,ep*.57)],melange(ton_table,.97+.044*sin(i*2.12)),BOIS)
        if dos:m.face([b[j],b[i],(0,cy,-ep*.64)],melange(ton_eclisse,.88+.12*cos(i*1.72)),BOIS)
    m.courbe(f+[f[0]],.011,NOYER,BOIS,6,cap=False,lisser=True)
    m.courbe(b+[b[0]],.009,ERABLE,BOIS,6,cap=False,lisser=True)

def luth(m,mode):
    e=1.18 if mode else .94
    contour=contour_luth(m,e);ep=.255*e
    coque(m,contour,ep,EPICEA,ACAJOU if mode else ERABLE)
    z=ep*.59
    # Rosace sculptée, tiges de chevalet, touche et chevilles en volumes.
    m.disque(0,.39*e,z+.007,.089*e,OMBRE,BOIS,24,.009)
    cercle(m,(0,.39*e,z+.018),(1,0,0),(0,1,0),.093*e,.009,DORURE,LAITON,30)
    for i in range(8):
        a=i*tau/8
        m.fut((.011*cos(a)*e,(.39+.011*sin(a))*e,z+.025),(.074*cos(a)*e,(.39+.074*sin(a))*e,z+.025),.006,.006,ERABLE,BOIS,6)
    m.taille_douce((0,.145*e,z+.026),(.21*e,.045*e,.055*e),NOYER,BOIS,coupe=.012)
    m.taille_douce((0,.84*e,z-.031),(.084*e,.52*e,.091*e),ACAJOU,BOIS,coupe=.014)
    m.taille_douce((0,.84*e,z+.029),(.102*e,.60*e,.037*e),OMBRE,BOIS,coupe=.009)
    for j in range(9):
        y=(.59+j*.053)*e
        m.bloc((0,y,z+.055),(.100*e,.006,.014),DORURE,LAITON)
    m.taille_douce((0,1.21*e,z-.025),(.153*e,.235*e,.094*e),NOYER,BOIS,coupe=.028)
    for s in (-1,1):
        for j in range(3):
            y=(1.12+j*.077)*e
            m.fut((s*.040*e,y,z-.015),(s*.117*e,y,z-.015),.013,.014,NOYER,BOIS,8)
            m.boule((s*.13*e,y,z-.015),(.025,.013,.024),DORURE,LAITON,9,5)
    for t in range(6):
        x=(t-2.5)*.021*e
        m.fut((x,.145*e,z+.055),(x*.38,1.23*e,z+.053),.0026,.0026,CORDES,LAITON,5)

def viole(m,mode):
    e=1.06 if mode else .87
    contour=contour_viole(e);ep=.135*e
    coque(m,contour,ep,"d5a674",ACAJOU)
    z=ep*.62
    for s in (-1,1):
        m.courbe([(s*.079*e,.24*e,z),(s*.103*e,.28*e,z+.005),(s*.088*e,.32*e,z+.005),(s*.10*e,.38*e,z)],.009,OMBRE,BOIS,7)
        m.boule((s*.079*e,.24*e,z),(.014,.019,.012),OMBRE,BOIS,8,4)
        m.boule((s*.10*e,.38*e,z),(.013,.018,.011),OMBRE,BOIS,8,4)
    m.taille_douce((0,.20*e,z+.036),(.12*e,.025,.052*e),EPICEA,BOIS,coupe=.009)
    m.taille_douce((0,.11*e,z+.018),(.073*e,.12*e,.039*e),OMBRE,BOIS,coupe=.015)
    m.taille_douce((0,.71*e,z-.015),(.078*e,.34*e,.070*e),ACAJOU,BOIS,coupe=.013)
    m.taille_douce((0,.69*e,z+.033),(.069*e,.42*e,.033*e),OMBRE,BOIS,coupe=.008)
    m.courbe([(0,.86*e,z),(0,.95*e,z-.02),(.021,.997*e,z-.015),(.035,.965*e,z-.01)],.034,ACAJOU,BOIS,10,lisser=True)
    for s in (-1,1):
        for j in range(2):
            m.fut((s*.025*e,(.87+j*.07)*e,z-.013),(s*.089*e,(.87+j*.07)*e,z-.013),.011,.010,OMBRE,BOIS,7)
    for t in range(4):
        x=(t-1.5)*.017*e
        m.fut((x,.10*e,z+.048),(x*.62,.89*e,z+.066),.0028,.0028,CORDES,LAITON,5)
    # Archet associé, distinct du corps.
    m.courbe([(.25*e,.02,z),(.27*e,.38*e,z+.02),(.25*e,.69*e,z)],.012,NOYER,BOIS,7,lisser=True)
    m.fut((.25*e,.02,z-.017),(.25*e,.69*e,z-.017),.004,.004,LIN,ÉTOFFE,5)

def harpe(m):
    # Harpe de table, cadre sculpté incurvé, uniquement représentation d'un objet.
    m.taille_douce((0,.05,0),(.68,.1,.28),NOYER,BOIS,coupe=.048)
    m.courbe([(-.27,.1,0),(-.28,.45,0),(-.24,.88,0),(-.12,1.13,0)], [.043,.040,.036,.034],ACAJOU,BOIS,12,lisser=True)
    m.courbe([(-.12,1.13,0),(.02,1.06,0),(.17,.95,0),(.32,.86,0)],.046,ACAJOU,BOIS,10,lisser=True)
    m.courbe([(.32,.86,0),(.30,.58,0),(.26,.26,0),(.24,.09,0)],.063,ERABLE,BOIS,10,lisser=True)
    for i in range(10):
        x=-.23+i*.050
        yt=1.09-(i/10)*.24
        m.fut((x,.135,.041),(x,yt,.041),.003,.003,CORDES,LAITON,5)
        m.boule((x,yt,.051),(.013,.013,.016),DORURE,LAITON,7,4)
    with m.repere(-.04,.10,.045):
        cadre(m,0,.0,0,.49,.11,.015,DORURE,profondeur=.019)
    for a in (-1,1):
        m.boule((a*.275,.06,0),(.070,.05,.11),DORURE,LAITON,10,5)

def cithare(m):
    # Caisse trapézoïdale à coins arrondis et deux rosaces. Verticale dans le présentoir.
    contour=[(-.39,.04),(.39,.04),(.41,.085),(.23,.63),(.17,.67),(-.17,.67),(-.23,.63),(-.41,.085)]
    coque(m,contour,.105,ERABLE,ACAJOU)
    z=.067
    for s in (-1,1):
        m.disque(s*.13,.28,z,.066,OMBRE,BOIS,20,.009)
        cercle(m,(s*.13,.28,z+.014),(1,0,0),(0,1,0),.066,.007,DORURE,LAITON,18)
        m.bloc((s*.17,.128,z+.015),(.09,.025,.033),NOYER,BOIS)
    for i in range(9):
        u=(i-4)*.06
        m.fut((u,.11,z+.035),(u*.56,.57,z+.035),.0027,.0027,CORDES,LAITON,5)
        m.boule((u*.56,.575,z+.031),(.012,.012,.014),DORURE,LAITON,8,4)

def chevalet(m,mode):
    # Berceau vertical sur feutre, supports en périphérie du volume mesuré.
    # Les instruments sont posés sur la surface y=.24 sans traverser les pieds
    # ou le dossier; l'arrière et la petite butée avant matérialisent l'appui.
    for side in (-1,1):
        m.poutre((side*.46,0,-.33),(side*.46,.74,-.32),.055,NOYER,BOIS)
        m.poutre((side*.46,0,.33),(side*.46,.74,-.32),.055,ERABLE,BOIS)
    m.taille_douce((0,.19,0),(.91,.10,.65),PRUNE,ÉTOFFE,coupe=.023)
    m.bloc((0,.66,-.32),(.89,.065,.060),ERABLE,BOIS)
    m.taille_douce((0,.27,.325),(.90,.06,.044),NOYER,BOIS,coupe=.012)
    for x in (-.43,.43):m.boule((x,.27,.33),(.020,.025,.018),DORURE,LAITON,8,4)

def tapis_harpe(m):
    m.taille_douce((0,.020,0),(.80,.035,.43),PRUNE,ÉTOFFE,coupe=.015)
def presentoir(m,w=3.28):
    # Buffet bas à gradins, traverse incrustée, trois niches séparées.
    m.taille_douce((0,.47,0),(w,.94,.92),ERABLE,BOIS,coupe=.075)
    for i in range(3):
        x=(i-1)*w/3
        cadre(m,x,.49,.48,w/3-.13,.68,.054,ACAJOU,profondeur=.036)
        losange(m,x,.49,.513,.105,.17,PRUNE,BOIS,.035)
        m.boule((x,.69,.544),(.044,.034,.035),DORURE,LAITON,10,5)
    m.taille_douce((0,.98,0),(w+.12,.14,1.05),NOYER,BOIS,coupe=.055)
    m.taille_douce((0,1.07,0),(w-.08,.035,.92),PRUNE,ÉTOFFE,coupe=.04)

def etagere(m,w=3.28,compact=False):
    # La version haute a deux rangs. Le logis sous aisseliers emploie un buffet
    # bas à un seul rang, même vocabulaire de menuiserie, pas d'instrument
    # traversant une tablette ou une charpente.
    haut=1.66 if compact else 2.64
    top=1.60 if compact else 2.58
    m.bloc((0,haut*.5,-.37),(w,haut,.09),NOYER,BOIS)
    for x in (-w*.5+.07,-w*.16,w*.15,w*.5-.07):
        m.taille_douce((x,haut*.5,-.04),(.125,haut,.71),ERABLE,BOIS,coupe=.022)
        m.bloc((x,top-.04,.35),(.163,.14,.065),DORURE,LAITON)
    for y in ((.16,top) if compact else (.16,1.52,top)):
        m.taille_douce((0,y,0),(w,.09,.80),ERABLE,BOIS,coupe=.021)
        m.bloc((0,y+.031,.399),(w,.032,.028),DORURE,LAITON)
    for i in range(3):
        x=(i-1)*w/3
        r=w/6-.10
        m.courbe([(x+r*cos(a),top+.01+r*.44*sin(a),.30) for a in (pi*j/16 for j in range(17))],.035,ACAJOU,BOIS,8,lisser=True)
    if compact:
        for i in range(3):
            x=(i-1)*w/3
            m.taille_douce((x,top+.128,-.06),(.56,.165,.45),NOYER,BOIS,coupe=.035)
            m.taille_douce((x,top+.216,-.06),(.59,.04,.47),ACAJOU,BOIS,coupe=.019)
            m.boule((x,top+.13,.179),(.025,.022,.021),DORURE,LAITON,8,4)
def établi(m,w=3.05):
    # Bois clair, traverse entre pieds courbes et étau de menuisier indépendant.
    for x in (-w*.38,w*.38):
        for z in (-.43,.43):
            m.courbe([(x,0,z*1.12),(x*.97,.28,z),(x*.88,.63,z*.92),(x*.91,.86,z*.85)],.075,ERABLE,BOIS,10,lisser=True)
        m.bloc((x,.31,0),(.12,.125,.99),ACAJOU,BOIS)
    m.bloc((0,.34,0),(w*.79,.10,.15),NOYER,BOIS)
    m.taille_douce((0,.88,0),(w,.155,1.24),ERABLE,BOIS,coupe=.055)
    for i in range(2):
        x=(i-.5)*.76
        m.taille_douce((x,.74,.56),(.65,.18,.145),ACAJOU,BOIS,coupe=.022)
        m.boule((x,.75,.648),(.052,.031,.040),DORURE,LAITON,10,5)
    # Étau en bois et poignée transversale.
    m.taille_douce((w*.43,.94,.49),(.35,.22,.21),NOYER,BOIS,coupe=.02)
    m.fut((w*.45,.94,.56),(w*.45,.94,.82),.026,.026,OMBRE,FER,8)
    m.fut((w*.45-.15,.94,.82),(w*.45+.15,.94,.82),.022,.022,ERABLE,BOIS,8)

def gabarit(m,mode):
    # Caisse de résonance ouverte sur une planche à tracer.
    e=1 if mode else .84
    cont=contour_viole(e) if mode else contour_luth(m,e)
    with m.repere(0,.012,0):
        m.taille_douce((0,.04,.29*e),(1.0,.078,.81),NOYER,BOIS,coupe=.04)
        # Repos à plat: xy d'origine remappé manuellement xz et épaisseur y.
        cy=sum(y for x,y in cont)/len(cont)
        outer=[(x,.24,yy) for x,yy in cont]
        inner=[(x*.90,.24,cy+(yy-cy)*.90) for x,yy in cont]
        back=[(x,.085,yy) for x,yy in cont]
        for j in range(len(cont)):
            k=(j+1)%len(cont)
            m.face([outer[j],outer[k],back[k],back[j]],ACAJOU,BOIS)
            m.face([outer[j],inner[j],inner[k],outer[k]],ERABLE,BOIS)
            m.face([inner[k],inner[j],(inner[j][0],.10,inner[j][2]),(inner[k][0],.10,inner[k][2])],NOYER,BOIS)
            m.face([back[k],back[j],(0,.084,cy)],EPICEA,BOIS)
        for t in (-1,1):
            m.poutre((t*.11,.10,.11),(t*.11,.10,.53),.026,ERABLE,BOIS)
        m.courbe([(-.39,.12,.02),(-.39,.12,.46),(-.30,.12,.64)],.025,DORURE,LAITON,8,lisser=True)

def outils(m):
    # Petits outils posés, formes stylisées, pas de mécanique de jeu.
    m.taille_douce((0,.04,0),(.38,.08,.16),NOYER,BOIS,coupe=.018)
    m.taille_douce((0,.1,0),(.11,.08,.125),OMBRE,FER,coupe=.013)
    m.boule((0,.153,0),(.07,.042,.065),ERABLE,BOIS,11,6)
    for i in range(3):
        with m.repere(-.30+i*.16,.062,.27,i*.31):
            m.fut((0,0,-.09),(0,0,.13),.022,.027,ERABLE,BOIS,9)
            m.fut((0,0,.13),(0,0,.26),.010,.007,OMBRE,FER,7)
    for i in range(12):
        a=2.39*i
        x=.30*cos(a);z=.23*sin(a)-.09
        m.courbe([(x,.10,z),(x+.043,.12,z+.053),(x+.015,.105,z+.10)],.009,EPICEA,BOIS,5)

def coffre_instrument(m,w=1.52):
    # Valise de transport bombée, coins en cuir, deux ferrures.
    m.taille_douce((0,.34,0),(w,.68,.78),NOYER,BOIS,coupe=.09)
    m.taille_douce((0,.72,0),(w+.09,.15,.84),ACAJOU,BOIS,coupe=.08)
    for x in (-w*.33,w*.33):
        m.bloc((x,.43,.399),(.088,.58,.048),OMBRE,ÉTOFFE)
        m.bloc((x,.761,0),(.095,.031,.82),OMBRE,ÉTOFFE)
        m.disque(x,.68,.432,.032,DORURE,LAITON,8,.029)
    m.courbe([(-.14,.49,.447),(-.10,.39,.49),(.10,.39,.49),(.14,.49,.447)],.022,DORURE,LAITON,8,lisser=True)

def planche_bois(m):
    # Séchoir vertical de petites planches asymétriques sur cadres en bois clair.
    for s in (-1,1):
        m.poutre((s*1.28,0,.50),(s*1.28,2.35,-.11),.13,NOYER,BOIS)
        m.bloc((s*1.28,1.18,-.34),(.13,2.37,.13),ERABLE,BOIS)
    for y in (.14,1.13,2.30):m.bloc((0,y,-.15),(2.70,.12,.28),ERABLE,BOIS)
    for i in range(9):
        x=(i-4)*.245
        h=1.51+.16*sin(i*1.86)
        m.taille_douce((x,.15+h*.5,-.05+.13*(i%2)),(.177,h,.055),melange(ERABLE,.86+.13*(i%3)),BOIS,coupe=.014)
        for j in range(2):
            m.bloc((x,.36+j*.79,-.008+.13*(i%2)),(.163,.018,.022),ACAJOU,BOIS)

def lit_niche(m):
    # Banquette-lit de l'atelier, dossier haut en bois clair et textile prune.
    m.taille_douce((0,.33,0),(2.13,.66,.97),ERABLE,BOIS,coupe=.07)
    for i in range(3):
        x=(i-1)*.65
        cadre(m,x,.34,.50,.55,.49,.046,ACAJOU,profondeur=.034)
    m.taille_douce((0,.73,0),(2.02,.16,.89),LIN,ÉTOFFE,coupe=.065)
    m.bloc((0,1.15,-.49),(2.1,.86,.10),NOYER,BOIS)
    for i in range(5):
        x=(i-2)*.36
        losange(m,x,1.19,-.43,.116,.25,ERABLE,BOIS,.032)
    m.taille_douce((.48,.86,.02),(1.02,.18,.90),PRUNE,ÉTOFFE,coupe=.05)
    for j in range(5):
        x=.09+j*.18
        m.courbe([(x,.928,-.42),(x,.956,0),(x,.928,.42)],.009,LIN,ÉTOFFE,5)
    m.taille_douce((-.72,.87,-.22),(.47,.19,.38),LIN,ÉTOFFE,coupe=.08)

def table_lecture(m):
    # Secrétaire incliné, tréteaux fins, livre et petit porte-paperasse.
    for s in (-1,1):
        m.poutre((s*.64,0,-.35),(s*.61,.74,-.31),.10,NOYER,BOIS)
        m.poutre((s*.64,0,.35),(s*.57,.74,.31),.095,ERABLE,BOIS)
    m.taille_douce((0,.83,0),(1.63,.18,.87),ERABLE,BOIS,coupe=.05)
    m.taille_douce((0,.95,-.10),(1.35,.055,.55),PRUNE,ÉTOFFE,coupe=.025)
    for x in (-.24,.24):
        m.taille_douce((x,.997,-.02),(.43,.035,.36),LIN,ÉTOFFE,coupe=.009)
        for i in range(5):m.bloc((x,1.021,-.13+i*.045),(.31,.004,.008),ARDOISE,BOIS)
    m.fut((.54,.973,.13),(.44,1.13,.21),.008,.004,NOYER,BOIS,6)

def tabouret(m):
    for a in (0,tau/3,2*tau/3):
        m.poutre((.23*cos(a),0,.23*sin(a)),(.15*cos(a),.44,.15*sin(a)),.068,ERABLE,BOIS)
    m.couronne(0,.48,0,.28,.10,NOYER,BOIS,18)
    m.couronne(0,.543,0,.253,.046,PRUNE,ÉTOFFE,19)

def ranger(d,x,z,y,w,a,compact=False):
    m=d.lot("GalerieLutherie","Instruments")
    with place(d,m,x,z,y,w,.84,1.89 if compact else 2.82,a):etagere(m,w,compact)
    rangs=[(.205,[("LuthP",luth,0,.0125),("VioleP",viole,0,.00466),("Cithare",cithare,None,.029)])]
    if not compact:
        # Les luths hauts ne passent pas sur la tablette supérieure.
        rangs.append((1.565,[("Cithare",cithare,None,.029),("VioleP",viole,0,.00466),("Cithare",cithare,None,.029)]))
    for debut,instruments in rangs:
        for i,(nom,f,arg,appui) in enumerate(instruments):
            u=(-.33*w+.035,-.005*w,.325*w-.035)[i]
            pos=(x+u*cos(a)-.050*sin(a),y+debut-appui+.003,z+u*sin(a)+.050*cos(a))
            if arg is None:d.serie(nom,pos,a,f)
            else:d.serie(nom,pos,a,f,arg)
def plan_lutherie(m,mode):
    # Planche d'atelier ouvragée : contours de moules et repères sans texte.
    w=2.28 if mode==0 else 1.50;h=1.13 if mode==0 else .72
    m.taille_douce((0,0,-.045),(w,h,.11),NOYER,BOIS,coupe=.035)
    cadre(m,0,0,.03,w-.11,h-.09,.065,DORURE,profondeur=.032)
    m.taille_douce((0,0,.019),(w-.20,h-.18,.028),LIN,ÉTOFFE,coupe=.015)
    if mode==0:
        for i,(cont,xx) in enumerate(((contour_luth(m,1.07),-.57),(contour_viole(1.05),.45))):
            cy=sum(y for x,y in cont)/len(cont)
            pts=[(x+xx,y-cy,.045) for x,y in cont]
            m.courbe(pts+pts[:1],.012,ACAJOU,BOIS,7)
            m.courbe([(xx,-.38,.05),(xx,.37,.05)],.007,ARDOISE,BOIS,5)
            for k in range(3):
                y=-.26+.26*k
                m.courbe([(xx-.32,y,.052),(xx+.32,y,.052)],.006,ARDOISE,BOIS,5)
            m.courbe([(xx-.09,.14,.054),(xx+.09,.14,.054)],.01,DORURE,LAITON,5)
            m.courbe([(xx-.07,-.20,.053),(xx+.07,-.20,.053)],.012,NOYER,BOIS,5)
        for k in range(7):
            x=-.94+k*.28
            m.courbe([(x,-.43,.048),(x,-.37,.048)],.007,NOYER,BOIS,5)
    else:
        # Deux sections incurvées et trois petits profils de bois.
        for j in range(3):
            x=-.46+j*.46
            pts=[(x+.16*cos(a),.04+.21*sin(a),.054) for a in (tau*i/20 for i in range(20))]
            m.courbe(pts+pts[:1],.018,ACAJOU if j%2 else DORURE,BOIS,7)
            m.courbe([(x-.14,-.27,.05),(x+.14,-.27,.05)],.007,NOYER,BOIS,5)
            m.courbe([(x,-.22,.05),(x,.25,.05)],.005,ARDOISE,BOIS,5)

def eclisses_mur(m,mode):
    # Petits échantillons de bois courbé sur plaque en bois sombre.
    m.taille_douce((0,0,-.045),(1.54,.70,.11),NOYER,BOIS,coupe=.035)
    cadre(m,0,0,.035,1.46,.63,.055,ERABLE,profondeur=.035)
    for i in range(4):
        x=-.51+i*.34
        pts=[(x+.08*sin(j*.47+i*.3),-.22+j*.038,.12+.03*cos(j*.4)) for j in range(12)]
        m.courbe(pts,.039,(EPICEA,ACAJOU,ERABLE,NOYER)[(i+mode)%4],BOIS,7,lisser=True)
        for y in (-.22,.20):m.boule((x,y,.06),(.038,.031,.023),DORURE,LAITON,8,4)

def chevet(m,mode=0):
    m.taille_douce((0,.24,0),(.72,.48,.61),NOYER,BOIS,coupe=.042)
    m.taille_douce((0,.51,0),(.80,.10,.67),ERABLE,BOIS,coupe=.043)
    cadre(m,0,.29,.315,.59,.32,.045,ACAJOU,profondeur=.035)
    m.boule((0,.29,.352),(.058,.024,.024),DORURE,LAITON,10,5)
    m.taille_douce((-.19,.615,-.04),(.24,.11,.24),PRUNE,ÉTOFFE,coupe=.045)
    with m.repere(.04,.56,-.11):profil(m,[(0,.11),(.035,.12),(.18,.10),(.22,.047),(.31,.055)],"b8a09b",ÉMAIL,16)
    # La petite coupe est posée sur le plateau à droite, distincte du vase.
    with m.repere(.17,.56,.11):
        profil(m,[(0,.065),(.042,.10),(.10,.12),(.12,.115)],"c8b699",ÉMAIL,16)

def meuble_linge(m,mode=0):
    # Cabinet bas ouvert, serviettes pliées et tiroir, usage domestique.
    m.taille_douce((0,.81,-.29),(1.46,1.62,.10),NOYER,BOIS,coupe=.04)
    for x in (-.69,.69):m.taille_douce((x,.81,0),(.13,1.62,.65),ERABLE,BOIS,coupe=.025)
    for h in (.18,.71,1.18,1.59):
        m.taille_douce((0,h,0),(1.42,.09,.69),ERABLE,BOIS,coupe=.028)
    m.taille_douce((0,.38,.01),(1.32,.32,.61),ACAJOU,BOIS,coupe=.035)
    m.boule((0,.40,.34),(.061,.026,.026),DORURE,LAITON,10,5)
    for j in range(2):
        for k in range(2):
            x=(k-.5)*.57;y=(.76,1.23)[j]
            for i in range(3):
                m.taille_douce((x,y+i*.09+.044,.035),(.49,.086,.48),(LIN,PRUNE,"c9b9a2")[i],ÉTOFFE,coupe=.025)
    m.taille_douce((0,1.67,.02),(1.54,.10,.74),NOYER,BOIS,coupe=.044)

def lavabo(m,mode=0):
    for x in (-.46,.46):
        for z in (-.21,.21):m.poutre((x,.035,z),(x,.84,z),.095,ERABLE,BOIS)
    m.taille_douce((0,.81,0),(1.16,.13,.69),NOYER,BOIS,coupe=.053)
    m.taille_douce((0,.37,0),(1.05,.075,.57),ERABLE,BOIS,coupe=.025)
    with m.repere(-.18,.88,.03):
        profil(m,[(0,.14),(.025,.19),(.115,.24),(.16,.24),(.16,.20),(.10,.18),(.04,.11)],"c4c6bf",ÉMAIL,20,boucher=False)
    with m.repere(.35,.88,-.09):
        profil(m,[(0,.10),(.035,.14),(.18,.13),(.23,.075),(.34,.071),(.36,.09)],"b4b1a2",ÉMAIL,16)
    with m.repere(.22,.415,.04):
        m.taille_douce((0,.04,0),(.45,.08,.42),PRUNE,ÉTOFFE,coupe=.025)
        m.taille_douce((0,.125,0),(.43,.079,.40),LIN,ÉTOFFE,coupe=.025)

def construit():
    d=Interieur(100010,"Atelier des Éclisses","Porte du luthier",SEUIL,DEHORS,ambiance="boutique",recul=2.53)
    d.plan.update(court="Luthier",superpose=True,largeur_entree=.97,largeur_sortie=.97,portee=3.5,accueil=1.63,regard=-.02,
        eclairage={"fond":"acb8bb","ambiant":"e4e0cf","energie":.31,"brume":"a6aeb2","densite":.0024,"lueur":.36},
        axe=[[0,0],[0,-1.63],[0,-3.1],[-6.5,-3.1],[-6.5,-5.5]],
        parcours=[[0,-2.8,0],[-1.4,-3.42,0],[-6.52,-3.42,0],[-6.52,-5.5,0],[-5.70,-5.5,0],[1.20,-5.5,H0],[2.12,-5.5,H0],[2.12,-7.04,H0],[2.62,-8.75,H0],[1.85,-8.75,H0],[-4.95,-8.75,H2],[-5.65,-8.75,H2],[-5.65,-7.0,H2],[-4.20,-5.2,H2],[2.3,-5.2,H2],[4.28,-4.1,H2],[2.3,-5.2,H2],[-4.20,-5.2,H2],[-5.65,-7.0,H2],[-5.65,-8.75,H2],[-4.95,-8.75,H2],[1.85,-8.75,H0],[2.62,-8.75,H0],[2.12,-7.04,H0],[2.12,-5.5,H0],[1.20,-5.5,H0],[-5.70,-5.5,0],[-6.52,-5.5,0],[-6.52,-3.42,0],[-1.4,-3.42,0],[0,-2.8,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PARQUET,mat=BOIS,module=(1.85,.178),joindre=.003)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15),(2,H2,H-.12)]:
        baies=[Baie(-4.4,1.56,1.85,1.58,"jour","LuthF"+str(niveau)+"A",PRUNE),Baie(4.4,1.56,1.85,1.58,"jour","LuthF"+str(niveau)+"B",PRUNE)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=ACAJOU))
        else:baies.insert(1,Baie(0,1.44,1.85,1.58,"jour","LuthF"+str(niveau)+"C",PRUNE))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("e2cbb0","d9d3ba","e0d2cf")[niveau],bois=ERABLE,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("d7c8ae","d2cab5","e1d5ca")[niveau],bois=NOYER,lambris=.75)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("d9d1c1","d1c6b7","e0ced0")[niveau],bois=ACAJOU,lambris=.85)
    # Trémie centrale, quatre dalles autour. Deux cages parallèles, séparées.
    hx0,hx1,hz0,hz1=-6.22,1.20,-6.76,-4.23
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=PARQUET,mat=BOIS,module=(2.18,.18),joindre=.004)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=ERABLE,portee=1.68,aisseliers=False)
    escalier(d,-5.70,hx1,-5.5,1.64,H0,n=22,ouvert=False,retour=None,couleur=NOYER)
    g=d.lot("GardeEclisses","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=ERABLE)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=ERABLE)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    fx0,fx1,fz0,fz1=-4.95,2.42,-9.98,-7.47
    for x0,x1,z0,z1 in [(-f,f,r,fz0),(-f,f,fz1,.025),(-f,fx0,fz0,fz1),(fx1,f,fz0,fz1)]:
        sol(d,x0,x1,z0,z1,y=H2,teintes=("c2a384","b29577","cdac92","b99b80"),mat=BOIS,module=(2.45,.158),joindre=.004)
        poutres(d,x0,x1,z0,z1,H2-.26,ton=NOYER,portee=1.72,aisseliers=False)
    escalier(d,1.85,fx0,-8.75,1.65,H2,bas=H0,n=18,ouvert=False,retour=None,couleur=ACAJOU)
    for z in (fz0+.09,fz1-.09):
        with g.repere((fx0+fx1)/2,H2,z):garde(g,fx1-fx0,barre=ACAJOU)
        d.bloc(((fx0+fx1)/2,H2+.53,z),(fx1-fx0,1.06,.12),plan=False)
    with g.repere(fx1,H2,(fz0+fz1)/2,pi/2):garde(g,fz1-fz0,barre=ACAJOU)
    d.bloc((fx1,H2+.53,(fz0+fz1)/2),(.12,1.06,fz1-fz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H2+H-.19,ton=NOYER,portee=1.87,aisseliers=True)

    # Galerie avant ; bois clair, médaillons et instruments modelés comme objets.
    m=d.lot("ComptoirEclisses","Vente")
    with place(d,m,-3.95,-1.75,0,3.36,1.10,1.09,pi):
        presentoir(m)
        for i in range(3):
            u=(i-1)*1.01
            with m.repere(u,1.09,-.02):chevalet(m,i)
    d.serie("LuthG",(-4.96,1.314,-1.755),pi,luth,1)
    d.serie("VioleG",(-3.95,1.324,-1.755),pi,viole,1)
    d.serie("Cithare",(-2.94,1.303,-1.755),pi,cithare)
    with place(d,m,4.52,-2.13,0,3.36,1.10,1.09,pi):
        presentoir(m)
        with m.repere(-1.01,1.09,0):tapis_harpe(m)
        for i in (1,2):
            with m.repere((i-1)*1.01,1.09,0):chevalet(m,1)
    d.serie("HarpeSalle",(5.53,1.130,-2.13),pi+.14,harpe)
    d.serie("LuthP",(4.52,1.320,-2.155),pi,luth,0)
    d.serie("VioleP",(3.51,1.328,-2.155),pi,viole,0)
    ranger(d,-7.40,-1.83,0,3.10,-pi/2)
    ranger(d,7.40,-4.45,0,3.23,pi/2)
    ranger(d,4.9,-10.51,0,3.28,0)
    # Rez atelier arrière, établi de réparation et caisses ouvertes ; passage côté droit de l'escalier.
    a=d.lot("EtablisEtEclisses","Métier")
    with place(d,a,4.40,-7.8,0,3.13,1.25,1.02):
        établi(a)
        with a.repere(-.62,.965,-.25):gabarit(a,0)
        with a.repere(.55,.965,.16):outils(a)
    with place(d,a,-3.78,-8.82,0,3.10,1.25,1.02):
        établi(a)
        with a.repere(-.56,.965,-.18):gabarit(a,1)
        with a.repere(.64,.965,.14):outils(a)
    with place(d,a,-7.4,-9.27,0,2.75,.95,2.40,-pi/2):planche_bois(a)
    with place(d,a,-6.92,-10.55,0,1.60,.84,.80):coffre_instrument(a)
    # Étage des luthiers : gabarits différents et bois en cours de séchage.
    b=d.lot("AtelierHautEclisses","Métier")
    with place(d,b,-3.35,-2.20,H0,3.10,1.25,1.02):
        établi(b)
        with b.repere(-.63,.965,-.10):gabarit(b,1)
        with b.repere(.57,.965,.11):outils(b)
    with place(d,b,4.69,-3.15,H0,3.10,1.25,1.02):
        établi(b)
        with b.repere(-.61,.965,-.10):gabarit(b,0)
        with b.repere(.57,.965,.11):outils(b)
    for x,z,a0 in [(-7.40,-2.47,-pi/2),(7.40,-4.21,pi/2),(6.1,-10.57,0),(-5.4,-10.56,0)]:
        with place(d,b,x,z,H0,2.75,.95,2.40,a0):planche_bois(b)
    with place(d,b,-4.31,-7.36,H0,1.60,.84,.80):coffre_instrument(b)
    # Haut : espace privé du maître, poches de lumière, pas de musique jouée.
    h=d.lot("LogisDuLuthier","Mobilier domestique")
    with place(d,h,-6.3,-4.7,H2,2.16,1.02,1.57,-pi/2):lit_niche(h)
    with place(d,h,-6.49,-1.28,H2,1.62,.86,.80):coffre_instrument(h)
    with place(d,h,4.55,-6.1,H2,1.67,.88,1.03):table_lecture(h)
    with place(d,h,4.55,-5.15,H2,.60,.60,.58):tabouret(h)
    # Le coffre de voyage laisse place au meuble à linge.
    with place(d,h,6.38,-9.53,H2,1.62,.86,.80):coffre_instrument(h)
    ranger(d,7.40,-5.75,H2,3.12,pi/2,compact=True)
    with place(d,h,-2.73,-2.24,H2,3.36,1.10,1.09):
        presentoir(h)
        with h.repere(0,1.09,0):tapis_harpe(h)
    d.serie("HarpeSalle",(-2.73,H2+1.130,-2.24),0,harpe)
    # Nouveaux objets domestiques indépendants pour contrôle des poses et des voies.
    def maison_serie(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode)
        c,s=abs(cos(a)),abs(sin(a))
        d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    maison_serie("ChevetEclisses",chevet,0,-6.32,-3.04,H2,.82,.70,.89,-pi/2)
    maison_serie("MeubleLingeEclisses",meuble_linge,0,6.52,-2.48,H2,1.56,.76,1.74,pi/2)
    maison_serie("LavaboEclisses",lavabo,0,-6.70,-7.95,H2,1.19,.73,1.25,-pi/2)
    # Panneaux fixés juste en avant de la volée : la décoration est tangentielle,
    # non un nouvel obstacle dans le chemin au seuil.
    d.serie("PlanMouleMural0",(-1.25,1.24,-4.54),0,plan_lutherie,0)
    d.serie("PlanMouleMural1",(-3.63,.65,-4.54),0,plan_lutherie,1)
    d.serie("EclissesMurales0",(.38,2.28,-4.57),0,eclisses_mur,0)
    # Logis : trois panneaux bas, au-dessous des aisseliers et hors baies.
    for x,z,a,k in [(-7.72,-4.70,-pi/2,1),(-7.72,-7.1,-pi/2,0),(-2.52,-10.90,0,1),(3.50,-10.90,0,0)]:
        d.serie("EclissesMurales"+str(k),(x,H2+1.43,z),a,eclisses_mur,k)
    d.serie("PlanMouleMural1",(6.3,H2+1.45,-.36),pi,plan_lutherie,1)
    # Incrustation de parquet au seuil et panneaux sculptés.
    t=d.lot("OrnementsEclisses","Ornements")
    x,z=0,-2.44
    for i in range(10):
        for s in (-1,1):
            q=z-1.125+i*.23
            with t.repere(x+s*.50,.016,q,s*pi/4):
                t.bloc((0,0,0),(.12,.015,.29),melange(ACAJOU,.93+.05*(i%3)),BOIS)
    # Tapis tissé près de la couche, affleurant le parquet.
    t.taille_douce((-4.88,H2+.017,-4.70),(1.28,.028,2.45),PRUNE,ÉTOFFE,coupe=.014)
    for side in (-1,1):
        for j in range(7):
            z=-5.68+j*.33
            with t.repere(-4.88+side*.48,H2+.034,z,side*pi/4):
                t.bloc((0,0,0),(.12,.012,.16),LIN if j%2 else DORURE,ÉTOFFE)
    for y,h,locs in [(0,H0,[(-4.0,-2.26),(3.8,-1.5),(-6.5,-5.5),(3.4,-5.3),(-3.6,-8.8),(4.5,-8.0)]),
      (H0,H,[(-3.0,-2.7),(4.2,-3.3),(-4.0,-7.45),(3.0,-8.4),(6.6,-8.0)]),
      (H2,H,[(-4.4,-2.8),(3.7,-2.7),(-5.2,-5.7),(4.2,-7.0)])]:
        for x,z in locs:
            suspension(d,x,z,y+h-.70,y+h-.24,taille=.37,teinte="fbe5be" if y<H2 else "ecd5c7",niveau=2.55,rayon=5.5,mouvement=.18)
    for y in (0,H0,H2):
        d.lumiere((-4.4,y+2.10,-.62),"e3dcb5",3.9,.80)
        d.lumiere((4.4,y+2.10,-.62),"e3dcb5",3.9,.80)

    stations=[("Seuil",0,-1.63,0),("Luths",-3.95,-3.20,0),("Harpe",4.52,-3.57,0),("Galerie",6.11,-4.28,0),("Réparation",4.4,-6.54,0),
         ("Volée basse",-6.52,-5.5,0),("Palier bas",2.12,-5.5,H0),("Bois",-5.98,-2.47,H0),("Gabarits",4.69,-4.45,H0),
         ("Volée haute",2.62,-8.75,H0),("Palier haut",-5.65,-8.75,H2),("Lit",-4.9,-4.7,H2),("Lecture",3.13,-6.1,H2),("Harpe en réserve",-2.73,-3.55,H2)]
    for nom,x,z,y in stations:d.repere(nom,x,z,y)
    for n,p,q,fov in [
        ("arrivee",(0,1.67,-1.63),(.25,1.38,-4.82),72),
        ("luths",(-3.95,1.67,-3.20),(-3.95,1.6,-1.75),65),
        ("harpe",(4.52,1.67,-3.57),(4.52,1.55,-2.13),65),
        ("galerie",(6.11,1.67,-4.28),(7.38,1.55,-4.45),62),
        ("reparation",(4.4,1.67,-6.54),(4.4,1.1,-7.8),60),
        ("escalier1",(-6.52,1.67,-5.5),(-1.7,2.2,-5.5),62),
        ("palier1",(2.12,H0+1.67,-5.5),(4.5,H0+1.13,-3.15),64),
        ("bois",(-5.98,H0+1.67,-2.47),(-7.40,H0+1.3,-2.47),58),
        ("gabarits",(4.69,H0+1.67,-4.45),(4.69,H0+1.19,-3.15),62),
        ("escalier2",(2.62,H0+1.67,-8.75),(-1.5,H0+2.0,-8.75),60),
        ("palier2",(-5.65,H2+1.67,-8.75),(-6.3,H2+1.18,-4.9),66),
        ("lit",(-4.9,H2+1.67,-4.7),(-6.3,H2+.86,-4.50),65),
        ("lecture",(3.13,H2+1.67,-6.1),(4.55,H2+.95,-6.1),62),
        ("reserve",(-2.73,H2+1.67,-3.55),(-2.73,H2+1.9,-2.24),60)]:
        d.vue(n,p,q,fov)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100010 and len(p["volees"])==2 and len(p["vues"])>=12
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
    from interieurs_001_blender import exemplaires
    exemplaires(objets,d.plan)
    from tremies import verifier as degagement
    print(CLE,degagement(d.plan["volees"]),"sondes sur les deux volées")
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,D/2,H0),19,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/f"{CLE}.glb")
    fichier=sortie/"jeu/monde/interieurs_001_additions"/f"{CLE}.json"
    fichier.parent.mkdir(parents=True,exist_ok=True)
    fichier.write_text(json.dumps(d.plan,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")
    print(CLE,len(objets),"lots",sum(len(l.faces) for l in d.lots.values()),"faces",flush=True)

if __name__=="__main__":main()
