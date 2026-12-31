"""E00024 : fromagerie inventée, aucune source canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00024.py -- RACINE
"""
from math import cos,sin,pi,tau
from pathlib import Path
import json,sys,bpy
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
from interieurs_001_blender import Interieur, cercle, cadre, losange, exemplaires
from ensembles_blender import preparer,livrer,SCENES,exporter
from charpente_logis import sol,mur,huis,Baie,poutres,escalier,garde,suspension,place
from profils import tour
from surfaces import verifier_surfaces
from maillage import BOIS,GRÈS,FER,LAITON,ÉTOFFE,PLEIN,ÉMAIL,CUIVRE,melange
from mobilier_variantes import Meuble,Palette,placer
CLE="e00024"; SCENE="FromagerieE00024"
L,D=18.840177788,10.398896554
H0,H=3.951197256,3.421950283; H2=H0+H
SEUIL=(2451.810216675,1206.493900757)
DEHORS=(-.534647381,.845075250); DOOR_W,DOOR_H=2.558822224,3.017037838
X=L/2-.18; ZF=-.125; ZR=-D+.18
BLEU="586d77"; ARDOISE="46565e"; CIRE="c99d58"; CLAIR="d3b88a"; BRUN="694e3b"; FER_D="564b48"; CREME="ecd7a6"; SAUGE="87958a"; PIERRE="aca49a"
CROUTES=("c8a05d","e1cf9c","ad9262","9e6953","c3ae75","dfbb76")
PAV=("a3a6a0","b3b0a7","989b94","c0bdb0")
LAMES=("a28261","b99873","a78a6d","bc9f7d")
PALETTE=Palette("7c7163","b29d7e","4c595c","b7a16d","84949a","e3d6c1")
LOGIS=Palette("735b42","b99a73","53473f","ba9b69","6c8792","e7d8b8")

def profil(m,coupe,ton,mat=ÉMAIL,n=24,boucher=True):
    tour(m,(0,0,0),coupe,ton,mat,n,boucher=boucher,nuance=.055)

def meule(m,mode):
    r=(.24,.32,.30,.23,.36,.19)[mode%6]
    h=(.13,.185,.21,.23,.15,.25)[mode%6]
    n=(24,32,12,16,24,18)[mode%6]
    ton=CROUTES[mode%len(CROUTES)]
    profil(m,[(0,r*.91),(.025,r),(h-.025,r),(h,r*.91)],ton,PLEIN,n)
    for y in (.031,h-.033):m.couronne(0,y,0,r*.998,.012,melange(ton,.85),PLEIN,n)
    if mode%2==0:
        m.couronne(0,h+.006,0,r*.52,.012,CREME,PLEIN,n)
        for k in range(5):
            a=tau*k/5
            m.boule((r*.68*cos(a),h+.010,r*.68*sin(a)),(.02,.011,.019),melange(ton,.79),PLEIN,8,4)
    else:
        for i in range(6):
            a=i*tau/6
            m.courbe([(r*.25*cos(a),h+.011,r*.25*sin(a)),(r*.57*cos(a+.08),h+.011,r*.57*sin(a+.08)),(r*.86*cos(a),h+.011,r*.86*sin(a))],.009,melange(ton,.82),PLEIN,6)

def part(m,mode):
    """Secteur ouvert jaune crème : croûte extérieure et tranche mate."""
    r=.34 if mode%2 else .29;h=.19; angle=.86
    points=[(0,0)]+[(r*cos(-angle*.5+i*angle/11),r*sin(-angle*.5+i*angle/11)) for i in range(12)]
    haut=[(x,h,z) for x,z in points];bas=[(x,0,z) for x,z in points]
    m.face(haut[::-1],CREME,PLEIN);m.face(bas,"caaf82",PLEIN)
    for i in range(len(points)):
        j=(i+1)%len(points)
        m.face([bas[i],bas[j],haut[j],haut[i]],CROUTES[(mode+1)%6] if i not in (0,len(points)-1) else "e5cc91",PLEIN)
    for x,z,s in [(r*.62,.018,.023),(r*.79,-.08,.017),(r*.42,.01,.025),(r*.85,.087,.014)]:
        m.boule((x,h+.003,z),(s,.007,s),"b9a372",PLEIN,10,5)

