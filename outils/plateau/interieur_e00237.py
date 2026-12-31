"""E00237 - Relais des messagers. Invention non canonique."""
import json,sys,os
from pathlib import Path
from math import sin,cos,pi,tau,hypot,sqrt,exp,atan2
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
CLE="e00237";SCENE="E00237";ID=100237
H=4.411634234;U=3.403667196;B=10.63;F=-10.64;R=-.22
SEUIL=(3614.662442093,1310.833617554);DEHORS=(-.102445312,.994738638)
NOYER="594c40";BOISF="bfab84";BRUN="917b59";CUIR="765f4f";OR="bf9366";OMBRE="3d5861";LIN="d1cab1";INDIGO="3d6882";CREME="dcd5bf";VERT="78917e";FERF="4a5155";NOIR=NOYER
MINI_CHAUX="cbb994";MINI_TUILE="9b5840";MINI_PIERRE="959088"
CONTACTS=[]
def pose_sur(m,x,y,z,a,f,args,appui,plafond=None):
    """Aligner la face du pied généré sur le haut mesuré du support.
    y est la pose ancienne, conservée pour chiffrer avant/après. La
    translation verticale ne modifie ni empreinte xz, ni normales, ni pose
    du meuble, ni collision. Un rayon haut trop serré échoue explicitement.
    """
    # Le repère parent peut déjà être élevé (colis posé dans une balance).
    origine=m.base[2][1] if m.base else 0.
    appui+=origine
    if plafond is not None:plafond+=origine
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




# Relais : écriture, tri du courrier à expédier, remise au voyageur ; colombier et
# habitation du gardien séparés à l'étage. Oiseaux décoratifs statiques, pas de
# vol, de fonction de messagerie réelle ou de contenu canonique.
def poutrelle(m,p0,p1,e=.075,ton=BRUN):
    m.poutre(p0,p1,e,ton,BOIS)

def plume(m,centre,longueur,largeur,angle=0,ton="9ea4a7"):
    """Plume en relief effilée, section bombée et rachis, contour à bout arrondi."""
    x,y,z=centre;cs,sn=cos(angle),sin(angle)
    def pt(t,q,haut):
        w=largeur*(.15+.85*sin(pi*t)**.68)/2
        xx=q*w;zz=longueur*(t-.5)
        return (x+cs*xx-sn*zz,y+haut*.013*sin(pi*t)*sqrt(max(0,1-q*q)),z+sn*xx+cs*zz)
    for i in range(10):
        a,b=i/10,(i+1)/10
        for q,r in ((-1,-.5),(-.5,0),(0,.5),(.5,1)):
            m.face([pt(a,q,1),pt(b,q,1),pt(b,r,1),pt(a,r,1)],melange(ton,.94+.06*sin(i*.27)),ÉTOFFE)
            m.face([pt(a,r,-1),pt(b,r,-1),pt(b,q,-1),pt(a,q,-1)],melange(ton,.92),ÉTOFFE)
    m.courbe([pt(i/12,0,1) for i in range(13)],.0018,melange(ton,.82),ÉTOFFE,6,lisser=True)

def colombe(m,genre=0):
    """Trois poses/volumes : blanche haute, grise penchée, fauve plus ronde."""
    genre%=3
    c,nu,ail=("d9d6c6","bfc7bd","dad7cb") if genre==0 else ("969da8","788c83","737c8c") if genre==1 else ("ae9781","c3afa2","9e8676")
    # Pieds + doigts posés sur leur support. Plante anatomique et petits anneaux.
    for s in (-1,1):
        xx=s*.055
        m.courbe([(xx,.008,.015),(xx,.075,-.014),(xx,.102,.008)],.010,"b47769",BOIS,10,lisser=True)
        for k in (-1,0,1):
            m.courbe([(xx,.014,.026),(xx+k*.020,.012,.056),(xx+k*.031,.011,.078)],.0058,"bd8474",BOIS,8,lisser=True)
        m.courbe([(xx,.013,-.012),(xx+s*.008,.009,-.045)],.0058,"bd8474",BOIS,8,lisser=True)
        cercle(m,(xx,.050,-.009),(1,0,0),(0,0,1),.012,.0032,OR,LAITON,16)
    # Torse, encolure et tête en une seule peau continue (loft de sections
    # elliptiques), au lieu de trois ellipsoïdes se raccordant visiblement.
    sy=.94 if genre==1 else 1.08 if genre==2 else 1.0
    yy,zz=(.350,.084) if genre==0 else (.286,.160) if genre==1 else (.330,.124)
    # Les sections sont l'enveloppe douce des volumes anatomiques, avec
    # rayon de calotte en racine carrée : pas de pointes ni de marches de
    # l'ancienne interpolation de rayons. La peau est toujours unique.
    neck_y=.286 if genre!=1 else .263
    ellipsoides=((.211,-.022,.116*sy,.142,.193*sy),
                 (neck_y,.076 if genre!=1 else .105,.082,.126 if genre!=1 else .075,.100),
                 (yy,zz,.075,.074,.084))
    ymin=min(y-ry for y,_,_,ry,_ in ellipsoides);ymax=max(y+ry for y,_,_,ry,_ in ellipsoides)
    def smax(a,b,k=.014):
        return max(a,b)+max(0,k-abs(a-b))**2/(4*k)
    def section(t):
        y=ymin+t*(ymax-ymin)
        if t<=0:return 0.,0.,-.022
        if t>=1:return 0.,0.,zz
        spans=[]
        for cy,cz,rx,ry,rz in ellipsoides:
            v=(y-cy)/ry
            if abs(v)<1:
                f=sqrt(max(0,1-v*v));spans.append((rx*f,cz-rz*f,cz+rz*f))
        if not spans:raise ValueError("section anatomique vide")
        rx,lo,hi=spans[0]
        for x,a,b in spans[1:]:
            rx=smax(rx,x);lo=-smax(-lo,-a);hi=smax(hi,b)
        return rx,(hi-lo)/2.,(hi+lo)/2.
    N=46;K=42
    def surf(t,a):
        rx,rz,zc=section(t);y=ymin+t*(ymax-ymin)
        return Vector((rx*cos(a),y,zc+rz*sin(a)))
    def face_body(indices):
        points=[surf(i/K,j*tau/N)for i,j in indices];normals=[];cols=[]
        for i,j in indices:
            t=i/K;a=j*tau/N
            if i==0:norm=Vector((0,-1,0))
            elif i==K:norm=Vector((0,1,0))
            else:
                dt=surf(min(1,t+.0001),a)-surf(max(0,t-.0001),a);da=surf(t,a+.0001)-surf(t,a-.0001)
                norm=dt.cross(da).normalized()
                rad=Vector((cos(a),0,sin(a)))
                if norm.dot(rad)<0:norm=-norm
            normals.append(norm)
            fac=max(0,min(1,(t-.52)/.13))*max(0,min(1,(.83-t)/.11))
            rgb0=tuple(int(c[k:k+2],16)for k in (0,2,4));rgb1=tuple(int(nu[k:k+2],16)for k in (0,2,4))
            col=''.join(f'{max(0,min(255,round((x*(1-fac)+y*fac)*(.98+.018*sin(j*.91+genre)*cos(i*.83))))):02x}'for x,y in zip(rgb0,rgb1));cols.append(col)
        if (points[1]-points[0]).cross(points[2]-points[0]).dot(sum(normals,Vector()))<0:
            points.reverse();normals.reverse();cols.reverse()
        m.face(points,cols[0],ÉTOFFE,normales=normals,tons=cols)
    for j in range(N):
        face_body(((0,j),(1,j),(1,j+1)))
        for i in range(1,K-1):face_body(((i,j),(i+1,j),(i+1,j+1),(i,j+1)))
        face_body(((K-1,j),(K,j),(K-1,j+1)))
    # Pupilles noires véritablement lisibles également depuis une vue de face.
    for s in (-1,1):
        ell(m,(s*.062,yy+.017,zz+.031),(.013,.014,.014),"b69d6b",BOIS,n=20,k=12)
        ell(m,(s*.069,yy+.017,zz+.043),(.009,.010,.010),"302c29",BOIS,n=18,k=12)
    z0=zz+.073; z1=zz+.130
    ridge=[(-.025,yy-.012,z0),(0,yy+.016,z0),(.025,yy-.012,z0),(0,yy-.021,z0)]
    tip=(0,yy-.023,z1); center=Vector((0,yy-.010,z0+.018))
    for k in range(4):
        q=[ridge[k],ridge[(k+1)%4],tip]
        v=[Vector(p) for p in q]
        if (v[1]-v[0]).cross(v[2]-v[0]).dot(sum(v,Vector())/3-center)<0:q.reverse()
        m.face(q,"d3be9c" if k<2 else "ac9478",BOIS)
    ell(m,(0,yy+.002,z0+.007),(.029,.013,.018),"ddd6bd",BOIS,n=18,k=12)
    # Ailes fermées avec rangées de rémiges modelées et queue en éventail.
    for s in (-1,1):
        ell(m,(s*.080*sy,.219,-.055),(.040,.090,.151),ail,ÉTOFFE,n=30,k=18,seed=genre+11)
        # Rémiges visibles sur le galbe réel de l'aile, rangées recouvrantes
        # effilées et légèrement bombées (x calculé sur l'ellipsoïde support).
        def tw(y,z):
            rad=1-((y-.219)/.090)**2-((z+.055)/.151)**2
            return .080*sy+.040*sqrt(max(.001,rad))
        for k in range(6):
            yc=.267-k*.017
            def feather(t,q):
                z=.036-.157*t+.014*k/5.
                y=yc-.014*t+q*.015*(.18+.82*sin(pi*t)**.65)
                return (s*(tw(y,z)+.0028+.0035*(1-q*q)*sin(pi*t)),y,z)
            for i in range(16):
                a,b=i/16,(i+1)/16
                for q,r in ((-1,0),(0,1)):
                    poly=[feather(a,q),feather(b,q),feather(b,r),feather(a,r)]
                    v=[Vector(p)for p in poly]
                    if (v[1]-v[0]).cross(v[2]-v[0]).x*s<0:poly.reverse()
                    m.face(poly,melange(ail,.94+.038*k/5-.045*abs(q+r)),ÉTOFFE)
            m.courbe([feather(i/16,0)for i in range(17)],.0015,melange(ail,.86),ÉTOFFE,7,lisser=True)
    for j in range(5):
        plume(m,((j-2)*.027,.158,-.223),.17,.029,(j-2)*.095,melange(ail,.94+.015*j))
    # A collar with restrained coloured plumage patch (different shapes retain
    # their own geometry); visible seams are plumage, not a toy/model seam.
    for s in (-1,1):
        m.courbe([(s*.046,.288,.114),(s*.058,.310,.103),(s*.052,.328,.087)],.006,nu,ÉTOFFE,8,lisser=True)

