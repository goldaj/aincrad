"""E00236 - Atelier des masques de fête. Invention non canonique."""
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
CLE="e00236";SCENE="E00236";ID=100236
H=3.864068323;U=3.138483281;B=6.68;F=-7.87;R=-.19
SEUIL=(2129.320916595,1301.917323914);DEHORS=(.523837230,-.851818383)
NOYER="5c4039";BOISF="b59879";BRUN="91664d";CUIR="986a50";OR="d5b070";OMBRE="674050";LIN="d6c3a8";INDIGO="526e85";CREME="e5d7c0";VERT="698677";FERF="474247";NOIR=NOYER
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



from math import isfinite
from collections import Counter
def shell(width,height,eye_x,eye_y,eye_w,eye_h,*,exponent=.65,taper=.83,depth=.065,thickness=.018,angles=48,rings=7):
    if not all(type(v) in (float,int) and isfinite(v) and v>0 for v in (width,height,eye_x,eye_w,eye_h,exponent,taper,depth,thickness)):
        raise ValueError('positive finite metric dimensions required')
    if type(eye_y) not in (int,float) or not isfinite(eye_y) or not .35<=exponent<=1.0 or not .6<=taper<=1 or type(angles) is not int or type(rings) is not int or not 16<=angles<=256 or angles%4 or not 2<=rings<=32:
        raise ValueError('invalid bilateral patch parameters')
    if eye_x<=eye_w or abs(eye_y)+eye_h>=height*.5:
        raise ValueError('aperture intersects seam or top/bottom')
    def width_at(y):
        u=y/height+.5
        if u<0 or u>1:return -1.0
        return width*.5*max(0.,sin(pi*u))**exponent*(taper+(1-taper)*u)
    def inside(x,y):return x>=0 and x<=width_at(y)+1e-12
    if not inside(eye_x,eye_y):raise ValueError('eye center outside outline')
    def profile_z(x,y):
        # Smooth bowl-like face shell, central nose ridge without needle tip.
        u=2*x/width;v=2*y/height
        return depth*(1-.62*u*u-.32*v*v)+.028*exp(-((x/.07)**2+((y-.01)/.13)**2))
    vertices=[];faces=[];patch_meta=[];lookup={}
    def vertex(x,y,z):
        p=(0.0 if abs(x)<1e-9 else x,y,z)
        key=tuple(round(q,9) for q in p)
        if key not in lookup:lookup[key]=len(vertices);vertices.append(p)
        return lookup[key]
    def face(ids,kind,desired_z=None):
        if len(set(ids))!=len(ids):raise ValueError('degenerate face')
        if desired_z is not None:
            a,b,c=(vertices[i]for i in ids[:3]);nz=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
            if nz*desired_z<0:ids=tuple(reversed(ids))
            elif abs(nz)<1e-14:raise ValueError('zero projected area')
        faces.append(ids);patch_meta.append(kind)
    min_clear=float('inf');bound=width+height
    for side in (-1,1):
        xy=[]
        for k in range(angles):
            t=k*tau/angles;dx,dy=cos(t),sin(t)
            ri=1/sqrt((dx/eye_w)**2+(dy/eye_h)**2)
            lo=0.0;hi=bound
            for _ in range(56):
                mid=(lo+hi)/2
                if inside(eye_x+mid*dx,eye_y+mid*dy):lo=mid
                else:hi=mid
            ro=lo;min_clear=min(min_clear,ro-ri)
            if ro-ri < max(.009,thickness*.5):raise ValueError('insufficient solid rim around aperture')
            xy.append((dx,dy,ri,ro))
        grids=[]
        front_start=len(faces)
        for front in (True,False):
            grid=[]
            for i in range(rings+1):
                row=[]
                for dx,dy,ri,ro in xy:
                    r=ri+(ro-ri)*i/rings
                    x=side*(eye_x+r*dx);y=eye_y+r*dy
                    if abs(x)<1e-9:x=0.0
                    z=profile_z(x,y)-(0 if front else thickness)
                    row.append(vertex(x,y,z))
                grid.append(row)
            for i in range(rings):
                for j in range(angles):
                    k=(j+1)%angles
                    face((grid[i][j],grid[i][k],grid[i+1][k],grid[i+1][j]), 'front' if front else 'back',1 if front else -1)
            grids.append(grid)
        f,b=grids
        front_edges={(a,b) for ids in faces[front_start:front_start+rings*angles] for a,b in zip(ids,ids[1:]+ids[:1])}
        for i,kind in ((0,'aperture'),(rings,'outer')):
            for j in range(angles):
                k=(j+1)%angles
                if i==rings and abs(vertices[f[i][j]][0])<1e-9 and abs(vertices[f[i][k]][0])<1e-9:continue
                # Orientation from front surface edge to opposing layer.
                q=(f[i][j],b[i][j],b[i][k],f[i][k])
                if (f[i][j],f[i][k]) not in front_edges:q=tuple(reversed(q))
                face(q,kind)
    edge_counts=Counter(tuple(sorted((a,b))) for ids in faces for a,b in zip(ids,ids[1:]+ids[:1]))
    bad=[(e,n)for e,n in edge_counts.items()if n!=2]
    if bad:raise ValueError(f'non-manifold welded shell: {len(bad)} edges')
    directed=Counter((a,b) for ids in faces for a,b in zip(ids,ids[1:]+ids[:1]))
    if any(n!=directed[b,a] for (a,b),n in directed.items()):raise ValueError('inconsistent winding')
    return vertices,faces,patch_meta,min_clear


# Trois formes proprement distinctes, autres que la couleur : paramètres d'outline,
# découpe des yeux et reliefs différents. Pas de masque de personnage canonique.
GEO_LOD=1.0
PARAMS=((.43,.42,.103,.035,.056,.035,.65,.76),(.47,.39,.116,.045,.067,.048,.40,.96),(.38,.48,.090,.03,.046,.026,.81,.88))
PALETTES=(("ad774e","ebc987","674e47","5c7f87"),("776750","d9ba75","4d5867","989e7d"),("73917b","d6c18a","456d6c","b18d68"))