def étagères(m,mode):
    """Rack d'affinage aux trays en bois, empilements de formes variées."""
    for x in (-1.53,1.53):
        m.taille_douce((x,1.22,0),(.16,2.44,.85),BRUN,BOIS,coupe=.035)
    for y in (.08,.65,1.22,1.79,2.38):
        m.taille_douce((0,y,0),(3.10,.09,.89),CLAIR,BOIS,coupe=.024)
        for x in (-1.42,1.42):m.boule((x,y+.018,.46),(.028,.028,.018),FER_D,FER,8,5)
    for j,y in enumerate((.13,.70,1.27,1.84)):
        for i in range(4):
            x=(i-1.5)*.71;v=(i+2*j+mode)%6
            with m.repere(x,y,.02,mode*.17+i*.27):meule(m,v)
            # Une seconde meule dans quelques cas, alignée sur sa voisine.
            if (i+j+mode)%3==0:
                hv=(.13,.185,.21,.23,.15,.25)[v]
                with m.repere(x,y+hv,.02,.22):meule(m,(v+5)%6)
        for x in (-1.42,1.42):
            m.taille_douce((x,y+.20,-.41),(.075,.35,.035),BLEU,BOIS,coupe=.010)
    m.taille_douce((0,2.46,.02),(3.25,.12,.93),BLEU,BOIS,coupe=.033)

def panier(m,mode):
    # Torons croisés sur panse à rebord, poignée et intérieur ouvert.
    r=.28+.035*(mode%2);h=.30
    profil(m,[(0,r*.73),(.04,r*.80),(h,r),(h,r-.035),(.055,r*.73)],CLAIR,BOIS,24,False)
    for j in range(5):
        yy=.045+j*.052; rr=r*(.80+.20*j/4)
        m.couronne(0,yy,0,rr,.022,melange(CLAIR,.86+.04*(j%3)),BOIS,24)
    for i in range(20):
        a=tau*i/20; b=a+.14
        m.courbe([(r*.8*cos(a),.04,r*.8*sin(a)),(r*.89*cos(b),.15,r*.89*sin(b)),(r*cos(a),h,r*sin(a))],.012,BRUN,BOIS,6)
    pts=[(r*cos(i*pi/20),h+r*.85*sin(i*pi/20),0) for i in range(21)]
    m.courbe(pts,.028,BRUN,BOIS,10,lisser=True)
    with m.repere(0,.045,0):meule(m,mode%6)

def présentoir(m,mode):
    """Vitrine ouverte en pierre et bois, étal incliné et parts de meule."""
    m.taille_douce((0,.45,0),(3.0,.90,1.00),BLEU,BOIS,coupe=.09)
    m.taille_douce((0,.94,0),(3.15,.14,1.18),"aaa397",GRÈS,coupe=.09)
    for i in range(4):
        x=(i-1.5)*.69
        cadre(m,x,.44,.51,.51,.58,.048,BRUN,profondeur=.033)
        losange(m,x,.44,.535,.12,.13,CIRE,BOIS,.022)
    for i in range(3):
        with m.repere(-1.02+i*.78,1.015,-.14,i*.3):meule(m,(i+mode)%6)
    with m.repere(.75,1.015,.24,-1.1):part(m,mode)
    with m.repere(.05,1.015,.29,.8):part(m,mode+1)

def presse(m):
    """Presse en charpente massive ; tige torsadée et plateau à rebords.
    Modèle visuel, statique, sans recette ni mécanisme interactif.
    """
    m.taille_douce((0,.18,0),(2.18,.36,1.62),PIERRE,GRÈS,coupe=.105)
    for x in (-.81,.81):
        m.taille_douce((x,1.24,0),(.23,1.77,.25),BRUN,BOIS,coupe=.045)
        m.taille_douce((x,.45,0),(.28,.22,.33),ARDOISE,BOIS,coupe=.035)
        m.poutre((x,.62,-.51),(x,1.30,0),.13,CLAIR,BOIS)
        for y in (.52,1.98):m.boule((x,y,.143),(.039,.039,.020),FER_D,FER,8,5)
    m.taille_douce((0,2.12,0),(2.10,.28,.52),BRUN,BOIS,coupe=.06)
    m.taille_douce((0,.69,0),(1.72,.17,1.34),CLAIR,BOIS,coupe=.07)
    with m.repere(0,.78,0):
        profil(m,[(0,.51),(.04,.53),(.44,.55),(.45,.49),(.07,.46)],CLAIR,BOIS,28,False)
        for y in (.08,.35):m.couronne(0,y,0,.535,.034,CIRE,LAITON,28)
        profil(m,[(.06,.46),(.10,.48),(.34,.48),(.35,.44)],CREME,ÉMAIL,24)
    m.taille_douce((0,1.27,0),(1.02,.15,.99),BRUN,BOIS,coupe=.05)
    m.fut((0,1.35,0),(0,2.53,0),.10,.10,FER_D,FER,18)
    pts=[(.13*cos(tau*i/24),1.39+i*.008,.13*sin(tau*i/24)) for i in range(132)]
    m.courbe(pts,.023,CIRE,LAITON,9,lisser=True)
    m.fut((-.91,2.49,0),(.91,2.49,0),.04,.04,FER_D,FER,12)
    for x in (-.89,.89):
        m.boule((x,2.49,0),(.10,.095,.095),CLAIR,BOIS,12,7)