def planche_aile(m,x,y,z,w,l,ton=BOISF):
    for j in range(4):
        zz=z+(j-1.5)*l/4
        m.taille_douce((x,y,zz),(w,.085,l/4-.004),melange(ton,.96+.025*sin(j*2.7)),BOIS,k=0,coupe=.012)
    for xx in (x-w*.44,x+w*.44):
        m.courbe([(xx,y+.044,z-l*.44),(xx+.012,y+.044,z-l*.15),(xx-.008,y+.044,z+l*.44)],.0028,NOYER,BOIS,6,lisser=True)

def bureau(m,w,l,y,ton=BOISF):
    for x in (-w*.43,w*.43):
        for z in (-l*.37,l*.37):
            m.taille_douce((x,y*.46,z),(.15,y*.87,.15),NOYER,BOIS,k=1,coupe=.025)
            m.bloc((x,.054,z),(.18,.108,.18),BRUN,BOIS)
        poutrelle(m,(x,.28,-l*.37),(x,.28,l*.37),.095)
    poutrelle(m,(-w*.43,.24,0),(w*.43,.24,0),.11)
    planche_aile(m,0,y-.0425,0,w,l,ton)

def enveloppe_papier(m,w=.34,l=.24,c=LIN,seal=True):
    # Épaisseur papier + vrai pli triangulaire et cachet légèrement irrégulier.
    m.taille_douce((0,.0045,0),(w,.009,l),c,ÉTOFFE,k=0,coupe=.0025)
    y=.010
    m.face([(-w*.48,y,l*.48),(w*.48,y,l*.48),(0,y,-l*.17)],melange(c,.94),ÉTOFFE)
    m.courbe([(-w*.48,y,l*.48),(0,y,-l*.17),(w*.48,y,l*.48)],.0013,melange(c,.77),ÉTOFFE,6,lisser=False)
    if seal:
        m.fut((0,y,.0),(0,y+.007,0),.034,.030,"96554a",ÉMAIL,26)
        cercle(m,(0,y+.008,0),(1,0,0),(0,0,1),.022,.0017,"b26b58",ÉMAIL,26)
        m.face([(-.012,y+.010,-.004),(0,y+.010,-.015),(.012,y+.010,-.004),(0,y+.010,.010)],"a05848",ÉMAIL)
    for i in range(3):
        m.poutre((-w*.34,y+.0018,-l*.3+i*.016),(-w*.1+i*.014,y+.0018,-l*.3+i*.016),.0013,BRUN,ÉTOFFE)

def paquet(m,w=.36,l=.28,h=.19,c="b9a17c"):
    m.taille_douce((0,h/2,0),(w,h,l),c,ÉTOFFE,k=0,coupe=.014)
    for a in (0,pi/2):
        with m.repere(0,0,0,a):
            ww,ll=(w,l)if a==0 else(l,w)
            for x in (-ww*.30,ww*.30):
                m.courbe([(x,.008,-ll*.5),(x,h-.01,-ll*.5),(x,h+.004,0),(x,h-.01,ll*.5),(x,.008,ll*.5)],.0055,"8b7458",ÉTOFFE,8,lisser=True)
    m.courbe([(-.036,h+.004,0),(0,h+.033,.018),(.044,h+.013,.028),(0,h+.004,0)],.006,BRUN,ÉTOFFE,8,lisser=True)
    m.courbe([(0,h+.004,0),(-.046,h+.013,-.028),(0,h+.029,-.028),(0,h+.004,0)],.006,BRUN,ÉTOFFE,8,lisser=True)

def encrier(m):
    # Petit volume tronqué assemblé à base carrée adoucie, bouche et cavité.
    m.taille_douce((0,.037,0),(.14,.074,.14),"586e72",ÉMAIL,k=0,coupe=.018)
    tour(m,(0,0,0),[(.065,.052),(.092,.060),(.126,.040),(.158,.036),(.162,.039),(.162,.026),(.135,.024),(.091,.031),(.086,.004)],"486269",ÉMAIL,32,boucher=True)
    m.fut((0,.086,0),(0,.089,0),.030,.030,"273239",ÉMAIL,24)

def ecritoire(m):
    bureau(m,3.54,1.35,1.02)
    # Pupitre de travail et lot de courrier véritablement plié/cacheté.
    m.taille_douce((-.72,1.083,0),(.99,.126,.83),BRUN,BOIS,k=0,coupe=.027)
    m.bloc((-.72,1.17,-.27),(.96,.034,.32),BOISF,BOIS)
    # Deux plis séparés sur la tablette haute, deux sur le pupitre bas.
    # Les lettres de la première itération se chevauchaient à y égal.
    for i,x in enumerate((-1.02,-.48)):
        pose_sur(m,x,1.187,-.27,.04*(i*2-1),enveloppe_papier,(.29,.21,LIN,True),1.187)
    for i,x in enumerate((-1.02,-.48)):
        pose_sur(m,x,1.146,.18,.07*(i*2-1),enveloppe_papier,(.30,.22,CREME,i==0),1.146)
    pose_sur(m,-1.34,1.02,-.04,0,encrier,(),1.02)
    # Quill at an angle on open desk, rachis and feather.
    m.poutre((-1.27,1.028,.24),(-1.03,1.031,.02),.007,"9a7151",BOIS)
    with m.repere(-1.005,1.038,-.015,-.7):plume(m,(0,0,0),.28,.071,0,"e4dbbd")
    for x,l,h in ((.42,.34,.16),(.93,.44,.27),(1.39,.25,.13)):
        pose_sur(m,x,1.02,.04,.16,paquet,(.34,l,h,"c0ad89"),1.02)
    # Three compartments below counter with visible frame, moulded drawer pulls.
    for j in range(3):
        x=-1.05+j*1.05
        m.taille_douce((x,.76,.638),(.94,.29,.085),OMBRE,BOIS,k=0,coupe=.018)
        m.courbe([(x-.094,.76,.695),(x-.058,.71,.721),(x+.058,.71,.721),(x+.094,.76,.695)],.014,OR,LAITON,10,lisser=True)