def masque(m,genre=0,brut=False):
    w,h,ex,ey,ew,eh,e,taper=PARAMS[genre%3]
    depth=.065;thickness=.018
    n=48 if GEO_LOD>.9 else 32;rings=7 if GEO_LOD>.9 else 5
    vertices,faces,kinds,clear=shell(w,h,ex,ey,ew,eh,exponent=e,taper=taper,depth=depth,thickness=thickness,angles=n,rings=rings)
    palette=PALETTES[genre%3]
    def zf(x,y):
        u=2*x/w;v=2*y/h
        return depth*(1-.62*u*u-.32*v*v)+.028*exp(-((x/.07)**2+((y-.01)/.13)**2))
    for face,kind in zip(faces,kinds):
        pts=[vertices[i] for i in face]
        x,y,z=(sum(p[k] for p in pts)/len(pts) for k in range(3))
        if brut:col="bd9e75" if kind in ("front","outer") else "967e65"
        elif kind!="front":col=palette[2]
        else:
            # Motifs peints suivent la coque, pas d'image ni de visage réutilisé.
            u=abs(2*x/w);v=2*y/h
            if genre==0:band=(u>.75 or abs(v-.43+.32*u)<.095)
            elif genre==1:band=(abs(v+.23+.27*cos(u*pi))<.12 or u>.84)
            else:band=(abs(u-.20-.27*sin(v*pi))<.085 or abs(v)>.83)
            col=palette[1] if band else palette[3] if v<-.35 and u>.40 else melange(palette[0],.93+.09*sin(9*x+12*y))
        if kind in ("front","back"):
            normals=[]
            for px,py,pz in pts:
                dx=(zf(px+.0001,py)-zf(px-.0001,py))/.0002;dy=(zf(px,py+.0001)-zf(px,py-.0001))/.0002
                q=Vector((-dx,-dy,1)).normalized();normals.append(q if kind=="front" else -q)
            m.face(pts,col,BOIS if brut or kind!="front" else ÉMAIL,normales=normals)
        else:m.face(pts,col,BOIS)
    if brut:return
    # Lèvres des évidements : relief fin sur la vraie géométrie de l'œil.
    for s in (-1,1):
        pts=[]
        for i in range(n+1):
            a=i*tau/n;x=s*ex+(ew+.005)*cos(a);y=ey+(eh+.005)*sin(a)
            pts.append((x,y,zf(x,y)+.0035))
        m.courbe(pts,.006,palette[1],ÉMAIL,9,cap=False,lisser=True)
    # Volume sculpté du nez / bec. Les points sont tous métriques au voisinage de coque.
    if genre==0:
        m.boule((0,-.045,zf(0,-.045)+.019),(.035,.047,.024),palette[2],BOIS,24,16)
        for s in (-1,1):
            pts=[(s*(.035+.11*i/24),.135+.021*sin(pi*i/24),zf(s*(.035+.11*i/24),.135+.021*sin(pi*i/24))+.005) for i in range(25)]
            m.courbe(pts,.008,palette[3],ÉMAIL,8,lisser=True)
    elif genre==1:
        # Silhouette nocturne : oreilles de hibou géométriques intégrées et bec courbe.
        for s in (-1,1):
            edge=[(s*.066,.104),(s*.155,.110),(s*.180,.170),(s*.155,.252),(s*.113,.211),(s*.075,.160)]
            front=[(x,y,zf(x,min(y,h*.46))+.006)for x,y in edge]
            back=[(x,y,z-.024)for x,y,z in front]
            if s<0:front.reverse();back.reverse()
            m.face(front,palette[0],BOIS);m.face(back[::-1],palette[2],BOIS)
            for i,a in enumerate(front):
                j=(i+1)%len(front);m.face([a,back[i],back[j],front[j]],palette[0],BOIS)
            m.courbe([(s*.12,.147,zf(s*.12,.15)+.012),(s*.145,.177,zf(s*.145,.177)+.012),(s*.15,.224,zf(s*.15,h*.46)+.012)],.006,palette[1],ÉMAIL,8,lisser=True)
        a=(0,-.105,zf(0,-.10)+.013);b=(-.045,-.015,zf(-.045,-.015)+.005);c=(.045,-.015,zf(.045,-.015)+.005);t=(0,-.036,zf(0,-.036)+.063)
        centre=(Vector(a)+Vector(b)+Vector(c)+Vector(t))*.25
        for q,col in (([a,b,t],palette[1]),([b,c,t],palette[1]),([c,a,t],palette[2]),([a,c,b],palette[2])):
            v=[Vector(p) for p in q]
            if (v[1]-v[0]).cross(v[2]-v[0]).dot(sum(v,Vector())/3-centre)<0:q.reverse()
            m.face(q,col,BOIS)
    else:
        # Nervures de feuille en relief, adaptées à la courbure et aux yeux.
        pts=[(0,-.19+.38*i/42,zf(0,-.19+.38*i/42)+.006)for i in range(43)]
        m.courbe(pts,.008,palette[1],BOIS,10,lisser=True)
        for s in (-1,1):
            for k in range(3):
                yy=-.15+.045*k
                pts=[(s*.105*i/20,yy+.045*sin(pi*i/40),zf(s*.105*i/20,yy+.045*sin(pi*i/40))+.005)for i in range(21)]
                m.courbe(pts,.006,palette[2],ÉMAIL,8,lisser=True)
    # Attaches et ruban derrière la coque, ancrés à la surface, pas d'objets suspendus sans support.
    for s in (-1,1):
        x=s*w*.42;y=-.025;z=zf(x,y)-thickness
        m.boule((x,y,z),(.014,.019,.012),palette[1],LAITON,14,9)
        m.courbe([(x,y,z),(s*w*.47,y-.02,z-.044),(s*w*.29,-.10,z-.105),(0,-.14,z-.13)],.012,OMBRE,ÉTOFFE,9,lisser=True)

def support_masque(m,genre=0,brut=False):
    # Pied à montant arrière, patins et bridage sur l'arrière de la coquille.
    m.taille_douce((0,.038,0),(.35,.076,.31),NOYER,BOIS,k=0,coupe=.025)
    m.taille_douce((0,.245,-.095),(.085,.35,.091),BRUN,BOIS,k=1,coupe=.020)
    # Appui central au verso sur le menton plein, aucun coussinet dans la perspective des yeux.
    m.poutre((0,.26,-.094),(0,.314,.062),.041,BOISF,BOIS)
    m.taille_douce((0,.314,.065),(.050,.044,.018),BRUN,BOIS,k=1,coupe=.006)
    with m.repere(0,.40,.015,0):masque(m,genre,brut)

def masque_secondaire(m,genre=0,brut=False):
    global GEO_LOD
    prev=GEO_LOD;GEO_LOD=.70
    try:support_masque(m,genre,brut)
    finally:GEO_LOD=prev

def plateau(m,w,l,y,ton=BOISF):
    # Quatre pieds galbés, traverses mortaisées et plateau à joints fins.
    for x in (-w*.42,w*.42):
        for z in (-l*.37,l*.37):
            m.taille_douce((x,y*.42,z),(.15,y*.80,.15),NOYER,BOIS,k=1,coupe=.027)
            m.taille_douce((x,.061,z),(.19,.122,.19),BRUN,BOIS,k=1,coupe=.017)
        m.poutre((x,.27,-l*.37),(x,.27,l*.37),.098,BRUN,BOIS)
    m.poutre((-w*.42,.29,0),(w*.42,.29,0),.11,NOYER,BOIS)
    planche(m,(0,y-.06,0),w,l,.12,ton)

