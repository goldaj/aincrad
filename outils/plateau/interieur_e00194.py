"""E00194 - Maison des gardiens des fontaines. Invention non canonique."""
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
from mathutils.bvhtree import BVHTree
CLE="e00194";SCENE="E00194";ID=100194
H=3.817526105;U=3.306183845;T=H+U;B=11.35;F=-12.60;R=-.19
SEUIL=(2995.509251709,1293.597518005);DEHORS=(.616211454,.787580754)
NOYER="564a3e";BOISF="af996e";BRUN="8c7151";CUIR="8f694c";OR="bd9658";OMBRE="655d51";LIN="ded0b0";INDIGO="4a7c90";CREME="eee0c7";VERT="61877d";FERF="545c59";NOIR=NOYER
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


ROUGE="9e5e47";POMME="b4ab92";ROUILLE="ae6f4a";FUMEE="726c88";IVOIRE="c4beaa";ENCRE="333f43";PIERRE="848576"

ACTOR_LOD=1.0
def ell(m,p,r,c,mat=BOIS,n=28,k=16,seed=0):
    """Ellipsoïde vrai, normales analytiques, variation de surface continue."""
    n=max(14,round(n*ACTOR_LOD));k=max(8,round(k*ACTOR_LOD))
    def pt(i,j):
        a=j*tau/n;b=pi*i/k
        return Vector((p[0]+r[0]*sin(b)*cos(a),p[1]+r[1]*cos(b),p[2]+r[2]*sin(b)*sin(a)))
    def face(ids):
        poly=[pt(*idx) for idx in ids]
        normal=[Vector(((v.x-p[0])/r[0]**2,(v.y-p[1])/r[1]**2,(v.z-p[2])/r[2]**2)).normalized() for v in poly]
        if (poly[1]-poly[0]).cross(poly[2]-poly[0]).dot(sum(normal,Vector()))<0:
            poly.reverse();normal.reverse();ids=tuple(reversed(ids))
        m.face(poly,c,mat,tons=[melange(c,.98+.018*sin(idx[0]*.91+seed)*cos(idx[1]*.83)) for idx in ids],normales=normal)
    for j in range(n):
        face(((0,j),(1,j),(1,j+1)))
        for i in range(1,k-1):face(((i,j),(i+1,j),(i+1,j+1),(i,j+1)))
        face(((k-1,j),(k,j),(k-1,j+1)))



# Modèles originaux : atelier et maison des gardiens de fontaines de quartier.
# Les pièces hydrauliques sont des objets décoratifs statiques, sans simulation.
BLEU="497f90";EMAIL="6a9699";ROCHE="b9b6a6";MOUSSE="8d987d";TERRE="b77b54";CENDRE="888982"
GEO_LOD=1.0

def vasque(m,rayon=.51,haut=.44,ton=ROCHE,grain=0):
    n=max(24,round((56 if rayon>.33 else 36)*GEO_LOD))
    profile=[(0,rayon*.38),(.048*haut,rayon*.49),(.17*haut,rayon*.53),(.27*haut,rayon*.64),(.55*haut,rayon*.92),(.83*haut,rayon*.99),(haut,rayon),(haut+.026,rayon*.94),(haut-.014,rayon*.84),(.78*haut,rayon*.79),(.47*haut,rayon*.49),(.20*haut,rayon*.16),(.18*haut,.012)]
    tour(m,(0,0,0),profile,ton,GRÈS,n,boucher=True,nuance=.055)
    # Bande taillée à petits motifs de gouttes, relief faible localisé sur le rebord.
    for i in range(12):
        a=i*tau/12
        # Gravure en faible relief : chaque sommet épouse la section de la vasque,
        # pas une plaquette plane qui se détache du galbe.
        motif=[];fond=[]
        hauteur_motif=min(.11,haut*.26);largeur_motif=min(.075,rayon*.15)
        n_motif=18 if rayon>.33 else 10
        for k in range(n_motif):
            t=k*tau/n_motif;yy=haut*.70+hauteur_motif*.5*cos(t)
            rr=rayon*(.92+.07*(yy/haut-.55)/.28)
            ang=a+largeur_motif*.5*sin(t)*(1-.18*cos(t))/rr
            motif.append(((rr+.008)*sin(ang),yy,(rr+.008)*cos(ang)))
            fond.append(((rr-.005)*sin(ang),yy,(rr-.005)*cos(ang)))
        col=melange(ton,.79+.09*sin(i*.7+grain))
        centre=(sum(v[0] for v in motif)/len(motif),haut*.70,sum(v[2] for v in motif)/len(motif))
        for k in range(len(motif)):
            j=(k+1)%len(motif)
            m.face([centre,motif[j],motif[k]],col,GRÈS)
            m.face([motif[k],motif[j],fond[j],fond[k]],col,GRÈS)

def jarre(m,h=.76,r=.30,ton=TERRE,genre=0):
    n=max(24,round(56*GEO_LOD));q=.72 if genre%2 else .83
    # Col creux, anneau pied, épaule et variations de forme, glaçure en bandes.
    p=[(0,r*.56),(.025,r*.64),(.08*h,r*.67),(.29*h,r*.92),(.51*h,r),(.69*h,r*q),(.82*h,r*.60),(.90*h,r*.52),(h,r*.57),(h+.022,r*.54),(h+.023,r*.42),(h-.022,r*.40),(.81*h,r*.42),(.54*h,r*.78),(.20*h,r*.47),(.036*h,.016)]
    tour(m,(0,0,0),p,ton,GRÈS,n,boucher=True,nuance=.066)
    for y,k in ((h*.09,.67),(h*.71,q*.96),(h*.76,q*.89)):
        cercle(m,(0,y,0),(1,0,0),(0,0,1),r*k,.012,EMAIL,ÉMAIL,n)
    s=1 if genre%2==0 else -1
    pts=[(s*r*.55,h*.87,0),(s*r*.94,h*.84,0),(s*r*1.14,h*.73,0),(s*r*1.12,h*.52,0),(s*r*.90,h*.45,0)]
    # Interpolation cubique des points de l'anse : jonctions arrondies, sans cassure de poutre.
    def lisse(pts):
        p=[Vector(x) for x in pts];r=[]
        for i in range(len(p)-1):
            a=p[max(0,i-1)];b=p[i];c=p[i+1];d=p[min(len(p)-1,i+2)]
            steps=6 if GEO_LOD>.9 else 4
            for k in range(steps):
                u=k/steps;r.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u*u*u))
        return r+[p[-1]]
    m.courbe(lisse(pts),.046,melange(ton,.92),GRÈS,14 if GEO_LOD>.9 else 10,lisser=True)
    if genre%2:
        m.courbe(lisse([(-s*x,y,z) for x,y,z in pts]),.040,ton,GRÈS,14 if GEO_LOD>.9 else 10,lisser=True)

def jarre_secondaire(m,*args):
    global GEO_LOD
    prev=GEO_LOD;GEO_LOD=.68
    try:jarre(m,*args)
    finally:GEO_LOD=prev

