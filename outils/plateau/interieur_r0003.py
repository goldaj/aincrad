"""R0003 - Atelier des marionnettes de récit. Invention non canonique."""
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
CLE="r0003";SCENE="R0003";ID=200003
H=5.226594536;U=4.032425951;B=9.98;F=-13.77;R=-.19
SEUIL=(1809.865862732,1826.707664490);DEHORS=(-.707107121,-.707106441)
NOYER="473333";BOISF="b58c61";BRUN="77514a";CUIR="75483e";OR="c69d60";OMBRE="5d4441";LIN="c5b194";INDIGO="516276";CREME="e9d8b8";VERT="647063";FERF="444442";NOIR=NOYER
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


ROUGE="903d4c";POMME="b1b38c";ROUILLE="bd7752";FUMEE="6c536c";IVOIRE="d8c0a1";ENCRE="382f32"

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

def manche(m,a,b,r0,r1,c):
    a=Vector(a);b=Vector(b);pts=[a+(b-a)*t for t in (0,.12,.32,.55,.81,1)]
    m.courbe(pts,[r0*.90,r0,r0*1.04,r0*.88,r1*1.16,r1],c,ÉTOFFE,16,lisser=True)
    for t,r in ((.05,r0*.92),(.96,r1*1.01)):
        u=a+(b-a)*t
        m.fut(u-(b-a).normalized()*.006,u+(b-a).normalized()*.006,r,r,OR,ÉTOFFE,16)

def tunique(m,w=.34,h=.36,c=ROUGE,detail=True):
    # Volume à plis de tissu, épaules cintrées et ourlet, jamais un tronc lisse.
    n=48 if detail else 16
    rings=[(.31,.44),(.27,.53),(.17,.61),(.10,.82),(0,1.0)]
    points=[]
    for i,(y,r) in enumerate(rings):
        row=[]
        for j in range(n):
            a=tau*j/n
            k=1+(.09 if detail else 0)*cos(a*7+i*.36)
            row.append(Vector((w*r*k*cos(a),.30+y*h/.31,w*r*.57*k*sin(a))))
        points.append(row)
    for i in range(len(points)-1):
        for j in range(n):
            m.face([points[i][j],points[i+1][j],points[i+1][(j+1)%n],points[i][(j+1)%n]],c,ÉTOFFE,tons=[melange(c,.94+.06*cos(j*tau/n*7))]*4)
    if detail:
        m.courbe([p+Vector((0,.004,0)) for p in points[-1]+[points[-1][0]]],.010,OR,ÉTOFFE,7,lisser=True)

def lien(m,p,q,c=LIN,r=.0045):
    m.poutre(p,q,r,c,ÉTOFFE)

def articulation(m,a,b,ray,c=BOISF):
    # Le bois est arrondi et percé de broches visuelles ; pivots décoratifs.
    m.courbe([Vector(a),Vector(a).lerp(Vector(b),.12),Vector(a).lerp(Vector(b),.85),Vector(b)],[ray*.86,ray,ray*.91,ray*.82],c,BOIS,16,lisser=True)

def acteur(m,genre=0,detail=True):
    # Hauteur des pieds = 0, yeux face +Z, point d'accrochage en haut de tête.
    # Trois silhouettes, pas une recoloration.
    if genre==0:
        peau="bd9272"
        if detail:
            for x in (-.11,.11):
                ell(m,(x,.051,.035),(.083,.051,.103),CUIR,BOIS,n=24,k=12)
                articulation(m,(x,.09,0),(x,.215,-.01),.035,BOISF)
                ell(m,(x,.215,-.01),(.052,.045,.045),BOISF,n=20,k=10)
                articulation(m,(x,.215,-.01),(x,.34,0),.035,BOISF)
            tunique(m,.17,.34,FUMEE,True)
            ell(m,(0,.605,0),(.103,.070,.070),FUMEE,ÉTOFFE,n=24,k=12)
            for s in (-1,1):
                a=(s*.15,.62,0);b=(s*.24,.48,.035);c=(s*.29,.39,.09)
                ell(m,(s*.117,.62,0),(.058,.048,.053),peau,n=24,k=14)
                m.fut((s*.117,.62,.045),(s*.117,.62,.064),.016,.016,OR,LAITON,12)
                manche(m,a,b,.059,.046,FUMEE)
                ell(m,b,(.043,.043,.039),peau,n=20,k=10)
                articulation(m,b,c,.033,peau)
                ell(m,c,(.042,.059,.035),peau,n=20,k=10)
                m.fut((s*.24,.48,.038),(s*.24,.48,.08),.014,.014,OR,LAITON,10)
            ell(m,(0,.68,0),(.059,.060,.058),peau)
            ell(m,(0,.80,0),(.133,.138,.108),peau,n=40,k=20)
            # Lèvres, nez sculpté et joues : petits volumes réels, pas de texture peinte.
            ell(m,(0,.790,.106),(.031,.035,.038),peau,n=22,k=12)
            for s in (-1,1):
                ell(m,(s*.117,.80,.005),(.027,.043,.026),peau,n=20,k=12)
                ell(m,(s*.047,.823,.096),(.030,.021,.015),IVOIRE,n=20,k=10)
                ell(m,(s*.047,.823,.108),(.010,.012,.008),ENCRE,n=20,k=10)
                m.courbe([(s*.025,.853,.098),(s*.048,.859,.103),(s*.077,.851,.088)],.007,BRUN,BOIS,7,lisser=True)
                ell(m,(s*.073,.776,.086),(.035,.024,.016),melange(peau,.91),n=20,k=10)
            m.courbe([(-.036,.751,.092),(0,.746,.105),(.036,.751,.092)],.006,BRUN,BOIS,8,lisser=True)
            ell(m,(0,.914,0),(.159,.033,.135),ROUGE,ÉTOFFE,n=32,k=12)
            ell(m,(0,.959,-.01),(.107,.063,.106),ROUGE,ÉTOFFE,n=28,k=14)
            m.courbe([(sin(tau*i/32)*.110,.922,cos(tau*i/32)*.110-.01) for i in range(33)],.011,OR,ÉTOFFE,8,lisser=True)
            m.fut((0,1.01,0),(0,1.035,0),.014,.011,OR,LAITON,12)
        else:
            m.bloc((0,.17,0),(.22,.34,.15),BOISF,BOIS)
            m.bloc((0,.49,0),(.31,.35,.19),FUMEE,ÉTOFFE)
            m.boule((0,.81,0),(.13,.14,.11),peau,BOIS,12,8)
            m.bloc((0,.95,0),(.26,.12,.25),ROUGE,ÉTOFFE)
    elif genre==1:
        # Renard de récit avec pattes articulées, museau bicolore et queue sculptée.
        for x in (-.105,.105):
            ell(m,(x,.050,.045),(.073,.050,.094),BRUN,n=24,k=12)
            articulation(m,(x,.086,0),(x,.24,0),.045,ROUILLE)
            ell(m,(x,.24,0),(.052,.050,.053),ROUILLE,n=22,k=12)
        ell(m,(0,.43,0),(.18,.24,.135),ROUILLE,n=40,k=20)
        ell(m,(0,.44,.111),(.113,.17,.031),IVOIRE,n=32,k=18)
        for s in (-1,1):
            articulation(m,(s*.14,.55,0),(s*.24,.37,.09),.043,ROUILLE)
            ell(m,(s*.24,.35,.09),(.052,.061,.041),BRUN,n=24,k=12)
        ell(m,(0,.76,0),(.167,.142,.139),ROUILLE,n=40,k=20)
        for s in (-1,1):
            # Oreille avec paroi, face intérieure et épaisseur.
            a=Vector((s*.08,.84,.025));b=Vector((s*.18,.85,.025));t=Vector((s*.18,1.01,-.018))
            m.face([a,b,t],ROUILLE,BOIS);m.face([v+Vector((0,0,-.038)) for v in (t,b,a)],BRUN,BOIS)
            for e,f in ((a,b),(b,t),(t,a)):m.face([e,f,f+Vector((0,0,-.038)),e+Vector((0,0,-.038))],ROUILLE,BOIS)
            aa=a.lerp(t,.20).lerp(b,.18);bb=b.lerp(t,.22).lerp(a,.15);tt=t.lerp(a,.25)
            m.face([v+Vector((0,0,.002)) for v in (aa,bb,tt)],IVOIRE,BOIS)
            ell(m,(s*.064,.793,.128),(.031,.020,.013),IVOIRE,n=22,k=10)
            ell(m,(s*.064,.793,.138),(.012,.012,.007),ENCRE,n=22,k=10)
        ell(m,(0,.718,.146),(.095,.064,.089),IVOIRE,n=32,k=16)
        ell(m,(0,.74,.222),(.034,.024,.022),BRUN,n=24,k=12)
        pts=[(0,.35,-.12),(.02,.31,-.22),(.19,.27,-.32),(.31,.32,-.36),(.38,.41,-.32),(.42,.49,-.26)]
        m.courbe(pts,[.05,.075,.09,.082,.059,.032],ROUILLE,BOIS,24,lisser=True)
        ell(m,pts[-1],(.035,.047,.036),IVOIRE,n=24,k=12)
        m.fut((0,.901,0),(0,.94,0),.012,.012,OR,LAITON,12)
    else:
        # Oiseau à silhouette étroite, ailes articulées avec plumes réellement superposées.
        for s in (-1,1):
            ell(m,(s*.075,.040,.048),(.057,.040,.095),OR,BOIS,n=24,k=12)
            articulation(m,(s*.075,.07,0),(s*.075,.25,0),.025,OR)
        ell(m,(0,.42,0),(.148,.217,.138),VERT,n=40,k=20)
        for s in (-1,1):
            ell(m,(s*.131,.437,-.024),(.055,.170,.129),INDIGO,n=32,k=16)
            for j in range(6):
                a=(s*(.146+j*.018),.48-j*.017,-.015);b=(s*(.173+j*.011),.31-j*.013,-.106)
                m.courbe([a,Vector(a).lerp(Vector(b),.45),b],[.028,.027,.010],melange(INDIGO,.85+.05*j),BOIS,12,lisser=True)
            m.fut((s*.154,.54,0),(s*.184,.54,0),.016,.016,OR,LAITON,12)
        m.courbe([(0,.51,0),(0,.67,.035),(0,.77,.07),(0,.83,.08)],[.065,.054,.047,.045],VERT,BOIS,24,lisser=True)
        ell(m,(0,.875,.079),(.100,.093,.092),POMME,n=38,k=18)
        for s in (-1,1):
            ell(m,(s*.071,.897,.115),(.028,.026,.016),IVOIRE,n=20,k=10)
            ell(m,(s*.077,.897,.128),(.011,.013,.008),ENCRE,n=20,k=10)
        m.fut((0,.867,.159),(0,.845,.28),.046,.0035,OR,BOIS,16)
        for j in range(-1,2):
            m.courbe([(j*.035,.37,-.10),(j*.063,.25,-.28),(j*.08,.20,-.39)],[.029,.026,.008],INDIGO,BOIS,12,lisser=True)
        m.fut((0,.965,.08),(0,.995,.08),.012,.011,OR,LAITON,12)

