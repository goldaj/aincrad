"""R0000 - Atelier des maquettes de bâtisseurs. Invention non canonique.
Maquettes originales, charpente miniature, atelier et logis familial sur deux niveaux.
Rejouer Blender -- <racine sortie>. Geometrie et plan editables.
"""
import json,sys,os
from pathlib import Path
from math import sin,cos,pi,tau,hypot,sqrt,exp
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
from maillage import CUIVRE,melange,rgb
from profils import tour
from mathutils import Vector
CLE="r0000";SCENE="R0000";ID=200000
H=4.454658807;U=3.618174168;B=10.16;F=-13.63;R=-.19
SEUIL=(2261.419110718,1809.545457458);DEHORS=(.923879679,-.382683079)
NOYER="594631";BOISF="a5845f";BRUN="896a4d";CUIR="815748";OR="c4a26c";OMBRE="79644c";LIN="d3c8ae";INDIGO="5b7584";CREME="e5d7bd";VERT="6c8370";FERF="3c4548";NOIR=NOYER
MINI_CHAUX="cbb994";MINI_TUILE="9b5840";MINI_PIERRE="959088"
CONTACTS=[]
def pose_sur(m,x,y,z,a,f,args,appui,plafond=None):
    """Aligner la face du pied généré sur le haut mesuré du support.
    y est la pose ancienne, conservée pour chiffrer avant/après. La
    translation verticale ne modifie ni empreinte xz, ni normales, ni pose
    du meuble, ni collision. Un rayon haut trop serré échoue explicitement.
    """
    debut=len(m.sommets)
    with m.repere(x,y,z,a):f(m,*args)
    coords=m.sommets[debut:]
    assert coords,"objet vide"
    bas=min(q[2] for q in coords);haut=max(q[2] for q in coords)
    delta=appui-bas
    for i in range(debut,len(m.sommets)):
        q=m.sommets[i]
        m.sommets[i]=(q[0],q[1],q[2]+delta)
    nouveau=min(q[2] for q in m.sommets[debut:])
    nouveau_haut=max(q[2] for q in m.sommets[debut:])
    if abs(nouveau-appui)>1e-6:raise ValueError("appui")
    marge=plafond-nouveau_haut if plafond is not None else None
    if marge is not None and marge<.015:raise ValueError(f"{m.nom} {f.__name__} marge rayon {marge:.5f}")
    CONTACTS.append(dict(mesh=m.nom,objet=f.__name__,x=x,z=z,appui=appui,gap_avant=bas-appui,gap_apres=nouveau-appui,haut=nouveau_haut,jeu_superieur=marge))
def planche(m,centre,w,l,t=.08,c=BOISF):
    x,y,z=centre
    for j in range(5):
        zz=z+(j-2)*l/5
        m.taille_douce((x,y,zz),(w,t,l/5-.004),melange(c,.94+.08*sin(j*1.9)),BOIS,k=0,coupe=.012)
        for s in (-1,1):
            m.fut((x+s*(w*.42),y+t*.5-.004,zz),(x+s*(w*.42),y+t*.5+.002,zz),.014,.014,NOYER,BOIS,10)


def mini_poteau(m,x,z,h=.48,width=.036):
    m.taille_douce((x,h*.5,z),(width,h,width),NOYER,BOIS,k=1,coupe=.004)
    for y in (.072,h-.045):m.disque(x,y,z+width*.52,.006,OR,LAITON,8,.002)
def mini_maison(m,w=.62,l=.47,h=.37,k=0,detail=True):
    # Maquette de démonstration générique ; aucune maison canonique.
    m.taille_douce((0,.027,0),(w+.12,.054,l+.12),BOISF,BOIS,k=0,coupe=.009)
    y=.054
    m.taille_douce((0,y+.038,0),(w,.076,l),MINI_PIERRE,GRÈS,k=0,coupe=.005)
    m.bloc((0,y+.076+h*.5,0),(w-.019,h,l-.019),MINI_CHAUX,CHAUX)
    for x in (-w*.5+.013,w*.5-.013):
        for z in (-l*.5+.013,l*.5-.013):
            with m.repere(x,y+.076,z):mini_poteau(m,0,0,h,.033)
    h0=y+.076+h
    for z in (-l*.5,l*.5):
        m.poutre((-w*.5,h0,z),(w*.5,h0,z),.029,NOYER,BOIS)
        m.poutre((-w*.5,y+.074,z),(w*.5,y+.074,z),.031,BOISF,BOIS)
        if k%2==0:
            for x in (-w*.30,w*.30):
                m.poutre((x,y+.076,z),(x,h0,z),.023,NOYER,BOIS)
                m.poutre((x-w*.1,h0-.09,z),(x+w*.1,h0,z),.017,NOYER,BOIS)
    for sgn in (-1,1):
        m.poutre((sgn*w*.5,h0,-l*.5),(sgn*w*.5,h0,l*.5),.029,NOYER,BOIS)
        # petits encadrements, vitrage stylisé gravé à l'échelle.
        for z in (-l*.20,l*.20):
            m.bloc((sgn*(w*.5+.003),y+.076+h*.58,z),(.012,.10,.079),INDIGO,BOIS)
            for yy in (y+.076+h*.58-.052,y+.076+h*.58+.052):m.bloc((sgn*(w*.5+.011),yy,z),(.018,.014,.095),NOYER,BOIS)
    m.taille_douce((0,y+.076+.075,l*.5+.006),(.102,.15,.018),NOYER,BOIS,k=1,coupe=.003)
    m.disque(.028,y+.151,l*.5+.018,.006,OR,LAITON,8,.003)
    for x in (-w*.28,w*.28):
        hh=y+.076+h*.62
        m.bloc((x,hh,l*.5+.009),(.079,.096,.014),INDIGO,VITRE)
        for t in (-1,1):m.bloc((x+t*.046,hh,l*.5+.018),(.015,.11,.015),NOYER,BOIS)
        for t in (-1,1):m.bloc((x,hh+t*.050,l*.5+.018),(.105,.014,.015),NOYER,BOIS)
        m.poutre((x-.04,hh,l*.5+.020),(x+.04,hh,l*.5+.020),.009,NOYER,BOIS)
    rr=.18+.035*k;rw=w*.5+.028;rz=l*.5+.023
    for z in (-rz,rz):
        poly=[(-rw,h0,z),(rw,h0,z),(0,h0+rr,z)];m.face(poly if z>0 else poly[::-1],MINI_CHAUX,CHAUX)
        m.poutre((-rw,h0,z),(0,h0+rr,z),.025,NOYER,BOIS)
        m.poutre((rw,h0,z),(0,h0+rr,z),.025,NOYER,BOIS)
    for sign in (-1,1):
        poly=[(0,h0+rr,-rz),(sign*rw,h0,-rz),(sign*rw,h0,rz),(0,h0+rr,rz)];m.face(poly[::-1] if sign>0 else poly,MINI_TUILE,BOIS)
        if detail:
            # Petites tuiles en quinconce, tranche et légère cambrure
            # réellement modelées au-dessus du panneau de toiture.
            n=8
            for j in range(7):
                xa=rw*j/7;xb=rw*(j+1)/7
                paso=2*rz/n
                starts=[-rz+(i-.5*(j%2))*paso for i in range(-1,n+1)]
                for i,zz in enumerate(starts):
                    za=max(-rz,zz);zb=min(rz,zz+paso-.0025)
                    if zb-za<.004:continue
                    zc=(za+zb)*.5
                    ya=h0+rr*(1-xa/rw)+.008;yb=h0+rr*(1-xb/rw)+.008
                    c=melange(MINI_TUILE,.94+.06*sin(j*1.6+i*.77))
                    q0=(sign*xa,ya,za);q1=(sign*xb,yb,za);q2=(sign*xb,yb,zb);q3=(sign*xa,ya,zb)
                    p0=(sign*xa,ya+.003,zc);p1=(sign*xb,yb+.003,zc)
                    u=[q0,q1,p1,p0];v=[p0,p1,q2,q3];m.face(u[::-1] if sign>0 else u,c,BOIS);m.face(v[::-1] if sign>0 else v,c,BOIS)
                    m.face([q1,(q1[0],q1[1]-.006,q1[2]),(q2[0],q2[1]-.006,q2[2]),q2,p1],melange(c,.86),BOIS)
            if sign==1:
                m.courbe([(0,h0+rr+.012,-rz+2*rz*j/10) for j in range(11)],.014,MINI_TUILE,BOIS,10,lisser=True)
                for j in range(1,7):
                    aa=-rz+j*2*rz/7
                    m.fut((0,h0+rr+.012,aa-.003),(0,h0+rr+.012,aa+.003),.015,.015,MINI_TUILE,BOIS,12)
    if k%2==1:
        x=w*.23;z=-l*.2;y0=h0+rr*(1-x/rw)
        m.taille_douce((x,y0+.031,z),(.078,.12,.081),MINI_PIERRE,GRÈS,k=1,coupe=.007)
        m.taille_douce((x,y0+.094,z),(.102,.022,.104),MINI_TUILE,BOIS,k=0,coupe=.003)