def cuve(m):
    """Baquet de laiterie sur tréteaux, cerclage et ladle visuels."""
    for x in (-.65,.65):
        m.taille_douce((x,.10,0),(.32,.20,1.38),BRUN,BOIS,coupe=.065)
        m.poutre((x,.20,-.50),(x*.70,.56,-.30),.17,CLAIR,BOIS)
        m.poutre((x,.20,.50),(x*.70,.56,.30),.17,CLAIR,BOIS)
    with m.repere(0,.55,0):
        profil(m,[(0,.58),(.07,.67),(.22,.74),(.70,.80),(.72,.74),(.09,.55)],BLEU,BOIS,32,False)
        for y,r in ((.09,.67),(.33,.75),(.67,.795)):m.couronne(0,y,0,r,.032,CIRE,LAITON,32)
        for j in range(24):
            a=j*tau/24
            m.courbe([(.67*cos(a),.07,.67*sin(a)),(.797*cos(a),.67,.797*sin(a))],.013,BRUN,BOIS,6)
        profil(m,[(.12,.54),(.16,.60),(.45,.695),(.46,.694)],CREME,ÉMAIL,32)
        m.courbe([(-.31,.45,.15),(-.28,.65,.25),(.22,.89,.53),(.41,.94,.68)],.035,BRUN,BOIS,9)
        m.boule((-.31,.47,.12),(.18,.075,.15),CLAIR,BOIS,16,8)

def baratte(m,mode):
    """Tonneau haut à couvercle, deux cerces, poignée transversale."""
    r=.28+.05*(mode%2)
    profil(m,[(0,r*.80),(.06,r),(.43,r*1.08),(.76,r),(.87,r*.84)],CLAIR,BOIS,24)
    for y,rr in ((.08,r),(.42,r*1.08),(.74,r*1.02)):
        m.couronne(0,y,0,rr,.030,FER_D,FER,24)
    profil(m,[(.86,r*.89),(.94,r*.96),(.97,r*.90)],BRUN,BOIS,24)
    m.fut((0,.95,0),(0,1.53,0),.05,.05,CLAIR,BOIS,12)
    m.fut((-.24,1.49,0),(.24,1.49,0),.042,.042,BRUN,BOIS,12)

def commande(m,mode):
    # Présentation figurative des produits et moules sur une planche de commandes.
    w=2.16 if mode==0 else 1.48
    h=1.13 if mode==0 else .76
    m.taille_douce((0,0,-.045),(w,h,.12),BLEU,BOIS,coupe=.055)
    cadre(m,0,0,.035,w-.11,h-.10,.075,CIRE,profondeur=.033)
    m.taille_douce((0,0,.025),(w-.24,h-.21,.025),CLAIR,ÉTOFFE,coupe=.02)
    for i in range(3):
        x=(i-1)*w*.29
        if mode==0:
            m.disque(x,.09,.078,.20,CROUTES[i],PLEIN,18,.065)
            cercle(m,(x,.09,.114),(1,0,0),(0,1,0),.15,.016,CREME,PLEIN,20)
        else:
            m.taille_douce((x,.035,.075),(.32,.33,.06),CROUTES[i+2],PLEIN,coupe=.05)
            for k in range(3):
                m.boule((x-.09+k*.09,.03,.11),(.022,.021,.014),BRUN,PLEIN,8,4)
        for k in range(3):
            m.courbe([(x-.14,-h*.35+k*.048,.065),(x+.14,-h*.35+k*.048,.065)],.007,ARDOISE,BOIS,5)
    # Repères de commande stylisés et non textuels.
    for i in range(4):
        x=-w*.32+i*w*.21
        m.boule((x,h*.34,.066),(.023,.023,.02),CIRE,LAITON,8,4)