def goutte(m,h=.18,r=.07,c=EMAIL):
    # Pendentif de façade, relief gravé dans pierre, aucune source canonique.
    n=24;pts=[]
    for i in range(n):
        t=tau*i/n;x=r*sin(t)*(1-.20*cos(t));y=h*.48*cos(t)
        pts.append((x,y,.015))
    m.face(list(reversed(pts)),c,ÉMAIL)
    m.face([(x,y,-.012) for x,y,z in pts],c,ÉMAIL)
    for i,p in enumerate(pts):
        q=pts[(i+1)%n];m.face([p,(p[0],p[1],-.012),(q[0],q[1],-.012),q],c,ÉMAIL)

def fontaine(m):
    # Bassin de démonstration à margelle modulaire, assise et joint de pierre séparés.
    n=14;R=.99;inside=.78
    for k in range(n):
        a=k*tau/n;b=(k+1)*tau/n;gap=.009
        def p(t,r,y):return (r*cos(t),y,r*sin(t))
        for (lo,hi,r0,r1) in ((0,.12,R*.93,R),(.12,.57,R*.91,R*.94),(.57,.72,R,R*1.025)):
            aa=a+gap;bb=b-gap
            m.face([p(aa,r0,lo),p(aa,r1,hi),p(bb,r1,hi),p(bb,r0,lo)],melange(ROCHE,.91+.11*sin(k*1.7)),GRÈS)
            m.face([p(bb,inside,lo),p(bb,inside,hi),p(aa,inside,hi),p(aa,inside,lo)],MOUSSE,GRÈS)
            m.face([p(aa,r1,hi),p(aa,inside,hi),p(bb,inside,hi),p(bb,r1,hi)],ROCHE,GRÈS)
            m.face([p(aa,r0,lo),p(bb,r0,lo),p(bb,inside,lo),p(aa,inside,lo)],CENDRE,GRÈS)
            for t,sign in ((aa,1),(bb,-1)):
                pts=[p(t,r0,lo),p(t,inside,lo),p(t,inside,hi),p(t,r1,hi)]
                m.face(pts if sign>0 else pts[::-1],CENDRE,GRÈS)
        with m.repere(.899*cos((a+b)*.5),.40,.899*sin((a+b)*.5),(a+b)*.5-pi/2):
            goutte(m,.20,.075,EMAIL)
    # Surface calme stylisée, plane en retrait; anneaux de niveau non animés.
    m.fut((0,0,0),(0,.061,0),inside,inside,ROCHE,GRÈS,n*4)
    m.fut((0,.06,0),(0,.105,0),inside,inside,EMAIL,ÉMAIL,n*4)
    for rad in (.30,.54,.69):cercle(m,(0,.107,0),(1,0,0),(0,0,1),rad,.003,VERT,ÉMAIL,60)
    # Pilier cannelé et rebord haut avec vasque réelle.
    tour(m,(0,0,0),[(.105,.34),(.18,.37),(.25,.32),(.39,.21),(.90,.20),(1.05,.29),(1.12,.33)],CENDRE,GRÈS,48,boucher=True,nuance=.045)
    for j in range(8):
        a=tau*j/8
        m.poutre((.19*sin(a),.40,.19*cos(a)),(.19*sin(a),.92,.19*cos(a)),.044,ROCHE,GRÈS)
    pose_sur(m,0,1.12,0,0,vasque,(.55,.43,ROCHE,0),1.12)
    # Bec décoratif en forme de coquille ouverte, supporté par le plateau.
    m.fut((0,1.105,0),(0,1.285,0),.08,.151,ROCHE,GRÈS,32)
    tour(m,(0,1.28,0),[(0,.15),(.07,.20),(.26,.12),(.37,.08),(.44,.07)],VERT,GRÈS,24,boucher=True)
    for j in range(6):
        a=j*tau/6
        with m.repere(.12*sin(a),1.55,.12*cos(a),-a):goutte(m,.16,.047,OR)

def rosace_bassin(m,x,z):
    # Pavés radiaux dédiés à la frange humide du bassin.
    n=48
    for j in range(2):
        a=1.08+j*.28;b=a+.278
        for i in range(n):
            t=i*tau/n+.002;u=(i+1)*tau/n-.002
            pts=[(x+a*cos(t),.012,z+a*sin(t)),(x+b*cos(t),.012,z+b*sin(t)),(x+b*cos(u),.012,z+b*sin(u)),(x+a*cos(u),.012,z+a*sin(u))]
            m.face(list(reversed(pts)),(EMAIL if (i+j*2)%6<2 else "9a9f91") if j==0 else (ROCHE if i%2 else CENDRE),GRÈS)

def banc_attente(m,genre=0):
    # Banc à dossier ajouré, chant arrondi et joints de bois visibles.
    w=2.16 if genre==0 else 2.45
    for x in (-w*.42,w*.42):
        for z in (-.22,.22):m.taille_douce((x,.22,z),(.14,.44,.14),NOYER,BOIS,k=1,coupe=.026)
        m.taille_douce((x,.91,-.28),(.13,1.01,.12),NOYER,BOIS,k=1,coupe=.021)
    m.taille_douce((0,.49,0),(w,.14,.64),BOISF,BOIS,k=0,coupe=.043)
    m.taille_douce((0,1.15,-.28),(w,.13,.16),BRUN,BOIS,k=0,coupe=.036)
    m.poutre((-w*.42,.27,-.20),(w*.42,.27,-.20),.11,BRUN,BOIS)
    for i in range(7):
        x=(i-3)*w*.116;m.poutre((x,.54,-.27),(x,1.10,-.27),.065,BOISF,BOIS)
    for i in range(2):
        x=(i-.5)*w*.48
        ell(m,(x,.585,.04),(w*.20,.065,.24),BLEU if genre==0 else VERT,ÉTOFFE,n=28,k=16,seed=i)

def table_ouest(m,w=3.2,l=1.25,hauteur=1.02,style=0):
    # Pieds coniques à mortaises visibles et traverses, plateau en six planches.
    for x in (-w*.42,w*.42):
        for z in (-l*.37,l*.37):
            m.taille_douce((x,hauteur*.42,z),(.20,hauteur*.84,.20),NOYER,BOIS,k=1,coupe=.035)
            m.taille_douce((x,.065,z),(.24,.13,.24),CENDRE,GRÈS,k=1,coupe=.023)
        m.poutre((x,.32,-l*.38),(x,.32,l*.38),.14,BRUN,BOIS)
    m.poutre((-w*.42,.36,0),(w*.42,.36,0),.16,BRUN,BOIS)
    for j in range(5):
        z=(j-2)*l/5
        m.taille_douce((0,hauteur-.07,z),(w,.14,l/5-.004),melange(BOISF,.96+.07*sin(j*2.7+style)),BOIS,k=0,coupe=.018)
        for x in (-w*.43,w*.43):m.fut((x,hauteur-.01,z),(x,hauteur+.002,z),.018,.018,NOYER,BOIS,10)

def maillet(m,scale=1.):
    m.fut((0,.058,0),(0,.058,.29*scale),.032,.023,NOYER,BOIS,16)
    m.taille_douce((0,.075,-.04),(.195*scale,.15,.13),BRUN,BOIS,k=0,coupe=.038)
    for x in (-.086*scale,.086*scale):m.taille_douce((x,.075,-.04),(.018,.155,.135),FERF,FER,k=0,coupe=.012)