def table_masques(m):
    plateau(m,3.30,1.35,1.04)
    for i,x in enumerate((-1.03,0,1.03)):
        pose_sur(m,x,1.04,-.07,-.65+.08*(i-1),support_masque,(i,False),1.04)
        m.taille_douce((x,1.076,.43),(.34,.072,.16),NOYER,BOIS,k=0,coupe=.014)
        for k in range(2):m.poutre((x-.12,1.115,.40+k*.055),(x+.12-.02*k,1.115,.40+k*.055),.007,LIN,BOIS)
    for i,x in enumerate((-.98,0,.98)):
        m.taille_douce((x,.68,.55),(.91,.34,.10),OMBRE,BOIS,k=0,coupe=.026)
        m.taille_douce((x,.68,.61),(.78,.24,.046),INDIGO,BOIS,k=0,coupe=.022)
        m.courbe([(x-.14,.68,.643),(x-.11,.63,.684),(x+.11,.63,.684),(x+.14,.68,.643)],.017,OR,LAITON,12,lisser=True)

def armoire_masques(m):
    for x in (-1.38,1.38):m.taille_douce((x,1.23,0),(.17,2.46,.72),NOYER,BOIS,k=1,coupe=.025)
    m.bloc((0,1.23,-.33),(2.62,2.46,.07),INDIGO,BOIS)
    for y in (.16,1.02,1.91,2.49):planche(m,(0,y,0),2.88,.81,.09,BOISF)
    for j,x in enumerate((-.87,0,.87)):
        pose_sur(m,x,.205,0,.12*(j-1),masque_secondaire,((j+1)%3,False),.205,.975)
        pose_sur(m,x,1.065,0,.10*(j-1),masque_secondaire,((j+2)%3,False),1.065,1.865)
    # Fournitures basses en petits coffrets sur plateau supérieur libre.
    for x in (-.82,0,.82):
        m.taille_douce((x,2.03,0),(.70,.20,.63),BRUN,BOIS,k=0,coupe=.028)
        m.taille_douce((x,2.15,0),(.74,.055,.65),NOYER,BOIS,k=0,coupe=.022)
        m.disque(x,2.04,.34,.035,OR,LAITON,16,.014)

def pot_peinture(m,ton="bda183",pigment="9c675b"):
    # Pot creux, vraie lèvre et niveau de pigment en retrait.
    tour(m,(0,0,0),[(0,.055),(.018,.064),(.065,.072),(.13,.072),(.148,.075),(.150,.063),(.138,.060),(.026,.045),(.021,.012)],ton,GRÈS,32,boucher=True,nuance=.036)
    m.fut((0,.043,0),(0,.049,0),.049,.049,pigment,ÉMAIL,28)
    cercle(m,(0,.148,0),(1,0,0),(0,0,1),.069,.005,OR,ÉMAIL,32)

def pinceau(m,l=.30,ton="a87950"):
    m.fut((0,.020,-l*.5),(0,.020,l*.24),.012,.013,BOISF,BOIS,14)
    m.fut((0,.020,l*.24),(0,.020,l*.35),.014,.016,OR,LAITON,14)
    m.boule((0,.020,l*.42),(.017,.014,l*.12),ton,ÉTOFFE,20,12)
    for i in range(5):
        x=(i-2)*.005;m.poutre((x,.020,l*.36),(x+.002,.020,l*.52),.0025,ton,ÉTOFFE)

def palette_peintre(m):
    n=48;pts=[]
    for i in range(n):
        a=i*tau/n;k=1+.09*sin(3*a+.3)
        pts.append((.29*k*cos(a),.018,.21*k*sin(a)))
    m.face(pts[::-1],BOISF,BOIS);m.face([(x,0,z)for x,y,z in pts],BRUN,BOIS)
    for i,a in enumerate(pts):
        b=pts[(i+1)%n];m.face([a,b,(b[0],0,b[2]),(a[0],0,a[2])],BOISF,BOIS)
    for i,(x,z) in enumerate(((-.15,-.085),(-.04,-.13),(.10,-.09),(.16,.015),(.065,.105),(-.105,.105))):
        ell(m,(x,.021,z),(.041,.011,.036),PALETTES[i%3][i%4],ÉMAIL,n=20,k=12,seed=i)

def etabli_peintre(m):
    plateau(m,3.10,1.35,1.02,NOYER)
    # Masque brut et palette de pigments, brosses distinctes, boîte basse de fournitures.
    pose_sur(m,-.89,1.02,-.10,.10,support_masque,(2,True),1.02)
    pose_sur(m,.10,1.02,.16,-.16,palette_peintre,(),1.02)
    for i,x in enumerate((.66,.94,1.22)):
        pose_sur(m,x,1.02,-.31,0,pot_peinture,("beaa8a",PALETTES[i][0]),1.02)
        pose_sur(m,x,1.02,.31,.22*i,pinceau,(.28+.03*i,PALETTES[i][2]),1.02)
    for i,x in enumerate((-.98,0,.98)):
        m.taille_douce((x,.63,.54),(.87,.28,.10),INDIGO,BOIS,k=0,coupe=.026)
        m.disque(x,.63,.60,.031,OR,LAITON,18,.012)
    planche(m,(0,.28,0),2.70,.96,.08,BRUN)

def coffret_matiere(m):
    for x in (-1.25,1.25):m.taille_douce((x,1.03,0),(.16,2.06,.79),NOYER,BOIS,k=1,coupe=.030)
    m.bloc((0,1.03,-.36),(2.43,2.06,.065),OMBRE,BOIS)
    for y in (.16,.80,1.44,2.10):planche(m,(0,y,0),2.66,.86,.10,BOISF)
    for k in range(3):
        y=.21+k*.64
        for i,x in enumerate((-.84,0,.84)):
            col=PALETTES[(k+i)%3][0]
            if k==1:
                for j in range(3):pose_sur(m,x-.21+j*.21,y,.05,0,pot_peinture,("b9a68a",col),y,y+.56)
            elif k==2:
                m.taille_douce((x,y+.105,0),(.72,.21,.65),BRUN,BOIS,k=0,coupe=.025)
                m.taille_douce((x,y+.215,0),(.73,.05,.67),NOYER,BOIS,k=0,coupe=.018)
                m.disque(x,y+.10,.35,.038,OR,LAITON,18,.014)
            else:
                for j in range(4):
                    # Feuilles de bois/papier de réserve, fil et palette neutre.
                    m.taille_douce((x,y+.019+j*.036,0),(.70,.038,.62),melange(LIN,.93+.05*sin(j)),BOIS,k=0,coupe=.006)

def panneau_fete(m):
    m.taille_douce((0,.62,0),(2.22,1.24,.077),NOYER,BOIS,k=0,coupe=.036)
    for i in range(5):
        x=(i-2)*.40;m.taille_douce((x,.62,.050),(.37,1.06,.038),INDIGO if i%2 else OMBRE,BOIS,k=1,coupe=.018)
    # Trois motifs abstraits de fêtes, reliefs géométriques propres au lieu.
    for j,x in enumerate((-.70,0,.70)):
        col=PALETTES[j][1]
        for k in range(8):
            a=k*tau/8
            m.disque(x+.112*cos(a),.62+.112*sin(a),.079,.103,col,BOIS,18,.026)
        m.disque(x,.62,.10,.176,PALETTES[j][0],BOIS,24,.035)
        cercle(m,(x,.62,.122),(1,0,0),(0,1,0),.145,.009,OR,LAITON,34)