def caisse_maturation(m,mode):
    # Petit casier ouvert avec tissu et deux labellages sans faux texte.
    m.taille_douce((0,.06,0),(.71,.12,.56),BRUN,BOIS,coupe=.035)
    for x in (-.33,.33):
        m.taille_douce((x,.14,0),(.065,.19,.56),CLAIR,BOIS,coupe=.016)
    for z in (-.25,.25):
        m.taille_douce((0,.15,z),(.64,.19,.065),CLAIR,BOIS,coupe=.016)
    m.taille_douce((0,.14,0),(.55,.05,.43),CREME,ÉTOFFE,coupe=.028)
    if mode%2:
        m.taille_douce((0,.22,0),(.44,.12,.35),CROUTES[(mode+1)%6],PLEIN,coupe=.035)
        for i in range(4):m.boule((-.12+i*.07,.286,.04),(.013,.010,.014),BRUN,PLEIN,8,4)
    else:
        profil(m,[(.16,.19),(.17,.21),(.28,.20),(.29,.18)],CROUTES[mode%6],PLEIN,16)
    m.taille_douce((0,.15,.295),(.19,.10,.018),CREME,BOIS,coupe=.014)
    for i in range(3):m.bloc((-.055+i*.055,.15,.307),(.013,.055,.01),BRUN,BOIS)

def rail_maturation(m,mode):
    # Carcasse plus basse que l'ancienne étagère vide, quatre vraies claies.
    m.taille_douce((0,1.08,-.29),(2.73,2.16,.10),BRUN,BOIS,coupe=.035)
    for x in (-1.30,1.30):m.taille_douce((x,1.08,0),(.13,2.16,.63),BLEU,BOIS,coupe=.029)
    for y in (.12,.63,1.14,1.65,2.11):
        m.taille_douce((0,y,0),(2.73,.08,.70),CLAIR,BOIS,coupe=.025)

    m.taille_douce((0,2.18,0),(2.79,.11,.73),BLEU,BOIS,coupe=.035)

def egouttage(m,mode):
    # Table à claies réellement différente du baquet rond de laiterie.
    for x in (-.68,.68):
        for z in (-.51,.51):m.poutre((x,.035,z),(x,.91,z),.14,BRUN,BOIS)
        m.taille_douce((x,.42,0),(.16,.11,1.05),CLAIR,BOIS,coupe=.026)
    m.taille_douce((0,.93,0),(1.72,.13,1.60),CLAIR,BOIS,coupe=.06)
    for i in range(8):
        x=-.65+i*.18
        m.fut((x,1.02,-.64),(x,1.02,.64),.027,.027,BRUN,BOIS,8)
    for j in range(3):
        with m.repere(-.48+j*.48,1.045,-.21):
            profil(m,[(0,.15),(.04,.19),(.18,.20),(.19,.18),(.05,.14)],CLAIR,BOIS,18,False)
            profil(m,[(.03,.13),(.15,.16),(.16,.13)],CREME,PLEIN,16)
    m.taille_douce((-.30,1.063,.38),(.66,.035,.48),CREME,ÉTOFFE,coupe=.02)
    with m.repere(.48,1.06,.40):part(m,mode)

def chevet(m,mode):
    for x in (-.25,.25):
        for z in (-.22,.22):m.poutre((x,.035,z),(x,.67,z),.08,BRUN,BOIS)
    m.taille_douce((0,.69,0),(.72,.12,.62),CLAIR,BOIS,coupe=.045)
    m.taille_douce((0,.31,0),(.55,.08,.52),BRUN,BOIS,coupe=.027)
    m.taille_douce((0,.42,0),(.46,.13,.43),CREME,ÉTOFFE,coupe=.03)
    with m.repere(.06,.753,-.03):
        profil(m,[(0,.095),(.04,.13),(.22,.15),(.27,.075),(.34,.08)],"b7b9ac",ÉMAIL,16)
    m.taille_douce((-.17,.78,.15),(.19,.053,.16),BLEU,ÉTOFFE,coupe=.03)

