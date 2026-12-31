"""E00191 - Maison des collectionneurs des sentiers. Invention non canonique."""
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
CLE="e00191";SCENE="E00191";ID=100191
H=4.184312019;U=3.228283398;B=5.48;F=-9.62;R=-.19
SEUIL=(2460.606034851,1291.221497803);DEHORS=(-.567700058,.823235473)
NOYER="514336";BOISF="b5a080";BRUN="8b7058";CUIR="806545";OR="c6a66f";OMBRE="665d51";LIN="c9c1a8";INDIGO="60777b";CREME="e2d9c6";VERT="718879";FERF="414c53";NOIR=NOYER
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


GEO_LOD=1.0

def roche(m,w=.62,l=.42,h=.18,seed=0,c=PIERRE,detail=True):
    # Bloc fermé, base d'appui plane, strates irrégulières et cassures.
    n=max(12,round(36*GEO_LOD)) if detail else 12
    rings=[]
    for j,(y,r) in enumerate(((0,.76),(.16,1.0),(.46,.93),(.77,.76),(.94,.39))):
        row=[]
        for i in range(n):
            t=tau*i/n
            k=r*(1+(.09 if detail else .035)*sin(t*3+seed*.61+j*.83)+.044*cos(t*7-seed*.43+j))
            yy=y*h+(0 if j==0 else .03*h*sin(t*5+seed+j)*sin(pi*y))
            row.append(Vector((w*.5*k*cos(t),yy,l*.5*k*sin(t))))
        rings.append(row)
    for j in range(len(rings)-1):
        for i in range(n):
            c1=melange(c,.91+.11*sin(i*.88+seed+j*.70)+.06*cos(j*2.7))
            m.face([rings[j][i],rings[j+1][i],rings[j+1][(i+1)%n],rings[j][(i+1)%n]],c1,GRÈS)
    centre=Vector((.037*w,h,-.041*l))
    for i in range(n):m.face([rings[-1][i],centre,rings[-1][(i+1)%n]],melange(c,.95+.08*sin(i*.87+seed)),GRÈS)
    m.face(rings[0],melange(c,.86),GRÈS)

def cristal(m,p,h=.25,r=.055,axis=(0,1,0),c="789ca9",detail=True,seed=0):
    # Forme irrégulière fermée, sommet relatif aux dimensions. Aucun
    # sommet absolu, ni aiguille de la taille de l'intérieur.
    ax=Vector(axis).normalized();a=ax.cross(Vector((1,0,0))).normalized()
    if a.length<.05:a=ax.cross(Vector((0,0,1))).normalized()
    b=ax.cross(a).normalized();p=Vector(p)
    n=6
    rings=[]
    for j,(z,k) in enumerate(((0,.79),(.15,1),(.72,.95),(1,1.0)) if detail else ((0,.79),(1,1))):
        row=[]
        for i in range(n):
            t=i*tau/n+seed*.37
            scale=k*(1+.07*sin(i*2.3+seed))
            row.append(p+ax*(h*z)+a*(r*scale*cos(t))+b*(r*scale*sin(t)))
        rings.append(row)
    for j in range(len(rings)-1):
        for i in range(n):
            col=melange(c,.88+.17*sin(i*1.6+seed)+.04*j)
            m.face([rings[j][i],rings[j][(i+1)%n],rings[j+1][(i+1)%n],rings[j+1][i]],col,ÉMAIL)
    tip=p+ax*(h+r*.72)+a*(r*.10*sin(seed))+b*(r*.07*cos(seed))
    for i in range(n):m.face([rings[-1][i],rings[-1][(i+1)%n],tip],melange(c,1.0+.12*cos(i*1.6+seed)),ÉMAIL)
    m.face(list(reversed(rings[0])),melange(c,.74),GRÈS)

def mineral(m,seed=0,detail=True):
    w=.68+.04*(seed%3);l=.53+.035*(seed%2);h=.21
    debut=len(m.sommets);nf=len(m.faces)
    roche(m,w,l,h,seed,"716f68",detail)
    roche_bvh=BVHTree.FromPolygons(m.sommets[debut:],[tuple(i-debut for i in f) for f in m.faces[nf:]],all_triangles=False)
    def surface(x,z):
        p=Vector((x,0,z))
        if m.base:p=m._orienter(p)+m.base[2]
        loc,_,_,_=roche_bvh.ray_cast(Vector((p.x,-p.z,p.y+.5)),Vector((0,0,-1)),1.0)
        return None if loc is None else float(loc.z-p.y)
    # Chaque cristal émerge d'une roche porteuse (pas de pierre flottante).
    colors=("829bad","a8c6ba","b3a5cc","afc3c4")
    for j,(x,z) in enumerate(((-.19,-.12),(-.07,-.09),(.12,-.11),(-.12,.08),(.10,.09),(.20,.01),(.01,.15))):
        k=seed+j*1.1;r=.052+.014*(sin(k)+1);height=.13+.115*(sin(k*1.2)+1)
        level=surface(x,z)
        assert level is not None
        with m.repere(x,max(.01,level-.045),z):
            cristal(m,(0,0,0),height,r,(.24*sin(k),1,.25*cos(k)),colors[(seed+j)%4],detail,seed+j)
    # Petits grains naturels fixés dans la matrice.
    if detail:
        for i in range(12):
            t=i*tau/12+seed*.48
            x=.28*cos(t);z=.22*sin(t)
            level=surface(x,z)
            for _ in range(8):
                if level is not None:break
                x*=.90;z*=.90;level=surface(x,z)
            assert level is not None
            y=level+.010
            ell(m,(x,y,z),(.031,.023,.024),colors[(seed+i)%4],GRÈS,n=14,k=8,seed=i)