def mini_pont(m,w=.81,l=.40,h=.23,k=0,detail=True):
    # Tablero cintré, pierres individuellement posées et garde-corps inclus.
    m.taille_douce((0,.027,0),(w+.16,.054,l+.15),BOISF,BOIS,k=0,coupe=.008)
    for s in (-1,1):
        m.taille_douce((s*(w*.41),.1255,0),(w*.20,.143,l*.91),MINI_PIERRE,GRÈS,k=1,coupe=.013)
    # Trois arches visibles, sans masse pleine sous le tablier.
    for sign in (-1,1):
        pts=[((i-8)*w/16,.12+h*sin(pi*i/16),sign*l*.36) for i in range(17)]
        for i in range(16):
            p,q=pts[i],pts[i+1]
            m.poutre(p,q,.055,BOISF,BOIS)
            if detail:
                m.disque(p[0],p[1],p[2]+sign*.028,.011,OR,LAITON,10,.005)
                if i==15:m.disque(q[0],q[1],q[2]+sign*.028,.011,OR,LAITON,10,.005)
    for i in range(17):
        x=(i-8)*w/16;y=.13+h*sin(pi*i/16)
        m.taille_douce((x,y,0),(w/16-.003,.039,l*.91),melange(BOISF,.92+.09*sin(i*1.9)),BOIS,k=2,coupe=.006)
        if i%4==0:
            for z in (-l*.43,l*.43):m.poutre((x,y,z),(x,y+.12,z),.021,NOYER,BOIS)
    for z in (-l*.43,l*.43):
        pts=[((i-8)*w/16,.25+h*sin(pi*i/16),z) for i in range(17)]
        m.courbe(pts,.012,NOYER,BOIS,8,lisser=True)
def mini_charpente(m,w=.69,l=.52,h=.41,k=0,detail=True):
    m.taille_douce((0,.027,0),(w+.13,.054,l+.12),BOISF,BOIS,k=0,coupe=.008)
    for x in (-w*.46,w*.46):
        for z in (-l*.43,0,l*.43):
            with m.repere(x,.054,z):mini_poteau(m,0,0,h,.046)
            m.poutre((x,.054+h*.62,z),(x*.70,.054+h,z),.025,NOYER,BOIS)
    for z in (-l*.43,0,l*.43):
        m.poutre((-w*.49,h+.054,z),(w*.49,h+.054,z),.042,BOISF,BOIS)
        m.poutre((-w*.50,h+.054,z),(0,h+.25,z),.036,BOISF,BOIS)
        m.poutre((w*.50,h+.054,z),(0,h+.25,z),.036,BOISF,BOIS)
        m.poutre((0,h+.054,z),(0,h+.25,z),.028,NOYER,BOIS)
        if detail:
            for sign in (-1,1):
                m.poutre((sign*w*.35,h+.068,z),(0,h+.25,z),.023,NOYER,BOIS)
                for yy,xx in ((h+.055,sign*w*.46),(h+.15,sign*w*.23)):
                    m.disque(xx,yy,z+.022,.009,OR,LAITON,10,.004)
    for u in (-w*.45,0,w*.45):
        yy=h+.054 if u else h+.25
        m.poutre((u,yy,-l*.48),(u,yy,l*.48),.035,BOISF,BOIS)
def plan_rose(m,w=1.30,l=.82):
    # papier gravé original sans reproduction d'un plan existant
    m.taille_douce((0,.012,0),(w,.024,l),CREME,ÉTOFFE,k=0,coupe=.008)
    for x in (-w*.42,w*.42):m.bloc((x,.025,0),(.010,.004,l*.83),BRUN,BOIS)
    for z in (-l*.42,l*.42):m.bloc((0,.025,z),(w*.84,.004,.010),BRUN,BOIS)
    for i in range(5):
        x=(i-2)*w*.15;m.bloc((x,.027,0),(.005,.003,l*.76),LIN,BOIS)
    for i in range(4):
        z=(i-1.5)*l*.24;m.bloc((0,.027,z),(w*.76,.003,.005),LIN,BOIS)
    for s in (-1,1):
        pts=[(s*w*.31,.030,-l*.22),(s*w*.31,.030,l*.20),(s*w*.08,.030,l*.20)]
        m.courbe(pts,.006,INDIGO,BOIS,6)
    for x in (-w*.31,w*.31):
        m.disque(x,.031,0,.026,OR,LAITON,12,.006)