def linge(m,mode):
    m.taille_douce((0,.86,-.26),(1.49,1.72,.10),BRUN,BOIS,coupe=.035)
    for x in (-.69,.69):m.taille_douce((x,.86,0),(.12,1.72,.61),CLAIR,BOIS,coupe=.027)
    for y in (.11,.66,1.16,1.67):
        m.taille_douce((0,y,0),(1.49,.085,.65),CLAIR,BOIS,coupe=.03)
        if y>=1.6:continue
        for i in range(2):
            x=(i-.5)*.57
            for j in range(3):m.taille_douce((x,y+.09+j*.10,.01),(.49,.09,.46),(CREME,BLEU,SAUGE)[(i+j)%3],ÉTOFFE,coupe=.027)
    m.taille_douce((0,1.75,0),(1.57,.11,.70),BLEU,BOIS,coupe=.035)

def repas_logis(m,mode):
    # Petit repas pris à deux : assiettes de part, boisson et pain figuré.
    for x in (-.36,.30):
        with m.repere(x,0,.03):
            profil(m,[(0,.14),(.03,.20),(.05,.22),(.06,.18),(.035,.13)],"c8c0ab",ÉMAIL,18,False)
            with m.repere(-.05,.06,.02,.4):part(m,mode)
    with m.repere(0,0,-.33):profil(m,[(0,.075),(.03,.10),(.19,.11),(.23,.075),(.32,.080)],"b0b3a5",ÉMAIL,16)
    m.taille_douce((.06,.047,.29),(.34,.08,.25),"a7814c",PLEIN,coupe=.05)

def garniture_coffre(m,mode):
    for i in range(3):
        m.taille_douce((-.25,.048+i*.091,0),(.48,.09,.48),(CREME,BLEU,SAUGE)[i],ÉTOFFE,coupe=.026)
    m.taille_douce((.28,.13,.05),(.39,.26,.38),BRUN,BOIS,coupe=.05)
    m.taille_douce((.28,.27,.05),(.41,.05,.40),CLAIR,BOIS,coupe=.023)
    m.boule((.28,.19,.255),(.039,.022,.021),CIRE,LAITON,8,4)