def plaque(m,w=.66,l=.55,h=.114,seed=0,c="9c927a"):
    # Plaque fracturée, partie supérieure utilisable pour relief fossilisé.
    n=max(12,round(30*GEO_LOD));rings=[]
    for j,(y,r) in enumerate(((0,.84),(.025,1.0),(h-.022,.97),(h,.84))):
        row=[]
        for i in range(n):
            t=tau*i/n
            k=r*(1+.07*sin(3*t+seed)+.045*cos(7*t+seed))
            row.append(Vector((w*.5*k*cos(t),y,l*.5*k*sin(t))))
        rings.append(row)
    for j in range(3):
        for i in range(n):m.face([rings[j][i],rings[j+1][i],rings[j+1][(i+1)%n],rings[j][(i+1)%n]],melange(c,.90+.11*sin(i*.61+j)),GRÈS)
    for i in range(n):m.face([rings[-1][i],Vector((0,h,0)),rings[-1][(i+1)%n]],melange(c,.98+.04*sin(i*.7+seed)),GRÈS)
    m.face(rings[0],melange(c,.87),GRÈS)

def ammonite(m,k=0,detail=True):
    # Coquille spirale minéralisée en relief, sutures et côtes volumétriques.
    # Géométrie autonome inventée, aucune source visuelle externe.
    h=.114;plaque(m,.75,.66,h,k,"9b927c")
    n=max(60,round(144*GEO_LOD)) if detail else 44
    pts=[];ray=[]
    for i in range(n+1):
        u=i/n;t=4.72*pi*u+.30*k;r=.244*(1-u)**1.17+.025
        base=.011+.043*(1-u)**.70
        y=h+base*.49
        pts.append(Vector((r*cos(t),y,r*sin(t))))
        rib=(1+.16*cos(t*13.0)) if detail else 1.0
        ray.append(base*rib)
    m.courbe(pts,ray,"bea980",GRÈS,16 if detail else 10,lisser=True)
    if detail:
        # Accent de sutures, petites côtes sur l'arrondi déjà modélisé.
        for i in range(8,n-9,max(3,round(6*GEO_LOD))):
            p=pts[i];dir=(pts[i+1]-pts[i-1]).normalized();u=dir.cross(Vector((0,1,0))).normalized();v=Vector((0,1,0))
            r=ray[i]*1.005
            arc=[p+r*(cos(tau*j/24)*u+sin(tau*j/24)*v) for j in range(13)]
            m.courbe(arc,.0035,"998b72",GRÈS,6,lisser=True)
    # Trois inclusions de sédiments, sans recouvrir toute l'empreinte.
    for j,(x,z) in enumerate(((-.27,-.18),(.22,.19),(.17,-.22))):
        ell(m,(x,h-.004,z),(.032,.016,.026),melange("c4b8a0",.94+.08*sin(j)),GRÈS,n=16,k=8)

def coquille(m,k=0,detail=True):
    # Bivalve en éventail : charnière et rayures en volume, section fermée.
    h=.105;plaque(m,.68,.59,h,k,"777f7b")
    n=max(30,round(72*GEO_LOD)) if detail else 24;nr=12 if detail else 6
    spread=pi*.70;r=.255
    def pt(i,j,arri=False):
        u=i/nr;a=-spread*.5+spread*j/n
        rr=r*u*(1+.035*sin(a*22)*u*u)
        x=rr*sin(a);z=-.117+rr*cos(a)
        y=h+.008+.062*sin(pi*u*.72)+.014*(.5+.5*cos(a*26))*u
        if arri:y=h-.003
        return Vector((x,y,z))
    for side in (False,True):
        for j in range(n):
            m.face([pt(0,j,side),pt(1,j+1,side),pt(1,j,side)] if side else [pt(0,j,side),pt(1,j,side),pt(1,j+1,side)],"d0c0a3",GRÈS)
            for i in range(1,nr):
                ids=((i,j),(i+1,j),(i+1,j+1),(i,j+1))
                if side:ids=tuple(reversed(ids))
                m.face([pt(*a,side) for a in ids],melange("d0c0a3",.91+.09*cos(j*.79)),GRÈS)
        for i in range(nr):
            for j in (0,n):
                a=pt(i,j);b=pt(i+1,j)
                # sides only once, not repeated in each face layer.
                if not side:m.face([a,b,pt(i+1,j,True),pt(i,j,True)],"b2a488",GRÈS)
    for j in range(n):m.face([pt(nr,j),pt(nr,j+1),pt(nr,j+1,True),pt(nr,j,True)],"b2aa90",GRÈS)
    m.courbe([pt(nr,j)+Vector((0,.003,0)) for j in range(n+1)],.006,"d9cdb1",GRÈS,9,lisser=True)
    if detail:
        for j in range(1,n,4):
            m.courbe([pt(i,j)+Vector((0,.004,0)) for i in range(1,nr)],.0037,melange("d8c8a9",.93+.055*cos(j)),GRÈS,6,lisser=True)
    ell(m,(0,h+.016,-.126),(.050,.021,.036),"a58f6e",GRÈS,n=20,k=10)