def pierre_joint(m,typ=0):
    # Échantillons de taillades et moulures; faces biseautées, joint apparent.
    if typ==0:
        m.taille_douce((0,.13,0),(.46,.26,.36),ROCHE,GRÈS,k=0,coupe=.035)
        m.taille_douce((0,.27,0),(.39,.055,.29),MOUSSE,GRÈS,k=0,coupe=.014)
    elif typ==1:
        tour(m,(0,0,0),[(0,.19),(.07,.23),(.14,.20),(.20,.17),(.265,.22),(.31,.23)],ROCHE,GRÈS,24,boucher=True)
    else:
        m.taille_douce((0,.10,0),(.40,.20,.32),ROCHE,GRÈS,k=0,coupe=.037)
        m.taille_douce((0,.23,0),(.28,.11,.32),CENDRE,GRÈS,k=0,coupe=.017)
        for j in range(4):m.poutre((-.12+j*.08,.285,-.13),(-.12+j*.08,.285,.13),.017,ROCHE,GRÈS)

def table_tailleur(m):
    table_ouest(m,3.35,1.40,1.05,0)
    for i,x in enumerate((-1.03,-.39,.24)):
        pose_sur(m,x,1.05,.14,-.12*i,pierre_joint,(i,),1.05)
    for i,x in enumerate((.75,1.15)):
        pose_sur(m,x,1.05,-.28,.6+i*.55,maillet,(.80+i*.12,),1.05)
    # Planche d'essai et règle, attaches visibles sans mécanique fonctionnelle.
    m.taille_douce((1.02,1.085,.30),(.78,.07,.45),NOYER,BOIS,k=0,coupe=.021)
    for i in range(6):m.poutre((.72+i*.1,1.126,.20),(.72+i*.1,1.126,.35),.007,OR,LAITON)

def porte_jarres(m,genre=0):
    w=3.42;l=.93;h=2.41
    for x in (-1.62,1.62):m.taille_douce((x,h*.5,0),(.17,h,.81),NOYER,BOIS,k=1,coupe=.028)
    m.bloc((0,h*.5,-.43),(3.16,h,.065),INDIGO,BOIS)
    for y in (.16,1.11,2.38):
        planche(m,(0,y,0),w,l,.11,BOISF)
        m.taille_douce((0,y-.045,.475),(w,.10,.045),BRUN,BOIS,k=0,coupe=.011)
    for i,x in enumerate((-1.08,-.35,.41,1.12)):
        pose_sur(m,x,.215,0,.25*i,jarre_secondaire,(.68+.05*(i%2),.24+.025*(i%3),TERRE if i%2 else VERT,(i+genre)%2),.215,1.055)
        pose_sur(m,x,1.165,0,.22*i,jarre,(.74+.05*(i%2),.25+.02*(i%3),BLEU if i%2 else "b9a582",(i+genre+1)%2),1.165,2.325)

def comptoir_dispatch(m):
    table_ouest(m,3.68,1.37,1.12,1)
    for j,x in enumerate((-1.15,0,1.15)):
        m.taille_douce((x,.76,.58),(1.06,.53,.095),INDIGO,BOIS,k=0,coupe=.034)
        m.taille_douce((x,.76,.644),(.83,.37,.031),BRUN,BOIS,k=0,coupe=.024)
        m.courbe([(x-.14,.78,.67),(x-.11,.72,.735),(x+.11,.72,.735),(x+.14,.78,.67)],.019,OR,LAITON,10,lisser=True)
    # Registre ouvert, fiches et bol à jetons non textuels.
    m.taille_douce((-.72,1.17,0),(.76,.10,.59),NOYER,BOIS,k=0,coupe=.026)
    for s in (-1,1):
        x=-.72+s*.17;m.taille_douce((x,1.25,0),(.33,.062,.51),LIN,ÉTOFFE,k=0,coupe=.012)
        for i in range(6):m.poutre((x-.12,1.284,-.18+i*.068),(x+.115-.01*(i%2),1.284,-.18+i*.068),.005,OMBRE,BOIS)
    pose_sur(m,.70,1.12,.25,0,vasque,(.24,.15,ROCHE,1),1.12)
    for j in range(5):m.fut((.70+.08*cos(j*1.73),1.185,.25+.08*sin(j*1.73)),(.70+.08*cos(j*1.73),1.213,.25+.08*sin(j*1.73)),.029,.029,OR,LAITON,12)

def seau(m,h=.46,r=.24,genre=0):
    n=24;profile=[(0,r*.72),(.035,r*.82),(h*.15,r*.84),(h*.92,r),(h,r),(h+.012,r*.91),(h-.025,r*.87),(h*.15,r*.67),(.042,.012)]
    tour(m,(0,0,0),profile,BRUN,BOIS,n,boucher=True,nuance=.11)
    for y,k in ((h*.16,.84),(h*.82,.98)):
        cercle(m,(0,y,0),(1,0,0),(0,0,1),r*k,.022,FERF,FER,n)
    # Douelles fines et anse en fer arrondie, deux attaches dans la lèvre.
    for i in range(12):
        a=i*tau/12
        m.poutre((r*.81*sin(a),h*.06,r*.81*cos(a)),(r*.99*sin(a),h*.96,r*.99*cos(a)),.008,NOYER,BOIS)
    pts=[(r*.97*cos(pi*i/24),h*.91+r*.95*sin(pi*i/24),0) for i in range(25)]
    m.courbe(pts,.018,FERF,FER,10,lisser=True)
    for s in (-1,1):cercle(m,(s*r*.97,h*.91,0),(0,1,0),(0,0,1),.037,.009,OR,LAITON,16)

def lot_seaux(m):
    # Support d'atelier, seaux ouverts. Les deux tailles et l'orientation varient.
    planche(m,(0,.14,0),2.88,1.08,.14,BRUN)
    for x in (-1.20,1.20):m.taille_douce((x,.065,0),(.25,.13,.98),NOYER,BOIS,k=2,coupe=.022)
    for i,x in enumerate((-.98,-.34,.34,.97)):
        pose_sur(m,x,.21,0,.37*i,seau,(.41+.06*(i%3),.20+.018*(i%2),i),.21)