def carnet_ouvert(m,w=.62,l=.46):
    m.taille_douce((0,.026,0),(w,.052,l),CUIR,BOIS,k=0,coupe=.016)
    for s in (-1,1):
        x=s*w*.245
        # Pages légèrement incurvées, bloc de feuillets et couture centrale.
        for i in range(10):
            v0=i/10;v1=(i+1)/10
            def pt(v,z):return (s*(.018+v*w*.447),.055+.018*sin(pi*v)+.006*(1-v),z)
            poly=[pt(v0,-l*.46),pt(v0,l*.46),pt(v1,l*.46),pt(v1,-l*.46)]
            if s<0:poly.reverse()
            m.face(poly,CREME,ÉTOFFE)
        for i in range(5):
            zz=(i-2)*l*.15
            m.courbe([(s*(.018+j*w*.42/14),.061+.018*sin(pi*j/14)+.006*(1-j/14),zz+.009*sin(j*.8)) for j in range(2,13)],.003,OMBRE,BOIS,5)
    m.courbe([(0,.069,-l*.46),(0,.067,0),(0,.069,l*.46)],.007,NOYER,ÉTOFFE,8)

def maillet_maquette(m):
    m.fut((0,.027,.02),(0,.027,.28),.018,.014,NOYER,BOIS,14)
    m.taille_douce((0,.055,-.01),(.17,.11,.092),BRUN,BOIS,k=0,coupe=.030)
    for x in (-.074,.074):m.taille_douce((x,.056,-.01),(.017,.113,.095),FERF,FER,k=0,coupe=.009)

def traverse_brute(m,l=.72,w=.08,h=.07,ton=BOISF):
    # Bois débité et tenons volontairement distincts du modèle fini.
    m.taille_douce((0,h*.5,0),(l-.13,h,w),ton,BOIS,k=0,coupe=.009)
    for s in (-1,1):
        m.taille_douce((s*(l*.5-.041),h*.5,0),(.082,h*.63,w*.62),ton,BOIS,k=0,coupe=.006)
        m.disque(s*(l*.5-.118),h*.56,w*.52,.012,NOYER,BOIS,10,.006)

def etau_maquette(m):
    # Petit support de serrage historique purement statique et décoratif.
    m.taille_douce((0,.035,0),(.39,.07,.30),NOYER,BOIS,k=0,coupe=.020)
    for x in (-.14,.14):m.taille_douce((x,.13,0),(.092,.17,.27),BRUN,BOIS,k=1,coupe=.014)
    m.fut((-.20,.13,0),(.20,.13,0),.017,.017,FERF,FER,16)
    m.courbe([(.202,.13,-.11),(.202,.13,0),(.202,.13,.11)],.014,OR,LAITON,10)
    for z in (-.11,.11):m.boule((.202,.13,z),(.026,.026,.026),OR,LAITON,12,8)
    m.taille_douce((0,.224,0),(.14,.054,.25),BOISF,BOIS,k=2,coupe=.006)

def gabarit_angle(m):
    # Équerre et gabarit de coupe de formes, sans texte ni copie d'un plan.
    pts=[(-.18,0,-.17),(.18,0,-.17),(.18,0,-.115),(-.116,0,-.115),(-.116,0,.17),(-.18,0,.17)]
    m.face(pts,OR,LAITON);m.face([(x,.016,z) for x,y,z in pts[::-1]],OR,LAITON)
    for i,p in enumerate(pts):
        q=pts[(i+1)%len(pts)];m.face([q,p,(p[0],.016,p[2]),(q[0],.016,q[2])],OR,LAITON)
    for j in range(5):m.poutre((-.095+j*.055,.019,-.16),(-.095+j*.055,.019,-.129),.004,NOYER,BOIS)

def table_miniatures(m,travaux=False):
    # Table large à maquettes, mortaises visibles, 3 modèles volumétriques.
    for x in (-1.68,1.68):
        for z in (-.58,.58):
            m.taille_douce((x,.49,z),(.19,.96,.19),NOYER,BOIS,k=1,coupe=.024)
            for y in (.24,.77):m.disque(x,y,z+.10,.028,OR,LAITON,12,.01)
    planche(m,(0,1.04,0),3.72,1.60,.15)
    for z in (-.58,.58):m.poutre((-1.55,.28,z),(1.55,.28,z),.14,BOISF,BOIS)
    if not travaux:
        pose_sur(m,-1.13,1.12,-.14,.20,mini_maison,(.72,.54,.43,0),1.115)
        pose_sur(m,0,1.12,.14,.12,mini_pont,(.94,.44,.28,0),1.115)
        pose_sur(m,1.18,1.12,-.15,-.14,mini_charpente,(.75,.54,.46,0),1.115)
    else:
        # Chantier WIP sur table haute : une charpente témoin intacte et ses
        # pièces en préparation, outils à main et carnet actif distinguables.
        pose_sur(m,-1.16,1.115,-.26,.11,mini_charpente,(.75,.54,.46,0),1.115)
        for j,(x,z,a,l) in enumerate(((-.96,.29,.12,.67),(-.88,.43,-.14,.58),(-.72,.58,.10,.53),(.02,-.40,pi/2,.54),(.16,-.37,pi/2,.48))):
            pose_sur(m,x,1.115,z,a,traverse_brute,(l,.075,.069,BOISF if j%2 else BRUN),1.115)
        pose_sur(m,.30,1.115,.38,.20,carnet_ouvert,(.64,.42),1.115)
        pose_sur(m,1.18,1.115,-.37,-.13,etau_maquette,(),1.115)
        pose_sur(m,1.17,1.115,.27,.54,maillet_maquette,(),1.115)
        pose_sur(m,.73,1.115,-.01,.36,gabarit_angle,(),1.115)
        # Petit plateau à chevilles de fabrication, pieds au support réel.
        m.taille_douce((-.30,1.142,.03),(.34,.054,.28),NOYER,BOIS,k=0,coupe=.012)
        for j in range(7):
            xx=-.41+j*.036;zz=.02+.032*sin(j*1.6)
            m.fut((xx,1.181,zz-.039),(xx+.012*sin(j),1.181,zz+.039),.012,.011,BOISF,BOIS,10)
    planche(m,(0,.38,0),3.20,1.19,.10)
    for x in (-1.02,0,1.02):
        m.taille_douce((x,.555,0),(.85,.25,.83),NOYER,BOIS,k=0,coupe=.024)
        m.poutre((x-.25,.555,.45),(x+.25,.555,.45),.034,OR,LAITON)
def table_travaux(m):table_miniatures(m,travaux=True)
def etabli(m):
    for x in (-1.42,1.42):
        for z in (-.49,.49):m.taille_douce((x,.43,z),(.19,.84,.19),NOYER,BOIS,k=1,coupe=.022)
    planche(m,(0,.90,0),3.18,1.37,.15)
    pose_sur(m,-.89,.98,-.10,.10,mini_charpente,(.74,.56,.47,1),.975)
    with m.repere(.30,.975,.10,.10):plan_rose(m,.82,.62)
    for i in range(4):
        x=.80+i*.16
        m.poutre((x,.99,.42),(x+.011,.99,.10),.018,BOISF,BOIS)
        m.poutre((x+.011,.99,.10),(x+.018,.99,.01),.014,OR,LAITON)
    for i in range(3):
        m.taille_douce((1.12,.995+i*.022,-.31),(.49,.022,.39),BOISF,BOIS,k=0,coupe=.003)
    planche(m,(0,.30,0),2.72,.96,.09)