def empreinte(m,seed=0,detail=True):
    # Relief d'une végétation imaginaire dans une plaque de schiste.
    h=.103;plaque(m,.60,.67,h,seed,"656f6a")
    pts=[(.03*sin(i*.21),h+.011,-.245+i*.024) for i in range(21)]
    m.courbe(pts,[.013*(1-i/30) for i in range(len(pts))],"a4a98d",GRÈS,10,lisser=True)
    for j in range(2,20,2):
        x,y,z=pts[j];q=.11*(1-j/25)+.02
        for sign in (-1,1):
            t=(x+sign*q,y+.007,z+.04)
            m.courbe([(x,y,z),(x+sign*q*.45,y+.008,z+.018),t],.007,"b4b195",GRÈS,8,lisser=True)
            for i in range(1,4):
                u=i/5;a=(x+sign*q*u,y+.006,z+.04*u)
                m.courbe([a,(a[0]+sign*.024*(1-u),a[1]+.005,a[2]+.025)],.0035,"b2ae91",GRÈS,6,lisser=True)

def vitrine_geo(m):
    # Établi de présentation bas, tiroirs à grands compartiments, trois
    # spécimens de silhouettes distinctes placés à la hauteur effective du plateau.
    for x in (-1.10,1.10):
        for z in (-.43,.43):
            m.taille_douce((x,.45,z),(.18,.90,.18),NOYER,BOIS,k=1,coupe=.033)
            m.disque(x,.70,z+.10,.021,OR,LAITON,14,.008)
    planche(m,(0,.97,0),2.52,1.20,.14)
    for s in (-1,1):
        m.taille_douce((s*.61,.67,.40),(1.15,.42,.18),BRUN,BOIS,k=0,coupe=.030)
        m.taille_douce((s*.61,.67,.501),(.99,.31,.045),VERT,BOIS,k=0,coupe=.024)
        m.courbe([(s*.61-.145,.68,.526),(s*.61-.11,.63,.567),(s*.61+.11,.63,.567),(s*.61+.145,.68,.526)],.020,OR,LAITON,12,lisser=True)
    pose_sur(m,-.80,1.04,-.05,-.08,mineral,(1,True),1.04)
    pose_sur(m,0,1.04,.015,.15,ammonite,(0,True),1.04)
    pose_sur(m,.80,1.04,-.06,-.12,coquille,(1,True),1.04)
    # Plaquettes de provenance fictives, sans mention canonique.
    for x in (-.80,0,.80):
        m.taille_douce((x,1.075,.46),(.37,.07,.17),NOYER,BOIS,k=0,coupe=.013)
        for i in range(2):m.poutre((x-.12,1.113,.42+i*.07),(x+.12-.02*i,1.113,.42+i*.07),.007,CREME,BOIS)

def specimen_secondaire(m,f,*args):
    global GEO_LOD
    prev=GEO_LOD;GEO_LOD=.70
    try:f(m,*args)
    finally:GEO_LOD=prev

def armoire_geo(m):
    for x in (-1.10,1.10):m.taille_douce((x,1.225,0),(.18,2.45,.76),NOYER,BOIS,k=1,coupe=.029)
    m.bloc((0,1.22,-.36),(2.18,2.44,.065),VERT,BOIS)
    for y in (.22,.98,1.70,2.42):planche(m,(0,y,0),2.37,.82,.10)
    for i,x in enumerate((-.78,0,.78)):
        pose_sur(m,x,.27,0,.09*i,specimen_secondaire,(mineral,i,True),.27,.93)
        f=(ammonite,coquille,empreinte)[i]
        pose_sur(m,x,1.03,0,.17*i,specimen_secondaire,(f,i,True),1.03,1.65)
        # Bacs de classement compartimentés, supports de disques.
        m.taille_douce((x,1.82,0),(.65,.14,.63),BRUN,BOIS,k=0,coupe=.024)
        for dx in (-.23,0,.23):m.taille_douce((x+dx,1.90,0),(.035,.12,.48),NOYER,BOIS,k=2,coupe=.010)
        for j,dx in enumerate((-.15,.15)):
            with m.repere(x+dx,1.89,0):roche(m,.21,.36,.15,i+j,"948b76",True)
    m.taille_douce((0,2.50,0),(2.45,.15,.87),NOYER,BOIS,k=0,coupe=.038)

def plan_carnet(m):
    for x in (-1.09,1.09):
        for z in (-.40,.40):m.taille_douce((x,.46,z),(.17,.92,.17),NOYER,BOIS,k=1,coupe=.028)
    planche(m,(0,.99,0),2.47,1.10,.14)
    m.taille_douce((0,.52,-.39),(2.22,.68,.16),BRUN,BOIS,k=0,coupe=.035)
    for x in (-.78,0,.78):
        m.taille_douce((x,.53,-.278),(.68,.53,.043),VERT,BOIS,k=1,coupe=.026)
        m.disque(x,.53,-.247,.039,OR,LAITON,18,.018)
    # Journal de terrain ouvert et deux fossiles distincts à inspecter.
    for s in (-1,1):
        m.taille_douce((-.30+s*.25,1.095,-.025),(.47,.070,.69),CREME,BOIS,k=1,coupe=.016)
        for j in range(11):m.poutre((-.30+s*.25-.188,1.132,-.30+j*.051),(-.30+s*.25+.18-(j%3)*.016,1.132,-.30+j*.051),.006,BRUN,BOIS)
    pose_sur(m,.68,1.06,-.06,0,empreinte,(1,True),1.06)
    m.courbe([(-.30,1.142,-.28),(-.28,1.143,-.05),(-.26,1.139,.30),(-.24,1.06,.40)],.010,ROUGE,ÉTOFFE,9,lisser=True)
    # Petit outil de brossage et échelle décorative, pas de mécanique.
    m.poutre((-.90,1.08,.40),(-.43,1.08,.40),.018,NOYER,BOIS)
    for i in range(12):m.poutre((-.40,1.075,.35+i*.009),(-.31,1.07,.35+i*.009),.004,LIN,BOIS)