def casier(m):
    # Open pigeonholes with letters on their actual shelves, not painted squares.
    w=3.12;h=2.14;l=.64
    for x in (-w/2+.065,w/2-.065):
        m.taille_douce((x,h/2,0),(.13,h,l),NOYER,BOIS,k=1,coupe=.022)
    m.bloc((0,h/2,-.30),(w-.15,h,.07),OMBRE,BOIS)
    for y in (.16,.65,1.14,1.63,2.1):planche_aile(m,0,y,0,3.05,.64,BOISF)
    for j in range(4):
        for i in range(5):
            x=(i-2)*.598;y=.2025+j*.49
            if i<4:m.bloc((x+.299,y+.221,0),(.045,.438,.59),BRUN,BOIS)
            if (j*7+i*3)%5 in (0,1):continue
            if (j+i)%3==0:
                pose_sur(m,x,y,0,.1*(i-2),paquet,(.34,.32,.19,"b6a486"),y,y+.445)
            else:
                count=1+(2*j+i)%4
                for k in range(count):
                    pose_sur(m,x+.004*sin(k),y+k*.013,.004*cos(k),.012*k,enveloppe_papier,(.41,.30,"d4c5a5",k==count-1),y+k*.013,y+.44)

def sacoche(m,w=.53,h=.49,l=.25,c=CUIR):
    # Deux flancs bombés, rabat cuivré et courroie à boucle.
    m.taille_douce((0,h*.45,0),(w,h*.90,l),c,BOIS,k=0,coupe=.063)
    m.taille_douce((0,h*.78,l*.36),(w*.95,h*.33,l*.36),melange(c,1.10),BOIS,k=0,coupe=.042)
    for x in (-w*.28,w*.28):
        m.bloc((x,h*.59,l*.54),(.054,h*.40,.020),BRUN,BOIS)
        m.bloc((x,h*.46,l*.56),(.075,.063,.029),OR,LAITON)
        m.bloc((x,h*.46,l*.58),(.045,.030,.018),FERF,FER)
    m.courbe([(-w*.42,h*.58,0),(-w*.42,h*1.22,-.04),(w*.42,h*1.20,-.04),(w*.42,h*.58,0)],.024,CUIR,BOIS,12,lisser=True)
    for s in (-1,1):
        for k in range(10):
            m.poutre((s*(w*.43-.005),h*.15+.028*k,l*.51),(s*(w*.43+.003),h*.162+.028*k,l*.51),.003,LIN,ÉTOFFE)


def relai_voyage(m):
    # Banc d'attente + accoudoirs et trois sacoches réellement suspendues sur
    # chevilles ou posées sur assise, sans réutiliser un meuble des archives.
    for x in (-1.47,1.47):
        for z in (-.34,.34):
            m.taille_douce((x,.25,z),(.14,.50,.14),NOYER,BOIS,k=1,coupe=.020)
    planche_aile(m,0,.49,0,3.35,.93,BRUN)
    for x in (-1.52,0,1.52):
        m.poutre((x,.45,-.35),(x,1.14,-.43),.10,NOYER,BOIS)
    m.taille_douce((0,.93,-.43),(3.22,.35,.095),BOISF,BOIS,k=0,coupe=.032)
    for x in (-1.48,1.48):
        m.poutre((x,.55,.35),(x,.86,.35),.10,NOYER,BOIS)
        m.taille_douce((x,.85,0),(.13,.11,.80),BRUN,BOIS,k=2,coupe=.022)
    for x in (-.97,.10):
        pose_sur(m,x,.535,.01,.13,sacoche,(.54,.48,.25,"877058"),.5325)
    # Plié sur la place libre du messager, tissu avec coutures plus ourlet.
    for j in range(3):
        m.taille_douce((.93,.558+j*.038,.02),(.58,.047,.39),INDIGO,ÉTOFFE,k=0,coupe=.018)
        m.poutre((.70,.57+j*.038,.222),(1.17,.57+j*.038,.222),.005,LIN,ÉTOFFE)

def garde_colombe(m):
    # Colombier sur pieds, niches de repos propres, glaçures et nourriture;
    # grille de montants sur le fond, façade ouverte sur zone de vol décorative.
    w=3.92;depth=.87;top=2.65
    for x in (-w*.46,w*.46):
        for z in (-depth*.37,depth*.37):
            m.taille_douce((x,.22,z),(.15,.44,.15),NOYER,BOIS,k=1,coupe=.026)
        m.taille_douce((x,1.52,0),(.15,2.25,depth),BRUN,BOIS,k=1,coupe=.022)
    m.bloc((0,1.57,-depth*.47),(w-.15,2.10,.07),OMBRE,BOIS)
    for y in (.49,1.50,2.59):
        planche_aile(m,0,y,0,3.85,depth,BOISF)
    for x in (-1.29,0,1.29):
        m.taille_douce((x-.61,1.53,0),(.09,2.10,depth),BRUN,BOIS,k=1,coupe=.016)
        # Rebord cintré d'une niche avec face ouverte et plaque numérale stylisée.
        with m.repere(x,1.59,.41):
            pts=[(-.57,0,0),(-.57,.58,0)]
            pts +=[(.57*cos(pi-i*pi/20),.58+.22*sin(pi-i*pi/20),0)for i in range(1,21)]
            pts += [(.57,0,0)]
            m.courbe(pts,.046,NOYER,BOIS,10,lisser=True)
            m.taille_douce((0,.88,.02),(.22,.10,.035),OR,LAITON,k=0,coupe=.012)
        for j in range(5):
            m.poutre((x-.46+j*.23,1.55,-depth*.43),(x-.46+j*.23,2.57,-depth*.43),.035,BRUN,BOIS)
        # Rebords/broches d'atterrissage, un oiseau au sol de chaque niche.
        m.taille_douce((x,1.535,.51),(1.13,.061,.17),BRUN,BOIS,k=0,coupe=.018)
        pose_sur(m,x,1.567,.19,.16*(x/.65),colombe,(int(round(x/1.29+1)),),1.5425,2.52)
    # Deux niveaux de paniers d'appoint en dessous, bois latéral et grain visible.
    for x in (-1.25,0,1.25):
        m.taille_douce((x,.93,0),(1.13,.65,.56),BRUN,BOIS,k=0,coupe=.037)
        for j in range(8):
            m.poutre((x-.52,.67+j*.068,.293),(x+.52,.67+j*.068,.293),.022,BOISF,BOIS)
        m.courbe([(x-.20,.90,.320),(x-.08,.79,.365),(x+.08,.79,.365),(x+.20,.90,.320)],.023,NOYER,BOIS,10,lisser=True)

def bec_abreuvoir(m):
    # Coupelle basse à rebord arrondi et réserve fermée, eau stylisée.
    tour(m,(0,0,0),[(0,.16),(.025,.20),(.06,.27),(.125,.31),(.16,.29),(.166,.25),(.13,.245),(.045,.15),(.043,.008)],"8faba8",ÉMAIL,44,boucher=True,nuance=.035)
    m.fut((0,.080,0),(0,.086,0),.21,.21,"9bb5b3",ÉMAIL,40)

def table_soins(m):
    bureau(m,3.05,1.44,.95,BOISF)
    pose_sur(m,-.91,.95,.16,0,bec_abreuvoir,(),.95)
    pose_sur(m,.88,.95,-.02,0,colombe,(1,),.95)
    # Plateaux de graines, cuillère, boîte de paille et petit linge roulé.
    tour(m,(-.08,.95,-.04),[(0,.23),(.022,.31),(.074,.36),(.088,.355),(.086,.312),(.036,.28),(.031,.002)],"ad885a",BOIS,38,boucher=True)
    for k in range(32):
        a=k*2.399963;rr=.23*sqrt((k+.5)/32)
        ell(m,(-.08+rr*cos(a),1.007,-.04+rr*sin(a)),(.022,.012,.030),"b99d70",BOIS,n=12,k=8,seed=k)
    m.courbe([(-.27,.962,.50),(-.18,.974,.47),(.14,.984,.40)],.014,BRUN,BOIS,10,lisser=True)
    ell(m,(-.32,.970,.51),(.072,.016,.045),BOISF,BOIS,n=20,k=12)
    m.fut((.68,1.005,.46),(1.10,1.005,.46),.055,.055,LIN,ÉTOFFE,26)
    for z in (.437,.48):m.poutre((.69,.06+.95,z),(1.10,.06+.95,z),.004,INDIGO,ÉTOFFE)