def plaque_outils(m):
    # Panneau autonome dans l'atelier, attaches et outils de nettoyage à usage statique.
    for x in (-1.40,1.40):m.taille_douce((x,1.12,0),(.14,2.24,.15),NOYER,BOIS,k=1,coupe=.024)
    for i in range(6):m.taille_douce(((i-2.5)*.45,1.22,-.04),(.43,1.60,.07),melange(BOISF,.92+.09*sin(i)),BOIS,k=1,coupe=.012)
    for i in range(5):
        x=-1.05+i*.51;z=.10
        m.taille_douce((x,1.70,z),(.14,.11,.08),FERF,FER,k=0,coupe=.018)
        m.courbe([(x,1.73,z),(x,1.73,z+.09),(x,1.67,z+.14)],.015,OR,LAITON,8)
        if i%2:
            # Brosse, poignée et rangs de fibres; accrochée par son anneau.
            m.fut((x,.89,z+.11),(x,1.58,z+.11),.027,.023,NOYER,BOIS,14)
            m.taille_douce((x,.84,z+.11),(.26,.12,.19),BRUN,BOIS,k=0,coupe=.027)
            for k in range(8):
                for j in range(3):m.poutre((x-.11+k*.032,.79,z+.06+j*.047),(x-.11+k*.032+.01*sin(k),.66,z+.06+j*.047),.013,LIN,ÉTOFFE)
        else:
            m.fut((x,.99,z+.11),(x,1.58,z+.11),.031,.024,NOYER,BOIS,16)
            m.taille_douce((x,.91,z+.11),(.22,.15,.07),FERF,FER,k=0,coupe=.022)
        cercle(m,(x,1.61,z+.11),(1,0,0),(0,1,0),.052,.010,OR,LAITON,18)
    # Cadre mural indépendant, plan propre inclut collision visible sur flanc.
    for x in (-1.4,1.4):m.taille_douce((x,2.11,-.035),(.20,.20,.17),CENDRE,GRÈS,k=1,coupe=.026)

def banc_vasques(m):
    table_ouest(m,3.54,1.57,.82,2)
    for x,r,h,ton in ((-1.10,.44,.38,ROCHE),(0,.48,.42,"a1a99c"),(1.07,.42,.33,"c3b4a1")):
        pose_sur(m,x,.82,0,0,vasque,(r,h,ton,1),.82)

def console_archives(m):
    table_ouest(m,2.95,1.21,.95,0)
    for x in (-.90,0,.90):
        m.taille_douce((x,.64,.48),(.82,.40,.10),INDIGO,BOIS,k=0,coupe=.024)
        m.disque(x,.64,.55,.038,OR,LAITON,18,.017)
    for i,x in enumerate((-.94,-.31,.33,.94)):
        h=.07+.02*(i%2);m.taille_douce((x,.95+h*.5,0),(.49,h,.66),melange(LIN,.92+.07*sin(i)),ÉTOFFE,k=2,coupe=.018)
        m.courbe([(x-.14,.95+h+.007,-.33),(x-.14,.95+h+.007,.33)],.012,BRUN,ÉTOFFE,6)
        m.courbe([(x+.14,.95+h+.007,-.33),(x+.14,.95+h+.007,.33)],.012,BRUN,ÉTOFFE,6)

def coffre_commun(m,genre=0):
    # Coffre massif à douelles de façade, frise incrustée, charnières et poignées.
    w=1.65 if genre==0 else 1.94;h=.76 if genre==0 else .98;l=.81
    for x in (-w*.42,w*.42):
        for z in (-l*.37,l*.37):m.taille_douce((x,.15,z),(.16,.30,.16),NOYER,BOIS,k=1,coupe=.026)
    m.taille_douce((0,.45*h+.12,0),(w,h*.64,l),BRUN,BOIS,k=0,coupe=.053)
    for i in range(7):
        x=(i-3)*w*.12;m.taille_douce((x,.49*h+.12,l*.505),(w*.112,h*.49,.052),melange(BOISF,.91+.11*sin(i*1.6)),BOIS,k=1,coupe=.013)
    m.taille_douce((0,h-.05,0),(w+.08,.14,l+.05),NOYER,BOIS,k=0,coupe=.046)
    for x in (-w*.32,w*.32):
        m.taille_douce((x,h*.63,l*.55),(.072,.40,.034),FERF,FER,k=1,coupe=.012)
        for yy in (h*.43,h*.79):m.disque(x,yy,l*.58,.017,OR,LAITON,16,.008)
    m.courbe([(-.16,h*.64,l*.56),(-.13,h*.50,l*.62),(.13,h*.50,l*.62),(.16,h*.64,l*.56)],.019,OR,LAITON,10,lisser=True)