def construit():
    d=Interieur(100024,"Fromagerie du ciel frais","Porte de la fromagerie",SEUIL,DEHORS,ambiance="boutique",recul=2.64)
    d.plan.update(court="Fromagerie",superpose=True,largeur_entree=1.12,largeur_sortie=1.12,portee=3.5,accueil=1.71,regard=-.11,orientation_accueil=-1.47,
        eclairage={"fond":"a4b3b0","ambiant":"e0e5df","energie":.29,"brume":"a0aaa4","densite":.0024,"lueur":.32},
        axe=[[0,0],[0,-1.71],[0,-2.9],[-7.15,-2.9],[-7.15,-4.5]],
        parcours=[[0,-2.9,0],[-7.15,-2.9,0],[-7.15,-4.5,0],[-6.3,-4.5,0],[1.3,-4.5,H0],[2.25,-4.5,H0],
          [2.25,-5.91,H0],[-4.0,-5.91,H0],[-6.7,-6.5,H0],[-4.0,-5.91,H0],[3.3,-5.91,H0],[3.3,-7.65,H0],[2.3,-7.65,H0],
          [-4.7,-7.65,H2],[-5.65,-7.65,H2],[-5.8,-5.4,H2],[-4.1,-4.7,H2],[2.0,-4.7,H2],[4.0,-5.4,H2],
          [2.0,-4.7,H2],[-4.1,-4.7,H2],[-5.8,-5.4,H2],[-5.65,-7.65,H2],[-4.7,-7.65,H2],
          [2.3,-7.65,H0],[3.3,-7.65,H0],[3.3,-5.91,H0],[2.25,-5.91,H0],[2.25,-4.5,H0],[1.3,-4.5,H0],
          [-6.3,-4.5,0],[-7.15,-4.5,0],[-7.15,-2.9,0],[0,-2.9,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(.82,.64),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15),(2,H2,H-.12)]:
        baies=[Baie(-5.65,1.56,1.85,1.56,"jour","FromF"+str(niveau)+"A",BLEU),Baie(5.65,1.56,1.85,1.56,"jour","FromF"+str(niveau)+"B",BLEU)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=BLEU))
        else:baies.insert(1,Baie(0,1.50,1.85,1.60,"jour","FromF"+str(niveau)+"C",BLEU))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("e2dfd0","e4e0d2","dfd2bd")[niveau],bois=BLEU,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("d6d5ca","d1d6d4","d9d2c2")[niveau],bois=BRUN,lambris=.83)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("d3d5ce","deded2","e0d4bf")[niveau],bois=BLEU,lambris=.80)
    hx0,hx1,hz0,hz1=-6.90,1.3,-5.76,-3.26
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=("a5a9a0","b9b8a9","aeb5ab","aeb0a4"),mat=GRÈS,module=(.80,.58),joindre=.007)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=BRUN,portee=1.66,aisseliers=False)
    escalier(d,-6.3,hx1,-4.5,1.66,H0,n=23,ouvert=False,retour=None,couleur=BLEU)
    g=d.lot("GardeCielFrais","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=BLEU)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=BLEU)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    fx0,fx1,fz0,fz1=-4.70,2.92,-8.92,-6.40
    for x0,x1,z0,z1 in [(-f,f,r,fz0),(-f,f,fz1,.025),(-f,fx0,fz0,fz1),(fx1,f,fz0,fz1)]:
        sol(d,x0,x1,z0,z1,y=H2,teintes=LAMES,mat=BOIS,module=(2.18,.18),joindre=.004)
        poutres(d,x0,x1,z0,z1,H2-.26,ton=BRUN,portee=1.66,aisseliers=False)
    escalier(d,2.3,fx0,-7.65,1.67,H2,bas=H0,n=20,ouvert=False,retour=None,couleur=BLEU)
    for z in (fz0+.09,fz1-.09):
        with g.repere((fx0+fx1)/2,H2,z):garde(g,fx1-fx0,barre=BLEU)
        d.bloc(((fx0+fx1)/2,H2+.53,z),(fx1-fx0,1.06,.12),plan=False)
    with g.repere(fx1,H2,(fz0+fz1)/2,pi/2):garde(g,fz1-fz0,barre=BLEU)
    d.bloc((fx1,H2+.53,(fz0+fz1)/2),(.12,1.06,fz1-fz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H2+H-.19,ton=BRUN,portee=1.88,aisseliers=True)

    # Vente : étals et racks à meules, panier posé, couleurs et formes variées.
    a=d.lot("EtalsDesMeules","Vente")
    for x,z,mode in [(-4.10,-1.51,0),(4.45,-1.85,2)]:
        with place(d,a,x,z,0,3.20,1.20,1.55):présentoir(a,mode)
    for x,z,angle,mode in [(-8.20,-2.20,-pi/2,0),(8.25,-3.56,pi/2,1),(-3.45,-9.37,0,2),(4.15,-9.37,0,3)]:
        with place(d,a,x,z,0,3.28,.96,2.55,angle):étagères(a,mode)
    meuble=lambda s,x,z,y,angle=0:placer(d,s,x,z,y,angle)
    meuble(Meuble("rangement","commode",2.5,.75,1.19,24001,PALETTE),8.56,-7.03,0,pi/2)
    meuble(Meuble("table","treteaux",2.20,1.05,.90,24002,PALETTE),4.45,-5.1,0)
    with a.repere(4.45,.904,-5.1):
        for i in range(2):
            with a.repere(-.55+1.10*i,0,0):panier(a,i)
    meuble(Meuble("banc","dossier",1.82,.62,1.10,24003,PALETTE),6.74,-5.25,0)
    with place(d,a,-6.9,-8.9,0,.75,.73,1.54):baratte(a,0)
    with place(d,a,-7.75,-8.83,0,.77,.75,1.54):baratte(a,1)

    # Atelier d'affinage : presse et baquet indépendants, rangements de travail.
    b=d.lot("PresseEtCuve","Métier")
    with place(d,b,5.08,-1.70,H0,2.25,1.70,2.61):presse(b)
    with place(d,b,-4.85,-1.64,H0,1.76,1.70,1.52):cuve(b)
    with place(d,b,5.65,-8.05,H0,2.25,1.70,2.61,pi/2):presse(b)
    with place(d,b,-7.98,-8.66,H0,1.76,1.70,1.52):egouttage(b,1)
    c=d.lot("RacksAffinage","Métier")
    for x,z,angle,mode in [(-8.20,-2.83,-pi/2,4),(8.25,-3.78,pi/2,5),(-1.87,-9.36,0,3),(8.25,-7.44,pi/2,1)]:
        with place(d,c,x,z,H0,3.28,.96,2.55,angle):étagères(c,mode)
    meuble(Meuble("table","etabli",2.50,1.05,1.02,24004,PALETTE),-.90,-1.34,H0)
    with b.repere(-.90,H0+1.024,-1.34):
        with b.repere(-.55,0,0):part(b,2)
        with b.repere(.55,0,0):panier(b,3)
    d.serie("RailMaturation",(-5.63,H0,-9.55),0,rail_maturation,0)
    d.bloc((-5.63,H0+1.12,-9.55),(2.81,2.24,.75))
    for j,y in enumerate((.12,.63,1.14,1.65)):
        for i in range(3):
            k=(i+j)%3;d.serie("CaisseMaturation"+str(k),(-5.63+(i-1)*.86,H0+y+.044,-9.48),0,caisse_maturation,k)
    meuble(Meuble("banc","coffre_siege",2.0,.68,.58,24006,PALETTE),-7.78,-5.77,H0,-pi/2)

    # Logis haut, mobilier différent et palette laine bleue/bois ambré.
    meuble(Meuble("lit","baldaquin",1.65,2.18,2.45,24007,LOGIS),-7.12,-2.20,H2,pi/2)
    meuble(Meuble("lit","montants",1.45,2.10,1.30,24008,LOGIS),6.20,-2.38,H2,-pi/2)
    meuble(Meuble("rangement","coffre",1.78,.74,.72,24009,LOGIS),-7.77,-7.75,H2,-pi/2)
    meuble(Meuble("rangement","commode",2.25,.62,1.18,24010,LOGIS),7.83,-8.0,H2,pi/2)
    meuble(Meuble("table","pied_central",1.50,1.18,.87,24011,LOGIS),5.58,-5.42,H2)
    meuble(Meuble("banc","treteaux_banc",1.65,.53,.49,24012,LOGIS),5.58,-4.33,H2)
    meuble(Meuble("rangement","etagere",2.40,.64,2.35,24013,LOGIS),-3.25,-.84,H2,pi)

    # Usage quotidien : deux chambres, coffre garni, repas et linge.
    def serie_logis(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode)
        c,s=abs(cos(a)),abs(sin(a))
        d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    serie_logis("ChevetFrais",chevet,0,-8.32,-3.63,H2,.76,.66,1.10,-pi/2)
    serie_logis("ChevetFrais",chevet,0,7.88,-1.16,H2,.76,.66,1.10,pi/2)
    serie_logis("LingeFrais",linge,0,7.83,-5.70,H2,1.61,.74,1.82,pi/2)
    d.serie("RepasLogis",(5.58,H2+.875,-5.42),0,repas_logis,0)
    d.serie("GarnitureCoffre",(-7.77,H2+.725,-7.75),-pi/2,garniture_coffre,0)
    # Deux plans figuratifs du métier sur le flanc de la volée, le plus grand
    # à droite où le panneau de bois est haut. Autres petits cadres au logis.
    d.serie("CommandeFromage0",(-1.35,1.36,-3.50),0,commande,0)
    d.serie("CommandeFromage1",(-3.92,.68,-3.50),0,commande,1)
    for x,z,a,k in [(-8.98,-1.9,-pi/2,1),(-8.98,-6.0,-pi/2,0),(8.98,-2.38,pi/2,1),(8.98,-8.0,pi/2,0),(-2.44,-9.96,0,1),(2.5,-9.96,0,0)]:
        d.serie("CommandeFromage"+str(k),(x,H2+1.48,z),a,commande,k)
    # Parure propre au lieu : emblèmes de gerbes et roues solaires, linges pliés.
    t=d.lot("EmblemesDuCielFrais","Ornements")
    for y,x,z,ang in [(0,0,-9.96,0),(H0,-2.4,-.39,pi),(H0,3.15,-9.99,0),(H2,2.41,-.39,pi)]:
        with t.repere(x,y+1.92,z,ang):
            t.taille_douce((0,0,-.045),(1.52,1.30,.12),BLEU,BOIS,coupe=.065)
            cercle(t,(0,0,.045),(1,0,0),(0,1,0),.47,.026,CIRE,LAITON,28)
            for k in range(12):
                a=tau*k/12
                t.courbe([(.10*cos(a),.10*sin(a),.052),(.35*cos(a+.06),.35*sin(a+.06),.053),(.45*cos(a),.45*sin(a),.058)],.019,CIRE,LAITON,7)
    for j in range(17):
        for s in (-1,1):
            with t.repere(s*.70,.014,-1.00-j*.16,s*pi/4):
                t.bloc((0,0,0),(.13,.018,.21),BLEU if j%2 else SAUGE,GRÈS)
    # Deux tapis de chambre en bandes de lin/bleu, dégagement des pieds.
    for x,z in [(-7.05,-4.70),(6.20,-3.55)]:
        t.taille_douce((x,H2+.017,z),(1.75,.026,.72),BLEU,ÉTOFFE,coupe=.017)
        for k in range(6):
            t.bloc((x-.67+k*.27,H2+.034,z-.29),(.12,.012,.14),CREME,ÉTOFFE)
    for y,h,locs in [(0,H0,[(-4.5,-1.8),(4.6,-1.8),(-7.0,-3.0),(2.9,-4.5),(-4.0,-8.2),(5.5,-8.1)]),
        (H0,H,[(-5.1,-1.7),(5.1,-1.9),(-7.4,-5.8),(2.7,-5.8),(5.8,-8.0),(-5.4,-8.9)]),
        (H2,H,[(-7.1,-2.6),(5.7,-2.1),(-5.8,-5.4),(4.3,-5.3),(-7.0,-8.4),(6.0,-8.5)])]:
        for x,z in locs:
            suspension(d,x,z,y+h-.70,y+h-.24,taille=.38,teinte="f5e6cb" if y<H2 else "f1dec3",niveau=2.42,rayon=5.5,mouvement=.17)
    for y in (0,H0,H2):
        for x in (-5.65,5.65):d.lumiere((x,y+2.10,-.62),"e9e3ce",4.0,.85)
    stations=[("Seuil",0,-1.71,0),("Etal",-4.1,-2.67,0),("Double étal",4.45,-3.05,0),("Meules",7.20,-3.56,0),("Paniers",4.45,-4.03,0),
         ("Volée basse",-7.15,-4.5,0),("Palier bas",2.25,-4.5,H0),("Presse",5.08,-3.05,H0),("Cuve",-4.85,-2.95,H0),("Affinage",-6.7,-6.5,H0),
         ("Seconde presse",3.75,-8.05,H0),("Volée haute",3.3,-7.65,H0),("Palier haut",-5.65,-7.65,H2),("Lit",-7.12,-3.6,H2),("Table",4.0,-5.4,H2),("Second lit",6.90,-3.75,H2)]
    for nom,x,z,y in stations:d.repere(nom,x,z,y)
    for n,p,q,fov in [
        ("arrivee",(0,1.67,-1.71),(3.979696,1.228217,-2.112503),72),
        ("etal",(-4.1,1.67,-2.67),(-4.1,1.20,-1.51),62),
        ("double_etal",(4.45,1.67,-3.05),(4.45,1.22,-1.85),64),
        ("meules",(7.20,1.67,-3.56),(8.56,1.24,-3.56),59),
        ("paniers",(4.45,1.67,-4.03),(4.45,1.11,-5.1),63),
        ("escalier1",(-7.15,1.67,-4.5),(-.5,2.1,-4.5),62),
        ("palier1",(2.25,H0+1.67,-4.5),(5.08,H0+1.25,-1.7),65),
        ("presse",(5.08,H0+1.67,-3.05),(5.08,H0+1.35,-1.70),65),
        ("cuve",(-4.85,H0+1.67,-2.95),(-4.85,H0+1.0,-1.64),63),
        ("affinage",(-6.7,H0+1.67,-6.5),(-7.98,H0+1.15,-8.66),61),
        ("presse2",(3.75,H0+1.67,-8.05),(5.65,H0+1.35,-8.05),67),
        ("escalier2",(3.3,H0+1.67,-7.65),(-1.0,H0+2.1,-7.65),60),
        ("palier2",(-5.65,H2+1.67,-7.65),(-7.77,H2+.82,-7.75),65),
        ("lit",(-7.12,H2+1.67,-3.6),(-7.12,H2+1.25,-2.20),65),
        ("table",(4.0,H2+1.67,-5.4),(5.58,H2+.90,-5.42),64),
        ("lit2",(6.90,H2+1.67,-3.75),(6.20,H2+.85,-2.38),67)]:
        d.vue(n,p,q,fov)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100024 and len(p["volees"])==2 and len(p["vues"])==16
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