def armoire(m):
    for x in (-1.43,1.43):m.taille_douce((x,1.19,0),(.19,2.38,.83),NOYER,BOIS,k=1,coupe=.026)
    m.bloc((0,1.19,-.37),(2.87,2.38,.06),VERT,BOIS)
    for y in (.20,.95,1.68,2.38):planche(m,(0,y,0),3.10,.87,.10)
    for i,x in enumerate((-.98,0,.98)):
        pose_sur(m,x,.25,0,.10*i,mini_maison,(.48,.37,.24,i%2),.25,.90)
        pose_sur(m,x,1.00,0,-.12*i,mini_pont,(.70,.31,.16,i),1.00,1.63)
        pose_sur(m,x,1.73,0,.10*i,mini_charpente,(.51,.34,.28,i),1.73,2.33)
    m.taille_douce((0,2.47,0),(3.18,.13,.92),NOYER,BOIS,k=0,coupe=.027)
def bureau_plan(m,lecture=False):
    m.taille_douce((0,.45,0),(2.68,.88,.94),NOYER,BOIS,k=0,coupe=.032)
    for x in (-.87,0,.87):
        m.taille_douce((x,.43,.488),(.78,.68,.044),VERT,BOIS,k=1,coupe=.026)
        m.poutre((x-.16,.44,.515),(x+.16,.44,.515),.029,OR,LAITON)
    planche(m,(0,.97,0),2.82,1.14,.12)
    if not lecture:
        with m.repere(-.55,1.03,.04,.05):plan_rose(m,1.06,.80)
        pose_sur(m,.83,1.03,-.07,.15,mini_maison,(.52,.40,.34,1),1.03)
    else:
        # Coin lecture privé, livre/lampe et souvenir de charpente non marchand.
        pose_sur(m,-.65,1.03,.08,.04,carnet_ouvert,(.76,.54),1.03)
        pose_sur(m,.67,1.03,-.22,.11,lampe_lecture,(),1.03)
        pose_sur(m,.55,1.03,.20,.28,carnet_ferme,(.34,.30),1.03)
        pose_sur(m,1.06,1.03,.13,.22,traverse_brute,(.34,.09,.08,BRUN),1.03)
def bureau_lecture(m):bureau_plan(m,lecture=True)
def reserve(m):
    for x in (-1.48,1.48):m.taille_douce((x,1.13,0),(.19,2.26,.84),NOYER,BOIS,k=1,coupe=.026)
    m.bloc((0,1.13,-.39),(2.98,2.26,.055),NOYER,BOIS)
    for y in (.22,.96,2.20):planche(m,(0,y,0),3.17,.87,.10)
    for i,x in enumerate((-1.01,0,1.01)):
        m.taille_douce((x,.57,0),(.89,.60,.69),VERT,BOIS,k=0,coupe=.037)
        for j in range(3):m.taille_douce((x,1.024+j*.027,0),(.77,.027,.61),melange(BOISF,.93+.05*j),BOIS,k=0,coupe=.005)
        pose_sur(m,x,1.12,0,.06*i,mini_charpente,(.52,.38,.28,i),1.0915,2.15)