def acteur_vitrine(m,genre=0,detail=True):
    global ACTOR_LOD
    avant=ACTOR_LOD;ACTOR_LOD=.70
    try:acteur(m,genre,detail)
    finally:ACTOR_LOD=avant

def controleur(m,genre,haut,detail=True):
    # Traverse et fils à points d'attache mesurés. Pas d'animation.
    m.taille_douce((0,haut,0),(.56,.044,.085),BOISF,BOIS,k=0,coupe=.012)
    m.taille_douce((0,haut,.0),(.09,.044,.37),BOISF,BOIS,k=2,coupe=.012)
    for x in (-.22,.22):m.fut((x,haut-.022,0),(x,haut+.027,0),.013,.013,OR,LAITON,10)
    if genre==0:points=((0,1.035,0),(-.29,.43,.09),(.29,.43,.09))
    elif genre==1:points=((0,.94,0),(-.24,.39,.09),(.24,.39,.09))
    else:points=((0,.995,.08),(-.155,.55,0),(.155,.55,0))
    for j,(x,y,z) in enumerate(points):
        lien(m,(x,y,z),((0,-.22,.22)[j],haut-.022,0),LIN,.005)

def drape(m,x,y,z,w,h,colour=ROUGE,side=1,ouvert=True):
    # Double paroi textile et silhouette de pli (pas plan géométrique lisse).
    n=44;ny=20
    def pt(i,j,back=False):
        u=i/n;v=j/ny
        bend=(.25*sin(pi*v)**1.6 if ouvert else 0)
        xx=x+(u-.5)*w+side*bend
        zz=z+(.044+.034*sin(pi*v))*cos(u*8*tau+v*.45)
        yy=y+h*v+.012*sin(u*tau*5)*(1-v)**3
        return Vector((xx,yy,zz-(.023 if back else 0)))
    for i in range(n):
        for j in range(ny):
            ids=((i,j),(i+1,j),(i+1,j+1),(i,j+1))
            for back in (False,True):
                ii=tuple(reversed(ids)) if back else ids
                poly=[pt(*a,back) for a in ii]
                normals=[]
                for a,b in ii:
                    du=pt(min(n,a+1),b,back)-pt(max(0,a-1),b,back)
                    dv=pt(a,min(ny,b+1),back)-pt(a,max(0,b-1),back)
                    no=du.cross(dv).normalized()
                    normals.append(-no if back else no)
                m.face(poly,colour,ÉTOFFE,tons=[melange(colour,.93+.065*cos(a*tau*8/n+b*.02)) for a,b in ii],normales=normals)
    contour=[(i,0) for i in range(n+1)]+[(n,j) for j in range(1,ny+1)]+[(i,ny) for i in range(n-1,-1,-1)]+[(0,j) for j in range(ny-1,0,-1)]
    for i,a in enumerate(contour):
        b=contour[(i+1)%len(contour)]
        m.face([pt(*a),pt(*a,True),pt(*b,True),pt(*b)],colour,ÉTOFFE)
    for j in (0,ny):
        m.courbe([pt(i,j)+Vector((0,0,.005)) for i in range(n+1)],.014,OR,ÉTOFFE,8,lisser=True)
    if ouvert:
        # Attache retenue par deux petites rosettes.
        j=int(ny*.4);p=pt(n//2,j)
        m.courbe([(p.x-w*.36,p.y,p.z-.06),(p.x,p.y-.055,p.z+.085),(p.x+w*.36,p.y,p.z-.06)],.028,OR,ÉTOFFE,10,lisser=True)

def decor_scene(m):
    # Relief abstrait d'un paysage, sans modèle issu d'une illustration publiée.
    m.taille_douce((0,1.96,-.69),(4.30,1.9,.12),INDIGO,BOIS,k=0,coupe=.018)
    for x in (-2.03,2.03):m.taille_douce((x,1.98,-.705),(.16,2.08,.14),NOYER,BOIS,k=1,coupe=.021)
    m.taille_douce((0,.982,-.69),(4.34,.084,.14),NOYER,BOIS,k=0,coupe=.012)
    m.taille_douce((0,2.93,-.69),(4.34,.12,.15),NOYER,BOIS,k=0,coupe=.019)
    # Trois crêtes à couches, contours sinueux et soleil gravé.
    for j,(h,c,d) in enumerate(((1.55,"71848a",-.608),(1.36,"819486",-.569),(1.18,"a4aa7f",-.530))):
        top=[(-2.04+i*4.08/36,h+.21*sin(i*.27+j*2)+.07*sin(i*.7+j),d) for i in range(37)]
        for a,b in zip(top,top[1:]):m.face([(a[0],1.02,d),(b[0],1.02,d),b,a],c,BOIS)
    m.disque(-1.35,2.38,-.589,.28,"d7b789",BOIS,42,.014)
    for x,z,h in ((-1.72,-.501,.74),(1.50,-.501,.68),(1.74,-.501,.53)):
        m.poutre((x,1.02,z),(x,1.02+h,z),.045,BRUN,BOIS)
        for j in range(3):
            y=1.13+j*.16;w=(.21-j*.055)*(h/.74)
            m.face([(x-w,y,z+.014),(x+w,y,z+.014),(x,y+.30,z+.014)],VERT,BOIS)

def theatre(m,detail=True):
    # Estrade sur assemblages, coulisse, proscenium et trois acteurs à pieds assis sur plancher.
    for x in (-1.97,-.66,.66,1.97):
        for z in (-.69,.69):m.taille_douce((x,.39,z),(.23,.78,.23),NOYER,BOIS,k=1,coupe=.029)
    planche(m,(0,.85,0),4.52,1.70,.18,BOISF)
    for x in (-1.72,-.86,0,.86,1.72):
        m.taille_douce((x,.49,.775),(.81,.56,.14),BRUN,BOIS,k=0,coupe=.033)
        m.taille_douce((x,.49,.853),(.67,.42,.048),ROUGE,BOIS,k=0,coupe=.025)
        for t in (-1,1):
            m.disque(x+t*.26,.49,.881,.019,OR,LAITON,12,.010)
    for s in (-1,1):
        m.taille_douce((s*2.15,2.13,-.04),(.24,2.38,.26),NOYER,BOIS,k=1,coupe=.056)
        m.taille_douce((s*2.15,1.12,-.04),(.31,.32,.32),OR,BOIS,k=1,coupe=.045)
        m.taille_douce((s*2.15,3.18,-.04),(.32,.23,.31),OR,BOIS,k=1,coupe=.038)
        for y in (1.45,1.90,2.35,2.80):
            m.disque(s*2.15,y,.12,.055,OR,LAITON,16,.014)
        drape(m,s*1.72,.96,.19,.61,2.19,ROUGE,s,True)
    m.taille_douce((0,3.38,-.02),(4.64,.35,.32),NOYER,BOIS,k=0,coupe=.055)
    m.taille_douce((0,3.39,.17),(4.38,.24,.045),FUMEE,BOIS,k=0,coupe=.030)
    for x in (-1.72,-1.15,-.57,0,.57,1.15,1.72):
        m.disque(x,3.39,.202,.077,OR,LAITON,24,.023)
        m.disque(x,3.39,.229,.054,ROUGE,ÉTOFFE,24,.012)
    decor_scene(m)
    for i,x in enumerate((-1.12,0,1.10)):
        pose_sur(m,x,.94,.13,0,acteur,(i,detail),.94)
        with m.repere(x,.94,.13,0):controleur(m,i,1.75,detail)
        # Barres de contrôle suspendues à traverse, non flottantes.
        lien(m,(x,2.71,.13),(x,3.20,.13),LIN,.008)
    m.taille_douce((0,3.20,.13),(4.36,.12,.09),NOYER,BOIS,k=0,coupe=.018)
    for s in (-1,1):
        m.fut((s*1.41,3.20,.19),(s*2.15,3.20,.19),.019,.019,OR,LAITON,16)
        for i in range(8):
            x=s*(1.46+i*.077)
            m.courbe([(x,3.154,.20),(x,3.18,.222),(x,3.216,.201),(x,3.189,.170),(x,3.154,.20)],.009,OR,LAITON,8,lisser=True)

def balustrade(m,x,y,z,w):
    for s in (-1,1):m.taille_douce((x+s*w*.5,y+.48,z),(.12,.96,.12),NOYER,BOIS,k=1,coupe=.022)
    m.taille_douce((x,y+.94,z),(w,.10,.14),BOISF,BOIS,k=0,coupe=.022)

def banc_spectacle(m,genre=0):
    w=2.86;dep=.64
    for s in (-1,1):
        x=s*1.18
        m.taille_douce((x,.29,0),(.20,.58,.57),NOYER,BOIS,k=1,coupe=.039)
        m.taille_douce((x,.73,-.24),(.15,.83,.15),NOYER,BOIS,k=1,coupe=.028)
        m.disque(x,.87,-.15,.049,OR,LAITON,16,.012)
    planche(m,(0,.54,0),w,dep,.105)
    m.taille_douce((0,.96,-.25),(w,.25,.13),BOISF,BOIS,k=0,coupe=.033)
    m.taille_douce((0,.28,-.04),(w-.30,.15,.15),BRUN,BOIS,k=0,coupe=.030)
    for i,x in enumerate((- .93,-.31,.31,.93)):
        ell(m,(x,.629,.04),(.285,.034,.25),ROUGE if genre==0 else FUMEE,ÉTOFFE,n=32,k=14,seed=i)

def affiche(m,genre=0):
    # Plaque pour silhouettes des personnages et emplacements de représentation, sans texte canonique.
    m.taille_douce((0,1.02,0),(1.44,2.04,.10),NOYER,BOIS,k=1,coupe=.032)
    m.taille_douce((0,1.06,.062),(1.25,1.78,.036),CREME,BOIS,k=1,coupe=.018)
    for s in (-1,1):m.taille_douce((s*.64,.22,-.04),(.13,.20,.16),OR,BOIS,k=1,coupe=.021)
    if genre==0:
        for i,x in enumerate((-.38,0,.38)):
            y=1.41
            m.disque(x,y,.10,.126,(FUMEE,ROUILLE,VERT)[i],BOIS,28,.028)
            m.taille_douce((x,y-.30,.12),(.23,.34,.055),(FUMEE,ROUILLE,VERT)[i],BOIS,k=1,coupe=.024)
        for j in range(4):m.taille_douce((0,.58+j*.12,.10),(.82-.08*(j%2),.027,.023),BRUN,BOIS,k=0,coupe=.006)
    else:
        # Tableau de préparation d'un autre récit inventé : décor montagne,
        # lune, silhouette-oiseau et chemin, pas copie de l'affiche publique.
        z=.09
        m.face([(-.54,.95,z),(-.28,1.52,z),(-.03,1.13,z),(.20,1.64,z),(.54,.95,z)],FUMEE,BOIS)
        m.face([(-.34,1.40,z+.003),(-.28,1.52,z+.003),(-.17,1.34,z+.003),(-.28,1.37,z+.003)],LIN,BOIS)
        m.face([(.08,1.47,z+.003),(.20,1.64,z+.003),(.33,1.45,z+.003),(.20,1.48,z+.003)],LIN,BOIS)
        m.disque(-.38,1.77,z+.006,.102,OR,LAITON,32,.012)
        for x,y in ((.33,1.81),(.13,1.72)):
            m.courbe([(x-.11,y,z+.016),(x,y-.065,z+.016),(x+.11,y,z+.016)],.009,ENCRE,BOIS,8,lisser=True)
        m.courbe([(-.51,.59,z+.018),(-.26,.78,z+.018),(.04,.64,z+.018),(.32,.89,z+.018),(.50,.78,z+.018)],.018,ROUILLE,BOIS,8,lisser=True)
        for i,x in enumerate((-.43,0,.43)):
            m.disque(x,.41,z+.014,.049,(ROUGE,VERT,OR)[i],BOIS,20,.015)

def console_entree(m):
    for x in (-1.34,1.34):
        for z in (-.39,.39):m.taille_douce((x,.47,z),(.19,.94,.19),NOYER,BOIS,k=1,coupe=.031)
    planche(m,(0,.96,0),3.12,1.06,.14)
    m.taille_douce((0,.54,-.22),(2.80,.70,.14),FUMEE,BOIS,k=0,coupe=.033)
    for x in (-.91,0,.91):
        m.taille_douce((x,.56,-.131),(.79,.52,.048),BRUN,BOIS,k=1,coupe=.027)
        m.disque(x,.56,-.103,.045,OR,LAITON,20,.017)
    # Petit exemple complet posé, contrôleur relié par chevalet.
    pose_sur(m,-.63,1.03,-.08,.14,acteur,(1,True),1.03)
    with m.repere(-.63,1.03,-.08,.14):
        controleur(m,1,1.19)
        m.poutre((.30,0,-.20),(.30,1.22,-.20),.034,NOYER,BOIS)
        m.poutre((.30,1.22,-.20),(0,1.22,0),.037,NOYER,BOIS)
        lien(m,(0,1.22,0),(0,1.19,0),LIN,.007)
        m.taille_douce((.30,.025,-.20),(.28,.05,.22),NOYER,BOIS,coupe=.012)
    # Carnet à pages sur appui et rouleau de billets décoratifs.
    for j in range(12):
        m.taille_douce((.74,1.033+j*.005,.16),(.51,.005,.35),melange(CREME,.92+.04*sin(j)),BOIS,k=0,coupe=.002)
    m.taille_douce((.74,1.096,.16),(.54,.022,.38),CUIR,BOIS,k=0,coupe=.013)
    m.poutre((.49,1.10,-.01),(.99,1.10,-.01),.012,OR,LAITON)
    m.fut((1.21,1.069,-.12),(1.21,1.069,.17),.039,.039,LIN,BOIS,20)

def armoire_poupees(m):
    for x in (-1.45,1.45):m.taille_douce((x,1.44,0),(.19,2.88,.84),NOYER,BOIS,k=1,coupe=.032)
    m.bloc((0,1.44,-.38),(2.85,2.88,.07),FUMEE,BOIS)
    for y in (.22,1.51,2.82):planche(m,(0,y,0),3.13,.91,.10)
    for i,x in enumerate((- .94,0,.94)):
        pose_sur(m,x,.27,.03,0,acteur_vitrine,(i,True),.27,1.46)
        # Crochets et petite barre décorative de rangement au dessus.
        with m.repere(x,1.28,.04):
            m.taille_douce((0,.047,-.30),(.33,.096,.06),BOISF,BOIS,k=0,coupe=.013)
            m.courbe([(0,.04,-.26),(0,.035,-.12),(0,-.021,-.08),(0,-.05,-.13)],.012,OR,LAITON,10,lisser=True)
        pose_sur(m,x,1.56,0,.15,acteur_vitrine,((i+1)%3,True),1.56,2.77)
    m.taille_douce((0,2.93,0),(3.21,.17,.98),NOYER,BOIS,k=0,coupe=.033)

def etabli_costumes(m,wip=False):
    for x in (-1.44,1.44):
        for z in (-.51,.51):m.taille_douce((x,.45,z),(.19,.90,.19),NOYER,BOIS,k=1,coupe=.025)
    planche(m,(0,.93,0),3.25,1.34,.14)
    m.taille_douce((0,.51,-.47),(3.02,.64,.20),BRUN,BOIS,k=0,coupe=.038)
    for x in (-.95,0,.95):
        m.taille_douce((x,.54,-.345),(.86,.43,.05),FUMEE,BOIS,k=1,coupe=.025)
        m.disque(x,.54,-.314,.037,OR,LAITON,16,.011)
    pose_sur(m,-.87,1.00,-.08,0,acteur,(0,True),1.00)
    # Mannequin de tunique sur socle fixée et bobines posées dans bac.
    m.taille_douce((.93,1.028,-.08),(.44,.056,.38),NOYER,BOIS,k=0,coupe=.015)
    m.poutre((.93,1.056,-.08),(.93,1.44,-.08),.044,BOISF,BOIS)
    with m.repere(.93,1.05,-.08):tunique(m,.23,.40,ROUGE,True)
    for j,x in enumerate((.05,.28)):
        m.fut((x,1.00,.31),(x,1.18,.31),.064,.064,BOISF,BOIS,26)
        m.fut((x,1.02,.31),(x,1.16,.31),.074,.074,(ROUGE,OR)[j],ÉTOFFE,30)
        for a in range(5):m.fut((x,1.033+a*.025,.31),(x,1.043+a*.025,.31),.077,.077,(ROUGE,OR)[j],ÉTOFFE,24)
    if wip:
        # Croix de manipulation en cours sur la surface centrale, extrémité
        # de fil visible et petite articulation démontée, sans toucher acteurs.
        m.taille_douce((-.06,1.019,-.37),(.56,.038,.074),BOISF,BOIS,k=0,coupe=.009)
        m.taille_douce((-.06,1.045,-.37),(.075,.036,.45),BRUN,BOIS,k=2,coupe=.009)
        for x,z in ((-.28,-.37),(.17,-.37),(-.06,-.55),(-.06,-.18)):
            m.fut((x,1.044,z),(x,1.061,z),.014,.014,OR,LAITON,14)
            cercle(m,(x,1.065,z),(1,0,0),(0,0,1),.019,.005,LIN,ÉTOFFE,18)
        # Fil cousu en boucle sur bobine et croisée, pas fil suspendu.
        m.courbe([(.05,1.10,.31),(.14,1.039,.21),(.13,1.012,.03),(-.03,1.016,-.11),(-.06,1.062,-.18)],.0045,ROUGE,ÉTOFFE,9,lisser=True)
        # Deux demi-articulations et le petit tampon de montage, posés
        # horizontalement dans la zone libre avant droite.
        for x in (.76,1.02):
            m.fut((x,1.00,.44),(x,1.07,.44),.045,.039,BOISF,BOIS,20)
            cercle(m,(x,1.070,.44),(1,0,0),(0,0,1),.021,.005,FERF,FER,18)
        m.poutre((1.22,1.027,.32),(1.22,1.027,.61),.043,BRUN,BOIS)
        m.taille_douce((1.22,1.065,.36),(.11,.10,.10),BOISF,BOIS,k=0,coupe=.019)

def reserve_costumes(m):
    for x in (-1.44,1.44):m.taille_douce((x,1.32,0),(.20,2.64,.88),NOYER,BOIS,k=1,coupe=.034)
    m.bloc((0,1.32,-.40),(2.86,2.64,.07),FUMEE,BOIS)
    for y in (.23,.94,1.88,2.60):planche(m,(0,y,0),3.10,.91,.10)
    for j,x in enumerate((-.95,0,.95)):
        m.taille_douce((x,.52,.0),(.87,.48,.71),BRUN,BOIS,k=0,coupe=.035)
        m.taille_douce((x,.52,.372),(.75,.36,.039),ROUGE,BOIS,k=0,coupe=.019)
        m.poutre((x-.19,.52,.403),(x+.19,.52,.403),.029,OR,LAITON)
        for i in range(4):
            ell(m,(x,.99+.064+i*.113,.02),(.35,.064,.27),(ROUGE,FUMEE,INDIGO,POMME)[(i+j)%4],ÉTOFFE,n=32,k=14,seed=j+i)
        # Bobines disposées sans plan agressif.
        for i,dx in enumerate((-.23,0,.23)):
            m.fut((x+dx,1.93,.03),(x+dx,2.27,.03),.081,.081,BOISF,BOIS,24)
            m.fut((x+dx,1.95,.03),(x+dx,2.25,.03),.092,.092,(FUMEE,ROUGE,OR)[i],ÉTOFFE,24)

def matelas_conteur(m):
    # Section super-elliptique, plateau gonflé et angles arrondis.
    n=72;k=24
    def sp(v,e):return (1 if v>=0 else -1)*abs(v)**e
    def pt(i,j):
        a=tau*j/n;t=pi*i/k;rho=sin(t)**.5
        return Vector((.835*rho*sp(cos(a),.48),.51+.156*cos(t),1.065*rho*sp(sin(a),.48)))
    def face(ids):
        poly=[pt(*a) for a in ids]
        norms=[Vector((4*v.x**3/.835**4,2*(v.y-.51)/.156**2,4*v.z**3/1.065**4)).normalized() for v in poly]
        if (poly[1]-poly[0]).cross(poly[2]-poly[0]).dot(sum(norms,Vector()))<0:poly.reverse();norms.reverse()
        m.face(poly,LIN,ÉTOFFE,normales=norms)
    for j in range(n):
        face(((0,j),(1,j),(1,j+1)))
        for i in range(1,k-1):face(((i,j),(i+1,j),(i+1,j+1),(i,j+1)))
        face(((k-1,j),(k,j),(k-1,j+1)))
    m.courbe([pt(k//2,j) for j in range(n+1)],.008,CREME,ÉTOFFE,8,lisser=True)

def lit_conteur(m):
    # Lit bas à tête cintrée, assemblage distinct du lit maquettes.
    for x in (-.87,.87):
        for z in (-1.12,1.12):
            m.taille_douce((x,.31,z),(.15,.62,.15),NOYER,BOIS,k=1,coupe=.033)
            m.taille_douce((x,.066,z),(.18,.132,.18),BOISF,BOIS,k=1,coupe=.028)
            m.disque(x,.36,z+.086,.034,OR,LAITON,16,.012)
    for s in (-1,1):m.taille_douce((s*.85,.37,0),(.17,.30,2.24),BRUN,BOIS,k=2,coupe=.029)
    planche(m,(0,.38,0),1.81,2.18,.13)
    # Matelas incurvé et coutures; drap de laine et son ourlet.
    matelas_conteur(m)
    nx=44;nz=34
    def pt(i,j):
        u=i/nx;v=j/nz
        x=(u-.5)*1.76
        z=-.54+v*1.52
        # Dessus modelé sur enveloppe du matelas, côtés retombants.
        y=.51+.156*sqrt(max(.0,1-(x/.835)**4-(z/1.065)**4))+.021
        y+=.010*sin(7*pi*u+.30*sin(5*pi*v))*sin(pi*u)*sin(pi*v)
        return Vector((x,y,z))
    for i in range(nx):
        for j in range(nz):
            ids=((i,j),(i,j+1),(i+1,j+1),(i+1,j))
            poly=[pt(*a) for a in ids]
            if (poly[1]-poly[0]).cross(poly[2]-poly[0]).y<0:ids=tuple(reversed(ids));poly.reverse()
            norms=[]
            for a,b in ids:
                du=pt(min(nx,a+1),b)-pt(max(0,a-1),b)
                dv=pt(a,min(nz,b+1))-pt(a,max(0,b-1))
                n=dv.cross(du).normalized();norms.append(n if n.y>0 else -n)
            m.face(poly,FUMEE,ÉTOFFE,normales=norms)
    # Retombée courte à bords surpiqués.
    contour=[(i,0) for i in range(nx+1)]+[(nx,j) for j in range(1,nz+1)]+[(i,nz) for i in range(nx-1,-1,-1)]+[(0,j) for j in range(nz-1,0,-1)]
    for i,a in enumerate(contour):
        b=contour[(i+1)%len(contour)];p,q=pt(*a),pt(*b)
        m.face([p,q,q-Vector((0,.026,0)),p-Vector((0,.026,0))],FUMEE,ÉTOFFE)
    for j in (3,7,12,17,22,27,31):
        m.courbe([pt(i,j)+Vector((0,.003,0)) for i in range(1,nx)],.0035,OR,ÉTOFFE,6,lisser=True)
    for x in (-.39,.39):
        ell(m,(x,.641,-.67),(.34,.117,.28),CREME,ÉTOFFE,n=40,k=20)
        m.courbe([(x+.323*cos(i*tau/44),.641,-.67+.267*sin(i*tau/44)) for i in range(45)],.008,OR,ÉTOFFE,7,lisser=True)
    for s in (-1,1):
        m.taille_douce((s*.88,1.02,-1.11),(.18,1.22,.19),NOYER,BOIS,k=1,coupe=.035)
        ell(m,(s*.88,1.66,-1.11),(.10,.10,.10),OR,BOIS,n=20,k=10)
        m.taille_douce((s*.88,1.34,-1.11),(.24,.18,.23),BRUN,BOIS,k=1,coupe=.028)
    for i in range(10):
        x=-.78+i*.174;y=1.28+.18*cos(x*pi/1.66)
        m.taille_douce((x,(y+.49)/2,-1.115),(.17,y-.49,.11),FUMEE,BOIS,k=1,coupe=.023)
    pts=[(-.88+1.76*i/40,1.29+.18*cos((- .88+1.76*i/40)*pi/1.76),-1.118) for i in range(41)]
    m.courbe(pts,.053,BOISF,BOIS,14,lisser=True)

def coffre_conteur(m):
    for x in (-.60,.60):
        for z in (-.32,.32):m.taille_douce((x,.08,z),(.14,.16,.14),NOYER,BOIS,k=1,coupe=.020)
    m.taille_douce((0,.45,0),(1.44,.68,.83),BRUN,BOIS,k=0,coupe=.039)
    for s in (-1,1):
        m.taille_douce((s*.43,.48,.434),(.16,.62,.042),NOYER,BOIS,k=1,coupe=.020)
        for y in (.22,.73):m.disque(s*.43,y,.463,.021,OR,LAITON,12,.013)
    # Couvercle bombé en lames réellement orientées sur son galbe.
    for i in range(9):
        z=-.36+i*.09;y=.811+.18*sqrt(max(0,1-(z/.43)**2))
        m.taille_douce((0,y,z),(1.49,.082,.088),melange(BOISF,.92+.08*sin(i)),BOIS,k=0,coupe=.012)
    m.taille_douce((0,.80,.453),(.26,.26,.055),OR,BOIS,k=1,coupe=.030)
    m.courbe([(-.085,.76,.49),(-.082,.69,.52),(0,.66,.54),(.082,.69,.52),(.085,.76,.49)],.020,OR,LAITON,12,lisser=True)

    # Linge roulé et petit souvenir personnel au milieu du galbe (z=0).
    # Appui central de couvercle 0.991+0.041 = 1.032 m, pas un objet flottant.
    m.fut((-.60,1.092,0),(.06,1.092,0),.060,.060,FUMEE,ÉTOFFE,36)
    for x in (-.51,-.04):cercle(m,(x,1.092,0),(0,1,0),(0,0,1),.060,.006,LIN,ÉTOFFE,36)
    for x in (-.602,.062):
        m.courbe([(x,1.092+(.006+.050*j/84)*cos(6*pi*j/84),(.006+.050*j/84)*sin(6*pi*j/84))for j in range(85)],.0028,LIN,ÉTOFFE,6,lisser=True)
    # Petit médaillon de scène dans une boîte à souvenir basse, lié au métier.
    m.taille_douce((.42,1.080,0),(.35,.096,.29),NOYER,BOIS,k=0,coupe=.022)
    m.taille_douce((.42,1.139,0),(.37,.022,.31),ROUGE,BOIS,k=0,coupe=.009)
    m.fut((.42,1.15,0),(.42,1.168,0),.076,.071,OR,LAITON,28)
    cercle(m,(.42,1.169,0),(1,0,0),(0,0,1),.054,.003,LIN,LAITON,26)
def chevet_lecture(m):
    for x in (-.31,.31):
        for z in (-.24,.24):m.taille_douce((x,.31,z),(.13,.62,.13),NOYER,BOIS,k=1,coupe=.025)
    m.taille_douce((0,.54,0),(.73,.41,.61),FUMEE,BOIS,k=0,coupe=.031)
    m.taille_douce((0,.54,.326),(.64,.32,.045),BRUN,BOIS,k=1,coupe=.021)
    m.disque(0,.54,.36,.049,OR,LAITON,20,.022)
    planche(m,(0,.77,0),.82,.74,.10)
    # Petite lampe à globe, véritable montant sur appui.
    m.fut((-.18,.82,-.10),(-.18,.87,-.10),.121,.083,OR,LAITON,28)
    m.fut((-.18,.87,-.10),(-.18,1.10,-.10),.032,.032,NOYER,BOIS,16)
    ell(m,(-.18,1.19,-.10),(.125,.14,.125),"f2d6ae",VITRE,n=36,k=18)
    m.fut((-.18,1.31,-.10),(-.18,1.35,-.10),.112,.054,OR,LAITON,28)
    # Cage de laiton sur le globe, elle suit le profil et est reliée aux
    # deux montures conservées. Petit carnet de scène à dos/reliure et signet.
    for j in range(4):
        a=j*tau/4
        m.courbe([(-.18+.083*cos(a),1.08,-.10+.083*sin(a)),(-.18+.126*cos(a),1.18,-.10+.126*sin(a)),(-.18+.080*cos(a),1.30,-.10+.080*sin(a))],.006,OR,LAITON,9,lisser=True)
    cercle(m,(-.18,1.18,-.10),(1,0,0),(0,0,1),.126,.005,OR,LAITON,32)
    m.taille_douce((.19,.832,.09),(.27,.024,.35),CUIR,BOIS,k=0,coupe=.012)
    for j in range(4):
        m.taille_douce((.19,.847+j*.004,.09),(.255,.004,.33),LIN,ÉTOFFE,k=0,coupe=.002)
    m.taille_douce((.19,.873,.09),(.27,.022,.35),ROUGE,BOIS,k=0,coupe=.009)
    m.poutre((.078,.883,-.065),(.078,.883,.245),.009,OR,LAITON)
    m.face([(.19,.885,.025),(.237,.885,.09),(.19,.885,.155),(.143,.885,.09)],OR,BOIS)
    m.bloc((.215,.848,.266),(.032,.009,.057),FUMEE,ÉTOFFE)

def salon_conteur(m):
    # Table à tréteaux et deux sièges en vis-à-vis, carnet de récit ouvert.
    for x in (-.57,.57):
        m.taille_douce((x,.42,0),(.18,.84,.83),NOYER,BOIS,k=1,coupe=.031)
        m.taille_douce((x,.10,0),(.22,.15,1.05),BOISF,BOIS,k=2,coupe=.027)
    planche(m,(0,.86,0),1.54,1.10,.13)
    for s in (-1,1):
        z=s*.92
        for x in (-.28,.28):
            for dz in (-.21,.21):m.taille_douce((x,.22,z+dz),(.105,.44,.105),NOYER,BOIS,k=1,coupe=.020)
        m.taille_douce((0,.46,z),(.70,.10,.53),BRUN,BOIS,k=0,coupe=.031)
        ell(m,(0,.558,z),(.32,.048,.22),FUMEE,ÉTOFFE,n=36,k=16)
    # Carnet ouvert à la bonne hauteur. Les feuilles partent d'une vraie
    # reliure, les marques sont suivant les surfaces courbes (pas de lignes
    # flottantes), et le motif raconte un autre décor miniature.
    y=.925;cz=-.16
    m.taille_douce((0,y+.012,cz),(.72,.024,.50),CUIR,BOIS,k=0,coupe=.010)
    def page(s,u,v):
        x=s*(.008+.335*u)
        z=cz+(v-.5)*.455
        yy=y+.03+.035*exp(-u*5)+.011*u*u+.003*sin(v*pi)*sin(u*pi)
        return x,yy,z
    for s in (-1,1):
        for i in range(18):
            for j in range(12):
                u=i/18;v=j/12
                q=[page(s,u,v),page(s,u+1/18,v),page(s,u+1/18,v+1/12),page(s,u,v+1/12)]
                if s>0:q.reverse()
                m.face(q,melange(CREME,.98+.018*sin(i*.27+j*.31)),ÉTOFFE)
        # Bloc de feuilles fermé par des chants courbes jusqu'à la reliure,
        # pas de page suspendue au-dessus du couvercle.
        for side in (0,1,2,3):
            n=18 if side<2 else 12
            def ep(t):
                return page(s,t,side)if side<2 else page(s,side-2,t)
            for k in range(n):
                a,b=ep(k/n),ep((k+1)/n)
                m.face([a,b,(b[0],y+.024,b[2]),(a[0],y+.024,a[2])],LIN,ÉTOFFE)
        for v in (0,1):
            m.courbe([page(s,i/18,v)for i in range(19)],.002,LIN,ÉTOFFE,6,lisser=True)
        for i in range(4):
            zz=cz-.19+.009*i
            m.poutre((s*.03,y+.026+i*.004,zz),(s*.325,y+.029+i*.003,zz),.0025,LIN,ÉTOFFE)
        # Geste d'écriture sur page gauche, notes courtes sur page droite.
        for j in range(6 if s<0 else 3):
            v=.17+j*.105;start=.16+.03*sin(j);end=.83-.13*((j+1)%3)
            pts=[]
            for k in range(13):
                u=start+(end-start)*k/12;xx,yy,zz=page(s,u,v+.008*sin(k*.9+j))
                pts.append((xx,yy+.0025,zz))
            m.courbe(pts,.0019,BRUN,ÉTOFFE,6,lisser=True)
    # Petit dessin de montagne/lune sur la page en cours, relief des traits.
    pts=[(.22,.53),(.42,.79),(.62,.57),(.78,.89),(.90,.53)]
    a=[]
    for u,v in pts:
        x,yy,z=page(1,u,v);a.append((x,yy+.003,z))
    for j in range(len(a)-1):m.poutre(a[j],a[j+1],.0045,FUMEE,ÉTOFFE)
    center=page(1,.34,.86)
    cercle(m,(center[0],center[1]+.003,center[2]),(1,0,0),(0,0,1),.023,.003,OR,ÉTOFFE,20)
    m.courbe([(0,y+.071,-.382),(0,y+.069,.073),(0,y+.034,.10)],.008,ROUGE,ÉTOFFE,8,lisser=True)
    # Gobelet effectivement creux, lèvre intérieure et fond.
    def gobelet(m):
        tour(m,(0,0,0),[(0,.048),(.016,.052),(.10,.059),(.145,.066),(.149,.061),(.145,.049),(.034,.040),(.022,.003)],"a59c7b",GRÈS,40,boucher=True,nuance=.036)
    pose_sur(m,.48,.925,.20,0,gobelet,(),.925)
    # Encrier creux et plume/calamus sur le bord opposé, attachés à la table.
    def encrier(m):
        tour(m,(0,0,0),[(0,.052),(.022,.066),(.060,.059),(.080,.041),(.101,.044),(.105,.037),(.102,.026),(.035,.023),(.020,.004)],FUMEE,ÉMAIL,36,boucher=True)
        m.fut((0,.027,0),(0,.030,0),.020,.020,ENCRE,ÉMAIL,24)
    pose_sur(m,-.53,.925,.15,0,encrier,(),.925)
    m.poutre((-.37,.933,.29),(-.12,.933,.08),.008,BRUN,BOIS)
    with m.repere(-.09,.934,.055,-.85):
        # Plume bombée à rachis, silhouette et nervures de part et d'autre.
        def feather(i,j):
            t=i/16;w=0. if i in (0,16) else .041*sin(pi*t)**.66
            return (j*w,0. if i in (0,16) else .012*(1-j*j)*sin(pi*t),.30*t)
        for i in range(16):
            for a,b in ((-1,0),(0,1)):
                q=[feather(i,a),feather(i+1,a),feather(i+1,b),feather(i,b)]
                # Deux extrémités ont un sommet commun; ne pas exporter de
                # triangles écrasés aux pôles.
                dd=[]
                for p in q:
                    if p not in dd:dd.append(p)
                if len(dd)>=3:m.face(dd,LIN,ÉTOFFE)
        m.courbe([feather(i,0)for i in range(17)],.003,BRUN,BOIS,7,lisser=True)
def tapis(m,x,y,z,w,l,colour=FUMEE):
    m.bloc((x,y+.018,z),(w,.036,l),colour,ÉTOFFE)
    for s in (-1,1):
        m.bloc((x+s*(w*.5-.07),y+.039,z),(.035,.013,l-.12),OR,ÉTOFFE)
        m.bloc((x,y+.039,z+s*(l*.5-.07)),(w-.12,.013,.035),OR,ÉTOFFE)
        n=max(1,int(w/.11))
        for i in range(n):
            xx=x+(i+.5-n/2)*w/n
            m.poutre((xx,y+.019,z+s*l*.5),(xx+.009*sin(i),y+.013,z+s*(l*.5+.09)),.010,LIN,ÉTOFFE)
    for i in range(11):
        u=x+(i-5)*w/13
        m.bloc((u,y+.041,z),(w/26,.009,l*.47),melange(colour,.89+.07*sin(i)),ÉTOFFE)

def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c9ced2",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"a6b1b8",VITRE)

class BaieConteur(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)

def flanc_theatre(m):
    # Une représentation des masques de scène, ajours, yeux, volume des visages.
    m.taille_douce((0,.45,0),(1.66,.90,.081),NOYER,BOIS,k=0,coupe=.034)
    for x in (-.64,.64):m.bloc((x,.29,-.09),(.13,.22,.11),NOYER,BOIS)
    for j,x in enumerate((-.42,0,.42)):
        ell(m,(x,.46,.085),(.154,.235,.061),(IVOIRE,ROUILLE,POMME)[j],BOIS,n=32,k=20)
        for s in (-1,1):ell(m,(x+s*.050,.51,.135),(.034,.019,.012),ENCRE,n=20,k=12)
        ell(m,(x,.452,.144),(.031,.050,.029),(IVOIRE,ROUILLE,POMME)[j],n=24,k=12)
        m.courbe([(x-.064,.374,.121),(x,.361,.151),(x+.064,.374,.121)],.012,BRUN,BOIS,10,lisser=True)

def construire():
    d=Interieur(ID,"Atelier des marionnettes de récit","Porte du théâtre des récits",SEUIL,DEHORS,ambiance="boutique",recul=1.62)
    d.plan.update(superpose=True,court="Marionnettes",largeur_entree=1.66,largeur_sortie=1.66,portee=3.10,accueil=1.46,
                    eclairage={"fond":"a4acbe","ambiant":"d9c8b7","energie":.27,"brume":"b2a7b3","densite":.002,"lueur":.31})
    sx=1.226218303;sy=1.296599984;sz=1.366597486
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"cfbaa9",.93),(1,H,U-.19,"d5c9b9",.73)):
        def baies(j,n,w,e):
            res=[]
            for i in range(n):
                u=-(i+.5-n/2)*w/n
                if j==0 and niveau==0 and i==n//2:
                    res.append(huis(0,2.771253365,3.555277157,ferme=True,couleur=NOYER,modele="PorteConteur"));continue
                typ="clos" if (i+6*4+j*5+niveau*3)%11==3 else "depoli"
                res.append(BaieConteur(u,min(1.37*e,w/n*.426),(1.548 if niveau else 1.937)*sy,(1.376 if niveau else 1.481)*sy,typ,f"Conteur{niveau}{int(j%2)}"+typ.title(),FUMEE))
            return res
        mur(d,0,R,2*B,ht,y=y,a=pi,baies=baies(0,5,20.404272566,sx),ton=col,lambris=lambris,bois=NOYER)
        mur(d,0,F,2*B,ht,y=y,baies=baies(2,4,20.404272566,sx),ton=col,lambris=lambris,bois=NOYER)
        for side,j in ((-1,3),(1,1)):mur(d,side*B,(F+R)/2,R-F,ht,y=y,a=side*pi/2,baies=baies(j,2,13.993958256,sz),ton=col,lambris=lambris,bois=NOYER)
    sol(d,-B,B,F,R,mat=BOIS,teintes=("a58b73","b4987c","a18a77","b29173"),module=(1.74,.35),joindre=.011)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-4.76,4.76,-11.78,1.72),teinte=BOISF,lames=("a18876","b39982","aa8d78","a88778"))
    d.plan["vues"]["montee"][0]=-5.696;d.plan["vues"]["descente"][0]=5.726
    def meuble(n,xyz,a,f,dim,station,*args):
        d.serie(n,xyz,a,f,*args);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("TheatrePrive",(-5.20,0,-8.60),0,theatre,(4.66,3.56,1.80),("Scène",-5.20,-6.82))
    meuble("BancConteurs",(-5.20,0,-4.62),pi,banc_spectacle,(2.86,1.12,.68),("Spectateurs",-5.20,-5.70),0)
    meuble("BancConteursHaut",(-5.20,0,-2.61),pi,banc_spectacle,(2.86,1.12,.68),("Banc",-5.20,-1.64),1)
    meuble("ConsoleBillets",(3.65,0,-2.87),0,console_entree,(3.18,2.28,1.14),("Accueil",3.65,-1.42))
    meuble("ArmoireMarionnettes",(8.40,0,-3.78),pi/2,armoire_poupees,(3.22,3.03,.98),("Marionnettes",6.91,-3.78))
    meuble("EtabliCostumes",(6.88,0,-7.12),0,etabli_costumes,(3.27,2.06,1.35),("Costumes",6.88,-5.72))
    meuble("ReserveCostumes",(8.33,0,-9.60),pi/2,reserve_costumes,(3.13,2.68,.96),("Réserve",6.85,-9.60))
    meuble("AffichePersonnages",(-8.98,0,-5.56),-pi/2,affiche,(1.48,2.05,.23),("Affiche",-7.83,-5.56))
    d.serie("FlancMasques",(.75,.60,-10.78),0,flanc_theatre)
    tapis(d.lot("TapisTheatre"),-5.20,0,-5.70,2.90,1.35,ROUGE)
    tapis(d.lot("TapisAccueil"),0,0,-2.41,2.30,2.50,FUMEE)
    # Rez-de-chaussée haut ouvert, étage organisé en atelier et logis clos.
    mur(d,2.80,-3.80,6.20,U-.22,y=H,a=pi/2,cloison=True,ep=.19,bois=FUMEE,lambris=.75,baies=[huis(.13,1.74,2.60,modele="PorteLogisConteur")])
    meuble("ArmoireMarionnettes",(-8.37,H,-3.57),-pi/2,armoire_poupees,(3.22,3.03,.98),("Acteurs",-6.91,-3.57))
    meuble("EtabliPreparation",(-3.85,H,-4.15),0,etabli_costumes,(3.27,2.06,1.35),("Finition",-3.85,-2.74),True)
    meuble("ReserveCostumes",(-8.33,H,-8.26),-pi/2,reserve_costumes,(3.13,2.68,.96),("Textiles",-6.85,-8.26))
    meuble("ConsoleBillets",(-2.87,H,-8.35),0,console_entree,(3.18,2.28,1.14),("Récits",-2.87,-6.86))
    meuble("LitConteur",(6.51,H,-3.77),0,lit_conteur,(1.96,1.78,2.38),("Chambre",4.92,-3.77))
    meuble("ChevetConteur",(8.25,H,-4.93),0,chevet_lecture,(.85,1.36,.74),("Chevet",8.25,-3.64))
    meuble("CoffreConteur",(8.20,H,-1.35),pi,coffre_conteur,(1.50,1.18,.88),("Linge",8.20,-2.57))
    meuble("SalonConteur",(6.20,H,-8.36),0,salon_conteur,(1.57,1.10,2.43),("Lecture",6.20,-6.58))
    meuble("AfficheScenario",(.70,H,-2.15),0,affiche,(1.48,2.05,.23),("Scénarios",.70,-.92),1)
    tapis(d.lot("TapisChambre"),4.91,H,-3.65,1.15,2.48,FUMEE)
    tapis(d.lot("TapisSalon"),6.20,H,-8.36,2.74,3.06,ROUGE)
    for y,ceil,poses in ((0,H-.26,((-5.20,-7.45,1.86),(-5.2,-4.62,1.50),(-8.0,-5.56,1.30),(3.65,-2.87,1.48),(7.2,-3.78,1.60),(6.88,-7.12,1.50),(7.0,-9.60,1.20),(0,-2.40,1.06))),(H,H+U-.25,((-7,-3.57,1.40),(-3.85,-4.15,1.55),(-7,-8.26,1.30),(-2.87,-8.35,1.45),(6.51,-3.77,1.26),(8.2,-1.35,1.22),(6.20,-8.36,1.44),(.70,-2.15,1.25)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.48,ceil,taille=.38,teinte="fbe3c5",niveau=e,rayon=4.8)
    # Focales additionnelles, pas de lampes invisibles hors gabarit.
    d.lumiere((-5.2,2.92,-7.46),"ffd1a3",3.58,2.0,.62)
    d.lumiere((-3.75,2.3,-7.2),"debcbd",2.5,1.02,.52)
    for nom,pos,target,fov,level in (
        ("arrivee",(0,1.67,-1.52),(-5.20,2.12,-8.60),64,0),
        ("scene",(-5.2,1.67,-3.70),(-5.2,2.01,-8.60),66,0),
        ("personnage_detail",(-5.2,1.67,-6.82),(-6.32,1.75,-8.47),41,0),
        ("renard_detail",(-5.2,1.67,-6.82),(-5.2,1.70,-8.47),38,0),
        ("oiseau_detail",(-5.2,1.67,-6.82),(-4.1,1.79,-8.47),40,0),
        ("rideau_detail",(-5.2,1.67,-6.82),(-3.5,1.90,-8.41),43,0),
        ("spectateurs",(-5.2,1.67,-5.70),(-5.2,1.68,-8.60),67,0),
        ("banc",(-5.2,1.67,-1.64),(-5.2,.64,-2.61),62,0),
        ("affiche",(-7.83,1.67,-5.56),(-8.98,1.46,-5.56),62,0),
        ("accueil",(3.65,1.67,-1.42),(3.02,1.78,-2.94),60,0),
        ("marionnettes",(6.91,1.67,-3.78),(8.40,1.57,-3.78),64,0),
        ("costumes",(6.88,1.67,-5.72),(6.01,1.70,-7.12),61,0),
        ("reserve",(6.85,1.67,-9.60),(8.33,1.48,-9.60),62,0),
        ("flanc",(.75,1.67,-9.52),(.75,1.07,-10.78),61,0),
        ("acteurs",(-6.91,H+1.67,-3.57),(-8.37,H+1.57,-3.57),64,1),
        ("finition",(-3.85,H+1.67,-2.74),(-4.72,H+1.66,-4.15),61,1),
        ("montage_detail",(-3.85,H+1.67,-2.74),(-3.60,H+1.07,-4.27),55,1),
        ("textiles",(-6.85,H+1.67,-8.26),(-8.33,H+1.48,-8.26),62,1),
        ("recits",(-2.87,H+1.67,-6.86),(-3.50,H+1.77,-8.42),62,1),
        ("chambre",(4.92,H+1.67,-3.77),(6.51,H+.85,-3.77),65,1),
        ("chevet",(8.25,H+1.67,-3.64),(8.07,H+1.24,-5.03),62,1),
        ("linge",(8.20,H+1.67,-2.57),(8.20,H+.78,-1.35),59,1),
        ("lecture",(6.20,H+1.67,-6.58),(6.20,H+.93,-8.36),63,1),
        ("scenarios",(.70,H+1.67,-.92),(.70,H+1.37,-2.15),58,1),
        ("logis_general",(3.70,H+1.67,-3.67),(7.05,H+.95,-3.35),69,1)
    ):d.vue(nom,pos,target,fov,level)
    d.plan["parcours"]=[[0,-1.46],[3.65,-1.42],[6.91,-1.42],[6.91,-3.78],[6.88,-5.72],[6.85,-5.72],[4.70,-5.72],[4.70,-9.60],[6.85,-9.60],[4.70,-9.60],[.75,-9.52],[-2.2,-9.52],[-2.2,-6.82],[-5.20,-6.82],[-7.45,-6.82],[-7.83,-5.56],[-7.45,-5.70],[-5.20,-5.70],[-7.45,-5.70],[-7.45,-1.64],[-5.20,-1.64],[-2.20,-1.64],[-2.20,-10.50],[-5.696,-10.50],[-5.696,-11.78],[-4.76,-11.78],[4.76,-11.78,H],[5.726,-11.78,H],[5.726,-10.46,H],[8.25,-10.46,H],[8.25,-6.58,H],[6.20,-6.58,H],[4.92,-6.58,H],[4.92,-3.77,H],[4.92,-2.20,H],[8.20,-2.20,H],[8.20,-2.57,H],[8.25,-3.64,H],[8.20,-2.57,H],[8.20,-2.20,H],[4.92,-2.20,H],[3.80,-3.67,H],[2.80,-3.67,H],[2.04,-3.67,H],[2.04,-.92,H],[.70,-.92,H],[-3.85,-.92,H],[-3.85,-2.74,H],[-6.91,-2.74,H],[-6.91,-3.57,H],[-6.85,-8.26,H],[-6.85,-6.86,H],[-2.87,-6.86,H],[.93,-6.86,H],[.93,-10.46,H],[5.726,-10.46,H],[5.726,-11.78,H],[4.76,-11.78,H],[-4.76,-11.78],[-5.696,-11.78],[-5.696,-10.50],[-2.20,-10.50],[-2.20,-1.52],[0,-1.46]]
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