def carte_relais(m):
    # Motif original de routes abstraites, non carte canonique.
    # Cadre autoportant devant la volée : deux pieds emboîtés, pas de contact
    # avec le panneau incliné de l'escalier.
    for x in (-1.05,1.05):
        m.taille_douce((x,.045,0),(.24,.09,.50),NOYER,BOIS,k=2,coupe=.026)
        m.taille_douce((x,.18,-.045),(.13,.36,.15),BRUN,BOIS,k=1,coupe=.020)
    m.taille_douce((0,1.05,0),(2.62,1.82,.15),NOYER,BOIS,k=0,coupe=.025)
    m.bloc((0,1.05,.081),(2.42,1.61,.045),LIN,ÉTOFFE)
    for j in range(6):
        x=-1.05+j*.39
        pts=[(x+.11*sin(k*.65+j),.39+k*.16,.111)for k in range(9)]
        m.courbe(pts,.006,"a4b5a6",ÉTOFFE,6,lisser=True)
    towns=[(-.96,.52),(-.53,1.08),(-.11,.82),(.32,1.42),(.91,1.17),(.97,.44)]
    for i,((x,y),(xx,yy))in enumerate(zip(towns,towns[1:])):
        m.courbe([(x,y,.11),((x+xx)/2+.13*sin(i),(y+yy)/2,.11),(xx,yy,.11)],.014,INDIGO,ÉTOFFE,8,lisser=True)
    for i,(x,y) in enumerate(towns):
        m.disque(x,y,.117,.037,OR,LAITON,18,.013)
    pts=[(-.92,1.58,.114),(-.73,1.76,.114),(-.55,1.58,.114),(-.73,1.40,.114)];
    for i in range(4):m.poutre(pts[i],pts[(i+1)%4],.009,OMBRE,ÉTOFFE)

def armature_repas(m):
    bureau(m,2.52,1.48,.91,BOISF)
    for x in (-.72,.72):
        for s in (-1,1):
            z=s*.92
            for dx in (-.21,.21):
                for dz in (-.20,.20):
                    m.taille_douce((x+dx,.23,z+dz),(.068,.46,.068),BRUN,BOIS,k=1,coupe=.011)
            m.taille_douce((x,.475,z),(.52,.095,.50),BOISF,BOIS,k=0,coupe=.035)
            m.taille_douce((x,.535,z),(.45,.095,.44),OMBRE,ÉTOFFE,k=0,coupe=.045)
            for dx in (-.21,.21):
                m.poutre((x+dx,.44,z+s*.22),(x+dx,1.02,z+s*.26),.072,BRUN,BOIS)
            m.taille_douce((x,.93,z+s*.25),(.48,.16,.07),BOISF,BOIS,k=0,coupe=.022)
    # Deux portions de soupe (légumes et herbes), un bol de fruits secs et
    # une assiette plus basse de fromage, pain partagé sur planche distincte.
    for i,(x,z) in enumerate(((-.63,-.30),(.63,-.30),(-.63,.30),(.63,.30))):
        rr,hh,ton=((.137,.077,"bec4bd"),(.143,.082,"b3a68e"),(.119,.058,"829e9d"),(.152,.042,CREME))[i]
        pose_sur(m,x,.91,z,0,bol_relais,(ton,rr,hh),.91)
        if i<2:
            y=.91+.047;r=rr*.66
            ell(m,(x,y,z),(r,.033,r),"b28960" if i==0 else "79976d",GRÈS,n=32,k=16)
            for k in range(7):
                a=k*tau/7+.22*i;d=r*(.45+.16*sin(k*2.7));yy=y+.033*sqrt(max(0,1-(d/r)**2))
                ell(m,(x+d*cos(a),yy-.004,z+d*sin(a)),(.017,.010,.013),(ROUILLE,LIN,VERT)[k%3],GRÈS,n=16,k=10)
        elif i==2:
            # Petits fruits secs sur fond du bol, volumes non sphériques assortis.
            for k in range(5):
                a=k*tau/5;d=.038;ell(m,(x+d*cos(a),.943,z+d*sin(a)),(.025,.019,.022),("96815c","a26b4c","c7ad71")[k%3],GRÈS,n=18,k=11)
        else:
            # Trois morceaux à coupes anguleuses sur fond de l'assiette.
            for k in range(3):
                u=x+(-.055+k*.055)
                m.taille_douce((u,.9395,z+.016*cos(k)),(.043,.029,.064),"d0b779",GRÈS,k=0,coupe=.008)
        # Cuillère en bois, pose latérale hors du diamètre du bol.
        sx=x+(.19 if x>0 else -.19);sg=1 if z>0 else -1
        m.courbe([(sx,.921,z+sg*.035),(sx,.921,z+sg*.12),(sx,.921,z+sg*.21)],.010,BRUN,BOIS,10,lisser=True)
        ell(m,(sx,.920,z+sg*.24),(.026,.010,.039),BOISF,BOIS,n=20,k=12)
    m.taille_douce((-.87,.923,.0),(.38,.026,.29),BRUN,BOIS,k=0,coupe=.020)
    ell(m,(-.92,.963,0),(.13,.027,.090),"ad8656",GRÈS,n=24,k=14)
    for j in range(2):m.taille_douce((-.75+j*.06,.945,.028),(.052,.018,.13),"c8a772",GRÈS,k=2,coupe=.008)
    # Linge de table d'usage, ourlet différent de la couverture et sacoche absente.
    m.taille_douce((.93,.924,0),(.34,.028,.25),LIN,ÉTOFFE,k=0,coupe=.010)
    m.poutre((.78,.942,.10),(1.08,.942,.10),.004,INDIGO,ÉTOFFE)
    pose_sur(m,0,.91,.01,0,cruche_relais,(),.91)

def bol_relais(m,ton,r,h):
    tour(m,(0,0,0),[(0,r*.44),(.014,r*.61),(h*.45,r*.87),(h,r),(h+.009,r*.94),(h-.006,r*.83),(.023,r*.57),(.015,.006)],ton,GRÈS,38,boucher=True,nuance=.027)
def cruche_relais(m):
    tour(m,(0,0,0),[(0,.105),(.018,.114),(.10,.166),(.18,.171),(.26,.133),(.31,.079),(.36,.085),(.368,.079),(.364,.065),(.33,.062),(.21,.105),(.025,.008)],"9aaaa8",ÉMAIL,44,boucher=True,nuance=.043)
    m.courbe([(.126,.26,0),(.22,.29,0),(.247,.18,0),(.18,.10,0)],.027,"9aaaa8",ÉMAIL,12,lisser=True)

def couche_relais(m):
    # Couchage double de gardiens, bois clair cintré, couverture en relief,
    # textile bordé et coutures alternées. Pas une copie de la maison précédente.
    for x in (-.95,.95):
        for z in (-1.04,1.04):
            m.taille_douce((x,.29,z),(.15,.58,.15),NOYER,BOIS,k=1,coupe=.026)
            m.fut((x,.57,z),(x,.66,z),.074,.049,BRUN,BOIS,16)
    m.taille_douce((0,.42,0),(2.04,.22,2.30),BRUN,BOIS,k=0,coupe=.027)
    m.taille_douce((0,.60,0),(1.91,.26,2.19),CREME,ÉTOFFE,k=0,coupe=.074)
    m.taille_douce((0,.99,-1.06),(1.91,.71,.11),NOYER,BOIS,k=0,coupe=.025)
    for x in (-.64,0,.64):
        m.taille_douce((x,1.01,-.989),(.51,.52,.034),OMBRE,BOIS,k=1,coupe=.026)
        m.courbe([(x-.19,.85,-.964),(x,.99,-.952),(x+.19,.85,-.964)],.012,OR,BOIS,10,lisser=True)
    m.courbe([(-.95,1.29,-1.06),(-.65,1.46,-1.06),(0,1.50,-1.06),(.65,1.46,-1.06),(.95,1.29,-1.06)],.061,BOISF,BOIS,12,lisser=True)
    # Couverture de laine de relais, relief long ondulé (pas damier plat),
    # couture fermée et retombée uniquement au-delà du vrai matelas .730m.
    nx,nz=28,28
    xs=sorted(set((i/nx-.5)*2.02 for i in range(nx+1))|{-.955,.955})
    zs=sorted(set(-.25+j/nz*1.38 for j in range(nz+1))|{1.095})
    def p(i,j,under=False):
        x=xs[i];z=zs[j];u=(x+1.01)/2.02;v=(z+.25)/1.38
        base=.767+.013*sin(5*tau*u+1.8*v)*sin(pi*v)+.005*sin(3*pi*v+.6*u)
        side=max(0,(abs(x)-.955)/.055);foot=max(0,(z-1.095)/.035)
        drape=max(side,foot);y=base-.105*drape**1.4
        if under:y-=.008+(base-.008-.729)*(1-min(1,drape))
        return x,y,z
    for i in range(len(xs)-1):
        for j in range(len(zs)-1):
            v=(zs[j]+zs[j+1])*.5
            col=INDIGO if int((v+.25)*6)%3==1 else OMBRE
            if i<2 or i>=len(xs)-3 or j>=len(zs)-3:col=LIN
            else:
                if j%7==2:col=melange(INDIGO,1.10)
            col=melange(col,.97+.035*sin(i*.27+j*.31))
            m.face([p(i,j),p(i,j+1),p(i+1,j+1),p(i+1,j)],col,ÉTOFFE)
            m.face([p(i,j,True),p(i+1,j,True),p(i+1,j+1,True),p(i,j+1,True)],melange(col,.92),ÉTOFFE)
    edges=[[(0,j) for j in range(len(zs))],[(i,0) for i in range(len(xs)-1,-1,-1)],[(len(xs)-1,j) for j in range(len(zs)-1,-1,-1)],[(i,len(zs)-1) for i in range(len(xs))]]
    for edge in edges:
        for a,b in zip(edge,edge[1:]):m.face([p(*a),p(*a,True),p(*b,True),p(*b)],LIN,ÉTOFFE)
    for i in (0,len(xs)-1):m.courbe([p(i,j) for j in range(len(zs))],.007,LIN,ÉTOFFE,8,lisser=True)
    m.courbe([p(i,len(zs)-1) for i in range(len(xs))],.007,LIN,ÉTOFFE,8,lisser=True)
    for x in (-.46,.46):ell(m,(x,.78,-.66),(.39,.115,.25),CREME,ÉTOFFE,n=34,k=18)