def sac_terrain(m,w=.52,h=.72,l=.32,c=CUIR,seed=0):
    # Volume souple à bords arrondis, cuir cousu, fermoirs et sangles ancrées.
    ell(m,(0,h*.48,0),(w*.48,h*.48,l*.48),c,BOIS,n=32,k=18,seed=seed)
    m.taille_douce((0,h*.68,l*.42),(w*.84,h*.26,.08),BRUN,BOIS,k=0,coupe=.028)
    for s in (-1,1):
        x=s*w*.27
        m.courbe([(x,h*.86,-l*.18),(x,h*.94,.0),(x,h*.77,l*.46),(x,h*.42,l*.49)],.032,NOYER,BOIS,11,lisser=True)
        m.taille_douce((x,h*.53,l*.53),(.092,.10,.043),OR,LAITON,k=1,coupe=.013)
        m.taille_douce((x,h*.53,l*.558),(.048,.055,.022),NOYER,BOIS,k=1,coupe=.008)
        m.courbe([(x,h*.47,-l*.43),(x,h*.18,-l*.52),(x,h*.15,-l*.61),(x,h*.46,-l*.60),(x,h*.83,-l*.23)],.029,BRUN,BOIS,10,lisser=True)
    for i in range(13):m.poutre((-w*.37+i*w*.74/12,h*.58,l*.47),(-w*.37+i*w*.74/12+.013,h*.58,l*.47),.003,LIN,ÉTOFFE)

def rayonnage_terrain(m):
    for x in (-1.07,1.07):m.taille_douce((x,1.12,0),(.15,2.24,.75),NOYER,BOIS,k=1,coupe=.026)
    m.bloc((0,1.12,-.34),(2.11,2.24,.06),VERT,BOIS)
    for y in (.20,.96,1.76,2.24):planche(m,(0,y,0),2.30,.83,.10)
    pose_sur(m,-.60,.25,0,-.14,sac_terrain,(.54,.63,.34,CUIR,2),.25,.91)
    pose_sur(m,.58,.25,0,.14,sac_terrain,(.57,.60,.37,"8f795e",3),.25,.91)
    # Boîtes de terrain et échantillons encapsulés.
    for i,x in enumerate((-.70,0,.70)):
        m.taille_douce((x,1.18,0),(.62,.34,.65),BRUN,BOIS,k=0,coupe=.027)
        m.taille_douce((x,1.18,.34),(.51,.25,.04),INDIGO,BOIS,k=0,coupe=.018)
        m.disque(x,1.18,.367,.037,OR,LAITON,18,.013)
        with m.repere(x,1.81,0):roche(m,.51,.46,.25,i,"9b9180",True)

def panneau_terrains(m):
    m.taille_douce((0,.43,0),(1.72,.86,.075),NOYER,BOIS,k=0,coupe=.028)
    for x in (-.69,.69):m.bloc((x,.28,-.095),(.13,.22,.14),NOYER,BOIS)
    # Les trois formes sont retenues par petites fixations, pas des blocs suspendus.
    for i,x in enumerate((-.55,0,.55)):
        m.taille_douce((x,.40,.061),(.39,.48,.055),BRUN,BOIS,k=1,coupe=.021)
        m.disque(x,.45,.095,.13,("a4aa98","a09c91","af987c")[i],GRÈS,36,.028)
        for s in (-1,1):m.poutre((x+s*.065,.56,.11),(x+s*.10,.31,.11),.014,OR,LAITON)