def lit_gardien(m,genre=0):
    # Deux silhouettes : simple à têtes courbes / double à montants et tablette, pas recoloration.
    w=(1.34,1.84)[genre];l=2.25;h=.55 if genre==0 else .69
    for x in (-w*.44,w*.44):
        for z in (-l*.45,l*.45):
            yy=.68 if genre==0 else (.90 if z<0 else .62)
            m.taille_douce((x,yy*.5,z),(.15,yy,.15),NOYER,BOIS,k=1,coupe=.029)
            ell(m,(x,yy+.035,z),(.091,.059,.091),BOISF,BOIS,n=20,k=12)
    for s in (-1,1):m.taille_douce((s*w*.49,h-.16,0),(.16,.26,l),BRUN,BOIS,k=2,coupe=.028)
    planche(m,(0,h-.13,0),w,l,.12,BOISF)
    m.taille_douce((0,h,0),(w-.06,.24,l-.09),CREME,ÉTOFFE,k=2,coupe=.078)
    nx=44;nz=32
    def pt(i,j):
        u=i/nx;v=j/nz;d=.105*max(0,1-min(u,1-u)/.15)**2
        x=(u-.5)*(w+.04)
        haut=h+.15-d+.012*sin(6*pi*u+.30*sin(tau*v))*sin(pi*u)*sin(pi*v)
        if genre==1 and abs(x)<=(w-.06)*.5:
            # Dessus exact du matelas à chanfrein .078: plateau, puis pente 45°.
            # Sur le seul lit double, éviter la bande de tissu traversant le
            # matelas au droit de la dernière couture. Le tombant hors
            # empreinte reste inchangé; la couture suit ce même profil.
            dessus=h+.12-max(0.,abs(x)-((w-.06)*.5-.078))
            haut=max(haut,dessus+.006)
        return Vector((x,haut,.16+(v-.5)*1.78))
    for i in range(nx):
        for j in range(nz):
            ids=((i,j),(i,j+1),(i+1,j+1),(i+1,j));pts=[pt(*a) for a in ids]
            if (pts[1]-pts[0]).cross(pts[2]-pts[0]).y<0:pts.reverse();ids=tuple(reversed(ids))
            color=(BLEU if (j//5)%3 else LIN) if genre==0 else (VERT if (i//6)%3 else INDIGO)
            normals=[]
            for a,b in ids:
                du=pt(min(nx,a+1),b)-pt(max(0,a-1),b);dv=pt(a,min(nz,b+1))-pt(a,max(0,b-1));n=dv.cross(du).normalized();normals.append(n if n.y>0 else -n)
            m.face(pts,color,ÉTOFFE,normales=normals)
    rim=[(i,0) for i in range(nx+1)]+[(nx,j) for j in range(1,nz+1)]+[(i,nz) for i in range(nx-1,-1,-1)]+[(0,j) for j in range(nz-1,0,-1)]
    for i,a in enumerate(rim):
        b=rim[(i+1)%len(rim)];v,p=pt(*a),pt(*b);m.face([v,p,p-Vector((0,.034,0)),v-Vector((0,.034,0))],BLEU if genre==0 else VERT,ÉTOFFE)
    for i in (5,11,17,23,29,35,41):m.courbe([pt(i,j)+Vector((0,.003,0)) for j in range(1,nz)],.0035,OR,ÉTOFFE,6,lisser=True)
    for i in range(1+genre):
        x=(i-.5*genre)*w*.43
        ell(m,(x,h+.18,-.82),(w*.28 if genre==0 else w*.20,.09,.19),LIN,ÉTOFFE,n=32,k=18,seed=i)
    if genre==0:
        m.courbe([(-w*.45+w*.90*i/32,h+.43+.13*sin(pi*i/32),-l*.46) for i in range(33)],.076,BRUN,BOIS,12,lisser=True)
        for i in range(5):
            x=(i-2)*w*.16;m.poutre((x,h-.02,-l*.46),(x,h+.45,-l*.46),.08,BOISF,BOIS)
    else:
        m.taille_douce((0,h+.37,-l*.46),(w*.91,.42,.13),NOYER,BOIS,k=0,coupe=.042)
        for i in range(5):
            x=(i-2)*w*.16
            with m.repere(x,h+.37,-l*.46+.074):goutte(m,.15,.064,EMAIL)

def table_repas(m):
    table_ouest(m,3.25,1.37,.91,1)
    for s in (-1,1):
        for x in (-1.10,1.10):m.taille_douce((x,.24,s*1.0),(.18,.48,.18),NOYER,BOIS,k=1,coupe=.025)
        m.taille_douce((0,.51,s*1.0),(2.80,.14,.53),BRUN,BOIS,k=0,coupe=.035)
        m.poutre((-1.12,.28,s*1.0),(1.12,.28,s*1.0),.095,BRUN,BOIS)
    m.taille_douce((0,.93,0),(1.38,.034,.98),LIN,ÉTOFFE,k=2,coupe=.012)
    for i,x in enumerate((-.99,.99)):
        for s in (-1,1):
            pose_sur(m,x,.91,s*.36,0,vasque,(.19,.10,VERT if s>0 else "ad8f71",i),.91)
    pose_sur(m,0,.947,0,.3,jarre,(.40,.17,TERRE,1),.947)    # Repas du soir déjà servi : plateau bas et trois petits pains distincts.
    m.fut((0,.947,.38),(0,.978,.38),.205,.213,NOYER,BOIS,24)
    for i,x in enumerate((-.115,0,.115)):
        y=1.023;z=.38+.019*sin(i*1.6)
        ell(m,(x,y,z),(.078,.045,.089),"c79b61",GRÈS,n=20,k=12,seed=i)
        for k in (-1,0,1):m.poutre((x-.036,y+.037,z+k*.036),(x+.032,y+.037,z+k*.036+.018),.005,"8f6541",GRÈS)
    for s in (-1,1):
        x=s*1.25;m.poutre((x,.928,-.07),(x,.928,.15),.015,BOISF,BOIS)
        ell(m,(x,.927,-.11),(.036,.017,.067),BOISF,BOIS,n=20,k=12)

def buffet_logis(m):
    for x in (-1.37,1.37):
        for z in (-.28,.28):m.taille_douce((x,.19,z),(.14,.38,.14),NOYER,BOIS,k=1,coupe=.023)
    m.taille_douce((0,.69,0),(2.92,.78,.72),BRUN,BOIS,k=0,coupe=.045)
    for i,x in enumerate((-.96,0,.96)):
        m.taille_douce((x,.72,.37),(.84,.59,.060),INDIGO,BOIS,k=1,coupe=.03)
        m.taille_douce((x,.72,.408),(.66,.44,.021),BOISF,BOIS,k=1,coupe=.021)
        m.disque(x,.75,.44,.039,OR,LAITON,18,.016)
    planche(m,(0,1.12,0),3.0,.83,.11,BOISF)
    pose_sur(m,-.80,1.175,0,.2,jarre,(.49,.21,"b2b5a3",0),1.175)
    pose_sur(m,.66,1.175,.04,0,vasque,(.27,.20,TERRE,2),1.175)
    for i in range(3):m.taille_douce((.02,1.20+i*.052,0),(.48,.05,.33),LIN if i%2 else BLEU,ÉTOFFE,k=2,coupe=.018)

def panneau_flanc(m):
    m.taille_douce((0,.74,0),(3.10,1.48,.085),NOYER,BOIS,k=0,coupe=.038)
    for i in range(7):
        x=(i-3)*.40;m.taille_douce((x,.74,.054),(.37,1.29,.041),INDIGO,BOIS,k=1,coupe=.015)
        with m.repere(x,.76,.081):goutte(m,.44,.13,EMAIL)
    # Relief continu stylisant quelques ondes, sans texte ou symbole canonique.
    for k in range(3):m.courbe([(-1.35+2.7*i/42,.27+.13*k+.05*sin(i*.34+k),.093) for i in range(43)],.013,OR,LAITON,7,lisser=True)

def table_inspection(m):
    # Table de pose distincte du tailleur : trois sections décoratives de margelle,
    # plateaux de relevés, bol de pâte et brosse non fonctionnelle.
    table_ouest(m,3.35,1.40,1.05,2)
    for i,x in enumerate((-.92,-.27,.38)):
        # Trois coupes de maçonnerie décoratives distinctes : V, auge arrondie,
        # épaulements rectangulaires. La section existe sur tout le volume.
        prof=[(-.25,0),(.25,0),(.25,.24),(.22,.29),(.17,.29)]
        if i==0:prof.extend(((.15,.26),(0,.105),(-.15,.26)))
        elif i==1:prof.extend((.165*cos(pi*j/18),.27-.16*sin(pi*j/18)) for j in range(19))
        else:prof.extend(((.17,.18),(.09,.18),(.09,.102),(-.09,.102),(-.09,.18),(-.17,.18)))
        prof.extend(((-.17,.29),(-.22,.29),(-.25,.24)))
        a=[(x+u,1.05+v,-.42) for u,v in prof];b=[(x+u,1.05+v,.38) for u,v in prof]
        col=melange(ROCHE,.90+.06*i)
        m.face(b,col,GRÈS);m.face(a[::-1],col,GRÈS)
        for j in range(len(prof)):
            k=(j+1)%len(prof)
            m.face([b[j],a[j],a[k],b[k]],MOUSSE if 5<=j<len(prof)-4 else col,GRÈS)
        for j in range(7):
            zz=-.37+j*.11;m.poutre((x-.225,1.292,zz),(x-.197,1.292,zz+.018),.007,CENDRE,GRÈS)
    pose_sur(m,1.08,1.05,-.28,0,vasque,(.20,.12,TERRE,0),1.05)
    m.fut((.98,1.105,.18),(1.21,1.105,.33),.025,.022,NOYER,BOIS,14)
    m.taille_douce((.95,1.08,.14),(.16,.06,.12),BRUN,BOIS,k=0,coupe=.016)
    for i in range(7):m.poutre((.89+i*.018,1.08,.16),(.89+i*.018,1.059,.22),.008,LIN,ÉTOFFE)

def chevet_gardien(m,genre=0):
    # Plateau galbé, tiroir, lampe en coupe, carnet ou gobelet.
    for x in (-.30,.30):
        for z in (-.22,.22):m.taille_douce((x,.31,z),(.11,.62,.11),NOYER,BOIS,k=1,coupe=.025)
    m.taille_douce((0,.49,0),(.72,.32,.61),BRUN,BOIS,k=0,coupe=.035)
    m.taille_douce((0,.50,.33),(.62,.24,.046),INDIGO if genre==0 else VERT,BOIS,k=0,coupe=.025)
    m.courbe([(-.10,.51,.359),(-.08,.47,.396),(.08,.47,.396),(.10,.51,.359)],.013,OR,LAITON,10)
    m.taille_douce((0,.72,0),(.81,.11,.68),BOISF,BOIS,k=0,coupe=.034)
    tour(m,(-.17,.775,-.06),[(0,.11),(.035,.12),(.08,.066),(.23,.044),(.26,.12)],OR,LAITON,28,boucher=True)
    ell(m,(-.17,1.10,-.06),(.123,.14,.123),"e9d8b8",VITRE,n=28,k=16)
    for i in range(6):
        a=i*tau/6;m.poutre((-.17+.11*sin(a),1.03,-.06+.11*cos(a)),(-.17+.09*sin(a),1.22,-.06+.09*cos(a)),.014,OR,LAITON)
    tour(m,(-.17,1.22,-.06),[(0,.11),(.04,.095),(.08,.04)],OR,LAITON,24,boucher=True)
    if genre==0:
        m.taille_douce((.20,.80,.04),(.24,.05,.29),BLEU,BOIS,k=2,coupe=.017)
    else:pose_sur(m,.20,.775,.04,0,jarre,(.23,.081,TERRE,1),.775)

def panneau_memoire(m):
    # Repère privé : petit souvenir sculpté de bassin/ondes, cadre assemblé.
    m.taille_douce((0,.58,0),(2.35,1.16,.09),NOYER,BOIS,k=0,coupe=.032)
    m.taille_douce((0,.58,.055),(2.16,.97,.040),LIN,ÉTOFFE,k=1,coupe=.021)
    for i in range(5):
        y=.18+.115*i;m.courbe([(-.96+1.92*j/42,y+.040*sin(j*.42+i),.085) for j in range(43)],.011,EMAIL,ÉMAIL,7)
    for j in range(3):
        with m.repere((j-1)*.52,.79,.081):goutte(m,.27,.11,INDIGO)

def tapis(m,x,y,z,w,l,colour=INDIGO):
    m.bloc((x,y+.018,z),(w,.036,l),colour,ÉTOFFE)
    for s in (-1,1):
        m.bloc((x+s*(w*.5-.07),y+.039,z),(.042,.013,l-.12),LIN,ÉTOFFE)
        n=max(1,int(w/.11))
        for i in range(n):
            xx=x+(i+.5-n/2)*w/n
            m.poutre((xx,y+.019,z+s*l*.5),(xx+.009*sin(i),y+.013,z+s*(l*.5+.09)),.010,LIN,ÉTOFFE)
    for k in range(3):m.courbe([(x+(i/48-.5)*(w-.30),y+.039,z+(k-1)*l*.23+.065*sin(tau*i/16+k*.9)) for i in range(49)],.009,OR,ÉTOFFE,6,lisser=True)

def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"b6c4c0",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"b2bbb1",VITRE)
class BaieGardiens(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)

def construire():
    d=Interieur(ID,"Maison des gardiens des fontaines","Cite7, porte des gardiens des fontaines",SEUIL,DEHORS,ambiance="pierre",recul=1.48)
    d.plan.update(superpose=True,court="Fontaines",largeur_entree=1.58,largeur_sortie=1.58,portee=2.90,accueil=1.44,eclairage={"fond":"a2b5b4","ambiant":"dfdac5","energie":.30,"brume":"a9b5b0","densite":.0015,"lueur":.30})
    sx,sy,sz=1.394444478,1.063081622,1.251724143
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"ced0be",.93),(1,H,U-.22,"b7cbc4",.76),(2,T,U-.21,"d8d0b6",.73)):
        for cote in range(4):
            n=5 if cote==0 else 4 if cote==2 else 2
            width=23.203556114 if cote%2==0 else 12.817655223
            scale=sx if cote%2==0 else sz
            baies=[]
            for i in range(n):
                u=-(i+.5-n/2)*width/n
                if cote==0 and niveau==0 and i==n//2:continue
                typ="clos" if (i+7*4+cote*5+niveau*3)%11==3 else "depoli"
                wy=(1.937 if niveau==0 else 3.591+1.548+(niveau-1)*3.11)*sy-y
                baies.append(BaieGardiens(u,min(1.37*scale,width/n*.426),wy,(1.481 if niveau==0 else 1.376)*sy,typ,f"Gardiens{niveau}{int(cote%2)}"+typ.title(),INDIGO))
            if cote==0 and niveau==0:baies.append(huis(0,3.151444520,2.914969808,ferme=True,modele="PorteGardiens",couleur=NOYER))
            ox,oz,w,a=((0,R,2*B,pi),(B,(R+F)/2,R-F,pi/2),(0,F,2*B,0),(-B,(R+F)/2,R-F,-pi/2))[cote]
            mur(d,ox,oz,w,ht,y=y,a=a,baies=baies,ton=col,bois=NOYER,lambris=lambris,ep=.19)
    # Fermer le joint visuel supérieur mesuré entre Pans (T+U-.21)
    # et sous-face du plafond (T+U-.152) : vide de 58 mm. Même chaux
    # et épaisseur .19, recouvrement local .005 m aux deux extrémités.
    # Cap non jouable et non collisionnel, plafond physique déjà présent.
    bot=T+U-.215;top=T+U-.147;cy=(bot+top)/2;ht=top-bot
    m=d.lot("Pans")
    for zz in (R,F):m.bloc((0,cy,zz),(2*B,ht,.19),"d8d0b6",CHAUX)
    for xx in (-B,B):m.bloc((xx,cy,(R+F)/2),(.19,ht,R-F),"d8d0b6",CHAUX)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("aab0a6","c0bbb0","9da49c","b5b9ab"),module=(.76,.66),joindre=.012)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.48,3.48,-11.05,1.62),teinte=BOISF,lames=("a89676","b09b7e","9e8d70","b7a688"),couvrir=False)
    galerie(d,adr,(3.25,-3.25,-1.44,1.48),teinte=BOISF,lames=("a89676","b09b7e","9e8d70","b7a688"),bas_sol=H,face_rue=True)
    for nom,x,lev in (("montee",-4.416,0),("descente",4.446,1),("monteeHaut",4.186,1),("descenteHaut",-4.216,2)):
        d.plan["vues"][nom][0]=x;d.plan["vues"][nom][-1]=lev
    def meuble(n,xyz,a,f,dim,station,*args):
        d.serie(n,xyz,a,f,*args);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    # Partie ouverte au public, puis l'atelier propre des gardiens.
    meuble("FontaineEssai",(-4.05,0,-3.64),0,fontaine,(2.14,1.80,2.14),("Bassin",-2.23,-3.64))
    rosace_bassin(d.lot("RosaceBassin"),-4.05,-3.64)
    meuble("BancAttenteA",(-6.43,0,-3.64),-pi/2,banc_attente,(2.21,1.43,.74),("Attente bassin",-5.51,-3.64),0)
    meuble("BancAttenteB",(1.50,0,-6.15),0,banc_attente,(2.50,1.43,.74),("Attente cour",1.50,-5.07),1)
    meuble("ComptoirGardiens",(4.05,0,-3.45),0,comptoir_dispatch,(3.70,1.65,1.41),("Registre",4.05,-1.94))
    meuble("TableTailleur",(-7.65,0,-6.50),0,table_tailleur,(3.40,1.45,1.44),("Taille",-7.65,-4.96))
    meuble("PorteJarresA",(-10.25,0,-7.60),-pi/2,porte_jarres,(3.43,2.44,1.00),("Jarres",-9.03,-7.60),0)
    meuble("PanneauOutils",(-8.20,0,-2.40),0,plaque_outils,(3.02,2.25,.42),("Outils",-8.20,-1.23))
    meuble("BancVasques",(7.43,0,-6.36),0,banc_vasques,(3.58,1.30,1.62),("Vasques",7.43,-4.82))
    meuble("PorteJarresB",(10.24,0,-4.65),pi/2,porte_jarres,(3.43,2.44,1.00),("Boissons",9.03,-4.65),1)
    meuble("LotSeaux",(7.80,0,-10.25),0,lot_seaux,(2.92,.91,1.10),("Seaux",7.80,-9.02))
    d.serie("PanneauFlancGardiens",(.42,.50,-10.120),0,panneau_flanc)
    tapis(d.lot("TapisAccueil"),0,0,-2.30,1.90,2.92,BLEU)
    # Premier étage : stock et inspection des pièces, banc de pose, archives de quartier.
    meuble("BancVasques",(-6.25,H,-6.10),0,banc_vasques,(3.58,1.30,1.62),("Essais",-6.25,-4.48))
    meuble("PorteJarresB",(-10.25,H,-6.90),-pi/2,porte_jarres,(3.43,2.44,1.00),("Cuissons",-9.03,-6.90),1)
    meuble("LotSeaux",(-8.20,H,-10.22),0,lot_seaux,(2.92,.91,1.10),("Contenants",-8.20,-8.92))
    meuble("ConsoleArchives",(5.83,H,-6.10),0,console_archives,(2.98,1.20,1.25),("Archives",5.83,-4.65))
    meuble("PorteJarresA",(10.24,H,-5.20),pi/2,porte_jarres,(3.43,2.44,1.00),("Réserve",9.03,-5.20),0)
    meuble("CoffreAtelier",(7.95,H,-10.40),0,coffre_commun,(2.04,1.05,.91),("Coffre",7.95,-9.26),1)
    meuble("PanneauOutils",(-8.20,H,-2.60),0,plaque_outils,(3.02,2.25,.42),("Nettoyage",-8.20,-1.33))
    meuble("TableInspection",(0,H,-7.10),0,table_inspection,(3.40,1.45,1.44),("Inspection",0,-5.56))
    tapis(d.lot("TapisArchives"),5.83,H,-4.75,2.29,1.45,VERT)
    # Dernier niveau collectif : plusieurs gardiens, couchages et pièces de vie cohérentes.
    meuble("LitVeilleur",(-7.05,T,-5.78),0,lit_gardien,(1.48,1.29,2.31),("Veilleur",-5.77,-5.78),0)
    meuble("LitCouple",(7.10,T,-5.78),0,lit_gardien,(2.01,1.45,2.31),("Couple",5.63,-5.78),1)
    meuble("LitReleve",(-8.90,T,-9.35),0,lit_gardien,(1.48,1.29,2.31),("Relève",-7.62,-9.35),0)
    meuble("CoffreLogis",(-10.25,T,-5.20),-pi/2,coffre_commun,(1.76,.86,.90),("Linge",-9.03,-5.20),0)
    meuble("CoffrePersonnel",(7.30,T,-3.10),0,coffre_commun,(2.04,1.05,.91),("Personnel",7.30,-1.96),1)
    meuble("BuffetRepas",(10.22,T,-9.18),pi/2,buffet_logis,(3.04,1.78,.87),("Buffet",9.03,-9.18))
    meuble("TablePartage",(0,T,-7.60),0,table_repas,(3.31,1.42,2.62),("Partage",0,-5.60))
    meuble("ConsoleRepos",(3.0,T,-4.05),0,console_archives,(2.98,1.20,1.25),("Repos",3.0,-2.68))
    meuble("ChevetVeilleur",(-7.05,T,-7.50),0,chevet_gardien,(.83,1.31,.70),("Chevet veilleur",-5.92,-7.50),0)
    meuble("ChevetCouple",(7.10,T,-7.50),0,chevet_gardien,(.83,1.31,.70),("Chevet couple",5.95,-7.50),1)
    meuble("ChevetReleve",(-8.90,T,-10.97),0,chevet_gardien,(.83,1.31,.70),("Chevet relève",-7.77,-10.97),0)
    d.serie("MemoireGardiens",(-5.76,T+.78,-12.43),0,panneau_memoire)
    d.serie("MemoireGardiens",(5.76,T+.78,-12.43),0,panneau_memoire)
    tapis(d.lot("TapisLogis"),0,T,-7.60,4.14,3.10,BLEU)
    tapis(d.lot("TapisVeilleur"),-5.98,T,-5.78,.86,2.30,VERT)
    tapis(d.lot("TapisCouple"),5.18,T,-5.78,.86,2.30,INDIGO)
    for yy,ceil,poses in ((0,H-.26,((-4.05,-3.64,1.78),(4.05,-3.45,1.45),(-7.65,-6.50,1.54),(-9.03,-7.60,1.22),(7.43,-6.36,1.50),(9.03,-4.65,1.21),(7.80,-10.25,1.20),(-8.2,-2.4,1.25),(0,-5.6,1.26))),
                             (H,T-.26,((-6.25,-6.10,1.52),(-9.03,-6.90,1.20),(5.83,-6.10,1.44),(9.03,-5.20,1.20),(-8.20,-10.22,1.2),(7.95,-10.40,1.15),(-8.2,-2.6,1.20),(0,-7.10,1.65))),
                             (T,T+U-.25,((-7.05,-5.78,1.35),(7.10,-5.78,1.36),(-8.90,-9.35,1.15),(-9.03,-5.20,1.16),(9.03,-9.18,1.35),(0,-7.60,1.60),(3.0,-4.05,1.35),(7.30,-3.10,1.15),(-7.05,-7.50,.95),(7.10,-7.50,.95),(-8.90,-10.97,.95)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.43,ceil,taille=.38,teinte="f1e2c7",niveau=e,rayon=5.1)
    # Cadrages de lecture de fonction et gros plans des familles propres à cette maison.
    for nom,pos,target,fov,level in (
        ("arrivee",(0,1.67,-1.44),(-4.05,1.12,-3.64),70,0),
        ("bassin",(-2.23,1.67,-3.64),(-4.05,.91,-3.64),64,0),
        ("attente",(-5.51,1.67,-3.64),(-6.43,.72,-3.64),60,0),
        ("bassin_detail",(-2.23,1.67,-3.64),(-4.05,1.36,-3.64),42,0),
        ("registre",(4.05,1.67,-1.94),(3.33,1.25,-3.45),62,0),
        ("registre_detail",(4.05,1.67,-1.94),(3.33,1.25,-3.45),38,0),
        ("taille",(-7.65,1.67,-4.96),(-7.65,1.18,-6.50),65,0),
        ("moulures_detail",(-7.65,1.67,-4.96),(-8.04,1.21,-6.36),39,0),
        ("jarres",(-7.90,1.67,-7.95),(-10.25,1.18,-7.60),68,0),
        ("jarre_detail",(-9.03,1.67,-7.60),(-10.25,1.57,-7.95),38,0),
        ("outils",(-8.20,1.67,-1.23),(-8.74,1.18,-2.29),75,0),
        ("vasques",(7.43,1.67,-4.82),(7.43,1.07,-6.36),68,0),
        ("seaux",(7.80,1.67,-9.02),(7.80,.52,-10.25),65,0),
        ("flanc",(.42,1.67,-8.25),(.42,1.23,-10.120),68,0),
        ("archives",(5.83,H+1.67,-4.65),(5.83,H+1.03,-6.10),69,1),
        ("essais",(-6.25,H+1.67,-4.48),(-6.25,H+1.02,-6.10),68,1),
        ("inspection",(0,H+1.67,-5.56),(-.39,H+1.19,-7.10),64,1),
        ("entretien",(-8.20,H+1.67,-1.33),(-8.74,H+1.18,-2.49),75,1),
        ("stock",(9.03,H+1.67,-5.20),(10.24,H+1.26,-5.20),65,1),
        ("reserve_seaux",(-8.20,H+1.67,-8.92),(-8.20,H+.52,-10.22),62,1),
        ("coffre",(7.95,H+1.67,-9.26),(7.95,H+.66,-10.40),61,1),
        ("logis_general",(0,T+1.67,-3.93),(0,T+.90,-7.60),78,2),
        ("veilleur",(-4.40,T+1.67,-4.95),(-7.05,T+.78,-6.10),70,2),
        ("couple",(5.00,T+1.67,-5.02),(7.10,T+.95,-6.10),72,2),
        ("releve",(-6.48,T+1.67,-8.60),(-8.90,T+.78,-9.55),70,2),
        ("linge",(-8.68,T+1.67,-5.20),(-10.25,T+.63,-5.20),62,2),
        ("personnel",(7.30,T+1.67,-1.96),(7.30,T+.65,-3.10),61,2),
        ("buffet",(8.65,T+1.67,-9.18),(10.22,T+1.15,-9.18),68,2),
        ("repos",(3.0,T+1.67,-2.68),(3.0,T+1.04,-4.05),66,2),
        ("chevet_veilleur",(-5.92,T+1.67,-7.50),(-7.22,T+1.10,-7.56),56,2),
        ("chevet_couple",(5.95,T+1.67,-7.50),(7.10,T+1.05,-7.50),56,2),
        ("souvenir",(-5.76,T+1.67,-11.05),(-5.76,T+1.38,-12.43),70,2)
    ):d.vue(nom,pos,target,fov,level)
    # Parcours continu via axe libre, stations distinctes et deux volées inverses.
    d.plan["parcours"]=[
        [0,-1.44],[-8.20,-1.23],[-2.23,-1.23],[-2.23,-3.64],[-2.23,-5.15],[-5.51,-5.15],[-5.51,-3.64],[-5.51,-5.15],[-7.65,-5.15],[-7.65,-4.96],[-7.65,-5.15],[-5.40,-5.15],[-5.40,-7.70],[-9.03,-7.70],[-9.03,-7.60],[-9.03,-8.98],[-4.416,-8.98],[-4.416,-11.05],[-3.48,-11.05],[3.48,-11.05,H],[4.446,-11.05,H],[4.446,-9.26,H],[7.95,-9.26,H],[9.03,-8.75,H],[9.03,-5.20,H],[9.03,-4.65,H],[5.83,-4.65,H],[4.186,-4.65,H],[4.186,-1.44,H],[3.25,-1.44,H],[-3.25,-1.44,T],[-4.216,-1.44,T],[-4.216,-3.82,T],[-9.03,-3.82,T],[-9.03,-5.20,T],[-9.03,-3.82,T],[-5.77,-3.82,T],[-5.77,-5.78,T],[-5.77,-7.50,T],[-5.92,-7.50,T],[-5.77,-8.24,T],[-7.62,-8.24,T],[-7.62,-9.35,T],[-7.77,-10.97,T],[-5.76,-10.97,T],[-5.76,-8.12,T],[-4.55,-7.70,T],[-4.55,-5.60,T],[0,-5.60,T],[5.63,-5.60,T],[5.63,-5.78,T],[5.63,-7.50,T],[5.95,-7.50,T],[5.63,-8.45,T],[9.03,-8.45,T],[9.03,-9.18,T],[9.03,-8.45,T],[8.65,-8.45,T],[8.65,-4.54,T],[8.65,-1.96,T],[7.30,-1.96,T],[4.0,-1.96,T],[4.0,-2.68,T],[3.0,-2.68,T],[-4.216,-2.68,T],[-4.216,-1.44,T],[-3.25,-1.44,T],[3.25,-1.44,H],[4.186,-1.44,H],[4.186,-3.94,H],[0,-3.94,H],[0,-5.56,H],[-4.00,-5.56,H],[-4.00,-4.48,H],[-6.25,-4.48,H],[-10.20,-4.48,H],[-10.20,-1.33,H],[-8.20,-1.33,H],[-10.20,-1.33,H],[-10.20,-4.48,H],[-9.03,-4.48,H],[-9.03,-6.90,H],[-9.03,-8.92,H],[-8.20,-8.92,H],[-4.0,-8.92,H],[-4.0,-8.50,H],[4.446,-8.50,H],[4.446,-11.05,H],[3.48,-11.05,H],[-3.48,-11.05],[-4.416,-11.05],[-4.416,-8.98],[.42,-8.25],[3.20,-8.25],[3.20,-5.07],[1.50,-5.07],[3.20,-5.07],[3.20,-8.25],[5.00,-8.25],[5.00,-9.02],[7.80,-9.02],[5.25,-9.02],[5.25,-4.82],[9.03,-4.65],[7.43,-4.82],[6.40,-4.82],[6.40,-1.94],[4.05,-1.94],[0,-1.44]]
    return d

def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1]);mats=preparer();piece=construire();ident=piece.plan["id"]
    try:piece.plan["id"]=1099;piece.verifier()
    finally:piece.plan["id"]=ident
    from tremies import verifier as degagement
    objets=[o.finir(mats) for o in piece.lots.values()];exemplaires(objets,piece.plan)
    print("Sondes de volée",degagement(piece.plan["volees"]),flush=True)
    SCENES[SCENE]="interieurs_001";livrer(SCENE,"interieurs_001",{CLE:objets},(0,6.1,7.0),18.0,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print("CONTACTS",json.dumps(CONTACTS,ensure_ascii=False),flush=True)
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