def lampe_relais(m):
    tour(m,(0,0,0),[(0,.10),(.020,.13),(.044,.12),(.10,.061),(.19,.035),(.224,.088)],OR,LAITON,34,boucher=True)
    tour(m,(0,.224,0),[(0,.147),(.018,.151),(.19,.087),(.20,.086),(.20,.073),(.18,.075),(.02,.136),(0,.133)],LIN,ÉTOFFE,36)
    for j in range(4):
        a=j*tau/4
        m.courbe([(.134*cos(a),.24,.134*sin(a)),(.077*cos(a),.413,.077*sin(a))],.006,BRUN,BOIS,8,lisser=True)

def carnet_gardien_prive(m):
    # Petit journal domestique offert, couverture reliée avec aigle abstrait
    # et tranche de papier visible, distinct du courrier cacheté professionnel.
    w,l,t=.26,.22,.043
    m.taille_douce((0,.007,0),(w,.014,l),CUIR,BOIS,k=0,coupe=.008)
    m.taille_douce((.008,.014+t/2,0),(w-.034,t,l-.025),CREME,BOIS,k=0,coupe=.009)
    for i in range(5):
        y=.019+i*t/5;m.bloc((w*.5-.007,y,0),(.002,.002,l-.039),melange(LIN,.86+.04*cos(i)),BOIS)
        m.bloc((.008,y,l*.5-.011),(w-.048,.002,.003),melange(LIN,.88+.04*sin(i)),BOIS)
    m.taille_douce((0,.014+t+.007,0),(w,.014,l),OMBRE,BOIS,k=0,coupe=.009)
    m.taille_douce((-w*.5+.011,.014+t/2,0),(.031,.014+t+.014,l),NOYER,BOIS,k=2,coupe=.010)
    yy=.014+t+.015
    m.courbe([(-.085,yy,.045),(-.042,yy,.01),(0,yy,-.024),(.042,yy,.01),(.085,yy,.045)],.003,OR,LAITON,8,lisser=True)
    m.courbe([(-.038,yy,.027),(0,yy,.049),(.038,yy,.027)],.0025,OR,LAITON,7,lisser=True)
    m.bloc((.042,.021,l*.5+.011),(.016,.006,.035),ROUILLE,ÉTOFFE)

def panier_linge_prive(m):
    # Petite corbeille de linge, trame en spirale et vraie anse incurvée.
    tour(m,(0,0,0),[(0,.13),(.017,.155),(.11,.18),(.21,.195),(.235,.191),(.237,.179),(.22,.176),(.03,.140),(.025,.12)],"9b825d",BOIS,40,boucher=True,nuance=.045)
    for k in range(7):
        y=.025+k*.03;r=.154+.04*y/.21
        m.courbe([(r*cos(i*tau/48),y+.008*sin(12*i*tau/48+k),r*sin(i*tau/48)) for i in range(49)],.008,"ad9370",BOIS,8,cap=False,lisser=True)
    m.courbe([(-.174+.348*i/28,.226+.2384871311187744*sin(pi*i/28),0)for i in range(29)],.019,"b29b6c",BOIS,12,lisser=True)
    # Rouleau de linge posé à fond et pli qui dépasse peu du panier.
    m.taille_douce((.015,.15,.025),(.22,.21,.23),LIN,ÉTOFFE,k=0,coupe=.045)
    m.courbe([(-.10,.25,.10),(-.04,.26,.12),(.02,.255,.12),(.11,.24,.085)],.009,OMBRE,ÉTOFFE,8,lisser=True)

def patere_privee(m):
    # Vêtement de repos suspendu au mur, usage domestique mais pas costume
    # iconique ni équipement de guichet. Une seule pièce, patères libres.
    m.taille_douce((0,.93,.025),(1.18,.19,.05),NOYER,BOIS,k=0,coupe=.014)
    for x in (-.43,-.03,.39):
        m.fut((x,.94,.045),(x,.94,.13),.033,.024,BOISF,BOIS,18)
        ell(m,(x,.94,.14),(.033,.035,.021),OR,LAITON,n=18,k=12)
    # Écharpe pliée en plis verticaux, s'appuie sur le crochet gauche;
    # petites vagues de tissu sans épaisseur artificiellement gonflée.
    nu,nv=12,23
    def p(i,j):
        u=i/nu;v=j/nv;x=-.43+(u-.5)*(.31+.11*v)+.055*sin(pi*v)
        y=.96-.71*v+.018*sin(u*3*pi)*v
        z=.09+.054*sin(pi*u)+.014*sin(u*4*pi+v*1.5)
        return x,y,z
    for i in range(nu):
        for j in range(nv):
            col=ROUILLE if i not in (0,nu-1) else LIN
            m.face([p(i,j),p(i+1,j),p(i+1,j+1),p(i,j+1)],melange(col,.96+.04*cos(i*.9)),ÉTOFFE)
    for i in (0,nu):m.courbe([p(i,j) for j in range(nv+1)],.005,LIN,ÉTOFFE,8,lisser=True)
    m.courbe([p(i,nv) for i in range(nu+1)],.006,LIN,ÉTOFFE,8,lisser=True)
    for i in range(nu+1):
        x,y,z=p(i,nv);m.poutre((x,y,z),(x+.003*sin(i),y-.036,z),.004,LIN,ÉTOFFE)
def chevet_relais(m):
    bureau(m,.92,.72,.74,BRUN)
    m.taille_douce((0,.54,.331),(.79,.28,.085),OMBRE,BOIS,k=0,coupe=.02)
    m.courbe([(-.11,.54,.39),(-.06,.49,.42),(.06,.49,.42),(.11,.54,.39)],.014,OR,LAITON,10,lisser=True)
    pose_sur(m,-.18,.74,.02,0,lampe_relais,(),.74)
    pose_sur(m,.18,.74,.04,.16,carnet_gardien_prive,(),.74)