def lit_chercheurs(m):
    # Lit bas double à croisillons de menuiserie, coffre inférieur
    # distinct du modèle des loupes et du théâtre.
    for x in (-.88,.88):
        for z in (-1.10,1.10):
            m.taille_douce((x,.27,z),(.15,.54,.15),NOYER,BOIS,k=1,coupe=.025)
            m.taille_douce((x,.065,z),(.18,.13,.18),BOISF,BOIS,k=1,coupe=.025)
    for s in (-1,1):
        m.taille_douce((s*.88,.37,0),(.17,.28,2.14),NOYER,BOIS,k=2,coupe=.029)
    planche(m,(0,.42,0),1.88,2.17,.13)
    m.taille_douce((0,.565,0),(1.69,.23,2.06),LIN,ÉTOFFE,k=2,coupe=.082)
    # Couverture de voyage à bandes et ourlet, ajustée sur le matelas.
    nx=40;nz=32
    def pt(i,j):
        u=i/nx;v=j/nz;x=(u-.5)*1.86;z=.125+(v-.5)*1.63
        dr=.108*max(0,1-min(u,1-u)/.15)**2
        y=.722-dr+.012*sin(7*pi*u+.3*sin(tau*v))*sin(pi*u)*sin(pi*v)
        return Vector((x,y,z))
    for i in range(nx):
        for j in range(nz):
            ids=((i,j),(i,j+1),(i+1,j+1),(i+1,j))
            poly=[pt(*a) for a in ids]
            if (poly[1]-poly[0]).cross(poly[2]-poly[0]).y<0:ids=tuple(reversed(ids));poly.reverse()
            norms=[]
            for a,b in ids:
                du=pt(min(nx,a+1),b)-pt(max(0,a-1),b);dv=pt(a,min(nz,b+1))-pt(a,max(0,b-1))
                n=dv.cross(du).normalized();norms.append(n if n.y>0 else -n)
            m.face(poly,VERT if j%13<10 else FUMEE,ÉTOFFE,normales=norms)
    contour=[(i,0) for i in range(nx+1)]+[(nx,j) for j in range(1,nz+1)]+[(i,nz) for i in range(nx-1,-1,-1)]+[(0,j) for j in range(nz-1,0,-1)]
    for i,a in enumerate(contour):
        b=contour[(i+1)%len(contour)];p,q=pt(*a),pt(*b)
        m.face([p,q,q-Vector((0,.032,0)),p-Vector((0,.032,0))],VERT,ÉTOFFE)
    for i in (4,9,14,19,24,29,34):
        m.courbe([pt(i,j)+Vector((0,.003,0)) for j in range(1,nz)],.004,OR,ÉTOFFE,6,lisser=True)
    for i,x in enumerate((-.42,.42)):
        ell(m,(x,.765,-.62),(.36,.09,.26),CREME,ÉTOFFE,n=40,k=20,seed=i)
        m.courbe([(x+.343*cos(i*tau/44),.765,-.62+.244*sin(i*tau/44)) for i in range(45)],.009,OR,ÉTOFFE,8,cap=False,lisser=True)
    for s in (-1,1):
        m.taille_douce((s*.88,1.00,-1.08),(.20,.99,.18),NOYER,BOIS,k=1,coupe=.032)
        ell(m,(s*.88,1.52,-1.08),(.099,.094,.099),BOISF,BOIS,n=20,k=12)
        m.taille_douce((s*.88,1.24,-1.08),(.25,.16,.22),BRUN,BOIS,k=1,coupe=.027)
    m.taille_douce((0,1.34,-1.08),(1.76,.18,.16),BOISF,BOIS,k=0,coupe=.033)
    m.taille_douce((0,.85,-1.08),(1.76,.13,.15),NOYER,BOIS,k=0,coupe=.028)
    for x in (-.58,0,.58):
        m.poutre((x-.26,.91,-1.08),(x+.26,1.25,-1.08),.065,BRUN,BOIS)
        m.poutre((x+.26,.91,-1.07),(x-.26,1.25,-1.07),.065,BRUN,BOIS)
        m.disque(x,1.08,-.998,.030,OR,LAITON,14,.014)

def carnet_prive(m,chevet=False):
    # Deux usages privés, mêmes gabarits de base mais matières et traces différentes.
    w,l=(.22,.29) if chevet else (.27,.29)
    t=.052 if chevet else .048
    cover=INDIGO if chevet else CUIR
    m.taille_douce((0,.007,0),(w,.014,l),cover,BOIS,k=0,coupe=.008)
    m.taille_douce((.008,.014+t/2,0),(w-.034,t,l-.025),CREME,BOIS,k=0,coupe=.009)
    for i in range(5):
        y=.019+i*t/5
        m.bloc((w*.5-.007,y,0),(.002,.002,l-.039),melange(LIN,.86+.04*cos(i)),BOIS)
        m.bloc((.008,y,l*.5-.011),(w-.048,.002,.003),melange(LIN,.88+.04*sin(i)),BOIS)
    m.taille_douce((0,.014+t+.007,0),(w,.014,l),cover,BOIS,k=0,coupe=.009)
    m.taille_douce((-w*.5+.011,.014+t/2,0),(.031,.014+t+.014,l),melange(cover,.78),BOIS,k=2,coupe=.010)
    for z in (-l*.32,l*.32):
        m.bloc((-w*.5+.019,.014+t+.014,z),(.032,.002,.007),OR,LAITON)
    if chevet:
        # Carnet de souvenirs : nervures d'une feuille gravée, marque de terrain.
        y=.014+t+.015
        m.courbe([(-.006,y,-.089),(.002,y,-.039),(.007,y,.008),(.014,y,.066)],.0024,OR,LAITON,7,lisser=True)
        for i in range(3):
            z=-.051+i*.035;x=.003+i*.004
            for a in (-1,1):m.courbe([(x,y,z),(x+a*.028,y,z+.025),(x+a*.046,y,z+.052)],.0021,OR,LAITON,7,lisser=True)
        m.bloc((.039,.021,l*.5+.010),(.019,.007,.039),"aa6754",ÉTOFFE)
    else:
        # Carnet domestique à courroie et agrafe de laiton sur chant droit.
        m.bloc((w*.5-.042,.014+t+.017,0),(.084,.009,.040),"9d8160",BOIS)
        m.bloc((w*.5-.001,.014+t/2+.011,0),(.007,t+.020,.040),"9d8160",BOIS)
        for z in (-.014,.014):m.bloc((w*.5-.041,.014+t+.023,z),(.027,.004,.004),OR,LAITON)
        m.bloc((w*.5-.054,.014+t+.023,0),(.004,.004,.030),OR,LAITON)
        m.bloc((w*.5-.028,.014+t+.023,0),(.004,.004,.030),OR,LAITON)

