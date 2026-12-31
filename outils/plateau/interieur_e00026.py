"""E00026 : atelier de cartographie imaginaire, sans géographie canonique.
Blender --background --factory-startup --threads 1 --python-exit-code 1 --python interieur_e00026.py -- RACINE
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
CLE="e00026"; SCENE="CartographeE00026"
L,D=23.203555847,12.888275751
H0,H=3.851105600,3.335265502; H2=H0+H
SEUIL=(2702.580249939,1210.136577759)
DEHORS=(-.366176410,.930545451); DOOR_W,DOOR_H=3.151444484,2.940610291
X=L/2-.18; ZF=-.125; ZR=-D+.18
PETROLE="385c67"; ENCRE="4a5150"; OR="ba965e"; SABLE="d5c1a0"; BOIS_D="72563d"; LIN="e4d7b8"; NOIX="504238"; FORET="778d6c"; RIVIERE="789da4"; PIERRE="acaca2"
PAV=("a6aeac","c0bdb0","aeb5b0","b3b0a7")
LAMES=("bd9f79","bfa786","b0906e","c3a781")
PALETTE=Palette("836b52","c1a580","3c5355","ad9458","547981","e4d9c0")
LOGIS=Palette("755845","b79a83","4d4140","ad955f","a18767","e6d3b3")

def graphique(m,w,h,mode,point):
    """Petit dessin topographique original, non cartographie d'Aincrad.
    point(u,v,relief) transforme le plan du dessin dans son espace."""
    def face(ps,ton,relief=.012):
        m.face([point(u,v,relief) for u,v in ps],ton,ÉTOFFE)
    def line(ps,ton,r=.006):
        m.courbe([point(u,v,.023) for u,v in ps],r,ton,ÉTOFFE,5)
    face([(-.48*w,-.47*h),(.48*w,-.47*h),(.48*w,.47*h),(-.48*w,.47*h)],"daccae",.004)
    # Trois contours fermés aux silhouettes distinctes, dessin à l'encre.
    for k in range(3):
        cx=w*(.12-.14*k);cy=h*(-.04+.04*k)
        pts=[]
        for i in range(18):
            a=tau*i/18
            rad=(1+.22*sin(3*a+mode*.7)+.09*cos(5*a+mode))*(.31-.075*k)
            pts.append((cx+w*rad*cos(a),cy+h*rad*.72*sin(a)))
        for i in range(len(pts)):
            j=(i+1)%len(pts)
            face([(cx,cy),pts[i],pts[j]],("b8bf96","9eae89","8f9b72")[k],.009+.003*k)
        line(pts+[pts[0]],FORET,.0048)
    # Ligne sinueuse et points de relevés. Aucun vrai tracé de lieu.
    line([(w*(-.33+.047*i),h*(.20*sin(i*.69+mode)-.06*cos(i*.33))) for i in range(15)],RIVIERE,.013)
    for k in range(7):
        x=w*(-.23+.065*k);v=h*(.12*sin(k*1.7+mode))
        line([(x-.018,v-.013),(x,v+.025),(x+.018,v-.013)],ENCRE,.006)
    line([(-.43*w,-.40*h),(-.18*w,-.40*h)],ENCRE,.0045)
    for i in range(6):
        x=-.43*w+i*.05*w
        line([(x,-.41*h),(x,-.39*h)],ENCRE,.0043)
    # Rose des vents, sans lettrage inventé.
    cx=.34*w;cy=.30*h;r=.102*min(w,h)
    pts=[(cx+r*cos(tau*i/28),cy+r*sin(tau*i/28)) for i in range(28)]
    line(pts+pts[:1],OR,.007)
    for i in range(8):
        a=tau*i/8;b=a+.22;c=a-.22;rr=r*(1.15 if not i%2 else .65)
        face([(cx,cy),(cx+.21*r*cos(b),cy+.21*r*sin(b)),(cx+rr*cos(a),cy+rr*sin(a)),(cx+.21*r*cos(c),cy+.21*r*sin(c))],ENCRE if i%2 else OR,.024)

def carte_mur(m,mode):
    m.taille_douce((0,0,-.045),(2.32,1.34,.13),NOIX,BOIS,coupe=.055)
    cadre(m,0,0,.03,2.22,1.24,.085,OR,profondeur=.037)
    graphique(m,2.05,1.12,mode,lambda u,v,r:(u,v,.046+r))

def rouleau(m,mode):
    w=.62+.07*(mode%3);r=.055+.012*(mode%3)
    m.fut((-w*.5,0,0),(w*.5,0,0),r,r,LIN,ÉTOFFE,12)
    m.fut((-w*.53,0,0),(-w*.5,0,0),r*.45,r*.45,BOIS_D,BOIS,10)
    m.fut((w*.50,0,0),(w*.53,0,0),r*.45,r*.45,BOIS_D,BOIS,10)
    for x in (-w*.32,w*.32):
        m.courbe([(x,r*cos(tau*i/14),r*sin(tau*i/14)) for i in range(15)],.009,OR if mode%2 else PETROLE,ÉTOFFE,5)

def casier_cartes(m,mode):
    # Tubes de carte, rayonnage bas et cases individuelles.
    m.taille_douce((0,1.08,-.24),(2.50,2.16,.11),NOIX,BOIS,coupe=.035)
    for x in (-1.20,1.20):
        m.taille_douce((x,1.08,0),(.14,2.16,.60),PETROLE,BOIS,coupe=.024)
    for y in (.05,.38,.72,1.06,1.40,1.74,2.105):
        m.taille_douce((0,y,0),(2.48,.065,.66),BOIS_D,BOIS,coupe=.016)
    for x in (-.60,0,.60):
        m.taille_douce((x,1.06,.02),(.055,2.10,.61),NOIX,BOIS,coupe=.012)
    for j in range(6):
        for i in range(4):
            x=(i-1.5)*.59;y=.155+.34*j
            if (i+j+mode)%5==0:continue
            # Rangement des rouleaux dans des compartiments, axe vers le joueur.
            rr=.066+.010*((i+j)%3);p=.45
            m.fut((x,y,-.17),(x,y,.27),rr,rr,LIN,ÉTOFFE,12)
            m.fut((x,y,.27),(x,y,.30),rr*.42,rr*.42,BOIS_D,BOIS,10)
            if j%2==0:
                m.boule((x+.14,y-.035,.23),(.047,.050,.037),OR,LAITON,8,4)
        m.taille_douce((0,.086+j*.34,.326),(2.45,.025,.023),OR,LAITON,coupe=.005)
    m.taille_douce((0,2.16,.02),(2.63,.10,.72),PETROLE,BOIS,coupe=.030)

def compas(m):
    # Instrument décoratif fermé, deux jambes convergeant au même pivot.
    for s in (-1,1):
        m.poutre((s*.19,0,-.19),(s*.036,.013,.18),.031,OR,LAITON)
        m.fut((s*.19,.01,-.19),(s*.22,.01,-.25),.018,.007,"5d605f",FER,6)
    m.boule((0,.028,.18),(.062,.025,.062),NOIX,BOIS,12,6)
    m.boule((0,.056,.18),(.026,.015,.026),OR,LAITON,10,5)

def boussole(m):
    m.fut((0,0,0),(0,.055,0),.16,.16,NOIX,BOIS,18)
    m.fut((0,.058,0),(0,.073,0),.137,.137,LIN,ÉMAIL,18)
    m.couronne(0,.073,0,.148,.019,OR,LAITON,22)
    for i in range(8):
        a=tau*i/8
        m.courbe([(.10*cos(a),.076,.10*sin(a)),(.119*cos(a),.076,.119*sin(a))],.006,ENCRE,FER,5)
    m.face([(-.024,.08,0),(0,.08,.113),(.024,.08,0)],PETROLE,ÉMAIL)
    m.face([(.024,.08,0),(0,.08,-.113),(-.024,.08,0)],OR,ÉMAIL)
    m.boule((0,.089,0),(.021,.013,.021),OR,LAITON,8,5)

def table_releves(m,mode):
    """Planche à dessin légèrement inclinée, deux tréteaux et instruments."""
    for x in (-1.09,1.09):
        for z in (-.43,.43):m.poutre((x,.035,z),(x*.95,.91,z*.80),.135,BOIS_D,BOIS)
        m.taille_douce((x,.37,0),(.15,.12,.87),NOIX,BOIS,coupe=.022)
    m.taille_douce((0,.40,0),(2.15,.095,.46),PETROLE,BOIS,coupe=.026)
    # Plateau horizontal puis planche de travail oblique montée dessus.
    m.taille_douce((0,.92,0),(2.75,.145,1.27),BOIS_D,BOIS,coupe=.065)
    def point(u,v,r):return (u,1.015+.37*(v+.43)+r,-v)
    ring=[(-1.12,-.43),(1.12,-.43),(1.12,.43),(-1.12,.43)]
    m.face([point(u,v,0) for u,v in ring],NOIX,BOIS)
    for i in range(4):
        a,b=ring[i],ring[(i+1)%4]
        m.face([point(*a,-.06),point(*b,-.06),point(*b,0),point(*a,0)],PETROLE,BOIS)
    graphique(m,2.0,.76,mode,point)
    for x in (-1.17,1.17):
        m.poutre((x,1.0,-.37),(x,1.33,-.37),.09,BOIS_D,BOIS)
    with m.repere(1.24,1.0,.26):boussole(m)
    with m.repere(-1.22,1.0,.26,.1):compas(m)
    with m.repere(.0,.994,.51):ecritoire(m,mode)

def terrain(m,mode):
    """Relief miniature, assemblage de bois/pierre, courbes non canoniques."""
    m.taille_douce((0,.46,0),(3.1,.92,1.94),PETROLE,BOIS,coupe=.085)
    m.taille_douce((0,.98,0),(3.22,.14,2.02),BOIS_D,BOIS,coupe=.072)
    # Relief basse résolution, une seule grille sans répétition des cellules.
    def haut(x,z):
        if mode==2:
            # Highland ledge and two unequal foothills with low sinuous valley, not same hills.
            return 1.075+.29*exp(-((x+.96)**2/.34+(z+.43)**2/.22))+.38*exp(-((x-.18)**2/.38+(z-.31)**2/.21))+.19*exp(-((x-.93)**2/.25+(z+.44)**2/.18))
        return 1.075+.36*exp(-((x+.70)**2+(z-.10)**2)/.28)+.27*exp(-((x-.73)**2+(z+.31)**2)/.36)
    nx,nz=13,9
    for j in range(nz):
        for i in range(nx):
            x0=-1.42+2.84*i/nx;x1=-1.42+2.84*(i+1)/nx
            z0=-.87+1.74*j/nz;z1=-.87+1.74*(j+1)/nz
            pts=[(x0,haut(x0,z0),z0),(x0,haut(x0,z1),z1),(x1,haut(x1,z1),z1),(x1,haut(x1,z0),z0)]
            yy=sum(q[1] for q in pts)/4
            ton=("a8ac86","889674","79846f","a49d88")[min(3,int(max(0,(yy-1.08))*9))]
            m.face(pts,ton,GRÈS)
    pts=[(-1.39+i*2.78/28,0,(.35*sin(i*.23+.80)-.10*cos(i*.49)) if mode==2 else .28*sin(i*.36+mode)) for i in range(29)]
    m.courbe([(x,haut(x,z)+.024,z) for x,_,z in pts],.025,RIVIERE,ÉMAIL,6)
    for x,z in (((-1.11,.57),(.46,-.55),(1.05,.60),(.05,-.16)) if mode==2 else ((-.95,-.64),(.86,.61),(.12,-.43))):
        y=haut(x,z)
        m.taille_douce((x,y+.042,z),(.14,.08,.11),LIN,GRÈS,coupe=.012)
    # Panneaux de façade, coins du socle et repère de rose des vents.
    for x in (-1.22,0,1.22):
        cadre(m,x,.49,.977,.61,.58,.055,OR,profondeur=.035)
    losange(m,0,.49,1.004,.15,.15,LIN,BOIS,.017)

def carte_debout(m,mode):
    """Porte-carte sur chevalet tripode."""
    for x in (-.68,.68):
        m.poutre((x,.04,.32),(x*.87,1.92,-.22),.11,BOIS_D,BOIS)
    m.poutre((0,.05,-.46),(0,1.60,-.18),.12,NOIX,BOIS)
    m.taille_douce((0,.84,.13),(1.53,.1,.23),BOIS_D,BOIS,coupe=.025)
    with m.repere(0,1.46,.11):
        m.taille_douce((0,0,-.045),(1.55,1.15,.11),NOIX,BOIS,coupe=.035)
        graphique(m,1.42,1.02,mode,lambda u,v,r:(u,v,.024+r))

def ecritoire(m,mode):
    # Low inkpot with recessed top, quill on rest, straightedge and short marked notes.
    with m.repere(-.48,0,0):
        tour(m,(0,0,0),[(0,.044),(.014,.064),(.060,.060),(.075,.035),(.075,.027),(.042,.026),(.018,.009)],PETROLE,ÉMAIL,16,boucher=True)
        m.fut((0,.042,0),(0,.047,0),.024,.024,ENCRE,PLEIN,12)
    m.taille_douce((-.12,.012,0),(.38,.022,.085),LIN,ÉTOFFE,coupe=.008,k=0)
    for i in range(4):m.poutre((-.25+.053*i,.026,-.018),(-.21+.053*i,.026,-.018),.003,ENCRE,ÉTOFFE)
    m.taille_douce((.40,.011,0),(.40,.022,.062),BOIS_D,BOIS,coupe=.008,k=0)
    for i in range(7):m.poutre((.24+i*.052,.024,-.017),(.24+i*.052,.024,.002),.003,ENCRE,ÉTOFFE)
    # Feather with central calamus lying beside inkpot.
    m.courbe([(-.27,.023,.039),(-.10,.033,.065),(.05,.037,.066)],.005,NOIX,BOIS,6)
    m.face([(-.10,.034,.065),(-.055,.046,.039),(.06,.040,.066),(-.025,.040,.085)],LIN,ÉTOFFE)


def rayon_reliefs(m,mode):
    # Archive of test pieces and cardboard cases, visibly used instead of empty rack.
    for x in (-1.20,1.20):m.taille_douce((x,1.20,0),(.08,2.4,.62),PETROLE,BOIS,coupe=.020,k=1)
    for y in (.08,.68,1.27,1.88,2.38):m.taille_douce((0,y,0),(2.43,.095,.64),BOIS_D,BOIS,coupe=.016,k=0)
    m.taille_douce((0,1.24,-.285),(2.38,2.26,.06),NOIX,BOIS,coupe=.013,k=0)
    for y,k in ((.128,0),(.728,1),(1.318,2),(1.928,0)):
        for i in range(3):
            x=(i-1)*.70
            if k==1:
                with m.repere(x,y+.069,.06,.12*(i-1)):rouleau(m,(i+k)%3)
            elif k==2:
                m.taille_douce((x,y+.096,.05),(.58,.19,.40),SABLE,BOIS,coupe=.028,k=0)
                cadre(m,x,y+.095,.259,.51,.15,.025,OR,profondeur=.019)
                for j in range(3):m.boule((x+(j-1)*.14,y+.21,.06),(.065,.032,.05),(PIERRE,FORET,RIVIERE)[j],GRÈS,9,5)
            else:
                m.taille_douce((x,y+.106,0),(.56,.21,.48),NOIX,BOIS,coupe=.030,k=0)
                m.taille_douce((x,y+.214,0),(.58,.035,.50),BOIS_D,BOIS,coupe=.014,k=0)
                m.taille_douce((x,y+.108,.252),(.25,.10,.018),LIN,ÉTOFFE,coupe=.012)


def objets_logis(m,mode):
    # Notebook, folded map, cup and personal bookmark; a domestic occupied surface, not a second archive.
    m.taille_douce((-.24,.024,.02),(.34,.048,.25),NOIX,BOIS,coupe=.018)
    m.taille_douce((-.24,.051,.02),(.32,.021,.23),LIN,ÉTOFFE,coupe=.008)
    m.taille_douce((-.24,.067,.02),(.35,.014,.25),PETROLE,BOIS,coupe=.008)
    m.courbe([(-.22,.075,.132),(-.23,.035,.150),(-.24,.006,.160)],.007,OR,ÉTOFFE,6)
    with m.repere(.26,0,.08):
        tour(m,(0,0,0),[(0,.052),(.017,.065),(.133,.078),(.145,.076),(.145,.063),(.028,.044)],LIN,ÉMAIL,20,boucher=True,nuance=.025)
    m.taille_douce((.12,.025,-.18),(.36,.040,.22),SABLE,ÉTOFFE,coupe=.017,k=0)
    for e in (-1,1):m.poutre((.12+e*.07,.047,-.27),(.12+e*.07,.047,-.095),.005,OR,ÉTOFFE)


def caisse_lecture(m,mode):
    # Low chest-top book and folded fabric, remains within chest footprint.
    m.taille_douce((-.20,.036,0),(.36,.064,.30),NOIX,BOIS,coupe=.017,k=0)
    m.taille_douce((-.20,.071,0),(.34,.018,.28),LIN,ÉTOFFE,coupe=.007,k=0)
    m.taille_douce((-.20,.087,0),(.37,.017,.30),PETROLE,BOIS,coupe=.008,k=0)
    for j in range(3):m.taille_douce((.28,.025+j*.044,0),(.43,.044,.33),(LIN, SABLE,PETROLE)[j],ÉTOFFE,coupe=.019,k=0)

def lettres_logis(m,mode):
    m.taille_douce((0,0,-.045),(1.72,.88,.12),NOIX,BOIS,coupe=.034)
    cadre(m,0,0,.033,1.66,.82,.055,OR,profondeur=.029)
    # Three personal paper notes with abstract handwriting, no real text.
    for i in range(3):
        x=(i-1)*.43;y=.02*sin(i*1.7)
        m.taille_douce((x,y,.036),(.36,.58,.024),SABLE if i%2 else LIN,ÉTOFFE,coupe=.026)
        m.boule((x,y+.25,.055),(.018,.014,.01),OR,LAITON,8,4)
        for j in range(6):m.poutre((x-.12,y+.15-j*.051,.053),(x+.10-.027*(j%3),y+.15-j*.051,.053),.004,ENCRE,ÉTOFFE)


def construit():
    d=Interieur(100026,"Cartographie des chemins d'encre","Porte du cartographe",SEUIL,DEHORS,ambiance="boutique",recul=2.70)
    d.plan.update(court="Cartographe",superpose=True,largeur_entree=1.38,largeur_sortie=1.38,portee=3.5,accueil=1.71,regard=-0.11,orientation_accueil=-1.37,
        eclairage={"fond":"a4bac0","ambiant":"e0e5df","energie":.31,"brume":"a0aaa4","densite":.0024,"lueur":.32},
        axe=[[0,0],[0,-1.71],[0,-3.1],[-8.5,-3.1],[-8.5,-5.0]],
        parcours=[[0,-3.1,0],[-8.5,-3.1,0],[-8.5,-5.0,0],[-7.6,-5.0,0],[1.3,-5.0,H0],[2.25,-5.0,H0],
          [2.25,-6.85,H0],[-4.0,-6.85,H0],[-7.5,-7.2,H0],[-4.0,-6.85,H0],[4.1,-6.85,H0],[4.1,-9.2,H0],[3.1,-9.2,H0],
          [-5.3,-9.2,H2],[-6.3,-9.2,H2],[-6.6,-6.5,H2],[-3.1,-6.5,H2],[2.3,-6.5,H2],[4.8,-6.5,H2],
          [2.3,-6.5,H2],[-3.1,-6.5,H2],[-6.6,-6.5,H2],[-6.3,-9.2,H2],[-5.3,-9.2,H2],
          [3.1,-9.2,H0],[4.1,-9.2,H0],[4.1,-6.85,H0],[2.25,-6.85,H0],[2.25,-5.0,H0],[1.3,-5.0,H0],
          [-7.6,-5.0,0],[-8.5,-5.0,0],[-8.5,-3.1,0],[0,-3.1,0],[0,-1.42,0]])
    f=X-.145;r=ZR+.12;mid=(ZR+ZF)/2;dep=ZF-ZR
    sol(d,-f,f,r,.025,teintes=PAV,mat=GRÈS,module=(1.15,.98),joindre=.008)
    for niveau,y,h in [(0,0,H0-.16),(1,H0,H-.15),(2,H2,H-.12)]:
        baies=[Baie(-6.3,1.56,2.04,1.58,"jour","CartF"+str(niveau)+"A",PETROLE),Baie(6.3,1.56,2.04,1.58,"jour","CartF"+str(niveau)+"B",PETROLE)]
        if niveau==0:baies.insert(1,huis(0,DOOR_W,DOOR_H,ferme=True,couleur=PETROLE))
        else:baies.insert(1,Baie(0,1.47,1.90,1.58,"jour","CartF"+str(niveau)+"C",PETROLE))
        mur(d,0,ZF,2*X,h,y=y,a=pi,ep=.24,baies=baies,ton=("e3dfd1","d8e0de","dcd3bd")[niveau],bois=PETROLE,lambris=.86)
        mur(d,0,ZR,2*X,h,y=y,ep=.24,ton=("d2d7d0","e1e2d9","d9d2c2")[niveau],bois=NOIX,lambris=.81)
        for s in (-1,1):
            mur(d,s*X,mid,dep,h,y=y,a=s*pi/2,ep=.24,ton=("ced9d8","d6e0d8","e0d4bf")[niveau],bois=PETROLE,lambris=.80)
    hx0,hx1,hz0,hz1=-8.20,1.3,-6.28,-3.72
    for x0,x1,z0,z1 in [(-f,f,r,hz0),(-f,f,hz1,.025),(-f,hx0,hz0,hz1),(hx1,f,hz0,hz1)]:
        sol(d,x0,x1,z0,z1,y=H0,teintes=LAMES,mat=BOIS,module=(3.05,.34),joindre=.005)
        poutres(d,x0,x1,z0,z1,H0-.26,ton=NOIX,portee=2.3,aisseliers=False)
    escalier(d,-7.6,hx1,-5.0,1.75,H0,n=24,ouvert=False,retour=None,couleur=PETROLE)
    g=d.lot("GardeCheminsEncre","Charpente")
    for z in (hz0+.09,hz1-.09):
        with g.repere((hx0+hx1)/2,H0,z):garde(g,hx1-hx0,barre=PETROLE,ornes=False)
        d.bloc(((hx0+hx1)/2,H0+.53,z),(hx1-hx0,1.06,.12),plan=False)
    with g.repere(hx0,H0,(hz0+hz1)/2,pi/2):garde(g,hz1-hz0,barre=PETROLE,ornes=False)
    d.bloc((hx0,H0+.53,(hz0+hz1)/2),(.12,1.06,hz1-hz0),plan=False)
    fx0,fx1,fz0,fz1=-5.3,3.8,-10.48,-7.92
    for x0,x1,z0,z1 in [(-f,f,r,fz0),(-f,f,fz1,.025),(-f,fx0,fz0,fz1),(fx1,f,fz0,fz1)]:
        sol(d,x0,x1,z0,z1,y=H2,teintes=("a68b7c","bda58e","ad9781","c5b099"),mat=BOIS,module=(3.05,.33),joindre=.005)
        poutres(d,x0,x1,z0,z1,H2-.26,ton=NOIX,portee=2.3,aisseliers=False)
    escalier(d,3.1,fx0,-9.2,1.75,H2,bas=H0,n=20,ouvert=False,retour=None,couleur=PETROLE)
    for z in (fz0+.09,fz1-.09):
        with g.repere((fx0+fx1)/2,H2,z):garde(g,fx1-fx0,barre=PETROLE,ornes=False)
        d.bloc(((fx0+fx1)/2,H2+.53,z),(fx1-fx0,1.06,.12),plan=False)
    with g.repere(fx1,H2,(fz0+fz1)/2,pi/2):garde(g,fz1-fz0,barre=PETROLE,ornes=False)
    d.bloc((fx1,H2+.53,(fz0+fz1)/2),(.12,1.06,fz1-fz0),plan=False)
    poutres(d,-f,f,r,ZF-.13,H2+H-.19,ton=NOIX,portee=2.35,aisseliers=True)

    # Séries métriques, appui AABB orthogonal. Les variantes sont spécifiques à E26.
    def série(nom,fn,mode,x,z,y,w,p,h,a=0.):
        d.serie(nom,(x,y,z),a,fn,mode)
        c,s=abs(cos(a)),abs(sin(a))
        d.bloc((x,y+h*.5,z),(w*c+p*s,h,w*s+p*c))
    def meuble(s,x,z,y,a=0.):return placer(d,s,x,z,y,a)
    # Rez : exposition de relevés, maquette de relief et rayonnages.
    for x,z,angle,mode in [(-5.1,-1.85,pi,0),(5.0,-1.78,pi/2,1),(-9.57,-1.85,0,2),(9.05,-2.16,0,1)]:
        série("CarteDebout"+str(mode),carte_debout,mode,x,z,0,1.64,.98,2.05,angle)
    série("ReliefEncreA",terrain,0,4.35,-5.10,0,3.24,2.04,1.50)
    série("TableReleveA",table_releves,0,-4.32,-8.40,0,2.78,1.30,1.42)
    for x,z,a,k in [(-10.68,-7.75,-pi/2,0),(10.65,-5.40,pi/2,1),(-5.17,-12.05,0,2),(5.35,-12.05,0,1)]:
        série("CasierCartes"+str(k),casier_cartes,k,x,z,0,2.66,.75,2.22,a)
    meuble(Meuble("table","treteaux",2.4,1.1,.94,26001,PALETTE),4.45,-8.9,0)
    for i in range(3):
        d.serie("RouleauEncre"+str(i),(3.66+i*.79,.94+.067+.012*i,-8.9),i*.25,rouleau,i)
    meuble(Meuble("rangement","commode",2.30,.72,1.16,26002,PALETTE),10.55,-9.6,0,pi/2)
    meuble(Meuble("banc","coffre_siege",2.20,.67,.59,26003,PALETTE),7.65,-7.25,0)
    # Atelier de relevés haut : chaque variante de métier différente des fonds.
    série("TableReleveB",table_releves,1,-5.82,-1.95,H0,2.78,1.30,1.42,pi)
    série("TableReleveC",table_releves,2,5.55,-2.08,H0,2.78,1.30,1.42,pi)
    série("ReliefEncreB",terrain,2,7.88,-9.80,H0,3.24,2.04,1.50)
    for x,z,a,k in [(-10.68,-3.25,-pi/2,0),(10.65,-3.5,pi/2,1),(-7.17,-12.05,0,2),(-2.95,-12.05,0,0),(3.75,-12.05,0,1)]:
        série("CasierCartes"+str(k),casier_cartes,k,x,z,H0,2.66,.75,2.22,a)
    meuble(Meuble("table","etabli",2.60,1.05,1.0,26004,PALETTE),-7.75,-9.4,H0)
    for i in range(3):
        d.serie("RouleauEncre"+str(i),(-8.54+i*.79,H0+1.0+.067+.012*i,-9.4),i*.25,rouleau,i)
    meuble(Meuble("banc","dossier",1.94,.62,1.10,26005,PALETTE),-10.0,-6.75,H0,-pi/2)
    série("RayonReliefs",rayon_reliefs,0,10.55,-8.55,H0,2.50,.69,2.45,pi/2)
    # Logis supérieur, lecture, archives.
    meuble(Meuble("lit","alcove",1.75,2.13,1.48,26007,LOGIS),-8.30,-3.2,H2,-pi/2)
    meuble(Meuble("lit","baldaquin",1.58,2.15,2.42,26008,LOGIS),8.35,-3.0,H2,-pi/2)
    meuble(Meuble("rangement","coffre",1.80,.76,.72,26009,LOGIS),-9.78,-9.80,H2,-pi/2)
    d.serie("CaisseLecture",(-9.78,H2+.72,-9.80),-pi/2,caisse_lecture,0)
    meuble(Meuble("banc","coffre_siege",1.52,.55,.49,26014,LOGIS),-7.92,-10.80,H2)
    d.serie("CaisseLecture",(-7.92,H2+.49,-10.80),0,caisse_lecture,0)
    meuble(Meuble("table","pied_central",1.64,1.26,.89,26010,LOGIS),6.70,-7.00,H2)
    d.serie("ObjetsLogis",(6.70,H2+.89,-7.00),0,objets_logis,0)
    meuble(Meuble("banc","treteaux_banc",1.64,.60,.49,26011,LOGIS),6.70,-5.80,H2)
    meuble(Meuble("rangement","commode",2.42,.70,1.18,26012,LOGIS),8.75,-11.9,H2)
    meuble(Meuble("rangement","etagere",2.60,.67,2.40,26013,LOGIS),-3.2,-.84,H2,pi)
    for x,z,a,k in [(-10.60,-6.25,-pi/2,2),(10.62,-7.6,pi/2,0)]:
        série("CasierCartes"+str(k),casier_cartes,k,x,z,H2,2.66,.75,2.22,a)
    # Cartes murales accrochées sous aisseliers et hors baies.
    for y,x,z,a,mode in [(0,0,-12.46,0,0),(0,-11.16,-5.0,-pi/2,1),(H0,-2.65,-.39,pi,2),(H0,2.90,-.39,pi,0),(H2,0,-12.46,0,1),(H2,2.9,-.39,pi,2)]:
        d.serie("CarteMur"+str(mode),(x,y+1.64,z),a,carte_mur,mode)
    for x,z in [(-8.55,-12.46),(6.35,-12.46)]:d.serie("LettresLogis",(x,H2+1.62,z),0,lettres_logis,0)
    t=d.lot("RoseEtFrisesCartographe","Ornements")
    # Flat reading mat in chest/bench corner, not collision or traversable platform.
    x,z,y=-8.05,-10.07,H2+.016
    t.face([(x-.92,y,z-.58),(x-.92,y,z+.58),(x+.92,y,z+.58),(x+.92,y,z-.58)],PETROLE,ÉTOFFE)
    for e in (-1,1):
        t.poutre((x-.86,y+.004,z+e*.49),(x+.86,y+.004,z+e*.49),.021,OR,ÉTOFFE)
        for i in range(8):
            xx=x+(i-3.5)*.24;t.poutre((xx,y+.006,z+e*.56),(xx,y+.006,z+e*.63),.009,LIN,ÉTOFFE)

    # Incrustation affleurante en forme d'aiguille de direction.
    x,z=0,-2.15;rr=1.15
    for i in range(16):
        a=tau*i/16;b=a+pi/16
        ra=rr if i%4==0 else rr*.63;rb=rr*.32
        t.face([(x,.016,z),(x+ra*cos(a),.016,z+ra*sin(a)),(x+rb*cos(b),.016,z+rb*sin(b))],OR if i%2 else PETROLE,GRÈS)
    t.couronne(0,.013,-2.15,rr,.018,PETROLE,GRÈS,36)
    for y,h,locs in [(0,H0,[(-6.0,-1.8),(6.1,-2.0),(-8.1,-3.2),(3.0,-4.8),(-4.4,-9.0),(5.5,-9.4),(-9.4,-9.5),(9.8,-8.8)]),
        (H0,H,[(-5.9,-1.9),(5.6,-2.1),(-8.5,-6.9),(2.8,-6.6),(7.7,-9.8),(-7.8,-9.4),(0,-1.9),(10.0,-3.8)]),
        (H2,H,[(-8.5,-3.5),(8.2,-3.4),(-6.5,-6.5),(5.5,-6.3),(-7.0,-10.1),(8.4,-9.8),(0,-3.0)])]:
        for x,z in locs:
            teinte="f5e6cb" if y<H2 else "f1dec3"
            haut=y+h-.70
            d.serie("LanterneEncreH" if y>=H2 else "LanterneEncreB",(x,haut,z),0,lanterne,.38,.46,teinte=teinte)
            d.lumiere((x,haut-.239,z),teinte,5.8,2.45,.17)
    for y in (0,H0,H2):
        for x in (-6.3,6.3):d.lumiere((x,y+2.10,-.62),"e9e3ce",4.0,.85)
    stations=[("Seuil",0,-1.71,0),("Chevalet",-5.1,-3.02,0),("Carte",3.40,-2.45,0),("Relief",2.35,-5.1,0),("Relevé",-4.32,-7.3,0),
         ("Volée basse",-8.5,-5.0,0),("Palier bas",2.25,-5.0,H0),("Relevé gauche",-6.55,-3.18,H0),("Relevé droit",5.98,-3.72,H0),("Archives",-7.5,-7.2,H0),
         ("Relief haut",5.85,-9.80,H0),("Volée haute",4.1,-9.2,H0),("Palier haut",-6.3,-9.2,H2),("Alcôve",-6.40,-4.48,H2),("Table",4.8,-6.5,H2),("Baldaquin",6.4,-3.0,H2)]
    for nom,x,z,y in stations:d.repere(nom,x,z,y)
    for n,p,q,fov in [
        ("arrivee",(0,1.67,-1.71),(3.974129,1.230887,-1.593908),72),
        ("chevalet",(-5.1,1.67,-3.02),(-5.1,1.35,-1.85),62),
        ("carte",(3.40,1.67,-2.45),(5.0,1.45,-1.78),64),
        ("relief",(2.35,1.67,-5.1),(4.35,1.2,-5.1),59),
        ("releve",(-4.32,1.67,-7.3),(-4.32,1.18,-8.40),63),
        ("escalier1",(-8.5,1.67,-5.0),(-.5,2.1,-5.0),62),
        ("palier1",(2.25,H0+1.67,-5.0),(5.55,H0+1.25,-2.08),65),
        ("releve_g",(-6.55,H0+1.67,-3.18),(-5.82,H0+1.15,-1.95),62),
        ("releve_d",(5.98,H0+1.67,-3.72),(5.55,H0+1.22,-2.08),58),
        ("archives",(-7.5,H0+1.67,-7.2),(-7.75,H0+1.15,-9.4),61),
        ("relief2",(5.85,H0+1.67,-9.80),(7.88,H0+1.35,-9.80),64),
        ("escalier2",(4.1,H0+1.67,-9.2),(-1.0,H0+2.1,-9.2),60),
        ("palier2",(-6.3,H2+1.67,-9.2),(-8.65,H2+.92,-10.05),67),
        ("alcove",(-6.40,H2+1.67,-4.48),(-8.30,H2+.93,-3.20),67),
        ("table",(4.8,H2+1.67,-6.5),(6.70,H2+.90,-7.0),64),
        ("baldaquin",(6.4,H2+1.67,-3.0),(8.35,H2+.85,-3.0),62)]:
        d.vue(n,p,q,fov)
    return d

def verifier(d):
    p=d.plan
    assert p["id"]==100026 and len(p["volees"])==2 and len(p["vues"])==16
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
    fichier.write_text(json.dumps(d.plan,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(",",":"))+"\n",encoding="utf-8")
    print(CLE,len(objets),"lots",sum(len(l.faces) for l in d.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