def coffre_relais(m):
    for x in (-.65,.65):
        for z in (-.33,.33):
            m.taille_douce((x,.085,z),(.13,.17,.13),NOYER,BOIS,k=1,coupe=.02)
    m.taille_douce((0,.39,0),(1.51,.59,.79),BRUN,BOIS,k=0,coupe=.05)
    # Couvercle légèrement cintré, sangles et poignées.
    m.taille_douce((0,.74,0),(1.55,.18,.84),BOISF,BOIS,k=0,coupe=.055)
    for x in (-.47,.47):
        for z in (-.40,.40):
            m.bloc((x,.42,z),(.09,.52,.032),CUIR,BOIS)
        m.bloc((x,.84,0),(.09,.025,.75),CUIR,BOIS)
    m.courbe([(-.18,.48,.42),(-.12,.36,.46),(.12,.36,.46),(.18,.48,.42)],.025,OR,LAITON,12,lisser=True)
    pose_sur(m,-.39,.83,.0,.07,panier_linge_prive,(),.83)
    # Rouleau de linge du logement, vraie forme et spirale sur les bouts.
    m.fut((.13,.921,0),(.63,.921,0),.091,.091,LIN,ÉTOFFE,36)
    for side in (-1,1):
        u=.38+side*.252
        pts=[(u,.921+.084*i/72*cos(i*4*pi/72),.084*i/72*sin(i*4*pi/72)) for i in range(73)]
        m.courbe(pts,.0032,OMBRE,ÉTOFFE,8,lisser=True)
    for u in (.24,.52):
        for i in range(36):
            a=i*tau/36;b=(i+1)*tau/36
            m.face([(u-.021,.921+.093*cos(a),.093*sin(a)),(u+.021,.921+.093*cos(a),.093*sin(a)),(u+.021,.921+.093*cos(b),.093*sin(b)),(u-.021,.921+.093*cos(b),.093*sin(b))],INDIGO,ÉTOFFE)

def tapis_relais(m,x,y,z,w,l,ton=OMBRE):
    m.bloc((x,y+.015,z),(w,.03,l),ton,ÉTOFFE)
    for j in range(7):
        xx=x+(j-3)*w/9
        m.face([(xx-w*.038,y+.032,z-l*.39),(xx+w*.038,y+.032,z-l*.39),(xx+w*.038,y+.032,z+l*.39),(xx-w*.038,y+.032,z+l*.39)],INDIGO if j%2 else LIN,ÉTOFFE)
    for s in (-1,1):
        m.bloc((x,y+.033,z+s*l*.43),(w,.006,.09),OR,ÉTOFFE)
        for i in range(max(1,int(w/.11))):
            xx=x+(i+.5-int(w/.11)/2)*w/max(1,int(w/.11))
            m.poutre((xx,y+.019,z+s*l*.5),(xx+.008*sin(i),y+.015,z+s*(l*.5+.07)),.008,LIN,ÉTOFFE)


def table_depart(m):
    bureau(m,3.54,1.54,.99,BRUN)
    for i,(w,l,h) in enumerate(((.48,.46,.25),(.40,.37,.31),(.65,.40,.22))):
        pose_sur(m,-1.17+i*1.10,.99,.08,.08*(i-1),paquet,(w,l,h,"b7a283"),.99)
    # Courrier au départ dans un bac ouvert bas, bord cintré et lattes.
    x=.13;z=-.43
    m.taille_douce((x,1.011,z),(.88,.042,.49),BOISF,BOIS,k=0,coupe=.015)
    for dx in (-.43,.43):
        m.taille_douce((x+dx,1.10,z),(.035,.18,.49),NOYER,BOIS,k=1,coupe=.012)
    for zz in (-.222,.222):
        m.taille_douce((x,1.10,z+zz),(.88,.18,.035),BRUN,BOIS,k=0,coupe=.012)
    for i in range(3):pose_sur(m,x-.24+i*.22,1.032,z,.09,enveloppe_papier,(.20,.31,LIN,True),1.032)
    # Ficelles, récupérations et sacoche sous le plateau.
    for j in range(3):
        m.fut((-1.15+j*.12,.998,.51),(-1.15+j*.12,1.092,.51),.045,.045,LIN,ÉTOFFE,24)
        for k in range(4):cercle(m,(-1.15+j*.12,1.017+k*.019,.51),(1,0,0),(0,0,1),.046,.0035,BRUN,ÉTOFFE,26)
    m.taille_douce((0,.30,0),(3.10,.11,.73),BOISF,BOIS,k=0,coupe=.016)
    pose_sur(m,-.87,.355,.01,.1,sacoche,(.62,.45,.26,"8e715a"),.355)
    pose_sur(m,.61,.355,.02,-.16,paquet,(.57,.54,.23,"aa9374"),.355)

def balance_colis(m):
    # Balance statique de comptoir, plateaux suspendus réellement par trois
    # tringles, fléau posé sur pointe et poids marqués sans mécanique active.
    m.taille_douce((0,.062,0),(.72,.124,.41),NOYER,BOIS,k=0,coupe=.035)
    tour(m,(0,.122,0),[(0,.09),(.03,.11),(.07,.061),(.42,.041),(.49,.075)],OR,LAITON,34,boucher=True)
    m.boule((0,.62,0),(.065,.065,.060),OR,LAITON,20,12)
    m.poutre((-.60,.62,0),(.60,.62,0),.052,OR,LAITON)
    for s in (-1,1):
        cx=s*.53
        m.boule((cx,.62,0),(.043,.043,.041),OR,LAITON,18,12)
        for j in range(3):
            a=j*tau/3;x=cx+.22*cos(a);z=.22*sin(a)
            m.poutre((cx,.595,0),(x,.249,z),.008,OR,LAITON)
        tour(m,(cx,.205,0),[(0,.12),(.025,.20),(.05,.24),(.06,.232),(.061,.208),(.035,.18),(.028,.004)],OR,LAITON,40,boucher=True)
    pose_sur(m,-.53,.266,0,.1,paquet,(.25,.25,.13,"b6a283"),.266)
    for j in range(3):
        x=.39+j*.10;r=.045-.007*j
        tour(m,(x,.266,.03),[(0,r),(.065,r*.88),(.075,r*.55),(.083,r*.55)],FERF,FER,22,boucher=True)

def tri_reception(m):
    bureau(m,3.10,1.52,1.00,BRUN)
    pose_sur(m,-.42,1.00,-.05,0,balance_colis,(),1.00)
    pose_sur(m,1.06,1.00,.12,-.17,paquet,(.53,.49,.27,"b8a382"),1.00)
    for i in range(2):
        pose_sur(m,.70,1.003+i*.013,.53,.07*i,enveloppe_papier,(.42,.24,LIN,i==1),1.00+i*.013)
    m.taille_douce((0,.28,-.04),(2.81,.10,.95),BOISF,BOIS,k=0,coupe=.020)
    for x,w in ((-1.0,.63),(0,.64),(.94,.56)):
        pose_sur(m,x,.33,-.04,.13,paquet,(w,.66,.29,"aa967a"),.33)
    for x in (-1.43,1.43):
        m.courbe([(x,.70,.38),(x,.65,.49),(x,.57,.45)],.021,OR,LAITON,9,lisser=True)

def meuble_tenue(m):
    # Placard ouvert à départ imminent, patères et cuir réellement accrochés
    # à une tablette, paquets au bas, cordages roulés sur cheville.
    w=2.86;h=2.37;dep=.80
    for x in (-w*.46,w*.46):
        m.taille_douce((x,h*.5,0),(.16,h,dep),NOYER,BOIS,k=1,coupe=.026)
        m.taille_douce((x,.08,0),(.18,.16,.82),BRUN,BOIS,k=1,coupe=.02)
    m.bloc((0,h*.5,-dep*.45),(w-.15,h,.08),OMBRE,BOIS)
    for y in (.22,.80,2.25):planche_aile(m,0,y,0,w,.78,BOISF)
    for x in (-.88,0,.88):
        m.bloc((x,1.66,-.345),(.26,.26,.055),BRUN,BOIS)
        m.courbe([(x,1.65,-.31),(x,1.54,-.22),(x,1.57,-.16)],.024,OR,LAITON,12,lisser=True)
        pose_sur(m,x,.8425,.04,.08,sacoche,(.57,.49,.27,"947358" if x==0 else CUIR),.8425,2.2)
        pose_sur(m,x,.2625,0,-.08,paquet,(.65,.52,.33,"b9a784"),.2625,.747)
    for j in range(3):
        with m.repere(.75,1.72,-.16):
            cercle(m,(0,0,.022*j),(1,0,0),(0,1,0),.16+.005*j,.016,LIN,ÉTOFFE,36)
    m.courbe([(.75,1.89,-.12),(.78,1.78,-.20),(.75,1.65,-.13)],.020,LIN,ÉTOFFE,10,lisser=True)