def repas_naturalistes(m,x,second=False):
    # Surface convexe au fond du bol, sous lèvre : morceaux dans bouillon, non opaques sur le rebord.
    c="b78e58" if not second else "6f8964"
    ell(m,(x,.996,-.04),(.101,.032,.101),c,GRÈS,n=32,k=16)
    for j in range(6):
        a=j*tau/6+(.22 if second else 0);r=.047+.012*sin(j*2.7)
        xx=x+r*cos(a);zz=-.04+r*sin(a)
        top=.996+.032*sqrt(max(0,1-(r/.101)**2))
        ell(m,(xx,top-.006,zz),(.016,.011,.014),('c8ab66','b47752','ded1a0')[j%3],GRÈS,n=18,k=10)
    for j in range(3):
        a=j*tau/3+1.4;r=.026;xx=x+r*cos(a);zz=-.04+r*sin(a)
        top=.996+.032*sqrt(1-(r/.101)**2)
        m.taille_douce((xx,top+.001,zz),(.023,.007,.009),"6a8056",GRÈS,k=0,coupe=.002)
def table_repas(m):
    # Table à plateau irrégulier et deux chaises distinctes, usage du soir.
    for x in (-.61,.61):
        m.taille_douce((x,.42,0),(.19,.84,.83),NOYER,BOIS,k=1,coupe=.028)
        m.taille_douce((x,.075,0),(.24,.15,1.03),BOISF,BOIS,k=2,coupe=.028)
    planche(m,(0,.88,0),1.49,1.03,.13)
    for s in (-1,1):
        z=s*.86
        for x in (-.28,.28):
            for dz in (-.21,.21):m.taille_douce((x,.22,z+dz),(.10,.44,.10),NOYER,BOIS,k=1,coupe=.020)
        m.taille_douce((0,.46,z),(.69,.10,.53),BRUN,BOIS,k=0,coupe=.033)
        ell(m,(0,.552,z),(.32,.048,.22),INDIGO if s<0 else VERT,ÉTOFFE,n=32,k=18)
    # Bol creux et jarre à anse, carnet de soirée.
    for x in (-.30,.30):
        tour(m,(x,.945,-.04),[(0,.08),(.014,.095),(.055,.14),(.115,.16),(.12,.148),(.104,.134),(.036,.073),(.023,.069)],"b9ad91",GRÈS,40,boucher=True,nuance=.025)
    tour(m,(.27,.945,.34),[(0,.064),(.02,.07),(.10,.104),(.21,.089),(.27,.055),(.32,.066),(.32,.05),(.26,.044),(.07,.063),(.02,.058)],"889f94",GRÈS,40,boucher=True,nuance=.025)
    m.courbe([(.35,1.19,.34),(.43,1.18,.34),(.44,1.08,.34),(.36,1.02,.34)],.024,"889f94",GRÈS,14,lisser=True)
    pose_sur(m,-.30,.945,.30,0,carnet_prive,(False,),.945)
    for x,second in ((-.30,False),(.30,True)):repas_naturalistes(m,x,second)
    m.courbe([(0,.957,-.32),(.002,.956,-.25),(.004,.957,-.15)],.009,BOISF,BOIS,10,lisser=True)
    ell(m,(.004,.956,-.119),(.029,.011,.045),BOISF,BOIS,n=20,k=12)

def coffre_expedition(m):
    for x in (-.57,.57):
        for z in (-.29,.29):m.taille_douce((x,.065,z),(.14,.13,.14),NOYER,BOIS,k=1,coupe=.018)
    m.taille_douce((0,.44,0),(1.37,.64,.76),CUIR,BOIS,k=0,coupe=.036)
    # Couvercle à profil bombé et ferrures rivetées.
    for i in range(9):
        z=-.34+i*.085;y=.774+.17*sqrt(max(0,1-(z/.43)**2))
        m.taille_douce((0,y,z),(1.42,.080,.082),melange(BOISF,.91+.08*sin(i)),BOIS,k=0,coupe=.011)
    for s in (-1,1):
        m.taille_douce((s*.43,.46,.399),(.16,.62,.042),NOYER,BOIS,k=1,coupe=.022)
        for y in (.22,.73):m.disque(s*.43,y,.425,.020,OR,LAITON,12,.009)
        m.courbe([(s*.43,y,z+.055) for z,y in ((-.36,.81),(-.21,.92),(0,.95),(.21,.92),(.36,.81))],.027,NOYER,BOIS,10,lisser=True)
    m.taille_douce((0,.76,.411),(.22,.24,.055),OR,BOIS,k=1,coupe=.026)
    m.courbe([(-.085,.72,.44),(-.076,.65,.49),(0,.62,.51),(.076,.65,.49),(.085,.72,.44)],.023,OR,LAITON,12,lisser=True)