def lit_famille(m):
    # Pieds à arc cintré, tête à panneaux en losanges et tresses de textile.
    for x in (-.72,.72):
        for z in (-1.03,1.03):
            m.taille_douce((x,.36,z),(.14,.72,.14),NOYER,BOIS,k=1,coupe=.033)
            m.boule((x,.76,z),(.083,.065,.083),OR,BOIS,22,10)
    for s in (-1,1):m.taille_douce((s*.78,.36,0),(.16,.24,2.11),BRUN,BOIS,k=2,coupe=.031)
    planche(m,(0,.405,0),1.67,2.16,.11,BOISF)
    m.taille_douce((0,.545,0),(1.60,.23,2.08),CREME,ÉTOFFE,k=2,coupe=.085)
    nx,nz=40,31
    def pt(i,j):
        u=i/nx;v=j/nz;edge=min(u,1-u)
        drape=.106*max(0,1-edge/.13)**2
        y=.704-drape+.018*sin(6*pi*u+.30*sin(5*pi*v))*sin(pi*u)*sin(pi*v)+.020*exp(-((v-.7)/.15)**2)*sin(3*pi*u)
        return Vector(((u-.5)*1.76,y,.16+(v-.5)*1.61))
    for i in range(nx):
        for j in range(nz):
            ids=((i,j),(i,j+1),(i+1,j+1),(i+1,j));pts=[pt(*idx)for idx in ids]
            if (pts[1]-pts[0]).cross(pts[2]-pts[0]).y<0:pts.reverse();ids=tuple(reversed(ids))
            norm=[]
            for a,b in ids:
                du=pt(min(nx,a+1),b)-pt(max(0,a-1),b);dv=pt(a,min(nz,b+1))-pt(a,max(0,b-1));n=dv.cross(du).normalized();norm.append(n if n.y>0 else -n)
            c=INDIGO if (i+j)//5%2==0 else OMBRE
            if i in (0,1,nx-2,nx-1) or j in (0,1,nz-2,nz-1):c=OR
            m.face(pts,c,ÉTOFFE,normales=norm)
    contour=[(i,0)for i in range(nx+1)]+[(nx,j)for j in range(1,nz+1)]+[(i,nz)for i in range(nx-1,-1,-1)]+[(0,j)for j in range(nz-1,0,-1)]
    for i,a in enumerate(contour):
        b=contour[(i+1)%len(contour)];p,q=pt(*a),pt(*b);m.face([p,q,q-Vector((0,.032,0)),p-Vector((0,.032,0))],OMBRE,ÉTOFFE)
    m.courbe([pt(*a)+Vector((0,.003,0))for a in contour+[contour[0]]],.005,LIN,ÉTOFFE,8,lisser=True)
    for i,x in enumerate((-.34,.34)):
        ell(m,(x,.72,-.70),(.31,.09,.20),LIN,ÉTOFFE,n=36,k=18,seed=i)
    for x in (-.75,.75):m.taille_douce((x,1.04,-1.035),(.15,.55,.16),NOYER,BOIS,k=1,coupe=.032)
    m.courbe([(-.75+1.50*i/36,1.26+.14*sin(pi*i/36),-1.04)for i in range(37)],.072,BRUN,BOIS,12,lisser=True)
    for x in (-.47,0,.47):
        m.taille_douce((x,1.04,-1.036),(.40,.41,.13),INDIGO,BOIS,k=1,coupe=.032)
        m.face([(x-.12,1.04,-.968),(x,1.18,-.968),(x+.12,1.04,-.968),(x,.90,-.968)],OR,BOIS)

def lampe(m):
    tour(m,(0,0,0),[(0,.10),(.03,.11),(.07,.08),(.20,.045),(.22,.10)],OR,LAITON,26,boucher=True)
    tour(m,(0,.22,0),[(0,.13),(.03,.145),(.20,.092),(.22,.091),(.224,.077),(.20,.077),(.02,.13),(0,.115)],LIN,ÉTOFFE,36)
    for y,r in ((.24,.14),(.438,.09)):cercle(m,(0,y,0),(1,0,0),(0,0,1),r,.008,OR,LAITON,36)
    for j in range(6):
        a=j*tau/6;m.poutre((.14*sin(a),.24,.14*cos(a)),(.09*sin(a),.438,.09*cos(a)),.009,OR,LAITON)

def livre(m,w=.26,l=.32):
    m.taille_douce((0,.022,0),(w,.044,l),CUIR,BOIS,k=0,coupe=.017)
    m.taille_douce((0,.05,0),(w*.92,.012,l*.94),CREME,ÉTOFFE,k=0,coupe=.006)
    m.taille_douce((0,.064,0),(w,.016,l),CUIR,BOIS,k=0,coupe=.012)
    m.courbe([(w*.16,.079,-l*.44),(w*.16,.079,l*.44)],.014,OR,ÉTOFFE,8)
    m.taille_douce((w*.16,.093,0),(.045,.018,.036),OR,LAITON,k=0,coupe=.008)

def carnet_personnel(m):
    # Petit carnet de chevet, reliure souple, feuillets et ruban de page.
    m.taille_douce((0,.007,0),(.23,.014,.29),INDIGO,ÉTOFFE,k=0,coupe=.008)
    m.taille_douce((0,.029,0),(.215,.030,.275),CREME,ÉTOFFE,k=0,coupe=.007)
    m.taille_douce((0,.05,0),(.23,.014,.29),INDIGO,ÉTOFFE,k=0,coupe=.008)
    m.taille_douce((-.109,.027,0),(.022,.052,.282),NOYER,ÉTOFFE,k=0,coupe=.008)
    # Trois piqûres de reliure, un petit motif de feuilles et non une sangle.
    for z in (-.10,0,.10):
        m.courbe([(-.097,.054,z-.012),(-.084,.057,z),(-.097,.054,z+.012)],.0025,LIN,ÉTOFFE,6)
    for k in (-1,1):
        m.courbe([(-.024,.058,0),(.003,.060,k*.024),(.035,.058,k*.047),(.043,.058,k*.018),(.000,.058,0)],.0027,OR,ÉTOFFE,6)
    # Ruban à queue d'aronde : un volume mince, ancré sous le coin de la couverture.
    poly=[(.045,.126),(.080,.126),(.075,.174),(.062,.163),(.045,.174)]
    bot=[Vector((x,.050,z))for x,z in poly];top=[Vector((x,.055,z))for x,z in poly]
    m.face(bot,ROUGE,ÉTOFFE);m.face(top[::-1],ROUGE,ÉTOFFE)
    for i in range(len(poly)):
        j=(i+1)%len(poly);m.face([bot[i],top[i],top[j],bot[j]],ROUGE,ÉTOFFE)