def reserve_graines(m):
    # Placard bas spécifique au colombier : bocaux secs ouverts et pelles,
    # trois bacs de paille, et un petit sac rond véritable.
    bureau(m,2.62,.73,.89,BOISF)
    for x,r,h in ((-.81,.19,.28),(0,.22,.33),(.81,.17,.24)):
        tour(m,(x,.89,0),[(0,r*.65),(.025,r*.76),(h*.44,r),(h*.84,r*.92),(h,r*.9),(h+.012,r*.83),(h-.006,r*.76),(.025,.01)],"b29a76",GRÈS,36,boucher=True)
        for i in range(9):
            a=2.399*i;rr=r*.53*sqrt((i+.5)/9)
            ell(m,(x+rr*cos(a),.89+h-.025,rr*sin(a)),(.022,.013,.024),"bd9f75",BOIS,n=12,k=8)
    for x in (-.81,0,.81):
        m.taille_douce((x,.33,0),(.74,.52,.60),BRUN,BOIS,k=0,coupe=.029)
        m.taille_douce((x,.31,.31),(.68,.44,.038),OMBRE,BOIS,k=0,coupe=.02)
        m.courbe([(x-.14,.30,.35),(x-.08,.22,.40),(x+.08,.22,.4),(x+.14,.30,.35)],.016,OR,LAITON,9,lisser=True)
    m.poutre((-.40,.90,.30),(.10,.90,.30),.024,BRUN,BOIS)
    ell(m,(-.47,.912,.30),(.10,.024,.064),BOISF,BOIS,n=22,k=12)

def bureau_gardien(m):
    bureau(m,1.88,.96,.89,BRUN)
    # Registre ouvert, feuille épaisse aux bords légèrement cintrés et
    # écritoire personnelle, différente du comptoir commercial.
    m.taille_douce((-.37,.908,0),(.77,.035,.51),OMBRE,BOIS,k=0,coupe=.015)
    for s in (-1,1):
        x=-.37+s*.164
        m.taille_douce((x,.936,0),(.325,.029,.46),LIN,ÉTOFFE,k=0,coupe=.009)
        for j in range(8):
            z=-.16+j*.041
            m.poutre((x-.12,.953,z),(x+.07+.03*sin(j),.953,z),.0025,BRUN,ÉTOFFE)
    pose_sur(m,.48,.89,-.08,0,lampe_relais,(),.89)
    pose_sur(m,.46,.89,.28,-.18,enveloppe_papier,(.29,.21,LIN,True),.89)
    m.taille_douce((0,.56,.45),(1.54,.23,.075),OMBRE,BOIS,k=0,coupe=.027)
    m.courbe([(-.11,.56,.51),(-.07,.5,.54),(.07,.5,.54),(.11,.56,.51)],.015,OR,LAITON,10,lisser=True)

def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),"c9d8d0",VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),"b8c5c6",VITRE)
class BaieRelais(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)