def console_repos(m):
    # Banque basse de repos, tiroirs et trois coussins avec couture.
    for x in (-.85,.85):
        for z in (-.30,.30):m.taille_douce((x,.23,z),(.13,.46,.13),NOYER,BOIS,k=1,coupe=.022)
    m.taille_douce((0,.46,0),(1.94,.34,.77),BRUN,BOIS,k=0,coupe=.032)
    for x in (-.61,0,.61):
        m.taille_douce((x,.47,.40),(.56,.23,.043),VERT,BOIS,k=0,coupe=.018)
        m.disque(x,.47,.426,.031,OR,LAITON,16,.014)
        ell(m,(x,.684,.0),(.28,.067,.31),INDIGO,ÉTOFFE,n=36,k=18)
        m.courbe([(x+.271*cos(i*tau/42),.684,.295*sin(i*tau/42)) for i in range(43)],.009,OR,ÉTOFFE,8,cap=False,lisser=True)
    for s in (-1,1):
        m.taille_douce((s*.95,.80,0),(.16,.69,.14),NOYER,BOIS,k=1,coupe=.027)
        m.taille_douce((s*.95,1.02,0),(.22,.11,.73),BOISF,BOIS,k=2,coupe=.028)

def chevet(m):
    for x in (-.30,.30):
        for z in (-.23,.23):m.taille_douce((x,.31,z),(.12,.62,.12),NOYER,BOIS,k=1,coupe=.025)
    m.taille_douce((0,.50,0),(.72,.35,.60),BRUN,BOIS,k=0,coupe=.030)
    m.taille_douce((0,.50,.317),(.61,.26,.040),VERT,BOIS,k=1,coupe=.019)
    m.disque(0,.50,.348,.039,OR,LAITON,18,.012)
    planche(m,(0,.71,0),.78,.65,.09)
    m.fut((-.19,.755,-.08),(-.19,.79,-.08),.102,.071,OR,LAITON,26)
    m.fut((-.19,.79,-.08),(-.19,1.00,-.08),.028,.028,NOYER,BOIS,20)
    ell(m,(-.19,1.10,-.08),(.113,.12,.113),"f3d9b2",VITRE,n=32,k=18)
    m.fut((-.19,1.21,-.08),(-.19,1.25,-.08),.10,.049,OR,LAITON,24)
    pose_sur(m,.19,.755,.08,0,carnet_prive,(True,),.755)

def tapis(m,x,y,z,w,l,colour=VERT):
    m.bloc((x,y+.018,z),(w,.036,l),colour,ÉTOFFE)
    for s in (-1,1):
        m.bloc((x+s*(w*.5-.07),y+.039,z),(.035,.013,l-.12),OR,ÉTOFFE)
        m.bloc((x,y+.039,z+s*(l*.5-.07)),(w-.12,.013,.035),OR,ÉTOFFE)
        n=max(1,int(w/.11))
        for i in range(n):
            xx=x+(i+.5-n/2)*w/n
            m.poutre((xx,y+.019,z+s*l*.5),(xx+.009*sin(i),y+.013,z+s*(l*.5+.09)),.010,LIN,ÉTOFFE)
    for i in range(9):
        x1=x+(i-4)*w/11
        m.bloc((x1,y+.041,z),(w/26,.008,l*.42),melange(colour,.89+.07*sin(i)),ÉTOFFE)

def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c4c9ba",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"b0bcb2",VITRE)

class BaieSentiers(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)