def coussin(m,x,y,z,w,h,l,c,seed=0):
    # Coussin cousu : section super-elliptique, silhouette gonflée, plis
    # localisés près de la couture, normales continues.
    n=40;nr=10
    def signed(v,e):return (1 if v>=0 else -1)*abs(v)**e
    def pt(i,j):
        t=(i+1)*pi/(nr+1);a=j*tau/n
        rr=sin(t)**.54
        wx=w*.5*signed(sin(a),.58)*rr
        wz=l*.5*signed(cos(a),.58)*rr
        yy=-h*.5*cos(t)+.008*sin(j*.81+seed)*sin(t)**4
        return Vector((x+wx,y+yy,z+wz))
    def normal(i,j):
        du=pt(i,j+1)-pt(i,j-1);dv=pt(min(nr-1,i+1),j)-pt(max(0,i-1),j)
        return du.cross(dv).normalized()
    for i in range(nr-1):
        for j in range(n):
            ids=((i,j),(i,j+1),(i+1,j+1),(i+1,j))
            m.face([pt(*q) for q in ids],c,ÉTOFFE,tons=[melange(c,.98+.025*sin(q[1]*.8+seed+q[0])) for q in ids],normales=[normal(*q) for q in ids])
    m.face([pt(0,j) for j in range(n-1,-1,-1)],c,ÉTOFFE)
    m.face([pt(nr-1,j) for j in range(n)],c,ÉTOFFE)
    m.courbe([pt(nr//2,j) for j in range(n+1)],.005,melange(c,.82),ÉTOFFE,6,cap=False,lisser=True)

def couvre_lit(m):
    # Une nappe souple et non des plaques collées : plis, retombées,
    # surpiqûres peu saillantes. Quatre bords fermés sur l'envers.
    nx=28;nz=28;w=1.76;l=1.52;x0=0;z0=.16
    def pt(i,j):
        u=i/nx;v=j/nz
        x=(u-.5)*w;z=z0+(v-.5)*l
        edge=min(u,1-u)
        drape=.105*max(0,1-edge/.12)**2+.012*max(0,1-min(v,1-v)/.10)**2
        y=.665-drape + .020*sin(7*pi*u+.35*sin(5*pi*v))*sin(pi*v)*sin(pi*u)
        y+=.025*exp(-((v-.74)/.15)**2)*sin(3*pi*u+.7)*sin(pi*u)
        y+=.010*sin(12*pi*v+.6*u)*sin(pi*u)*sin(pi*v)
        if edge>.12 and .10<v<.90:y=max(.627,y)
        return Vector((x,y,z))
    for i in range(nx):
        for j in range(nz):
            ids=((i,j),(i,j+1),(i+1,j+1),(i+1,j))
            poly=[pt(*a) for a in ids]
            if (poly[1]-poly[0]).cross(poly[2]-poly[0]).y<0:poly.reverse();ids=tuple(reversed(ids))
            normals=[]
            for a,b in ids:
                du=pt(min(nx,a+1),b)-pt(max(0,a-1),b)
                dv=pt(a,min(nz,b+1))-pt(a,max(0,b-1))
                n=dv.cross(du).normalized();normals.append(n if n.y>0 else -n)
            m.face(poly,melange(INDIGO,.74) if i in (0,1,nx-2,nx-1) or j in (0,1,nz-2,nz-1) else INDIGO,ÉTOFFE,normales=normals)
    contour=[(i,0) for i in range(nx+1)]+[(nx,j) for j in range(1,nz+1)]+[(i,nz) for i in range(nx-1,-1,-1)]+[(0,j) for j in range(nz-1,0,-1)]
    for i in range(len(contour)):
        a,b=pt(*contour[i]),pt(*contour[(i+1)%len(contour)])
        m.face([a,b,b-Vector((0,.026,0)),a-Vector((0,.026,0))],melange(INDIGO,.74),ÉTOFFE)
    m.courbe([pt(*q)+Vector((0,.003,0)) for q in contour+[contour[0]]],.0055,LIN,ÉTOFFE,8,lisser=True)
    for i in (3,7,11,15,18):
        pts=[pt(i,j)+Vector((0,.003,0)) for j in range(1,nz)]
        m.courbe(pts,.0035,melange(INDIGO,1.15),ÉTOFFE,5,lisser=True)
    for j in (3,7,11,15,19):
        pts=[pt(i,j)+Vector((0,.003,0)) for i in range(1,nx)]
        m.courbe(pts,.0035,melange(INDIGO,1.15),ÉTOFFE,5,lisser=True)


def lit(m):
    for x in (-.79,.79):
        for z in (-1.07,1.07):
            m.taille_douce((x,.32,z),(.14,.64,.14),NOYER,BOIS,k=1,coupe=.022)
            m.taille_douce((x,.065,z),(.18,.11,.18),OMBRE,BOIS,k=1,coupe=.020)
            m.boule((x,.68,z),(.088,.064,.088),BOISF,BOIS,20,10)
    planche(m,(0,.33,0),1.69,2.14,.12)
    m.taille_douce((0,.51,0),(1.59,.22,2.07),CREME,ÉTOFFE,k=2,coupe=.057)
    couvre_lit(m)
    for i,x in enumerate((-.35,.35)):coussin(m,x,.69,-.65,.64,.18,.41,LIN,i)
    for x in (-.80,.80):
        m.taille_douce((x,1.03,-1.08),(.17,.61,.18),NOYER,BOIS,k=1,coupe=.024)
        m.boule((x,1.36,-1.08),(.12,.10,.12),BOISF,BOIS,22,10)
    m.taille_douce((0,1.30,-1.08),(1.60,.14,.18),NOYER,BOIS,k=0,coupe=.024)
    for x in (-.52,0,.52):
        m.taille_douce((x,1.01,-1.08),(.44,.49,.10),BOISF,BOIS,k=1,coupe=.025)
        with m.repere(x,.77,-1.014,0):
            m.bloc((0,.22,0),(.31,.38,.026),VERT,BOIS)
            for s in (-1,1):m.disque(s*.13,.09,.028,.018,OR,LAITON,12,.009)
def lampe_lecture(m):
    # Monture laiton/bois à pied galbé et abat-jour ouvert à double paroi.
    tour(m,(0,0,0),[(0,.11),(.025,.12),(.055,.105),(.083,.055),(.16,.034),(.182,.072)],OR,LAITON,28,boucher=True,nuance=.036)
    tour(m,(0,.184,0),[(0,.102),(.035,.118),(.23,.081),(.252,.078),(.254,.064),(.229,.065),(.020,.103),(0,.091)],CREME,ÉTOFFE,36,nuance=.035)
    for y,r in ((.202,.113),(.416,.082)):
        cercle(m,(0,y,0),(1,0,0),(0,0,1),r,.009,OR,LAITON,32)
    for j in range(6):
        a=j*tau/6
        m.poutre((.117*sin(a),.218,.117*cos(a)),(.082*sin(a),.416,.082*cos(a)),.010,OR,LAITON)
    m.fut((0,.176,0),(0,.212,0),.065,.054,"b98754",CUIVRE,20)

def carnet_ferme(m,w=.26,l=.31):
    m.taille_douce((0,.018,0),(w,.036,l),CUIR,BOIS,k=0,coupe=.012)
    m.taille_douce((0,.039,0),(w*.92,.012,l*.94),CREME,ÉTOFFE,k=0,coupe=.006)
    m.taille_douce((0,.054,0),(w,.018,l),CUIR,BOIS,k=0,coupe=.011)
    m.courbe([(-w*.35,.066,-l*.45),(-w*.35,.066,l*.45)],.009,NOYER,BOIS,8)
    m.courbe([(w*.17,.066,-l*.45),(w*.17,.066,l*.45)],.016,OR,ÉTOFFE,8)
    m.taille_douce((w*.17,.077,0),(.055,.017,.044),OR,LAITON,k=0,coupe=.009)

def chevet(m):
    for x in (-.32,.32):
        for z in (-.25,.25):m.taille_douce((x,.31,z),(.10,.59,.10),NOYER,BOIS,coupe=.015)
    m.taille_douce((0,.49,0),(.71,.32,.61),NOYER,BOIS,coupe=.024)
    m.taille_douce((0,.49,.32),(.62,.25,.037),VERT,BOIS,coupe=.018)
    m.poutre((-.11,.47,.35),(.11,.47,.35),.03,OR,LAITON)
    planche(m,(0,.70,0),.78,.68,.09)
    pose_sur(m,-.18,.745,-.06,0,lampe_lecture,(),.745)
    pose_sur(m,.19,.745,.09,.13,carnet_ferme,(.22,.28),.745)
def table(m,w,l,y=.89):
    for x in (-w*.43,w*.43):
        for z in (-l*.34,l*.34):
            m.taille_douce((x,y*.46,z),(.15,y*.91,.15),NOYER,BOIS,k=1,coupe=.020)
            m.taille_douce((x,.14,z),(.183,.08,.183),BRUN,BOIS,k=1,coupe=.018)
    planche(m,(0,y,0),w,l,.13)
    for x in (-w*.43,w*.43):
        m.poutre((x,.23,-l*.34),(x,.23,l*.34),.09,BOISF,BOIS)
def bol_repas(m,r=.14,h=.075,ton=CREME):
    tour(m,(0,0,0),[(0,r*.46),(.014,r*.62),(h*.42,r*.82),(h*.84,r*.99),(h,r),(h+.009,r*.94),(h-.006,r*.83),(h*.53,r*.62),(.017,.014)],ton,GRÈS,40,boucher=True,nuance=.046)
    cercle(m,(0,h+.004,0),(1,0,0),(0,0,1),r*.94,.006,INDIGO,ÉMAIL,40)

def gobelet(m,ton=VERT):
    r=.075;h=.19
    tour(m,(0,0,0),[(0,.059),(.022,.064),(.14,r*.91),(h,r),(h+.012,r*.97),(h+.012,r*.80),(h-.015,r*.77),(.028,.052),(.024,.012)],ton,GRÈS,42,boucher=True,nuance=.035)
    cercle(m,(0,h+.006,0),(1,0,0),(0,0,1),r*.89,.006,OR,ÉMAIL,40)
    # Anse cintrée, deux extrémités enfoncées dans la paroi.
    pts=[(.068,.155,0),(.10,.149,0),(.126,.122,0),(.130,.091,0),(.118,.058,0),(.066,.045,0)]
    m.courbe(pts,.015,ton,GRÈS,12,lisser=True)

def pain_repas(m):
    # Petits pains, sillons et support de bois. Pas une copie de nourriture canonique.
    m.fut((0,0,0),(0,.028,0),.16,.172,NOYER,BOIS,30)
    for i,x in enumerate((-.075,.075)):
        m.boule((x,.074,0),(.069,.046,.078),melange("cda06a",.94+.08*i),GRÈS,24,14)
        for k in (-1,0,1):m.poutre((x-.033,.114,k*.031),(x+.034,.114,k*.031+.018),.005,"8f6541",GRÈS)

def banc_repas(m):
    table(m,1.40,.89,.84)
    m.taille_douce((0,.915,0),(1.23,.020,.62),LIN,ÉTOFFE,k=0,coupe=.009)
    pose_sur(m,0,.925,0,0,pain_repas,(),.925)
    for i,x in enumerate((-.42,.42)):
        pose_sur(m,x,.925,.11,.08,bol_repas,(.14,.075,CREME if i==0 else "b9bca1"),.925)
        pose_sur(m,x,.925,-.20,pi*i,gobelet,(VERT if i==0 else INDIGO,),.925)
        # Cuillère à côté du bol, tête et manche réellement en contact.
        xx=x+(-.17 if i==0 else .17)
        m.fut((xx,.939,.03),(xx,.939,.23),.010,.010,BOISF,BOIS,14)
        m.boule((xx,.938,.255),(.025,.013,.043),BOISF,BOIS,20,10)
        for dx in (-.17,.17):
            for dz in (-.17,.17):m.taille_douce((x+dx,.23,.69+dz),(.068,.43,.068),NOYER,BOIS,k=1,coupe=.013)
        coussin(m,x,.47,.69,.45,.13,.42,CUIR,1)
        for dx in (-.18,.18):m.poutre((x+dx,.49,.84),(x+dx,.88,.84),.065,BOISF,BOIS)
        m.taille_douce((x,.87,.84),(.46,.13,.085),NOYER,BOIS,k=0,coupe=.021)
def linge_plie(m,x,y,z,w,l,h,c,seed=0):
    # Étoffe pliée en accordéon doux, un bord roulé et plis asymétriques.
    # Le dessous commence exactement à y, les retombées suivent le contour.
    nx=13;nz=11
    def pt(i,j,f=True):
        u=i/nx;v=j/nz
        xx=x+(u-.5)*w;zz=z+(v-.5)*l
        edge=min(u,1-u)
        curve=.013*sin(5*pi*u+seed)*sin(pi*v)+.007*cos(6*pi*v+seed)
        yy=y+(h*.80+curve-h*.25*max(0,1-edge/.13)**2 if f else .001)
        return Vector((xx,yy,zz))
    def normale(i,j):
        du=pt(min(nx,i+1),j)-pt(max(0,i-1),j)
        dv=pt(i,min(nz,j+1))-pt(i,max(0,j-1))
        return dv.cross(du).normalized()
    for i in range(nx):
        for j in range(nz):
            ids=((i,j),(i,j+1),(i+1,j+1),(i+1,j))
            m.face([pt(*q) for q in ids],c,ÉTOFFE,normales=[normale(*q) for q in ids])
    contour=[(i,0) for i in range(nx+1)]+[(nx,j) for j in range(1,nz+1)]+[(i,nz) for i in range(nx-1,-1,-1)]+[(0,j) for j in range(nz-1,0,-1)]
    for i in range(len(contour)):
        a,b=contour[i],contour[(i+1)%len(contour)]
        m.face([pt(*a),pt(*b),pt(*b,False),pt(*a,False)],c,ÉTOFFE)
    for i in (2,nx-2):
        pts=[pt(i,j)+Vector((0,.003,0)) for j in range(nz+1)]
        m.courbe(pts,.0035,melange(c,.82),ÉTOFFE,6,lisser=True)
    m.courbe([pt(i,nz)+Vector((0,.002,0)) for i in range(nx+1)],.006,c,ÉTOFFE,8,lisser=True)
def linge_roule(m,w=.60,r=.073,ton=INDIGO):
    # Rouleau serré : courbe de couture autour des deux extrémités.
    m.fut((-w*.5,r,0),(w*.5,r,0),r,r,ton,ÉTOFFE,32)
    for s in (-1,1):
        pts=[]
        for i in range(90):
            v=i/89;a=6*pi*v;rr=.007+(r-.012)*v
            pts.append((s*(w*.5+.002),r+rr*cos(a),rr*sin(a)))
        m.courbe(pts,.0028,melange(ton,.80),ÉTOFFE,6,lisser=True)
    for x in (-w*.32,w*.32):cercle(m,(x,r,0),(0,1,0),(0,0,1),r,.006,LIN,ÉTOFFE,32)

def sac_personnel(m):
    m.taille_douce((0,.075,0),(.31,.15,.23),CUIR,BOIS,k=0,coupe=.052)
    m.taille_douce((0,.144,-.027),(.30,.064,.18),BRUN,BOIS,k=0,coupe=.025)
    for i in range(11):
        x=-.13+i*.026;m.poutre((x,.149,.063),(x+.011,.149,.063),.004,LIN,ÉTOFFE)
    m.courbe([(-.07,.168,-.060),(-.05,.212,-.06),(.05,.212,-.06),(.07,.168,-.06)],.018,NOYER,BOIS,10,lisser=True)
    m.taille_douce((0,.114,.122),(.060,.060,.026),OR,LAITON,k=0,coupe=.012)

def coffre_famille(m):
    # Coffre du foyer, distinct des archives de maquettes et de l'établi.
    for x in (-.68,.68):
        for z in (-.32,.32):
            m.taille_douce((x,.13,z),(.14,.24,.14),NOYER,BOIS,k=1,coupe=.019)
    m.taille_douce((0,.41,0),(1.54,.58,.81),NOYER,BOIS,k=0,coupe=.032)
    planche(m,(0,.73,0),1.60,.87,.10)
    for x in (-.54,.54):
        m.taille_douce((x,.40,.417),(.096,.49,.027),OMBRE,BOIS,k=1,coupe=.011)
        for y in (.22,.58):m.disque(x,y,.435,.023,OR,LAITON,14,.01)
    m.courbe([(-.18,.44,.432),(0,.48,.46),(.18,.44,.432)],.024,OR,LAITON,10,lisser=True)
    linge_plie(m,-.30,.779,-.16,.70,.34,.12,LIN,1)
    pose_sur(m,-.29,.78,.20,.06,linge_roule,(.67,.075,INDIGO),.78)
    pose_sur(m,.48,.78,-.10,.11,carnet_ferme,(.34,.27),.78)
    pose_sur(m,.47,.78,.23,.09,sac_personnel,(),.78)
def tapis(m,x,y,z,w,l):
    m.taille_douce((x,y+.016,z),(w,.031,l),INDIGO,ÉTOFFE,coupe=.016)
    for s in (-1,1):
        m.bloc((x+s*w*.42,y+.034,z),(.035,.006,l*.85),OR,ÉTOFFE)
        for i in range(8):
            zz=z+(i-3.5)*l*.1
            m.taille_douce((x+s*w*.30,y+.036,zz),(.18,.010,.08),LIN,ÉTOFFE,coupe=.004)
    for j in range(12):
        xx=x+(j-5.5)*w*.065
        for sign in (-1,1):
            m.courbe([(xx,y+.019,z+sign*l*.50),(xx+.014*sin(j),y+.015,z+sign*(l*.5+.075))],.009,LIN,ÉTOFFE,5)
def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c5d0be",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"b5c3b0",VITRE)
class BaieMaquettes(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
def panneau_escalier(m):
    # Échantillons repoussé : deux petites plaques fixées sur planche,
    # motif abstrait distinct du panneau de droite.
    m.taille_douce((0,.34,0),(1.32,.68,.067),NOYER,BOIS,k=0,coupe=.020)
    for x in (-.48,.48):m.bloc((x,.26,-.09),(.12,.17,.110),NOYER,BOIS)
    for j,x in enumerate((-.37,.37)):
        r=.23 if j==0 else .19
        tour(m,(x,.34,.037),[(.002,r*.84),(.013,r),(.028,r*.93),(.048,r*.73),(.073,r*.16)],CUIV,CUIVRE,40,frontal=True,boucher=True,nuance=.025)
        for k in range(8):
            a=k*tau/8
            m.boule((x+r*.62*cos(a),.34+r*.62*sin(a),.076),(.023,.023,.009),OR,LAITON,10,5)
def panneau_charpentes(m,k=0):
    m.taille_douce((0,.36,0),(1.54,.72,.075),NOYER,BOIS,k=0,coupe=.022)
    for x in (-.58,.58):
        m.bloc((x,.27,-.09),(.12,.17,.11),NOYER,BOIS)
        for y in (.075,.645):m.disque(x,y,.04,.025,OR,LAITON,14,.01)
    if k==0:
        for i,x in enumerate((-.38,.38)):
            h=(.27,.39)[i];w=.53
            m.poutre((x-w/2,.14,.067),(x+w/2,.14,.067),.035,BOISF,BOIS)
            m.poutre((x-w/2,.14,.067),(x,.14+h,.067),.035,BOISF,BOIS)
            m.poutre((x+w/2,.14,.067),(x,.14+h,.067),.035,BOISF,BOIS)
            m.poutre((x,.14,.067),(x,.14+h,.067),.025,OR,LAITON)
    else:
        for i,x in enumerate((-.38,.38)):
            for y in (.16,.35,.55):m.poutre((x-.27,y,.06),(x+.27,y,.06),.023,LIN,BOIS)
            for s in (-1,1):
                m.poutre((x+s*.27,.16,.06),(x+s*.27,.55,.06),.023,LIN,BOIS)
            m.poutre((x-.27,.16,.082),(x+.27,.55,.082),.016,OR,LAITON)
def construire():
    d=Interieur(ID,"Atelier des maquettes de bâtisseurs","Porte de l atelier des maquettes",SEUIL,DEHORS,ambiance="boutique",recul=1.60)
    d.plan.update(superpose=True,court="Maquettes",largeur_entree=1.60,largeur_sortie=1.60,portee=3.10,accueil=1.43,eclairage={"fond":"aebdbe","ambiant":"e1d6c1","energie":.29,"brume":"b9bdb4","densite":.002,"lueur":.32})
    sx=1.247682396;sy=1.163400054;sz=1.352797907
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"dbcfb6",.80),(1,H,U-.19,"d2c8b3",.73)):
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,2.819762215,3.190042948,ferme=True,couleur=NOYER,modele="PorteMaquettes"));continue
                typ="clos" if (i+8*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieMaquettes(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*sy,(1.376 if niveau else 1.481)*sy,typ,f"Maquettes{niveau}{int(j%2)}"+typ.title(),VERT))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,20.761435067,sx),ton=col,lambris=lambris,bois=NOYER)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,20.761435067,sx),ton=col,lambris=lambris,bois=NOYER)
        for side,j in ((-1,3),(1,1)):mur(d,side*B,(F+R)/2,R-F,ht,y=y,a=side*pi/2,baies=baies(j,2,13.852650564,sz),ton=col,lambris=lambris,bois=NOYER)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("b0a994","bcb8a4","a7a28f","b9af98"),module=(.76,.68),joindre=.011)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-4.15,4.15,-11.60,1.58),teinte=BOISF,lames=("ac9275","b39b7c","a88d70","aa967c"))
    for nom,x in (("montee",-5.086),("descente",5.116)):d.plan["vues"][nom][0]=x
    def meuble(n,xyz,a,f,dim,station):
        d.serie(n,xyz,a,f);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("TableMaquettes",(-3.65,0,-3.18),0,table_miniatures,(3.77,1.99,1.65),("Maquettes",-3.65,-1.62))
    meuble("ArmoireModeles",(-8.57,0,-4.05),-pi/2,armoire,(3.22,2.56,.95),("Modèles",-7.13,-4.05))
    meuble("BureauPlans",(2.83,0,-3.10),0,bureau_plan,(2.86,1.72,1.18),("Accueil",2.83,-1.75))
    meuble("EtabliMaquettes",(7.40,0,-4.21),pi/2,etabli,(3.23,1.77,1.41),("Assemblage",5.95,-4.21))
    meuble("ReserveMaquettes",(8.45,0,-8.25),pi/2,reserve,(3.21,2.30,.91),("Bois",7.01,-8.25))
    meuble("ReserveMaquettes",(-8.44,0,-8.29),-pi/2,reserve,(3.21,2.30,.91),("Gabarits",-7.01,-8.29))
    meuble("EtabliMaquettes",(-3.55,0,-8.55),0,etabli,(3.23,1.77,1.41),("Préparation",-3.55,-7.10))
    meuble("TableMaquettes",(3.73,0,-8.63),0,table_miniatures,(3.77,1.99,1.65),("Échantillons",3.73,-7.05))
    d.serie("PanneauCharpentes",(-.80,.45,-10.70),0,panneau_charpentes,0)
    d.serie("PanneauEquerres",(1.50,1.30,-10.70),0,panneau_charpentes,1)
    tapis(d.lot("TapisVente"),0,0,-1.80,2.24,2.76)
    tapis(d.lot("TapisAtelier"),0,0,-6.27,2.18,2.37)
    # Cloison partielle : logis privé et pièce famille à droite, ouverture intégrée.
    mur(d,2.98,-3.72,6.12,U-.21,y=H,a=pi/2,cloison=True,ep=.19,bois=VERT,lambris=.78,baies=[huis(.13,1.83,2.54,modele="PorteLogisMaquettes")])
    meuble("ArmoireModeles",(-8.43,H,-3.40),-pi/2,armoire,(3.22,2.56,.95),("Archives",-7.00,-3.40))
    meuble("EtabliMaquettes",(-4.17,H,-4.23),0,etabli,(3.23,1.77,1.41),("Retouches",-4.17,-2.78))
    meuble("BureauPlans",(.42,H,-2.08),0,bureau_plan,(2.86,1.72,1.18),("Carnet",.42,-.75))
    meuble("ReserveMaquettes",(-8.40,H,-8.03),-pi/2,reserve,(3.21,2.30,.91),("Réserve",-7.00,-8.03))
    meuble("TableTravaux",(-2.87,H,-8.37),0,table_travaux,(3.77,1.99,1.65),("Travaux",-2.87,-6.82))
    meuble("LitMaquettes",(6.66,H,-3.73),0,lit,(1.86,1.49,2.30),("Chambre",5.23,-3.73))
    meuble("ChevetMaquettes",(7.95,H,-5.22),0,chevet,(.83,1.23,.72),("Chevet",7.95,-3.90))
    meuble("BancRepasMaquettes",(6.48,H,-8.20),0,banc_repas,(1.45,1.25,1.80),("Repas",6.48,-6.78))
    meuble("BureauLecture",(8.45,H,-9.60),pi/2,bureau_lecture,(2.86,1.72,1.18),("Lecture",7.00,-9.60))
    meuble("CoffreFamilleMaquettes",(8.58,H,-1.30),pi,coffre_famille,(1.64,.98,.91),("Affaires",8.58,-2.50))
    tapis(d.lot("TapisLogis"),5.25,H,-3.73,1.20,2.40)
    tapis(d.lot("TapisRepas"),5.86,H,-8.20,2.64,2.72)
    for y,ceil,poses in ((0,H-.26,((-3.65,-3.18,1.50),(-7.13,-4.05,1.30),(2.83,-3.10,1.46),(5.95,-4.21,1.54),(7.01,-8.25,1.30),(-7.01,-8.29,1.25),(-3.55,-8.55,1.41),(3.73,-8.63,1.45))),(H,H+U-.25,((-7,-3.4,1.30),(-4.17,-4.23,1.50),(.42,-2.08,1.34),(-7,-8.03,1.25),(-2.87,-8.37,1.45),(6.66,-3.73,1.20),(6.48,-8.2,1.35),(7.0,-9.6,1.25)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.47,ceil,taille=.38,teinte="fbe5c2",niveau=e,rayon=4.8)
    for nom,pos,target,fov,level in (("arrivee",(0,1.67,-1.5),(-3.65,1.42,-3.18),72,0),("maquettes",(-3.65,1.67,-1.62),(-3.65,1.46,-3.18),61,0),("maison_detail",(-3.65,1.67,-1.62),(-4.78,1.46,-3.32),40,0),("pont_detail",(-3.65,1.67,-1.62),(-3.65,1.61,-2.84),40,0),("charpente_detail",(-3.65,1.67,-1.62),(-2.81,1.50,-3.10),40,0),("modeles",(-7.13,1.67,-4.05),(-8.57,1.35,-4.05),64,0),("accueil",(2.83,1.67,-1.75),(3.66,1.42,-3.17),61,0),("assemblage",(5.95,1.67,-4.21),(7.50,1.35,-5.10),61,0),("bois",(7.01,1.67,-8.25),(8.45,1.38,-8.25),62,0),("gabarits",(-7.01,1.67,-8.29),(-8.44,1.36,-8.29),62,0),("preparation",(-3.55,1.67,-7.10),(-4.80,1.23,-8.41),62,0),("echantillons",(3.73,1.67,-7.05),(2.60,1.47,-8.77),62,0),("archives",(-7,H+1.67,-3.4),(-8.43,H+1.36,-3.40),62,1),("retouches",(-4.17,H+1.67,-2.78),(-5.40,H+1.23,-4.09),62,1),("carnet",(.42,H+1.67,-.75),(1.25,H+1.40,-2.15),61,1),("reserve",(-7,H+1.67,-8.03),(-8.4,H+1.32,-8.03),62,1),("travaux",(-2.87,H+1.67,-5.78),(-2.70,H+1.17,-8.20),74,1),("chambre",(5.23,H+1.67,-3.73),(6.66,H+.79,-3.73),61,1),("chevet",(7.95,H+1.67,-3.90),(7.95,H+.86,-5.22),62,1),("repas",(6.48,H+1.67,-6.78),(6.48,H+1.01,-8.20),64,1),("lecture",(6.6,H+1.67,-9.60),(8.45,H+1.13,-9.60),74,1)):d.vue(nom,pos,target,fov,level)
    d.vue("affaires",(8.58,H+1.67,-2.50),(8.58,H+.83,-1.30),58,1)
    d.vue("logis_general",(4.18,H+1.67,-3.59),(6.66,H+.94,-3.73),71,1)
    d.vue("flanc",(-.80,1.67,-9.55),(-.80,.81,-10.70),60,0)
    d.plan["parcours"]=[[0,-1.43],[-3.65,-1.62],[-7.13,-1.62],[-7.13,-4.05],[-7.01,-8.29],[-7.01,-10.65],[-5.086,-10.65],[-5.086,-11.60],[-4.15,-11.60],[4.15,-11.60,H],[5.116,-11.60,H],[5.116,-10.60,H],[7,-10.60,H],[7,-9.60,H],[5.25,-9.60,H],[5.25,-6.78,H],[6.48,-6.78,H],[5.23,-6.78,H],[5.23,-3.73,H],[5.23,-2.14,H],[7.95,-2.14,H],[8.58,-2.50,H],[7.95,-2.50,H],[7.95,-3.90,H],[7.95,-2.14,H],[5.23,-2.14,H],[4.15,-3.59,H],[2.98,-3.59,H],[2.28,-3.59,H],[2.28,-.75,H],[.42,-.75,H],[-2.35,-.75,H],[-4.17,-2.78,H],[-7,-2.78,H],[-7,-3.4,H],[-7,-8.03,H],[-7,-6.82,H],[-2.87,-6.82,H],[1.20,-6.82,H],[1.20,-10.45,H],[5.116,-10.45,H],[5.116,-11.60,H],[4.15,-11.60,H],[-4.15,-11.60],[-5.086,-11.60],[-5.086,-10.65],[-5.54,-10.65],[-5.54,-7.10],[-3.55,-7.10],[3.73,-7.05],[7.01,-7.05],[7.01,-8.25],[5.95,-8.25],[5.95,-4.21],[5.95,-1.75],[2.83,-1.75],[0,-1.43]]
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
    livrer(SCENE,"interieurs_001",{CLE:objets},(0,4.7,7.0),15.0,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print("CONTACTS",json.dumps(CONTACTS,ensure_ascii=False),flush=True)
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