def folio_ouvert(m):
    # Folio de consultation ouvert : deux vrais blocs de feuillets courbes.
    # Les marques graphiques sont des aplats dans la surface, pas des calques.
    for sign in (-1,1):
        m.taille_douce((sign*.135,.009,0),(.25,.018,.34),NOYER,BOIS,k=0,coupe=.007)
    m.taille_douce((0,.009,0),(.034,.018,.34),CUIR,BOIS,k=0,coupe=.006)
    nx,nz=24,30
    for sign in (-1,1):
        def pt(i,j):
            u=i/nx;v=j/nz
            return Vector((sign*(.014+.237*u),.031+.020*sin(pi*u)+.011*(1-u)+.0025*cos(pi*v)*sin(pi*u),(v-.5)*.318))
        grid=[[pt(i,j)for j in range(nz+1)]for i in range(nx+1)]
        def up(poly,col,tones=None):
            if (poly[1]-poly[0]).cross(poly[2]-poly[0]).y<0:poly.reverse()
            m.face(poly,col,ÉTOFFE)
        for i in range(nx):
            for j in range(nz):
                u=(i+.5)/nx;v=(j+.5)/nz
                # Notes de consultation sur une page, vignette d'ornement fictive sur l'autre.
                ink=False
                if sign<0:
                    ink=3<=j<=25 and j%4==0 and 3<=i<20-(j//4)%4
                else:
                    # Croquis abstrait d'un décor de fête, deux arches et marque centrale.
                    rr=((u-.52)/.31)**2+((v-.43)/.23)**2
                    ink=(.84<rr<1.20 and .17<u<.87 and .13<v<.69)or (abs(v-.43)<.045 and .30<u<.73)or(j in (23,26)and 4<=i<19)
                col=("756553" if sign<0 else INDIGO) if ink else melange(CREME,.94+.025*sin(i*.36+j*.18))
                up([grid[i][j],grid[i][j+1],grid[i+1][j+1],grid[i+1][j]],col)
        rim=[(i,0)for i in range(nx+1)]+[(nx,j)for j in range(1,nz+1)]+[(i,nz)for i in range(nx-1,-1,-1)]+[(0,j)for j in range(nz-1,0,-1)]
        for k,a in enumerate(rim):
            b=rim[(k+1)%len(rim)];v,p=grid[a[0]][a[1]],grid[b[0]][b[1]]
            if sign<0:v,p=p,v
            m.face([p,v,Vector((v.x,.018,v.z)),Vector((p.x,.018,p.z))],melange(CREME,.80+.06*sin(k*.6)),ÉTOFFE)
        # Feuillets visibles le long de la tranche, raccordés à leur support.
    m.courbe([(0,.041,-.157),(0,.043,0),(0,.041,.157)],.004,CUIR,ÉTOFFE,8)

def lampe_lecture(m):
    # Lampe de consultation basse en céramique, bec couvert et petite anse.
    tour(m,(0,0,0),[(0,.073),(.015,.092),(.043,.121),(.073,.123),(.097,.084),(.109,.033),(.116,.025)],ROUILLE,GRÈS,36,boucher=True,nuance=.036)
    tour(m,(0,0,0),[(.095,.035),(.112,.034),(.126,.027),(.126,.021),(.106,.021)],OR,LAITON,28)
    with m.repere(.105,.077,0):
        m.taille_douce((.017,0,0),(.080,.050,.060),ROUILLE,GRÈS,k=0,coupe=.014)
        m.fut((.040,.021,0),(.040,.034,0),.009,.008,NOIR,ÉTOFFE,12)
    m.courbe([(-.099,.080,0),(-.150,.101,0),(-.179,.073,0),(-.165,.040,0),(-.102,.038,0)],.014,ROUILLE,GRÈS,12,lisser=True)
    cercle(m,(0,.040,0),(1,0,0),(0,0,1),.115,.0035,OR,LAITON,36)

def necessaire_linge(m):
    # Linge plié prêt à remettre en état, pelote d'épingles et bobine.
    m.taille_douce((0,.017,0),(.30,.034,.26),LIN,ÉTOFFE,k=0,coupe=.013)
    m.taille_douce((-.012,.048,-.008),(.255,.028,.224),ROUGE,ÉTOFFE,k=0,coupe=.011)
    for z in (-.088,.080):
        m.courbe([(-.125,.061,z),(-.03,.062,z+.003),(.105,.061,z)],.0025,LIN,ÉTOFFE,6)
    with m.repere(.052,.062,-.026):
        tour(m,(0,0,0),[(0,.037),(.008,.039),(.015,.027),(.052,.027),(.059,.039),(.067,.037)],BOISF,BOIS,24,boucher=True)
        for j in range(7):
            cercle(m,(0,.016+j*.005,0),(1,0,0),(0,0,1),.0275,.0029,LIN,ÉTOFFE,26)
    ell(m,(-.072,.083,.045),(.057,.023,.043),INDIGO,ÉTOFFE,n=24,k=12,seed=3)
    # Deux petites épingles plantées dans la pelote, têtes colorées.
    for x,z in ((-.09,.040),(-.05,.062)):
        m.fut((x,.098,z),(x+.008,.115,z+.003),.0014,.0014,FERF,FER,8)
        ell(m,(x+.008,.115,z+.003),(.0045,.0045,.0045),OR,LAITON,n=14,k=8)

def chevet(m):
    plateau(m,.84,.72,.70,BOISF)
    m.taille_douce((0,.46,.32),(.69,.24,.062),OMBRE,BOIS,k=0,coupe=.024)
    m.disque(0,.46,.36,.038,OR,LAITON,20,.018)
    pose_sur(m,-.19,.70,-.06,0,lampe,(),.70)
    pose_sur(m,.20,.70,.08,.08,carnet_personnel,(),.70)

def bol(m,ton=CREME,r=.14,h=.075):
    tour(m,(0,0,0),[(0,r*.48),(.015,r*.62),(h*.42,r*.84),(h*.84,r*.99),(h,r),(h+.01,r*.94),(h-.006,r*.83),(h*.55,r*.62),(.017,.014)],ton,GRÈS,38,boucher=True,nuance=.047)
    cercle(m,(0,h+.006,0),(1,0,0),(0,0,1),r*.94,.005,INDIGO,ÉMAIL,38)

def cruche(m):
    tour(m,(0,0,0),[(0,.11),(.025,.12),(.10,.15),(.20,.16),(.27,.105),(.34,.075),(.365,.090),(.375,.081),(.375,.065),(.345,.061),(.24,.09),(.045,.07),(.030,.012)],VERT,GRÈS,44,boucher=True,nuance=.044)
    m.courbe([(.10,.30,0),(.16,.29,0),(.202,.25,0),(.21,.17,0),(.172,.114,0),(.15,.10,0)],.027,VERT,GRÈS,13,lisser=True)

def portion_soupe(m):
    bol(m,CREME,.13,.070)
    # Fond réel à .017, surface du bouillon à .050, presque tangente à la paroi.
    tour(m,(0,0,0),[(.017,.013),(.030,.054),(.0385,.080),(.050,.092)],"aa8151",ÉMAIL,38,boucher=True)
    for i,(x,z) in enumerate(((-.034,.025),(.032,.024),(.003,-.045),(-.042,-.031),(.047,-.022))):
        ell(m,(x,.054,z),(.018+.005*(i%2),.011,.016),("c9a15d","a96642","75885b","d0b77d","b77546")[i],GRÈS,n=20,k=10,seed=i)
    for i,(x,z) in enumerate(((-.01,.018),(.018,-.015),(-.022,-.022))):
        ell(m,(x,.053,z),(.010,.006,.009),VERT,GRÈS,n=16,k=8,seed=i)

def portion_puree(m):
    bol(m,"a7b49c",.13,.050)
    # Assiette basse vernissée ; portion épaisse distincte du bouillon.
    tour(m,(0,0,0),[(.017,.013),(.026,.077),(.035,.090)],"788957",GRÈS,38,boucher=True)
    for i,(x,z) in enumerate(((-.038,-.012),(.007,-.038),(.043,.021))):
        with m.repere(x,.038,z,.35+i*.6):
            m.taille_douce((0,.004,0),(.046,.016,.028),("d9b07c","b77c50","c89c69")[i],GRÈS,k=0,coupe=.007)
    for i,(x,z) in enumerate(((-.043,.038),(.009,.042),(.038,-.032),(-.009,.006))):
        ell(m,(x,.040,z),(.011,.009,.014),"dbbe87",GRÈS,n=16,k=8,seed=i)

def pain_entier(m):
    ell(m,(0,.043,0),(.095,.043,.073),"c09258",GRÈS,n=28,k=16,seed=4)
    for i,x in enumerate((-.045,0,.045)):
        pts=[]
        for k in range(13):
            z=-.034+.068*k/12;xx=x+.008*sin(pi*k/12);yy=.043+.043*sqrt(max(0,1-(xx/.095)**2-(z/.073)**2))
            pts.append((xx,yy-.001,z))
        m.courbe(pts,.0026,"8d603b",GRÈS,8,lisser=True)

def pain_coupe(m):
    # Planche courte et deux tranches coupées : croûte et mie au véritable contact.
    m.taille_douce((0,.009,0),(.218,.018,.154),NOYER,BOIS,k=0,coupe=.006)
    for j,cx in enumerate((-.052,.052)):
        n=20;verts=[]
        for i in range(n):
            t=tau*i/n;co,si=cos(t),sin(t)
            shape=1+.09*sin(3*t+j*.8)
            verts.append((cx+.044*co*shape,0,.055*si*shape))
        lower=[Vector((x,.018,z))for x,_,z in verts];upper=[Vector((x,.037+j*.003,z))for x,_,z in verts]
        inner=[Vector((cx+(v.x-cx)*.82,v.y,v.z*.80))for v in upper]
        m.face(lower,"996b3d",GRÈS)
        for i in range(n):
            q=(i+1)%n;m.face([lower[i],upper[i],upper[q],lower[q]],"b98749",GRÈS)
            face=[upper[i],inner[i],inner[q],upper[q]]
            if (face[1]-face[0]).cross(face[2]-face[0]).y<0:face.reverse()
            m.face(face,"b8874e",GRÈS)
        if (inner[1]-inner[0]).cross(inner[2]-inner[0]).y<0:inner.reverse()
        m.face(inner,"dfbc83",GRÈS)
        for x,z in ((cx-.014,-.018),(cx+.009,.012),(cx-.006,.030)):
            ell(m,(x,.037+j*.003-.001,z),(.004,.002,.006),"a8875e",GRÈS,n=14,k=8,seed=j)

def cuillere_bois(m,l=.25):
    # Cuilleron creusé dans le bois et bord épaissi, poignée emboîtée.
    N=24;ctr=l*.30
    rows=[[(r*.036*cos(tau*k/N),y,ctr+r*.050*sin(tau*k/N))for k in range(N)]for r,y in ((.35,0),(.78,.005),(1.,.026),(.85,.024),(.62,.013),(.26,.008))]
    m.face(rows[0],melange(BOISF,.82),BOIS)
    for i,(a,b) in enumerate(zip(rows,rows[1:])):
        for k in range(N):
            j=(k+1)%N;m.face([a[k],b[k],b[j],a[j]],melange(BOISF,.88+.025*i),BOIS)
    m.face(rows[-1][::-1],BOISF,BOIS)
    m.fut((0,.012,-l*.43),(0,.014,l*.16),.012,.013,NOYER,BOIS,16)

def table_repas(m):
    plateau(m,1.64,.98,.90,BOISF)
    m.taille_douce((0,.91,0),(.93,.020,.73),LIN,ÉTOFFE,k=2,coupe=.013)
    for s in (-1,1):
        for dx in (-.18,.18):
            for z in (-.20,.20):m.taille_douce((s*.56+dx,.25,.68+z),(.075,.48,.075),NOYER,BOIS,k=1,coupe=.014)
        ell(m,(s*.56,.51,.68),(.248,.078,.22),OMBRE,ÉTOFFE,n=32,k=18,seed=1)
        for x in (-.20,.20):m.poutre((s*.56+x,.51,.86),(s*.56+x,.95,.86),.066,BRUN,BOIS)
        m.taille_douce((s*.56,.94,.86),(.45,.14,.085),NOYER,BOIS,k=0,coupe=.031)
    pose_sur(m,-.34,.92,.16,0,portion_soupe,(),.92)
    pose_sur(m,.34,.92,.16,0,portion_puree,(),.92)
    pose_sur(m,0,.92,-.10,.21,cruche,(),.92)
    pose_sur(m,-.34,.92,-.19,.10,pain_entier,(),.92)
    pose_sur(m,.34,.92,-.18,-.12,pain_coupe,(),.92)
    pose_sur(m,-.61,.90,.10,.08,cuillere_bois,(.25,),.90)
    pose_sur(m,.63,.90,.13,-.14,cuillere_bois,(.21,),.90)

def coffre_famille(m):
    for x in (-.67,.67):
        for z in (-.32,.32):m.taille_douce((x,.13,z),(.14,.24,.14),NOYER,BOIS,k=1,coupe=.023)
    m.taille_douce((0,.40,0),(1.54,.56,.81),BRUN,BOIS,k=0,coupe=.040)
    planche(m,(0,.73,0),1.60,.87,.10,BOISF)
    for i,x in enumerate((-.48,0,.48)):
        m.taille_douce((x,.41,.416),(.43,.43,.045),OMBRE,BOIS,k=1,coupe=.025)
        m.face([(x-.12,.41,.445),(x,.55,.445),(x+.12,.41,.445),(x,.27,.445)],OR,BOIS)
    m.courbe([(-.15,.42,.447),(-.11,.36,.48),(.11,.36,.48),(.15,.42,.447)],.022,OR,LAITON,10,lisser=True)
    # Rouleau de linge à couture spiralée et livre privé.
    m.fut((-.62,.855,.05),(.02,.855,.05),.075,.075,INDIGO,ÉTOFFE,34)
    for x in (-.52,-.08):cercle(m,(x,.855,.05),(0,1,0),(0,0,1),.075,.007,LIN,ÉTOFFE,34)
    for x in (-.622,.022):m.courbe([(x,.855+(.01+.058*i/90)*cos(6*pi*i/90),.05+(.01+.058*i/90)*sin(6*pi*i/90))for i in range(91)],.003,LIN,ÉTOFFE,6,lisser=True)
    pose_sur(m,.44,.78,.045,.10,necessaire_linge,(),.78)

def plateau_souvenirs(m):
    # Vide-poche du foyer, trois petits jetons peints (souvenirs des fêtes).
    # Fond plat vérifiable, pas de petites sphères traversant un bol concave.
    m.taille_douce((0,.009,0),(.31,.018,.23),BOISF,BOIS,k=0,coupe=.008)
    for x in (-.148,.148):m.taille_douce((x,.025,0),(.014,.032,.218),NOYER,BOIS,k=0,coupe=.005)
    for z in (-.107,.107):m.taille_douce((0,.025,z),(.287,.032,.014),NOYER,BOIS,k=0,coupe=.005)
    for i,(x,z) in enumerate(((-.085,.024),(.005,-.047),(.082,.036))):
        r=(.029,.026,.031)[i];h=(.012,.014,.010)[i];col=(OMBRE,INDIGO,VERT)[i]
        m.fut((x,.018,z),(x,.018+h,z),r,r*.94,col,BOIS,24)
        if i==0:
            pts=[(x+r*.62*cos(tau*k/6),.018+h+.001,z+r*.62*sin(tau*k/6))for k in range(7)]
        elif i==1:
            pts=[(x,.018+h+.001,z-r*.65),(x+r*.48,.018+h+.001,z),(x,.018+h+.001,z+r*.65),(x-r*.48,.018+h+.001,z),(x,.018+h+.001,z-r*.65)]
        else:
            pts=[(x-r*.55,.018+h+.001,z-r*.32),(x,.018+h+.001,z+r*.52),(x+r*.55,.018+h+.001,z-r*.32)]
        m.courbe(pts,.0022,OR,BOIS,6)

def console_famille(m):
    plateau(m,2.08,.88,.86,NOYER)
    for i,x in enumerate((-.65,0,.65)):
        m.taille_douce((x,.58,.41),(.56,.30,.055),INDIGO,BOIS,k=0,coupe=.025)
        m.disque(x,.58,.45,.032,OR,LAITON,16,.014)
    pose_sur(m,-.65,.86,-.10,.08,lampe_lecture,(),.86)
    pose_sur(m,.56,.86,.08,.10,folio_ouvert,(),.86)
    pose_sur(m,0,.86,-.07,0,plateau_souvenirs,(),.86)

def tapis(m,x,y,z,w,l,colour=INDIGO):
    m.bloc((x,y+.018,z),(w,.036,l),colour,ÉTOFFE)
    for s in (-1,1):
        m.bloc((x+s*(w*.5-.07),y+.039,z),(.041,.013,l-.12),OR,ÉTOFFE)
        n=max(1,int(w/.11))
        for i in range(n):
            xx=x+(i+.5-n/2)*w/n
            m.poutre((xx,y+.019,z+s*l*.5),(xx+.009*sin(i),y+.013,z+s*(l*.5+.09)),.010,LIN,ÉTOFFE)
    for i in range(7):
        zz=z+(i-3)*l/8
        m.face([(x-.14,y+.039,zz),(x,y+.039,zz-.095),(x+.14,y+.039,zz),(x,y+.039,zz+.095)],OR,ÉTOFFE)

def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    p=("c2bdad","adaab0")
    m.bloc((0,h*.25,-.049),(w,h*.50,.019),p[0],VITRE)
    m.bloc((0,-h*.25,-.049),(w,h*.50,.019),p[1],VITRE)
class BaieFete(Baie):
    def poser(self,d,origine,a,ep):
        if self.type!="depoli":return super().poser(d,origine,a,ep)
        d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)