def construire():
    d=Interieur(ID,"Relais des messagers","Cite2, porte des messagers",SEUIL,DEHORS,ambiance="boutique",recul=1.92)
    d.plan.update(superpose=True,court="Messagers",largeur_entree=2.38,largeur_sortie=2.38,portee=3.12,accueil=1.67,orientation_accueil=atan2(3.82,1.51),regard=atan2(-.54,hypot(3.82,1.51)),eclairage={"fond":"a4bcc3","ambiant":"e4d8c6","energie":.28,"brume":"b9c9c7","densite":.002,"lueur":.32})
    sx,sy,sz=1.310000003,1.094426751,1.062931061
    for level,y,height,clr in ((0,0,H,"d8d0bd"),(1,H,U,"ded6c4")):
        for side in range(4):
            span=21.798400058 if side%2==0 else 10.884414061;scale=sx if side%2==0 else sz
            n=max(2,round(span/scale/3.87))
            if side==0 and n%2==0:n+=1
            if side%2:n=2
            baies=[]
            for j in range(n):
                u=-(j+.5-n/2)*span/n
                if level==0 and side==0 and j==n//2:
                    baies.append(huis(0,2.960600008,3.000918152,ferme=True,modele="PorteRelais",couleur=NOYER));continue
                typ="clos" if (j+2*4+side*5+level*3)%11==3 else "depoli"
                baies.append(BaieRelais(u,min(1.37*scale,span/n*.426),(1.937 if level==0 else 1.548)*sy,(1.481 if level==0 else 1.376)*sy,typ,f"Relais{level}{side%2}{typ.title()}",OMBRE))
            ox,oz,w,a=((0,R,2*B,pi),(B,(R+F)/2,R-F,pi/2),(0,F,2*B,0),(-B,(R+F)/2,R-F,-pi/2))[side]
            mur(d,ox,oz,w,height-.22,y=y,a=a,baies=baies,ton=clr,bois=NOYER,lambris=.92 if level==0 else .76,ep=.20)
    # Pavés fins et zones fonctionnelles, sans changer dimensions de façade.
    sol(d,-B,-3.0,F,R,mat=GRÈS,teintes=("b0ab9e","bdb7aa","a49f91"),module=(.68,.54),joindre=.010)
    sol(d,-3.0,3.0,F,R,mat=GRÈS,teintes=("c4b8a4","c0b49f","b2a898"),module=(.76,.70),joindre=.010)
    sol(d,3.0,B,F,R,mat=GRÈS,teintes=("b2ada1","c3b9a6","acaa9d"),module=(.68,.54),joindre=.010)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    x0,x1,z=-4.40,4.40,-9.10
    galerie(d,adr,(x0,x1,z,1.66),teinte=OMBRE,lames=("baab8e","c0ac91","b3a68e","b6a58c"))
    d.plan["vues"]["montee"][0]=x0-.98;d.plan["vues"]["descente"][0]=x1+.98
    # Séparation haute entre colombier et habitation, porte large et passage
    # de communication en façade. L'escalier reste accessible des deux côtés.
    mur(d,-1.52,-4.75,5.14,U-.22,y=H,a=pi/2,cloison=True,ep=.19,ton="d0cfc0",bois=OMBRE,lambris=.88,baies=[huis(.13,1.82,2.25,modele="Communication")])
    # Joint de chaux supérieur : gap export V5 Pans=7.595301628 et sous-face
    # plafond=7.663301468 (68 mm). Fermer seulement le vide visuel avec
    # recouvrement local de 5 mm, hors volume du joueur. Appuis/exterieurs
    # et plafond d'origine inchangés ; la collision de plafond existe déjà.
    bot=H+U-.225;top=H+U-.147;cy=(bot+top)/2;ht=top-bot
    m=d.lot("Pans")
    for zz in (R,F):m.bloc((0,cy,zz),(2*B,ht,.20),"ded6c4",CHAUX)
    for xx in (-B,B):m.bloc((xx,cy,(R+F)/2),(.20,ht,R-F),"ded6c4",CHAUX)
    m.bloc((-1.52,cy,-4.75),(.19,ht,5.14),"d0cfc0",CHAUX)
    volumes={}
    def meuble(n,xyz,a,f,station,*args):
        d.serie(n,xyz,a,f,*args);x,y,z=xyz;vertices=d.lots["Serie"+n].sommets;c,s=cos(a),sin(a)
        pts=[(x+c*u+s*w,y+h,z+s*u-c*w)for u,w,h in vertices]
        mn=[min(q[i]for q in pts)for i in range(3)];mx=[max(q[i]for q in pts)for i in range(3)]
        assert y-.04<=mn[1]<=y+.04,(n,mn,y)
        mn[0]-=.014;mn[2]-=.014;mx[0]+=.014;mx[2]+=.014;mn[1]=min(mn[1],y)
        d.bloc(tuple((x+y)/2 for x,y in zip(mn,mx)),tuple(y-x for x,y in zip(mn,mx)))
        d.repere(station[0],station[1],station[2],y);volumes[n]=[mn,mx]
    meuble("EcritoireRelais",(-3.82,0,-3.18),0,ecritoire,("Écriture",-3.82,-1.80))
    meuble("CasierCourrier",(-9.85,0,-4.25),-pi/2,casier,("Courrier",-8.52,-4.25))
    meuble("BancVoyage",(6.43,0,-2.62),0,relai_voyage,("Attente",6.43,-1.38))
    meuble("TableDepart",(4.30,0,-5.75),0,table_depart,("Départ",4.30,-4.29))
    meuble("ReceptionColis",(-7.20,0,-6.30),0,tri_reception,("Pesée",-7.20,-4.88))
    meuble("VestiaireRelais",(9.80,0,-6.48),pi/2,meuble_tenue,("Équipement",8.50,-6.48))
    meuble("CarteRelais",(.25,0,-7.75),0,carte_relais,("Itinéraires",.25,-6.50))
    tapis_relais(d.lot("TapisGuichet"),-3.82,0,-1.72,3.35,1.34)
    tapis_relais(d.lot("TapisAttente"),6.43,0,-1.37,3.35,1.42,OMBRE)
    meuble("Colombier",(-9.75,H,-4.14),-pi/2,garde_colombe,("Colombier",-8.40,-4.14))
    meuble("TableSoins",(-5.30,H,-4.22),0,table_soins,("Soins",-5.30,-2.76))
    meuble("CoucheRelais",(6.14,H,-4.14),0,couche_relais,("Logis",4.67,-4.14))
    meuble("ChevetRelais",(8.47,H,-3.86),0,chevet_relais,("Chevet",8.47,-2.73))
    meuble("CoffreRelais",(8.40,H,-6.59),0,coffre_relais,("Effets",8.40,-5.42))
    meuble("RepasRelais",(1.30,H,-3.14),0,armature_repas,("Repas",3.05,-3.14))
    meuble("ReserveGraines",(-8.04,H,-9.77),0,reserve_graines,("Graines",-8.04,-8.55))
    meuble("BureauGardien",(1.16,H,-6.61),0,bureau_gardien,("Carnet",1.16,-5.39))
    with d.lot("PateresPrivees").repere(10.53,H+1.12,-5.43,pi/2):patere_privee(d.lot("PateresPrivees"))
    tapis_relais(d.lot("TapisLogis"),4.68,H,-4.14,1.00,2.40,OMBRE)
    tapis_relais(d.lot("TapisRepas"),1.30,H,-3.14,3.04,3.25,OMBRE)
    for x,z,e in ((-3.82,-3.18,1.68),(-8.52,-4.25,1.35),(6.43,-2.62,1.32),(4.30,-5.75,1.50),(0,-5.60,1.55),(-7.20,-6.30,1.39),(8.50,-6.48,1.31)):
        suspension(d,x,z,H-.72,H-.282,taille=.38,teinte="f9e1bc",niveau=e,rayon=5.1)
    for x,z,e in ((-8.40,-4.14,1.54),(-5.3,-4.22,1.45),(6.14,-4.14,1.37),(8.40,-6.59,1.13),(1.30,-3.14,1.47),(0,-7.55,1.02),(-8.04,-9.77,1.26),(1.16,-6.61,1.21)):
        suspension(d,x,z,H+U-.60,H+U-.19,taille=.35,teinte="f7deb9",niveau=e,rayon=4.8)
    for nom,pos,target,fov,level in (
        ("arrivee",(0,1.67,-1.67),(-3.82,1.13,-3.18),73,0),
        ("ecriture",(-3.82,1.67,-1.80),(-3.82,1.18,-3.20),71,0),
        ("pli_cachet",(-4.52,1.67,-1.80),(-4.54,1.21,-3.36),39,0),
        ("colis",(-2.87,1.67,-1.80),(-2.90,1.17,-3.11),43,0),
        ("courrier",(-8.52,1.67,-4.25),(-9.85,1.16,-4.25),67,0),
        ("case_detail",(-8.30,1.67,-4.25),(-9.62,1.43,-4.25),39,0),
        ("attente",(6.43,1.67,-1.38),(6.43,.86,-2.70),70,0),
        ("sacoche",(5.46,1.67,-1.38),(5.46,.83,-2.61),42,0),
        ("depart",(4.30,1.67,-4.29),(4.30,1.12,-5.92),68,0),
        ("carte",(.25,1.67,-5.43),(.25,1.05,-7.72),69,0),
        ("pesee",(-7.20,1.67,-4.88),(-7.62,1.28,-6.36),67,0),
        ("balance_detail",(-7.62,1.67,-4.88),(-7.62,1.39,-6.36),65,0),
        ("vestiaire",(8.50,1.67,-6.48),(9.80,1.17,-6.48),65,0),
        ("colombier_general",(-6.60,H+1.67,-2.10),(-9.62,H+1.59,-4.14),69,1),
        ("colombier",(-8.40,H+1.67,-4.14),(-9.75,H+1.81,-4.14),71,1),
        ("colombe_blanche",(-8.16,H+1.67,-2.50),(-9.69,H+1.80,-2.85),44,1),
        ("colombe_grise",(-8.16,H+1.67,-3.79),(-9.69,H+1.80,-4.14),44,1),
        ("colombe_fauve",(-8.16,H+1.67,-5.08),(-9.69,H+1.80,-5.43),44,1),
        ("soins",(-5.30,H+1.67,-2.76),(-5.30,H+1.11,-4.22),68,1),
        ("abreuvoir",(-6.21,H+1.67,-2.76),(-6.21,H+1.03,-4.06),37,1),
        ("logis_general",(3.73,H+1.67,-1.56),(6.14,H+.91,-4.14),71,1),
        ("lit",(4.67,H+1.67,-4.14),(6.14,H+.93,-4.14),68,1),
        ("chevet",(8.47,H+1.67,-2.73),(8.47,H+.90,-3.86),58,1),
        ("effets",(8.40,H+1.67,-5.42),(8.40,H+.92,-6.59),59,1),
        ("repas",(3.05,H+1.67,-3.14),(1.30,H+1.03,-3.14),67,1),
        ("graines",(-8.04,H+1.67,-8.55),(-8.04,H+1.06,-9.77),67,1),
        ("carnet",(1.16,H+1.67,-5.39),(1.16,H+1.05,-6.61),65,1),
    ):d.vue(nom,pos,target,fov,level)
    # Waypoints visitent tous les repères puis retour; seuils et volée sans saut.
    d.plan["parcours"]=[[0,-1.67],[-3.82,-1.80],[-6.40,-1.80],[-8.52,-1.80],[-8.52,-4.25],[-7.20,-4.88],[-9.15,-4.88],[-9.15,-7.80],[-8.52,-7.80],[-5.38,-7.80],[-5.38,-9.10],[-4.40,-9.10],[4.40,-9.10,H],[5.38,-9.10,H],[5.38,-7.86,H],[8.40,-7.86,H],[9.85,-7.86,H],[9.85,-5.42,H],[8.40,-5.42,H],[9.85,-5.42,H],[9.85,-2.10,H],[8.47,-2.10,H],[8.47,-2.73,H],[8.47,-2.10,H],[4.67,-2.10,H],[4.67,-4.14,H],[4.67,-2.10,H],[3.05,-2.10,H],[3.05,-3.14,H],[3.05,-5.39,H],[1.16,-5.39,H],[3.05,-5.39,H],[3.05,-1.12,H],[-5.30,-1.12,H],[-5.30,-2.76,H],[-7.30,-2.76,H],[-8.40,-2.76,H],[-8.40,-4.14,H],[-8.40,-7.82,H],[-8.04,-8.55,H],[-8.04,-7.82,H],[-5.38,-7.82,H],[5.38,-7.82,H],[5.38,-9.10,H],[4.40,-9.10,H],[-4.40,-9.10],[-5.38,-9.10],[-5.38,-7.78],[-2.00,-7.78],[-2.00,-6.50],[.25,-6.50],[.25,-4.29],[4.30,-4.29],[6.68,-4.29],[8.50,-4.29],[8.50,-6.48],[8.50,-4.29],[6.68,-4.29],[4.30,-4.29],[4.30,-1.38],[6.43,-1.38],[0,-1.67]]
    d._qa_volumes=volumes
    return d

def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1]);mats=preparer();piece=construire();ident=piece.plan["id"]
    try:piece.plan["id"]=1099;piece.verifier()
    finally:piece.plan["id"]=ident
    from tremies import verifier as degagement
    objets=[o.finir(mats)for o in piece.lots.values()];exemplaires(objets,piece.plan)
    print("Sondes de volée",degagement(piece.plan["volees"]),flush=True)
    SCENES[SCENE]="interieurs_001";livrer(SCENE,"interieurs_001",{CLE:objets},(0,4.7,7.0),15.0,masques=("Appuis",))
    verifier_surfaces(sortie/"jeu/art/interieurs_001"/(CLE+".glb"))
    fragment=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");fragment.parent.mkdir(parents=True,exist_ok=True)
    fragment.write_text(json.dumps(piece.plan,ensure_ascii=False,allow_nan=False,indent=2)+"\n","utf-8",newline="\n")
    print("CONTACTS",json.dumps(CONTACTS,ensure_ascii=False),flush=True)
    print(CLE,len(objets),"maillages",sum(len(o.faces) for o in piece.lots.values()),"faces",flush=True)
if __name__=="__main__":main()