def construire():
    d=Interieur(ID,"Maison des collectionneurs des sentiers","Porte des collectionneurs",SEUIL,DEHORS,ambiance="boutique",recul=1.44)
    d.plan.update(superpose=True,court="Sentiers",largeur_entree=1.08,largeur_sortie=1.08,portee=2.70,accueil=1.31,
                    eclairage={"fond":"afb7b0","ambiant":"e2d4bd","energie":.27,"brume":"b8bab1","densite":.002,"lueur":.32})
    sx=.686111127;sy=1.038033247;sz=.961206889
    # Cite10 : largeur locale 16.64, 5 travées frontales, 4 arrière, 2 pignon.
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"cfccba",.78),(1,H,U-.19,"d1c6b0",.72)):
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,1.550611148,2.846287163,ferme=True,couleur=NOYER,modele="PorteSentiers"));continue
                typ="clos" if (i+10*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieSentiers(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*sy,(1.376 if niveau else 1.481)*sy,typ,f"Sentiers{niveau}{int(j%2)}"+typ.title(),VERT))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,11.416889158,sx),ton=col,lambris=lambris,bois=NOYER)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,11.416889158,sx),ton=col,lambris=lambris,bois=NOYER)
        for side,j in ((-1,3),(1,1)):mur(d,side*B,(F+R)/2,R-F,ht,y=y,a=side*pi/2,baies=baies(j,2,9.842758541,sz),ton=col,lambris=lambris,bois=NOYER)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("a7a69a","afad9e","979c94","b6b0a1"),module=(.74,.64),joindre=.011)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.48,3.48,-7.95,1.52),teinte=BOISF,lames=("a89b81","b3a68e","a5967b","ac9f87"))
    d.plan["vues"]["montee"][0]=-4.416;d.plan["vues"]["descente"][0]=4.446
    def meuble(n,xyz,a,f,dim,station,*args):
        d.serie(n,xyz,a,f,*args);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("VitrineSentiers",(-2.87,0,-2.61),-pi/2,vitrine_geo,(2.57,1.70,1.22),("Minéraux",-1.38,-2.61))
    meuble("ArmoireSentiers",(-4.52,0,-5.27),-pi/2,armoire_geo,(2.46,2.60,.89),("Collection",-3.30,-5.27))
    meuble("TableCarnet",(2.87,0,-2.87),pi/2,plan_carnet,(2.50,1.27,1.13),("Journal",1.48,-2.87))
    meuble("RayonnageTerrain",(4.52,0,-5.49),pi/2,rayonnage_terrain,(2.32,2.27,.84),("Expéditions",3.28,-5.49))
    d.serie("PanneauTerrains",(.42,.60,-7.055),0,panneau_terrains)
    tapis(d.lot("TapisCollecte"),0,0,-1.60,1.73,2.23,INDIGO)
    meuble("LitChercheurs",(-3.30,H,-4.58),0,lit_chercheurs,(1.94,1.64,2.26),("Logis",-1.86,-4.58))
    meuble("CoffreExpedition",(-4.55,H,-2.21),-pi/2,coffre_expedition,(1.45,1.02,.86),("Linge",-3.28,-2.21))
    meuble("ChevetSentiers",(-4.73,H,-6.14),0,chevet,(.81,1.25,.67),("Chevet",-3.57,-6.14))
    meuble("TableRepas",(2.83,H,-3.18),0,table_repas,(1.53,1.36,2.31),("Repas",2.83,-1.57))
    meuble("ArmoireSentiers",(4.49,H,-5.08),pi/2,armoire_geo,(2.46,2.60,.89),("Souvenirs",3.16,-5.08))
    meuble("ConsoleRepos",(.50,H,-6.10),0,console_repos,(2.12,1.12,.80),("Repos",.50,-4.90))
    tapis(d.lot("TapisRepos"),-.35,H,-3.82,1.68,2.51,VERT)
    for y,ceil,poses in ((0,H-.26,((-2.87,-2.61,1.62),(-3.30,-5.27,1.34),(2.87,-2.87,1.48),(3.28,-5.49,1.24),(0,-4.4,1.12))),(H,H+U-.25,((-3.30,-4.58,1.25),(-3.28,-2.21,1.11),(2.83,-3.18,1.45),(3.16,-5.08,1.32),(.50,-6.10,1.32)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.43,ceil,taille=.36,teinte="f3dfc5",niveau=e,rayon=4.5)
    for nom,pos,target,fov,level in (
        ("arrivee",(0,1.67,-1.31),(-2.92,1.38,-1.81),67,0),
        ("mineraux",(-1.38,1.67,-2.61),(-2.855,1.22,-2.61),62,0),
        ("cristaux_detail",(-1.38,1.67,-2.61),(-2.92,1.34,-1.81),39,0),
        ("ammonite_detail",(-1.38,1.67,-2.61),(-2.855,1.20,-2.61),38,0),
        ("coquille_detail",(-1.38,1.67,-2.61),(-2.93,1.20,-3.41),38,0),
        ("collection",(-3.30,1.67,-5.27),(-4.52,1.45,-5.27),63,0),
        ("journal",(1.48,1.67,-2.87),(2.82,1.15,-3.17),62,0),
        ("empreinte_detail",(1.48,1.67,-2.87),(2.93,1.16,-2.19),38,0),
        ("expeditions",(2.62,1.67,-5.49),(4.52,.88,-5.49),70,0),
        ("flanc",(.42,1.67,-5.87),(.42,1.05,-7.055),59,0),
        ("logis",(-1.86,H+1.67,-4.58),(-3.30,H+.84,-4.58),64,1),
        ("linge",(-3.28,H+1.67,-2.21),(-4.55,H+.80,-2.21),61,1),
        ("chevet",(-3.48,H+1.67,-6.21),(-4.92,H+1.10,-6.22),60,1),
        ("repas",(2.83,H+1.67,-1.57),(2.83,H+.99,-3.18),63,1),
        ("souvenirs",(3.16,H+1.67,-5.08),(4.49,H+1.45,-5.08),62,1),
        ("repos",(.50,H+1.67,-4.90),(.50,H+.78,-6.10),62,1),
        ("logis_general",(0,H+1.67,-2.60),(-2.70,H+.89,-4.58),72,1)
    ):d.vue(nom,pos,target,fov,level)
    d.plan["parcours"]=[[0,-1.31],[-1.38,-2.61],[-1.38,-4.30],[-3.30,-4.30],[-3.30,-5.27],[-3.30,-6.86],[-4.416,-6.86],[-4.416,-7.95],[-3.48,-7.95],[3.48,-7.95,H],[4.446,-7.95,H],[4.446,-6.82,H],[3.16,-6.82,H],[3.16,-5.08,H],[2.37,-5.08,H],[2.37,-4.90,H],[.50,-4.90,H],[-1.86,-4.90,H],[-1.86,-4.58,H],[-1.86,-3.10,H],[-3.28,-3.10,H],[-3.28,-2.21,H],[-1.86,-2.21,H],[0,-2.21,H],[0,-1.57,H],[2.83,-1.57,H],[.90,-1.57,H],[.90,-5.20,H],[-1.86,-5.20,H],[-1.86,-6.14,H],[-3.57,-6.14,H],[-1.86,-6.14,H],[-1.86,-6.82,H],[3.16,-6.82,H],[4.446,-6.82,H],[4.446,-7.95,H],[3.48,-7.95,H],[-3.48,-7.95],[-4.416,-7.95],[-4.416,-6.86],[-1.80,-6.86],[.42,-5.87],[3.28,-5.87],[3.28,-5.49],[1.48,-5.49],[1.48,-2.87],[0,-1.31]]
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