def construire():
    d=Interieur(ID,"Atelier des masques de fête","Cite8, porte des masques de fête",SEUIL,DEHORS,ambiance="boutique",recul=1.48)
    d.plan.update(superpose=True,court="Masques",largeur_entree=1.45,largeur_sortie=1.45,portee=2.90,accueil=1.38,eclairage={"fond":"aba5b3","ambiant":"e5cfbd","energie":.28,"brume":"a9a4ac","densite":.002,"lueur":.34})
    sx,sy,sz=.833888911,1.009158611,.787068937
    for niveau,y,ht,col,lambris in ((0,0,H-.22,"dac5b6",.81),(1,H,U-.22,"d6c3b0",.73)):
        for cote in range(4):
            n=5 if cote==0 else 4 if cote==2 else 2
            width=13.875911475 if cote%2==0 else 8.059585918;scale=sx if cote%2==0 else sz
            baies=[]
            for i in range(n):
                u=-(i+.5-n/2)*width/n
                if cote==0 and niveau==0 and i==n//2:continue
                typ="clos" if (i+8*4+cote*5+niveau*3)%11==3 else "depoli"
                wy=(1.937 if niveau==0 else 3.829+1.548)*sy-y
                baies.append(BaieFete(u,min(1.37*scale,width/n*.426),wy,(1.481 if niveau==0 else 1.376)*sy,typ,f"Fete{niveau}{int(cote%2)}"+typ.title(),OMBRE))
            if cote==0 and niveau==0:baies.append(huis(0,1.884588938,2.767112912,ferme=True,modele="PorteFete",couleur=NOYER))
            ox,oz,w,a=((0,R,2*B,pi),(B,(R+F)/2,R-F,pi/2),(0,F,2*B,0),(-B,(R+F)/2,R-F,-pi/2))[cote]
            mur(d,ox,oz,w,ht,y=y,a=a,baies=baies,ton=col,bois=NOYER,lambris=lambris,ep=.19)
    # V6 : joint visuel de chaux supérieur, gap mesuré 68 mm.
    # Recouvrement local 5 mm de chaque face ; aucun changement Appuis.
    bot=H+U-.225;top=H+U-.147;cy=(bot+top)/2;ht=top-bot
    m=d.lot("Pans")
    for zz in (R,F):m.bloc((0,cy,zz),(2*B,ht,.19),"d6c3b0",CHAUX)
    for xx in (-B,B):m.bloc((xx,cy,(R+F)/2),(.19,ht,R-F),"d6c3b0",CHAUX)
    sol(d,-B,B,F,R,mat=GRÈS,teintes=("b8ada1","bdb3a5","a99d91","b0a498"),module=(.72,.60),joindre=.011)
    adr=SimpleNamespace(emprise=(B,F,R),front=SimpleNamespace(rez=H),etage=U,nom=d.plan["nom"])
    galerie(d,adr,(-3.48,3.48,-6.62,1.47),teinte=BOISF,lames=("a78d76","b39680","9d846f","b29b88"))
    d.plan["vues"]["montee"][0]=-4.416;d.plan["vues"]["descente"][0]=4.446
    def meuble(n,xyz,a,f,dim,station,*args):
        d.serie(n,xyz,a,f,*args);x,y,z=xyz;w,ht,l=dim
        if abs(abs(a)-pi/2)<.01:w,l=l,w
        d.bloc((x,y+ht*.5,z),(w,ht,l));d.repere(station[0],station[1],station[2],y)
    meuble("TableMasques",(-3.10,0,-2.46),0,table_masques,(3.36,1.76,1.39),("Masques",-3.10,-1.15))
    meuble("ArmoireMasques",(-5.89,0,-4.06),-pi/2,armoire_masques,(2.92,2.56,.86),("Collection",-4.68,-4.06))
    meuble("EtabliPeinture",(3.21,0,-2.98),0,etabli_peintre,(3.16,1.70,1.39),("Peinture",3.21,-1.61))
    meuble("CoffretMatiere",(5.85,0,-4.48),pi/2,coffret_matiere,(2.70,2.17,.91),("Pigments",4.65,-4.48))
    d.serie("PanneauFete",(.44,.55,-5.79),0,panneau_fete)
    tapis(d.lot("TapisAccueil"),0,0,-1.55,1.74,2.27,OMBRE)
    # Habitation des artisans, distincte du commerce : lit, repas et lecture.
    meuble("LitFete",(-3.30,H,-3.18),0,lit_famille,(1.88,1.53,2.29),("Logis",-1.90,-3.18))
    meuble("ChevetFete",(-5.44,H,-2.45),0,chevet,(.88,1.18,.76),("Chevet",-4.60,-2.45))
    meuble("CoffreFete",(-5.64,H,-4.88),-pi/2,coffre_famille,(1.66,1.03,.92),("Linge",-4.42,-4.88))
    meuble("TableRepasFete",(3.44,H,-3.02),0,table_repas,(1.69,1.34,1.95),("Repas",3.44,-1.62))
    meuble("ConsoleFete",(5.69,H,-4.51),pi/2,console_famille,(2.14,1.36,.91),("Lecture",4.45,-4.51))
    tapis(d.lot("TapisChambre"),-1.90,H,-3.18,1.08,2.29,INDIGO)
    tapis(d.lot("TapisRepas"),3.44,H,-3.02,2.21,2.65,OMBRE)
    for y,ceil,poses in ((0,H-.26,((-3.10,-2.46,1.62),(-4.68,-4.06,1.24),(3.21,-2.98,1.57),(4.65,-4.48,1.28),(0,-3.90,1.17))),
                             (H,H+U-.25,((-3.30,-3.18,1.30),(-4.60,-2.45,1.09),(-4.42,-4.88,1.12),(3.44,-3.02,1.43),(4.45,-4.51,1.26),(0,-3.30,1.08)))):
        for x,z,e in poses:suspension(d,x,z,ceil-.43,ceil,taille=.35,teinte="f8dfc1",niveau=e,rayon=4.5)
    for nom,pos,target,fov,level in (
        ("arrivee",(0,1.67,-1.38),(-3.10,1.44,-2.53),66,0),
        ("masques",(-2.65,1.67,-.68),(-3.10,1.46,-2.53),76,0),
        ("masque_astre",(-3.58,1.67,-1.15),(-4.13,1.46,-2.45),36,0),
        ("masque_hibou",(-2.55,1.67,-1.15),(-3.10,1.46,-2.45),36,0),
        ("masque_feuille",(-1.52,1.67,-1.15),(-2.07,1.46,-2.45),36,0),
        ("collection",(-4.38,1.67,-4.06),(-5.89,1.43,-4.06),68,0),
        ("peinture",(3.21,1.67,-1.61),(2.32,1.40,-3.08),69,0),
        ("brut_detail",(2.32,1.67,-1.61),(2.32,1.42,-3.08),38,0),
        ("palette_detail",(3.21,1.67,-1.61),(3.31,1.05,-2.82),38,0),
        ("pigments",(4.65,1.67,-4.48),(5.85,1.30,-4.48),65,0),
        ("flanc",(.44,1.67,-4.61),(.44,1.17,-5.79),61,0),
        ("logis_general",(0,H+1.67,-1.90),(-3.30,H+.88,-3.18),73,1),
        ("logis",(-1.75,H+1.67,-3.18),(-3.30,H+.78,-3.18),72,1),
        ("chevet",(-4.60,H+1.67,-2.45),(-5.63,H+1.01,-2.51),60,1),
        ("linge",(-4.12,H+1.67,-4.88),(-5.64,H+.80,-4.88),63,1),
        ("repas",(3.44,H+1.67,-1.62),(3.44,H+.98,-3.02),67,1),
        ("lecture",(4.45,H+1.67,-4.51),(5.69,H+1.05,-4.51),63,1),
    ):d.vue(nom,pos,target,fov,level)
    d.plan["parcours"]=[[0,-1.38],[-3.10,-1.15],[-1.05,-1.15],[-1.05,-4.08],[-4.68,-4.08],[-4.68,-4.06],[-4.68,-5.54],[-4.416,-5.54],[-4.416,-6.62],[-3.48,-6.62],[3.48,-6.62,H],[4.446,-6.62,H],[4.446,-5.58,H],[4.45,-5.58,H],[4.45,-4.51,H],[4.85,-4.51,H],[4.85,-1.62,H],[3.44,-1.62,H],[1.35,-1.62,H],[1.35,-4.75,H],[-1.90,-4.75,H],[-1.90,-3.18,H],[-1.90,-1.05,H],[-4.60,-1.05,H],[-4.60,-2.45,H],[-4.60,-1.05,H],[-1.90,-1.05,H],[-1.90,-4.88,H],[-4.42,-4.88,H],[-4.42,-5.57,H],[4.446,-5.57,H],[4.446,-6.62,H],[3.48,-6.62,H],[-3.48,-6.62],[-4.416,-6.62],[-4.416,-5.54],[-1.40,-5.54],[-1.40,-4.61],[.44,-4.61],[4.65,-4.61],[4.65,-4.48],[4.65,-4.10],[1.18,-4.10],[1.18,-1.61],[3.21,-1.61],[0,-1.38]]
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
