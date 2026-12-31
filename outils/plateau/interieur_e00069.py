"""E00069 — le foyer des rondes de nuit, objets inertes et décor originaux."""
from pathlib import Path
import math, json, sys, os, heapq
from math import pi, tau, sin, cos, sqrt

ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
import interieurs_001_blender as atelier
from interieurs_001_blender import Interieur, profil
from ensembles_blender import SCENES
from charpente_logis import Baie, mur, huis, sol, garde, escalier, suspension, croisee, point, poutres
from maillage import BOIS, CHAUX, BLOC, GRÈS, FER, LAITON, ÉTOFFE, ÉMAIL, PLEIN, LAMPE, VITRE, melange

class BaieLocale(Baie):
    def poser(self,d,origine,a,ep):
        if self.type=="depoli":
            d.serie("Croisee"+self.modele,point(origine,a,self.u,self.y,0),a,vitrage,self.w,self.h,self.type,self.couleur,ep)
        else:super().poser(d,origine,a,ep)

def vitrage(m,w,h,typ,ton,ep):
    croisee(m,w,h,"vue",ton,ep)
    m.bloc((0,0,-.049),(w,h,.019),"c7d7c6",VITRE)

def fenetres(level,side):
    span=W if side%2==0 else D
    scale=SX if side%2==0 else SZ
    n=max(2,round(span/scale/3.87))
    if side==0 and n%2==0:n+=1
    if side%2:n=2
    result=[]
    for i in range(n):
        if level==0 and side==0 and i==n//2:
            result.append(huis(0,DW,DH,ferme=True,modele="PorteLocale",couleur=BOIS_FENETRE));continue
        u=-(i+.5-n/2)*span/n
        ferme=(i+VARIANTE*4+side*5+level*3)%11==3
        typ="clos" if ferme else "depoli"
        result.append(BaieLocale(u,min(1.37*scale,span/n*.426),(1.937 if level==0 else 1.548)*SY,(1.481 if level==0 else 1.376)*SY,
                                typ,f"Locale{level}{side%2}{typ.title()}",BOIS_FENETRE))
    return result


def enveloppe(d,colors,bois):
    for lev,y in enumerate(LEVELS):
        h=H if lev==0 else U
        color=colors[min(lev,len(colors)-1)]
        for side,sgn in ((0,0),(2,0),(1,1),(3,-1)):
            if side==0:
                mur(d,0,FRONT,2*X,h-.04,y=y,a=pi,baies=fenetres(lev,0),ton=color,ep=.20,bois=bois,lambris=.83)
            elif side==2:
                mur(d,0,BACK,2*X,h-.04,y=y,baies=fenetres(lev,2),ton=color,ep=.20,bois=bois,lambris=.83)
            else:
                mur(d,sgn*X,(FRONT+BACK)/2,FRONT-BACK,h-.04,y=y,a=sgn*pi/2,baies=fenetres(lev,side),ton=color,ep=.20,bois=bois,lambris=.83)

def sol_avec_tremie(d,vol,y,teintes,bois=BOIS):
    p,q,z,w=vol; a,b=sorted((p,q));z0,z1=z-w/2-.09,z+w/2+.09
    sol(d,XL,XR,z1,ZR,y=y,teintes=teintes,mat=bois)
    sol(d,XL,a,z0,z1,y=y,teintes=teintes,mat=bois)
    sol(d,b,XR,z0,z1,y=y,teintes=teintes,mat=bois)
    sol(d,XL,XR,ZL,z0,y=y,teintes=teintes,mat=bois)
    return z0,z1

def vol_et_garde(d,vol,bas,haut,bois,n):
    p,q,z,w=vol; a,b=sorted((p,q))
    z0,z1=z-w/2-.09,z+w/2+.09
    escalier(d,p,q,z,w,haut,bas=bas,n=n,ouvert=False,retour=None,couleur=bois)
    m=d.lot("Garde"+str(round(haut*100)),"Charpente")
    # Retirer 0,24 m au côté du retour pour ne pas superposer les montants.
    sens=1 if q>p else -1
    for bord in (z0,z1):
        with m.repere((p+q)/2+sens*.12,haut,bord):
            garde(m,abs(q-p)-.24,haut=1.05,barre=bois,ornes=False)
        d.bloc(((p+q)/2,haut+.52,bord),(abs(q-p),1.04,.10),plan=True)
    with m.repere(p,haut,z,pi/2):
        garde(m,z1-z0-.15,haut=1.05,barre=bois,ornes=False)
    d.bloc((p,haut+.52,z),(.10,1.04,z1-z0),plan=True)

def poser_auto(d,nom,fn,x,z,y,a=0,*,marge=.018):
    # Mesurer la géométrie native du lot après sa construction, en repère
    # jeu réel (bvec a stocké x,-z,y). Boîte conservative des sommets posés,
    # non un gabarit hypothétique. La série visible ne change pas.
    d.serie(nom,(x,y,z),a,fn)
    cs,sn=cos(a),sin(a);v=d.lots["Serie"+nom].sommets
    if not v:raise ValueError("Meuble vide "+nom)
    pts=[(x+u*cs+zb*sn,y+yb,z+u*sn-zb*cs) for u,zb,yb in v]
    mn=[min(t[i] for t in pts) for i in range(3)]
    mx=[max(t[i] for t in pts) for i in range(3)]
    if not (y-.04<=mn[1]<=y+.04):raise ValueError("Pieds sans appui "+nom+str(mn))
    mn=[mn[0]-marge,min(mn[1],y),mn[2]-marge]
    mx=[mx[0]+marge,mx[1]+marge,mx[2]+marge]
    d.bloc(tuple((a+b)/2 for a,b in zip(mn,mx)),tuple(b-a for a,b in zip(mn,mx)))
    return tuple(mn),tuple(mx)

def accroche(d,nom,fn,x,z,y,a):
    d.serie(nom,(x,y,z),a,fn)

def coupe_rectangle_ouvert(a,b,xlo,xhi,zlo,zhi):
    """Intersection non vide de l'intérieur du rectangle et du segment.
    Contact ponctuel avec un bord ou coin est autorisé; aucun pas discret."""
    t0,t1=0.,1.
    for u,v,lo,hi in ((a[0],b[0],xlo,xhi),(a[1],b[1],zlo,zhi)):
        delta=v-u
        if delta==0:
            if not lo<u<hi:return False
            continue
        r,s=sorted(((lo-u)/delta,(hi-u)/delta))
        t0=max(t0,r);t1=min(t1,s)
        if t0>=t1:return False
    return t0<t1


def chemin(d,entries,vols):
    # Recherche de trajectoires horizontales bornée sur les boîtes de plan,
    # rayon conservateur .395 m contre AABB, capsule réelle .31 m ; QA native obligatoire.
    radius=.395; step=.13
    from functools import lru_cache
    @lru_cache(maxsize=120000)
    def libre(x,z,y):
        # Les trajectoires horizontales évitent l'emprise des volées,
        # y compris sous les marches: Godot peut s'engager sur leur rampe.
        # Les seuls points franchissant ce masque sont les transitions
        # explicites pied/haut de chaque escalier, jamais un trajet de pièce.
        for px,py,pz,qx,qy,qz,w in d.plan["volees"]:
            if abs(y-py)>.02 and abs(y-qy)>.02:continue
            if min(px,qx)-.53 < x < max(px,qx)+.53 and min(pz,qz)-w/2-.53 < z < max(pz,qz)+w/2+.53:return False
        if not any(abs(yy-y)<.02 and abs(x-cx)<=w/2+.001 and abs(z-cz)<=dep/2+.001
                   for cx,cz,w,dep,yy in d.plan["pieces"]):return False
        for cx,cz,w,dep,lo,h in d.plan["murs"]:
            if lo+h>=y+.025 and lo<y+1.79 and max(abs(x-cx)-w/2,0)**2+max(abs(z-cz)-dep/2,0)**2<radius**2:return False
        return True
    def segment(a,b,y):
        # Intersection analytique du masque, y compris les raccourcis
        # A* qui ne touchent aucun échantillon de .08 m dans un coin.
        for px,py,pz,qx,qy,qz,w in d.plan["volees"]:
            if abs(y-py)>.02 and abs(y-qy)>.02:continue
            if coupe_rectangle_ouvert(a,b,min(px,qx)-.53,max(px,qx)+.53,min(pz,qz)-w/2-.53,max(pz,qz)+w/2+.53):return False
        n=max(1,math.ceil(math.dist(a,b)/.08))
        return all(libre(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n,y) for i in range(n+1))
    def chercher(a,b,y):
        if not libre(*a,y) or not libre(*b,y):raise ValueError(f"Station bloquée {a} -> {b} au niveau {y}")
        if segment(a,b,y):return [b]
        def tokey(q):return tuple(round(v/step) for v in q)
        def xy(k):return (k[0]*step,k[1]*step)
        def near(q):
            ix,iz=tokey(q)
            cand=[(ix+i,iz+j) for i in range(-2,3) for j in range(-2,3)]
            ok=[k for k in cand if segment(q,xy(k),y)]
            if not ok:raise ValueError("Grille inaccessible "+str(q))
            return min(ok,key=lambda k:math.dist(q,xy(k)))
        start,goal=near(a),near(b); costs={start:0}; prev={}; queue=[(0,start)]
        while queue:
            _,k=heapq.heappop(queue)
            if k==goal:break
            for i,j in ((-1,0),(1,0),(0,-1),(0,1),(-1,-1),(-1,1),(1,-1),(1,1)):
                q=k[0]+i,k[1]+j
                if not segment(xy(k),xy(q),y):continue
                g=costs[k]+math.hypot(i,j)
                if g<costs.get(q,math.inf):
                    costs[q]=g;prev[q]=k;heapq.heappush(queue,(g+math.dist(q,goal),q))
        if goal not in costs:raise ValueError("Pas de trajet "+str((a,b,y)))
        pts=[xy(goal)];k=goal
        while k!=start:k=prev[k];pts.append(xy(k))
        pts= [a]+list(reversed(pts))+[b]
        out=[]; curr=pts[0]; i=1
        while i<len(pts):
            j=i
            while j+1<len(pts) and segment(curr,pts[j+1],y):j+=1
            out.append(pts[j]);curr=pts[j];i=j+1
        return out

    for title,key,x,z,y,target in entries:
        d.repere(title,x,z,y);d.vue(key,(x,y+1.67,z),target,65 if key!="entree" else 71,int(y>0))
    route=[]
    for level,y in enumerate(LEVELS):
        stations=[(x,z) for _,_,x,z,yy,_ in entries if abs(yy-y)<.01]
        if level:
            p,q,z,w=vols[level-1]
            debut=(q+(.72 if q>p else -.72),z)
            stations=[debut]+stations
        else:route.append([*stations[0],y])
        if level<len(vols):
            p,q,z,w=vols[level]
            fin=(p-(.72 if q>p else -.72),z)
            stations.append(fin)
        for a,b in zip(stations,stations[1:]):
            route.extend([[x,z,y] for x,z in chercher(a,b,y)])
        if level<len(vols):
            p,q,z,w=vols[level]
            h=LEVELS[level+1]
            route.extend([[p,z,y],[q,z,h],[q+(.72 if q>p else -.72),z,h]])
    # Retour direct par niveau, sans revisiter les stations déjà éprouvées.
    current=tuple(route[-1][:2])
    for level in range(len(LEVELS)-1,-1,-1):
        y=LEVELS[level]
        if level:
            p,q,z,w=vols[level-1];sign=1 if q>p else -1
            landing=(q+.72*sign,z)
            route.extend([[x,z,y] for x,z in chercher(current,landing,y)])
            route.extend([[q,z,y],[p,z,LEVELS[level-1]],[p-.72*sign,z,LEVELS[level-1]]])
            current=(p-.72*sign,z)
        else:
            start=tuple(route[0][:2])
            route.extend([[x,z,y] for x,z in chercher(current,start,y)])
    d.plan["parcours"]=route
    print(CLE,"route",len(d.plan["parcours"]),"points; AABB automatiques",flush=True)

def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    atelier.RECETTES[CLE]=(SCENE,"interieur_"+CLE)
    SCENES[SCENE]="interieurs_001"
    plan=atelier.fabriquer(CLE,sortie)
    f=sortie/"jeu/monde/interieurs_001_additions"/(CLE+".json");f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(json.dumps(plan,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(",",":"))+"\n",encoding="utf-8",newline="\n")

# Primitive finition_artisanale.py SHA256 43495f5bd5e04effdabc0122ec0b3603c78304d738875475af889ba2d3be29b9
"""Primitives paramétriques de détail artisanal, sans dépendance moteur/Blender.

Coordonnées locales x,y,z (y vertical). Le lot appelant choisit matière et
palette. Dimensions métriques, surfaces et contours vrais, pas de texture
externe ni de promesse de qualité. Les séries finies restent spécifiques.
"""
import math as _fin_math
import random as _fin_random


def _positif(*v):
    if any(not _fin_math.isfinite(x) or x <= 0 for x in v):raise ValueError("Dimensions positives et finies requises")


def contour_galbe(w, l, *, poire=.0, taille=.0, n=64, exposant=2.):
    """Contour fermé CCW en x,z; poire asymétrique et taille resserrée.

    w/l sont les dimensions maximales nominales après normalisation. On
    normalise par axes pour que le modèle respecte son propre gabarit.
    """
    _positif(w,l)
    if n<24 or n>256 or n%4 or not -.45<=poire<=.45 or not 0<=taille<=.40 or not 2.<=exposant<=6.:
        raise ValueError("Contour hors domaine")
    raw=[]
    for i in range(n):
        a=i*_fin_math.tau/n;sv=_fin_math.sin(a);cv=_fin_math.cos(a)
        z=_fin_math.copysign(abs(sv)**(2/exposant),sv);x=_fin_math.copysign(abs(cv)**(2/exposant),cv)
        facteur=1+poire*z-taille*_fin_math.exp(-((z-.16)/.27)**2)
        raw.append((x*facteur,z))
    wx=max(abs(x) for x,z in raw);lz=max(abs(z) for x,z in raw)
    return [(x*w/(2*wx),z*l/(2*lz)) for x,z in raw]


def coquille_galbee(m, contour, niveaux, couleur, matiere, *, bandes=None, uv_scale=None, lisser=False):
    """Enveloppe entre anneaux (y, échelle x, échelle z), pas de capuchon.

    Retourne les anneaux exacts pour la table, le dos et les filets; pas de
    centre dégénéré. `bandes` assigne les teintes alternées par segment.
    """
    n=len(contour)
    if n<24 or len(niveaux)<2 or any(b[0]<=a[0] for a,b in zip(niveaux,niveaux[1:])):raise ValueError("Anneaux croissants requis")
    for y,sx,sz in niveaux:_positif(sx,sz)
    rings=[[(x*sx,y,z*sz) for x,z in contour] for y,sx,sz in niveaux]
    normals=None
    if lisser:
        normals=[]
        for j,r in enumerate(rings):
            ligne=[]
            for i in range(n):
                u=[a-b for a,b in zip(rings[min(j+1,len(rings)-1)][i],rings[max(0,j-1)][i])]
                v=[a-b for a,b in zip(r[(i+1)%n],r[(i-1)%n])]
                q=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]);d=_fin_math.hypot(*q);_positif(d)
                ligne.append(tuple(x/d for x in q))
            normals.append(ligne)
    arc=[0.]
    for a,b in zip(contour,contour[1:]+contour[:1]):arc.append(arc[-1]+_fin_math.dist(a,b))
    if uv_scale:_positif(*uv_scale)
    for j,(bas,haut) in enumerate(zip(rings,rings[1:])):
        for i in range(n):
            c=bandes(i,j) if bandes else couleur;k=(i+1)%n
            kw={}
            if normals:kw['normales']=[normals[j][i],normals[j+1][i],normals[j+1][k],normals[j][k]]
            if uv_scale:
                u0,u1=arc[i]/uv_scale[0],arc[i+1]/uv_scale[0];v0,v1=bas[i][1]/uv_scale[1],haut[i][1]/uv_scale[1]
                kw['uv']=[(u0,v0),(u0,v1),(u1,v1),(u1,v0)]
            m.face([bas[i],haut[i],haut[k],bas[k]],c,matiere,**kw)
    return rings


def table_ajouree(m, anneau, centre, rayon, couleur, matiere, *, segments_intermediaires=2, bande=None, uv_scale=None):
    """Ferme une table annulaire autour d'un véritable orifice circulaire.

    Centre x,z. L'orifice n'est pas dessiné sur un capuchon opaque; les
    segments rayonnants assurent une ouverture topologique explicite.
    Aucun rendu n'est déduit de cette propriété.
    """
    _positif(rayon)
    if not 1<=segments_intermediaires<=8 or len(anneau)<24:raise ValueError("Segmentation hors domaine")
    n=len(anneau);y=anneau[0][1];cx,cz=centre;inner=[]
    for x,yy,z in anneau:
        if abs(yy-y)>1e-8:raise ValueError("Table plane requise")
        dx,dz=x-cx,z-cz;d=_fin_math.hypot(dx,dz)
        if d<rayon*1.25:raise ValueError("Orifice trop proche de l'enveloppe")
        inner.append((cx+rayon*dx/d,y,cz+rayon*dz/d))
    if uv_scale:_positif(*uv_scale)
    rows=[[(a[0]+(b[0]-a[0])*j/segments_intermediaires,y,a[2]+(b[2]-a[2])*j/segments_intermediaires) for a,b in zip(inner,anneau)] for j in range(segments_intermediaires+1)]
    for j,(a,b) in enumerate(zip(rows,rows[1:])):
        for i in range(n):
            k=(i+1)%n;pts=[a[i],a[k],b[k],b[i]]
            kw={"uv":[(x/uv_scale[0],z/uv_scale[1]) for x,y,z in pts]} if uv_scale else {}
            m.face(pts,bande(i,j) if bande else couleur,matiere,**kw)
    return inner


def fermer_dos(m, anneau, couleur, matiere, *, uv_scale=None):
    if len(anneau)<24:raise ValueError("Contour insuffisant")
    c=tuple(sum(v[i] for v in anneau)/len(anneau) for i in range(3))
    if uv_scale:_positif(*uv_scale)
    for a,b in zip(anneau,anneau[1:]+anneau[:1]):
        pts=[c,a,b];kw={"uv":[(x/uv_scale[0],z/uv_scale[1]) for x,y,z in pts]} if uv_scale else {}
        m.face(pts,couleur,matiere,**kw)


def filet_surface(m, anneau, rayon, couleur, matiere, *, hauteur=.0015, segments=8):
    _positif(rayon)
    if not 6<=segments<=20:raise ValueError("Segments hors domaine")
    pts=[(x,y+hauteur,z) for x,y,z in anneau]
    m.courbe(pts+pts[:1],rayon,couleur,matiere,segments)


def chevilles_joint(m, positions, rayon, profondeur, couleur, matiere, *, segments=12):
    """Fixations visibles normalisées, têtes affleurantes au plan y."""
    _positif(rayon,profondeur)
    if not 8<=segments<=32:raise ValueError("Segments hors domaine")
    for x,y,z in positions:m.fut((x,y-profondeur,z),(x,y+.001,z),rayon,rayon*.99,couleur,matiere,segments)


def patine_zone(m, centre, w,l, couleur,matiere, *, graine=0,n=24, hauteur=.0015, angle=0):
    """Fines ellipses allongées et dispersées dans un seul secteur d'usure.

    Pas un changement de texture à l'aveugle : l'appelant doit donner une
    zone plane et des valeurs de matière/teinte proches. Micro-relief <3mm,
    pas d'intersection avec les objets posés vérifiée par cette primitive.
    """
    _positif(w,l,hauteur)
    if not 0<n<=128 or hauteur>.003:raise ValueError("Patine hors domaine")
    rng=_fin_random.Random(graine);cx,cy,cz=centre;c,s=_fin_math.cos(angle),_fin_math.sin(angle)
    for _ in range(n):
        x=rng.uniform(-w*.38,w*.38);z=rng.uniform(-l*.38,l*.38)
        dx=rng.uniform(.012,.065)*w;dz=rng.uniform(.004,.012)*l
        pts=[]
        for i in range(8):
            a=i*_fin_math.tau/8;u=x+dx*_fin_math.cos(a);v=z+dz*_fin_math.sin(a)
            pts.append((cx+c*u-s*v,cy+hauteur,cz+s*u+c*v))
        m.face(list(reversed(pts)),couleur,matiere)


def couture(m, a,b, couleur,matiere, *, intervalle=.035, longueur=.018, rayon=.0025, relief=.002):
    """Points discontinus et alignés sur une surface textile plane; y constant."""
    _positif(intervalle,longueur,rayon,relief)
    if longueur>=intervalle or abs(a[1]-b[1])>1e-8:raise ValueError("Couture plane espacée requise")
    d=_fin_math.hypot(b[0]-a[0],b[2]-a[2]);_positif(d)
    n=int(d/intervalle)
    if n>300:raise ValueError("Trop de points de couture")
    ux=(b[0]-a[0])/d;uz=(b[2]-a[2])/d
    for i in range(n):
        t=(i+.5)*intervalle;pa=(a[0]+ux*(t-longueur/2),a[1]+relief,a[2]+uz*(t-longueur/2));pb=(a[0]+ux*(t+longueur/2),a[1]+relief,a[2]+uz*(t+longueur/2))
        m.courbe([pa,pb],rayon,couleur,matiere,6)


def textile_drape(m, centre, w,l, couleur,matiere, *, largeur_support, longueur_support, amplitude=.012, chute=.10, nx=24,nz=24,ep=.012, graine=0):
    """Nappe/couverture à grille vraie et épaisseur. Chute seulement hors support.

    Pas une simulation physique: l'auteur fournit l'emprise du support et
    vérifie contacts et tenue. UV métriques continues; retourne bords pour
    couture ou passepoil. Variations de plis déterministes.
    """
    _positif(w,l,largeur_support,longueur_support,amplitude,chute,ep)
    if largeur_support>w or longueur_support>l or not 8<=nx<=64 or not 8<=nz<=64 or ep>.05 or amplitude>.06 or chute>.40:
        raise ValueError("Drapé hors domaine")
    rng=_fin_random.Random(graine);phase=rng.uniform(0.,_fin_math.tau);cx,cy,cz=centre
    def pt(i,j,bas=0):
        x=w*(i/nx-.5);z=l*(j/nz-.5)
        px=max(0.,abs(x)-largeur_support/2);pz=max(0.,abs(z)-longueur_support/2)
        tx=px/max((w-largeur_support)/2,.00001);tz=pz/max((l-longueur_support)/2,.00001)
        fold=amplitude*(_fin_math.sin(x*16+z*2+phase)+.35*_fin_math.sin(z*12+x*5+phase))
        height=cy+fold-chute*max(tx,tz)**1.35-bas
        return (cx+x,height,cz+z)
    for i in range(nx):
        for j in range(nz):
            idx=[(i,j),(i,j+1),(i+1,j+1),(i+1,j)];pts=[pt(a,b) for a,b in idx];uv=[((a/nx-.5)*w/1.3,(b/nz-.5)*l/1.3) for a,b in idx]
            m.face(pts,couleur,matiere,uv=uv);m.face([pt(a,b,ep) for a,b in reversed(idx)],couleur,matiere,uv=list(reversed(uv)))
    bords=[[(i,0) for i in range(nx+1)],[(nx,j) for j in range(nz+1)],[(i,nz) for i in range(nx,-1,-1)],[(0,j) for j in range(nz,-1,-1)]]
    for bord in bords:
        for (i,j),(a,b) in zip(bord,bord[1:]):m.face([pt(i,j),pt(a,b),pt(a,b,ep),pt(i,j,ep)],couleur,matiere)
    return [[pt(i,j) for i,j in bord] for bord in bords]


def revolution_ouverte(m, profil, centre, couleur,matiere, *, n=48, bande=None):
    """Profil de tour complet extérieur/rim/intérieur; creux réel et fond fermé.

    `profil`: (hauteur, rayon), commence et finit au rayon zéro, au moins
    deux anneaux positifs entre; profil sans auto-intersection à la charge de
    l'auteur. Les centres produisent triangles, jamais quads dégénérés.
    Normales aux sommets des anneaux par pente radiale, caps orientés.
    """
    if n<24 or n>128 or n%4 or len(profil)<5 or profil[0][1]!=0 or profil[-1][1]!=0 or any(r<=0 for y,r in profil[1:-1]):raise ValueError("Profil ouvert hors domaine")
    if any(not _fin_math.isfinite(y) or not _fin_math.isfinite(r) for y,r in profil) or any(a==b for a,b in zip(profil,profil[1:])):raise ValueError("Profil invalide")
    cx,cy,cz=centre;rings=[[(cx+r*_fin_math.cos(i*_fin_math.tau/n),cy+y,cz+r*_fin_math.sin(i*_fin_math.tau/n)) for i in range(n)] for y,r in profil]
    normals=[]
    for j,(y,r) in enumerate(profil):
        if r==0:normals.append([(0.,-1. if j==0 else 1.,0.)]*n);continue
        ya,ra=profil[j-1];yb,rb=profil[j+1];dy,dr=yb-ya,rb-ra;d=_fin_math.hypot(dy,dr);_positif(d)
        normals.append([(dy*_fin_math.cos(i*_fin_math.tau/n)/d,-dr/d,dy*_fin_math.sin(i*_fin_math.tau/n)/d) for i in range(n)])
    for j,(a,b) in enumerate(zip(rings,rings[1:])):
        c=bande(j) if bande else couleur
        for i in range(n):
            k=(i+1)%n
            if profil[j][1]==0:pts=[a[i],b[i],b[k]];ns=[normals[j][i],normals[j+1][i],normals[j+1][k]]
            elif profil[j+1][1]==0:pts=[a[i],b[i],a[k]];ns=[normals[j][i],normals[j+1][i],normals[j][k]]
            else:pts=[a[i],b[i],b[k],a[k]];ns=[normals[j][i],normals[j+1][i],normals[j+1][k],normals[j][k]]
            m.face(pts,c,matiere,normales=ns)

from maillage import PATE
CLE='e00069';SCENE='E00069';ID=100069;VARIANTE=0
SEUIL=(2663.894253235,1229.246042480);DEHORS=(.286190103,-.958172858)
W=15.595378269;D=7.856551698;H=3.986660474;U=3.238055387
SX=.937222252;SY=1.041175365;SZ=.767241377;DW=2.118122289;DH=2.854902852
X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=-X+.12;XR=X-.12;ZL=BACK+.12;ZR=FRONT-.12
LEVELS=(0,H);VOLS=((-5.7,1.52,-6.34,1.52),)
HERO_ANGLE=-.65
def hero_point(x,y,z):return (-2.72+x*cos(HERO_ANGLE)-z*sin(HERO_ANGLE),y,-2.75+x*sin(HERO_ANGLE)+z*cos(HERO_ANGLE))
N='42372e';M='765c46';CH='ad8c68';OR='b89a56';FERN='41494e';LIN='d7c7a6';IVO='eadcbd';NUIT='334b60';NUIT2='3c5369';SAUGE='859087';ROUIL='925b43';TERRE='a26d4e';CUIR='5c4030';COUV='596c7a';BOIS_FENETRE=NUIT

def architecture(d):
    enveloppe(d,('d7c6a9','e0d1b3'),NUIT)
    sol(d,XL,XR,ZL,ZR,teintes=('9e8e78','aa9b85','b6a58f'),mat=GRÈS,module=(.57,.49))
    mur(d,1.52,-3.78,2.95,H-.23,a=pi/2,cloison=True,ep=.19,ton='d3c2a6',bois=N,lambris=.86,baies=[huis(.10,1.86,2.23,modele='AccesRepas')])
    sol_avec_tremie(d,VOLS[0],H,('ba9c81','a58c72','c1a68b'));vol_et_garde(d,VOLS[0],0,H,N,20)
    mur(d,.45,-3.18,3.98,U-.22,y=H,a=pi/2,cloison=True,ep=.19,ton='e0d3bd',bois=NUIT,lambris=.76,baies=[huis(.10,1.83,2.12,modele='ReposJour')])
    poutres(d,XL,XR,-4.95,ZR,H-.28,fermer=False,ton=N,portee=1.72,aisseliers=True)
    poutres(d,XL,XR,ZL,ZR,H+U-.25,ton=M,portee=1.66,aisseliers=True)

def panneau_plisse(m,rows,ton,ton2,*,amplitude=.035,n=32,ep=.018,phase=0.):
    """Panneau textile fermé à plis longitudinaux, silhouette par rangs (y,cx,w,z)."""
    if len(rows)<2 or any(b[0]<=a[0] for a,b in zip(rows,rows[1:])) or any(w<=0 for y,x,w,z in rows):raise ValueError("panneau")
    a=[];b=[]
    for j,(y,cx,w,z) in enumerate(rows):
        f=[];g=[]
        for i in range(n+1):
            t=i/n;xx=cx+w*(t-.5);zz=z+amplitude*(.62*sin(tau*(3.25*t+.15*j)+phase)+.38*sin(tau*(6.33*t-.11*j)+phase))*(.5+.5*sin(pi*t))
            f.append((xx,y,zz+ep*.5));g.append((xx,y,zz-ep*.5))
        a.append(f);b.append(g)
    # Normales continues de la surface plissée et opposées sur le dos.
    normal=[]
    for j in range(len(rows)):
      rr=[]
      for i in range(n+1):
        u=[x-y for x,y in zip(a[j][min(n,i+1)],a[j][max(0,i-1)])]
        v=[x-y for x,y in zip(a[min(len(rows)-1,j+1)][i],a[max(0,j-1)][i])]
        z=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]);l=math.hypot(*z)
        if l<1e-10:raise ValueError("normale textile")
        rr.append(tuple(x/l for x in z))
      normal.append(rr)
    for j in range(len(rows)-1):
      for i in range(n):
        co=ton2 if i%7==1 else ton
        ns=[normal[j][i],normal[j][i+1],normal[j+1][i+1],normal[j+1][i]]
        m.face([a[j][i],a[j][i+1],a[j+1][i+1],a[j+1][i]],co,ÉTOFFE,normales=ns)
        m.face([b[j+1][i],b[j+1][i+1],b[j][i+1],b[j][i]],co,ÉTOFFE,normales=[tuple(-x for x in v) for v in reversed(ns)])
      for k in (0,n):
        pts=[b[j][k],a[j][k],a[j+1][k],b[j+1][k]]
        m.face(pts if k==0 else list(reversed(pts)),ton,ÉTOFFE)
    for j in (0,len(rows)-1):
      for i in range(n):
        pts=[b[j][i],b[j][i+1],a[j][i+1],a[j][i]]
        m.face(pts if j==0 else list(reversed(pts)),ton,ÉTOFFE)
    return a,b

def arrondi_profil(m,x,y,z,coupes,ton,mat,n=48):
    # Profiles galbés et normales continues, extrema conservés.
    with m.repere(x,y,z):
      o=[]
      for (a,ra),(b,rb) in zip(coupes,coupes[1:]):
        if not b>a or min(ra,rb)<=0:raise ValueError("profil")
        for j in range(4):
          t=j/4;q=t*t*(3-2*t);r=ra+(rb-ra)*q;o.append((a+(b-a)*t,r,r))
      h,r=coupes[-1];o.append((h,r,r));c=[(cos(tau*i/n),sin(tau*i/n)) for i in range(n)]
      rings=coquille_galbee(m,c,o,ton,mat,lisser=True)
      fermer_dos(m,rings[0],ton,mat);fermer_dos(m,list(reversed(rings[-1])),ton,mat)

def lanterne_portative(m,x,y,z):
    # Petit objet de décor inerte : cage, vitrage teinté, coiffe, poignée et usure.
    with m.repere(x,y,z):
      arrondi_profil(m,0,0,0,[(0,.11),(.025,.143),(.054,.146),(.071,.113),(.086,.112)],FERN,FER,48)
      c=[(cos(tau*i/48),sin(tau*i/48)) for i in range(48)]
      r=coquille_galbee(m,c,[(.087,.109,.109),(.102,.115,.115),(.285,.115,.115),(.300,.105,.105)],'d2ab5e',VITRE,lisser=True);fermer_dos(m,r[0],'d2ab5e',VITRE);fermer_dos(m,list(reversed(r[-1])),'d2ab5e',VITRE)
      for i in range(6):
        a=tau*i/6
        m.courbe([(.116*cos(a),.060,.116*sin(a)),(.127*cos(a),.145,.127*sin(a)),(.122*cos(a),.251,.122*sin(a)),(.105*cos(a),.312,.105*sin(a))],.012,FERN,FER,12,lisser=True)
        m.boule((.137*cos(a),.07,.137*sin(a)),(.014,.014,.014),OR,LAITON,10,6)
      arrondi_profil(m,0,.300,0,[(0,.122),(.023,.132),(.048,.108),(.076,.060),(.096,.050)],FERN,FER,48)
      m.courbe([(.06,.388,0),(.085,.439,0),(.067,.499,0),(0,.514,0),(-.067,.499,0),(-.085,.439,0),(-.06,.388,0)],.010,OR,LAITON,12,lisser=True)
      m.courbe([(.0,.076,.148),(.09,.076,.115),(.139,.076,.04)],.004,OR,LAITON,8,lisser=True)

def botte(m,x,y,z,ton):
    # Semelle galbée et tige en cuir d'un seul modèle décoratif complet, plis et coutures.
    with m.repere(x,y,z):
      c=contour_galbe(.30,.54,poire=.18,exposant=2.9,n=48);r=coquille_galbee(m,c,[(0,.91,.94),(.021,1,1),(.043,1,1),(.055,.91,.94)],N,BOIS,lisser=True);fermer_dos(m,r[0],N,BOIS);fermer_dos(m,list(reversed(r[-1])),N,BOIS)
      with m.repere(0,.055,.06):
        c=contour_galbe(.28,.40,poire=.15,exposant=2.7,n=48);r=coquille_galbee(m,c,[(0,.94,.94),(.025,1,1),(.095,.93,.91),(.128,.73,.68)],ton,BOIS,lisser=True);fermer_dos(m,r[0],ton,BOIS);fermer_dos(m,list(reversed(r[-1])),ton,BOIS)
      with m.repere(0,.095,-.087):
        c=contour_galbe(.257,.248,exposant=2.4,n=48);r=coquille_galbee(m,c,[(0,.91,.89),(.045,1,1),(.20,.87,.91),(.31,1,1),(.34,.95,.94)],ton,BOIS,lisser=True);fermer_dos(m,r[0],ton,BOIS);fermer_dos(m,list(reversed(r[-1])),'3c2d25',BOIS)
      for q in range(3):
        zz=.088+q*.044
        m.courbe([(-.095,.154,zz),(-.048,.163,zz+.006),(.0,.168,zz),(.048,.163,zz+.006),(.095,.154,zz)],.004,LIN,ÉTOFFE,8,lisser=True)
      m.courbe([(-.107,.37,-.087),(-.072,.365,-.192),(0,.365,-.204),(.072,.365,-.192),(.107,.37,-.087)],.006,M,BOIS,10,lisser=True)

def vestiaire(m):
    # Rack de départ : un manteau de veille, une lanterne portable, deux bottes et rangement individuel.
    for x in (-.87,.87):
      m.taille_douce((x,.065,0),(.20,.13,.69),N,BOIS,k=0,coupe=.035)
      m.taille_douce((x,1.08,-.24),(.13,2.04,.13),M,BOIS,k=1,coupe=.027)
      m.poutre((x,.13,.27),(x,.66,-.24),.082,N,BOIS)
      m.boule((x,2.12,-.24),(.11,.11,.11),CH,BOIS,20,10)
    m.taille_douce((0,2.01,-.24),(1.80,.13,.10),N,BOIS,k=0,coupe=.023)
    m.taille_douce((0,.24,.0),(1.90,.12,.65),CH,BOIS,k=0,coupe=.036)
    m.taille_douce((0,.49,-.23),(1.60,.14,.12),M,BOIS,k=2,coupe=.020)
    # Manteau à deux devants, dos et coutures latérales/épaules; ouverture frontale voulue.
    fronts={}
    for side in (-1,1):
      rows=[(.63,side*.37-.28,.48,.015),(.85,side*.34-.28,.46,.017),(1.08,side*.30-.28,.40,.044),(1.28,side*.28-.28,.37,.056),(1.48,side*.29-.28,.39,.042),(1.66,side*.31-.28,.42,.0),(1.78,side*.24-.28,.32,-.06),(1.82,side*.17-.28,.14,-.10)]
      a,b=panneau_plisse(m,rows,NUIT,NUIT2,amplitude=.025,n=32,phase=side*.51)
      fronts[side]=(a,b)
      # Filet d'ourlet et col, suivre les points exacts de surface.
      m.courbe([(x,y+.006,z+.003) for x,y,z in a[0]],.004,LIN,ÉTOFFE,8,lisser=True)
      k=0 if side>0 else -1
      m.courbe([(r[k][0],r[k][1],r[k][2]+.004) for r in a],.005,M,ÉTOFFE,8,lisser=True)
      sleeve=[(.88,side*.68-.28,.23,.04),(1.05,side*.67-.28,.25,.055),(1.25,side*.63-.28,.25,.045),(1.44,side*.58-.28,.28,.016),(1.62,side*.49-.28,.30,-.015),(1.70,side*.37-.28,.18,-.045)]
      sa,sb=panneau_plisse(m,sleeve,NUIT2,NUIT,amplitude=.018,n=24,phase=side)
      m.courbe([(x,y,z+.004) for x,y,z in sa[0]],.004,LIN,ÉTOFFE,8,lisser=True)
    # Dos continu derrière la fente des devants, sans condamner l'encolure.
    # Couronne plus étroite sous les épaules ; rabattus cousus sur les bords réels.
    rear_rows=[(.63,-.28,1.10,-.126),(.85,-.28,1.10,-.128),(1.08,-.28,.97,-.132),(1.28,-.28,.92,-.135),(1.48,-.28,.94,-.132),(1.66,-.28,.94,-.14),(1.78,-.28,.72,-.155),(1.82,-.28,.48,-.166)]
    ra,rb=panneau_plisse(m,rear_rows,NUIT2,NUIT,amplitude=.015,n=48,phase=.71)
    # Jonctions exactes entre les deux enveloppes déjà épaisses, extérieur et doublure.
    # Les bords de panneaux existants restent des coutures internes jointives.
    for side in (-1,1):
      fa,fb=fronts[side];fk=0 if side<0 else -1;rk=0 if side<0 else -1
      for j in range(len(rear_rows)-1):
        outer=[fa[j][fk],rb[j][rk],rb[j+1][rk],fa[j+1][fk]]
        inner=[fb[j][fk],ra[j][rk],ra[j+1][rk],fb[j+1][fk]]
        m.face(list(reversed(outer)) if side<0 else outer,NUIT2,ÉTOFFE)
        m.face(inner if side<0 else list(reversed(inner)),NUIT,ÉTOFFE)
      # Épaule raccordée seulement à gauche/droite; col central reste ouvert.
      # Échantillon du dos exactement sur la rangée haute, sans modifier les devants.
      def at_x(row,x):
        if x<=row[0][0]+1e-10:return row[0]
        if x>=row[-1][0]-1e-10:return row[-1]
        for i in range(len(row)-1):
          if row[i][0]<=x<=row[i+1][0]:
            t=(x-row[i][0])/(row[i+1][0]-row[i][0]);return tuple((1-t)*a+t*b for a,b in zip(row[i],row[i+1]))
        raise ValueError('épaule hors dos')
      for i in range(len(fa[-1])-1):
        f0,f1=fa[-1][i:i+2];g0,g1=fb[-1][i:i+2]
        q0,q1=at_x(rb[-1],f0[0]),at_x(rb[-1],f1[0]);r0,r1=at_x(ra[-1],g0[0]),at_x(ra[-1],g1[0])
        m.face([f0,q0,q1,f1],NUIT2,ÉTOFFE)
        m.face([g0,g1,r1,r0],NUIT,ÉTOFFE)
    m.courbe([(x,y+.006,z-.003) for x,y,z in rb[0]],.004,LIN,ÉTOFFE,8,lisser=True)
    m.courbe([(-.44,1.83,-.105),(-.28,1.89,-.10),(-.12,1.83,-.105)],.023,N,BOIS,12,lisser=True)
    # Crochet de cintre en fer, engagé dans le bois du cintre et dans la traverse (montage volontaire).
    m.courbe([(-.28,1.885,-.10),(-.28,1.96,-.10),(-.28,2.015,-.115),(-.28,2.025,-.16),(-.28,2.025,-.210)],.012,FERN,FER,14,lisser=True)
    # Attaches et lanières visibles, objet rangé au crochet.
    m.courbe([(.64,1.75,-.24),(.64,1.75,.02),(.64,1.60,.06),(.64,1.52,.02)],.018,OR,LAITON,12,lisser=True)
    # Bras latéral de fixation : joint en T sur le crochet, flasque et tige engagés dans le montant droit.
    m.fut((.625,1.75,-.24),(.825,1.75,-.24),.018,.018,OR,LAITON,14)
    m.fut((.795,1.75,-.24),(.825,1.75,-.24),.038,.038,OR,LAITON,24)
    lanterne_portative(m,.64,1.0,.03)
    botte(m,.27,.30,.02,CUIR);botte(m,.65,.30,.02,'654735')
    # Sac de patrouille non fonctionnel, lacet de fermeture.
    m.taille_douce((-.30,.41,.07),(.39,.22,.38),ROUIL,ÉTOFFE,k=0,coupe=.040)
    m.courbe([(-.43,.523,-.05),(-.30,.532,.05),(-.18,.523,.18)],.009,LIN,ÉTOFFE,10,lisser=True)
    for x in (-.70,.72):chevilles_joint(m,[(x,.301,-.19)],.016,.016,OR,LAITON)

def ecritoire(m):
    # Table à deux tiroirs, carnet d'heures fictifs, plume, tasse de veille.
    for x in (-.61,.61):
      for z in (-.31,.31):m.poutre((x,.026,z),(x*.91,.72,z*.93),.11,N,BOIS)
    m.taille_douce((0,.62,0),(1.17,.23,.70),M,BOIS,k=0,coupe=.026)
    m.taille_douce((0,.79,0),(1.40,.13,.83),CH,BOIS,k=0,coupe=.042)
    for x in (-.31,.31):
      m.taille_douce((x,.63,.363),(.52,.16,.026),NUIT,BOIS,k=0,coupe=.012)
      m.courbe([(x-.073,.634,.38),(x,.582,.427),(x+.073,.634,.38)],.009,OR,LAITON,12,lisser=True)
    m.taille_douce((-.29,.883,.01),(.54,.054,.48),CUIR,BOIS,k=0,coupe=.018)
    for x in (-.41,-.17):
      m.taille_douce((x,.918,.01),(.22,.016,.43),IVO,ÉTOFFE,k=0,coupe=.006)
      for j in range(6):
        z=-.16+j*.065;m.taille_douce((x,.928,z),(.15 if j%2 else .11,.002,.003),'92816a',BOIS,k=0,coupe=.0005)
      for j in range(3):m.taille_douce((x-.07,.930,-.13+j*.13),(.018,.004,.018),NUIT,BOIS,k=0,coupe=.003)
    m.fut((.03,.875,.27),(.37,.875,.35),.008,.005,N,BOIS,12)
    revolution_ouverte(m,[(0,0),(0,.044),(.023,.066),(.112,.073),(.145,.065),(.144,.053),(.11,.043),(.022,.035),(.021,0)],(.40,.856,-.17),TERRE,ÉMAIL,n=40)
    m.courbe([(.455,.969,-.17),(.507,.969,-.17),(.516,.916,-.17),(.456,.904,-.17)],.012,TERRE,ÉMAIL,12,lisser=True)
    patine_zone(m,(.27,.856,.10),.28,.30,'9a7f61',BOIS,n=20,graine=69)

def banc_depart(m):
    # Banc d'enfilage bas, tiroir intégré et siège à coussin court, différent de la banquette haute.
    for x in (-.60,.60):
      for z in (-.24,.24):m.taille_douce((x,.13,z),(.14,.26,.14),N,BOIS,k=1,coupe=.032)
    m.taille_douce((0,.31,0),(1.40,.21,.56),M,BOIS,k=0,coupe=.027)
    m.taille_douce((0,.46,0),(1.47,.10,.65),CH,BOIS,k=0,coupe=.038)
    m.taille_douce((0,.31,.294),(1.11,.14,.026),NUIT,BOIS,k=0,coupe=.012)
    m.courbe([(-.12,.315,.312),(0,.27,.365),(.12,.315,.312)],.012,OR,LAITON,12,lisser=True)
    c=contour_galbe(.99,.52,exposant=3.4,n=48)
    with m.repere(-.15,.51,0):
      r=coquille_galbee(m,c,[(0,.91,.92),(.035,1,1),(.105,.95,.93),(.139,.86,.86)],ROUIL,ÉTOFFE,lisser=True);fermer_dos(m,r[0],ROUIL,ÉTOFFE);fermer_dos(m,list(reversed(r[-1])),ROUIL,ÉTOFFE)
      m.courbe(r[-2]+[r[-2][0]],.004,LIN,ÉTOFFE,8,lisser=True)
    # Brosse et petite pochette de toilette inertes.
    m.taille_douce((.53,.545,-.10),(.19,.07,.29),N,BOIS,k=0,coupe=.026)
    for i in range(5):
      for j in range(7):
        x=.47+i*.029;z=-.20+j*.032;m.fut((x,.58,z),(x+.006,.633,z-.005),.006,.004,LIN,ÉTOFFE,8)

def desserte(m):
    # Desserte du foyer; assiettes de réserve, torchon, cruche et boîte personnelle.
    for x in (-.65,.65):
      for z in (-.28,.28):m.taille_douce((x,.09,z),(.13,.18,.13),N,BOIS,k=1,coupe=.028)
    m.taille_douce((0,.64,0),(1.43,.91,.63),M,BOIS,k=0,coupe=.037)
    m.taille_douce((0,1.17,0),(1.55,.14,.73),CH,BOIS,k=0,coupe=.031)
    for x in (-.36,.36):
      m.taille_douce((x,.61,.331),(.61,.70,.025),NUIT,BOIS,k=0,coupe=.022)
      m.courbe([(x-.095,.62,.35),(x,.56,.414),(x+.095,.62,.35)],.012,OR,LAITON,12,lisser=True)
    for i in range(3):
      revolution_ouverte(m,[(0,0),(0,.094),(.015,.14),(.034,.144),(.045,.136),(.039,.122),(.014,.080),(.012,0)],(-.42,1.24+i*.041,.03),IVO,ÉMAIL,n=40,bande=lambda j:NUIT if j==4 else IVO)
    b=textile_drape(m,(.31,1.2681833973575471,0),.51,.79,LIN,ÉTOFFE,largeur_support=.51,longueur_support=.73,amplitude=.012,chute=.12,nx=24,nz=24,ep=.012,graine=69)
    for q in b[1:]:m.courbe(q,.003,NUIT,ÉTOFFE,8,lisser=True)
    revolution_ouverte(m,[(0,0),(0,.066),(.02,.104),(.14,.10),(.22,.067),(.29,.060),(.30,.066),(.297,.054),(.22,.044),(.025,.045),(.021,0)],(.10,1.241,-.19),TERRE,ÉMAIL,n=40)
    m.courbe([(.152,1.47,-.19),(.226,1.47,-.19),(.239,1.37,-.19),(.20,1.29,-.19)],.012,TERRE,ÉMAIL,12,lisser=True)

def repas(m):
    # Table modeste à deux places, petit déjeuner avant la ronde.
    for x in (-.61,.61):
      for z in (-.35,.35):m.poutre((x,.025,z),(x*.91,.69,z*.92),.10,N,BOIS)
    c=contour_galbe(1.68,1.15,exposant=3.2,n=64);r=coquille_galbee(m,c,[(.73,.94,.94),(.77,1,1),(.85,1,1),(.88,.95,.95)],CH,BOIS,lisser=True);fermer_dos(m,r[0],N,BOIS);fermer_dos(m,list(reversed(r[-1])),M,BOIS)
    for x in (-.45,.45):
      revolution_ouverte(m,[(0,0),(0,.072),(.02,.13),(.09,.15),(.107,.14),(.104,.123),(.03,.086),(.021,.05),(.019,0)],(x,.881,.05),IVO,ÉMAIL,n=40,bande=lambda j:NUIT if j==4 else IVO)
      m.boule((x,.96,.05),(.104,.018,.104),'b08d61',PATE,28,12)
      m.fut((x-.15,.895,.25),(x+.11,.895,.32),.008,.007,N,BOIS,12)
      revolution_ouverte(m,[(0,0),(0,.041),(.02,.063),(.13,.068),(.146,.057),(.144,.047),(.026,.034),(.023,0)],(x,.881,-.27),NUIT,ÉMAIL,n=36)
    m.taille_douce((0,.894,.08),(.30,.028,.37),LIN,ÉTOFFE,k=0,coupe=.022)
    m.boule((0,.973,.13),(.13,.064,.094),'c4a278',PATE,32,14)
    for a in (-.04,.04):m.courbe([(a-.035,1.029,.11),(a,1.036,.15),(a+.031,1.028,.19)],.004,'92704a',PATE,8,lisser=True)

def chaise(m):
    for x in (-.23,.23):
      for z in (-.22,.22):m.poutre((x,.025,z),(x*.91,.46,z*.94),.085,N,BOIS)
      m.poutre((x,.46,-.22),(x,1.05,-.32),.072,M,BOIS)
    m.taille_douce((0,.50,0),(.57,.105,.57),CH,BOIS,k=0,coupe=.034)
    m.taille_douce((0,.585,.035),(.49,.065,.44),ROUIL,ÉTOFFE,k=0,coupe=.026)
    m.courbe([(-.23,1.02,-.32),(0,1.13,-.34),(.23,1.02,-.32)],.050,N,BOIS,12,lisser=True)
    for x in (-.13,.13):m.courbe([(x,.55,-.22),(x+.025,.82,-.28),(x,1.095,-.33)],.026,M,BOIS,12,lisser=True)

def lit_repos(m):
    # Lit de repos diurne : dossier à panneau ajouré et couette-oreiller distincts.
    for x in (-.67,.67):
      for z in (-.93,.93):m.taille_douce((x,.29,z),(.14,.58,.15),N,BOIS,k=1,coupe=.029)
      m.taille_douce((x,.43,0),(.15,.16,2.0),M,BOIS,k=2,coupe=.020)
    m.taille_douce((0,.60,0),(1.46,.18,2.08),N,BOIS,k=2,coupe=.042)
    m.taille_douce((0,.80,0),(1.39,.22,1.96),LIN,ÉTOFFE,k=2,coupe=.061)
    # Dessus du matelas .91, bord ondulé et repli réel.
    b=textile_drape(m,(0,.9521912995601519,.24),1.60,1.44,COUV,ÉTOFFE,largeur_support=1.39,longueur_support=1.44,amplitude=.021,chute=.12,nx=28,nz=28,ep=.014,graine=69)
    for a in b[1:]:m.courbe(a,.004,IVO,ÉTOFFE,8,lisser=True)
    with m.repere(0,.912,-.68):
      c=contour_galbe(1.0,.44,exposant=3.5,n=48);r=coquille_galbee(m,c,[(0,.90,.86),(.035,1,1),(.12,.90,.92),(.17,.61,.67)],IVO,ÉTOFFE,lisser=True);fermer_dos(m,r[0],IVO,ÉTOFFE);fermer_dos(m,list(reversed(r[-1])),IVO,ÉTOFFE)
    for x in (-.70,.70):m.poutre((x,.51,-.95),(x,1.40,-1.04),.11,N,BOIS)
    m.courbe([(-.70,1.40,-1.04),(-.38,1.51,-1.05),(0,1.55,-1.06),(.38,1.51,-1.05),(.70,1.40,-1.04)],.064,M,BOIS,12,lisser=True)
    for x in (-.44,-.22,0,.22,.44):m.courbe([(x,.69,-.94),(x+.04,1.08,-1.0),(x,1.49-abs(x)*.16,-1.04)],.037,CH,BOIS,12,lisser=True)
    # Masque de sommeil décoratif replié à côté de l'oreiller (au niveau exact du matelas).
    m.taille_douce((.60,.932,-.62),(.15,.044,.16),NUIT,ÉTOFFE,k=0,coupe=.033)
    m.courbe([(.54,.949,-.57),(.54,.930,-.53),(.66,.944,-.53)],.006,NUIT,ÉTOFFE,10,lisser=True)

def chevet(m):
    # Meuble de repos personnel, pendule de sable fictive, coupe et carnet.
    for x in (-.24,.24):
      for z in (-.19,.19):m.taille_douce((x,.08,z),(.12,.16,.13),N,BOIS,k=0,coupe=.025)
    m.taille_douce((0,.40,0),(.60,.48,.55),M,BOIS,k=0,coupe=.033)
    m.taille_douce((0,.70,0),(.69,.10,.63),CH,BOIS,k=0,coupe=.028)
    for y in (.31,.50):
      m.taille_douce((0,y,.291),(.47,.15,.027),NUIT,BOIS,k=0,coupe=.012);m.boule((0,y,.315),(.023,.023,.013),OR,LAITON,14,8)
    # Sablier de décor non fonctionnel, profil de verre et cadre.
    x,z=-.18,-.10
    for yy in (.751,1.036):arrondi_profil(m,x,yy,z,[(0,.087),(.018,.097),(.035,.087)],N,BOIS,32)
    arrondi_profil(m,x,.785,z,[(0,.058),(.03,.061),(.075,.035),(.119,.013),(.16,.047),(.205,.061),(.235,.058)],'b4c3bd',VITRE,40)
    for ang in (0,tau/3,2*tau/3):m.fut((x+.073*cos(ang),.785,z+.073*sin(ang)),(x+.073*cos(ang),1.035,z+.073*sin(ang)),.010,.010,OR,LAITON,14)
    m.taille_douce((.16,.767,.06),(.23,.034,.25),ROUIL,BOIS,k=0,coupe=.016)
    m.taille_douce((.16,.790,.06),(.20,.018,.23),IVO,ÉTOFFE,k=0,coupe=.010)

def armoire(m):
    # Coffret haut de linge, deux portes de largeur asymétrique et casier personnel.
    for x in (-.63,.63):
      for z in (-.29,.29):m.taille_douce((x,.10,z),(.16,.20,.14),N,BOIS,k=1,coupe=.030)
      m.taille_douce((x,1.18,0),(.15,1.95,.67),M,BOIS,k=1,coupe=.024)
    m.taille_douce((0,1.18,-.31),(1.18,1.93,.09),N,BOIS,k=0,coupe=.017)
    for y in (.23,.94,2.16):m.taille_douce((0,y,0),(1.17,.10,.61),CH,BOIS,k=0,coupe=.022)
    for x,w in ((-.36,.50),(.23,.66)):
      m.taille_douce((x,1.43,.339),(w,1.33,.038),NUIT if x<0 else M,BOIS,k=0,coupe=.027)
      for h in (1.11,1.79):m.taille_douce((x,h,.365),(w*.80,.30,.024),CH,BOIS,k=0,coupe=.021)
      m.courbe([(x-.05,1.45,.384),(x,1.34,.425),(x+.05,1.45,.384)],.012,OR,LAITON,12,lisser=True)
    for i in range(3):m.taille_douce((-.30,.31+i*.053,.04),(.46,.052,.44),[LIN,ROUIL,SAUGE][i],ÉTOFFE,k=0,coupe=.015)
    m.taille_douce((.31,.42,.01),(.46,.29,.50),N,BOIS,k=0,coupe=.040)
    m.courbe([(.23,.42,.269),(.31,.38,.32),(.39,.42,.269)],.010,OR,LAITON,10,lisser=True)

def table_privee(m):
    # Table de couture et souvenirs, objets du quotidien, forme arrondie.
    for x in (-.49,.49):
      for z in (-.27,.27):m.poutre((x,.025,z),(x*.86,.67,z*.90),.10,N,BOIS)
    c=contour_galbe(1.30,.78,exposant=3.0,poire=.09,n=48);r=coquille_galbee(m,c,[(.71,.96,.96),(.74,1,1),(.83,1,1),(.86,.95,.94)],CH,BOIS,lisser=True);fermer_dos(m,r[0],N,BOIS);fermer_dos(m,list(reversed(r[-1])),M,BOIS)
    # Étoffe cousue et bobines décoratives; objets de famille, pas poste de travail.
    m.taille_douce((-.30,.881,.03),(.48,.042,.41),SAUGE,ÉTOFFE,k=0,coupe=.021)
    for z in (-.13,.18):couture(m,(-.49,.904,z),(-.11,.904,z),LIN,ÉTOFFE,intervalle=.043,longueur=.016,rayon=.002)
    for i in range(3):arrondi_profil(m,-.04+i*.14,.861,-.20,[(0,.045),(.015,.05),(.024,.037),(.054,.037),(.064,.05),(.074,.042)],(LIN,ROUIL,NUIT)[i],ÉTOFFE,32)
    m.taille_douce((.28,.883,.14),(.34,.044,.26),NUIT,BOIS,k=0,coupe=.018)
    m.taille_douce((.28,.914,.14),(.30,.018,.22),IVO,ÉTOFFE,k=0,coupe=.007)
    for i in range(4):m.taille_douce((.28,.925,.055+i*.053),(.24,.003,.004),'9b8871',BOIS,k=0,coupe=.001)
    m.fut((.06,.875,.27),(.27,.875,.32),.007,.006,N,BOIS,12)

def banquette(m):
    # Détente du foyer : trois assises tressées d'apparence et dossier à lames galbées.
    for x in (-.72,.72):
      for z in (-.26,.26):m.taille_douce((x,.15,z),(.15,.30,.14),N,BOIS,k=1,coupe=.025)
    m.taille_douce((0,.39,0),(1.61,.15,.63),M,BOIS,k=0,coupe=.040)
    m.taille_douce((0,.49,0),(1.51,.068,.57),CH,BOIS,k=0,coupe=.021)
    for x in (-.70,.70):m.poutre((x,.39,-.27),(x,1.12,-.35),.092,N,BOIS)
    for x in (-.48,-.24,0,.24,.48):m.courbe([(x,.48,-.24),(x+.05,.78,-.31),(x,1.10,-.35)],.030,M,BOIS,10,lisser=True)
    m.courbe([(-.70,1.11,-.35),(-.36,1.17,-.37),(0,1.19,-.37),(.36,1.17,-.37),(.70,1.11,-.35)],.064,CH,BOIS,12,lisser=True)
    for i,x in enumerate((-.49,0,.49)):
      m.taille_douce((x,.577,.05),(.45,.106,.47),(ROUIL,NUIT,SAUGE)[i],ÉTOFFE,k=0,coupe=.028)
      for z in (-.12,.22):couture(m,(x-.17,.631,z),(x+.17,.631,z),LIN,ÉTOFFE,intervalle=.043,longueur=.016)
    # Petit livre fermé posé, aucun objet flottant.
    m.taille_douce((.49,.649,.05),(.28,.036,.28),N,BOIS,k=0,coupe=.014)

def coffre(m):
    # Coffre de linge bombé et petit objet-souvenir personnel.
    for x in (-.50,.50):
      for z in (-.24,.24):m.taille_douce((x,.08,z),(.15,.16,.14),N,BOIS,k=0,coupe=.027)
    m.taille_douce((0,.44,0),(1.28,.56,.70),M,BOIS,k=0,coupe=.046)
    c=contour_galbe(1.36,.78,exposant=4.4,n=56);r=coquille_galbee(m,c,[(.72,.95,.95),(.76,1,1),(.83,.94,.92),(.86,.85,.82)],N,BOIS,lisser=True);fermer_dos(m,r[0],N,BOIS);fermer_dos(m,list(reversed(r[-1])),CH,BOIS)
    for x in (-.45,.45):
      m.taille_douce((x,.50,.36),(.082,.37,.036),OR,LAITON,k=1,coupe=.013)
      for y in (.36,.62):m.boule((x,y,.377),(.014,.014,.011),FERN,FER,10,6)
    m.taille_douce((-.25,.894,.03),(.52,.068,.43),LIN,ÉTOFFE,k=0,coupe=.030)
    m.taille_douce((-.25,.949,.03),(.48,.043,.40),NUIT,ÉTOFFE,k=0,coupe=.022)
    m.courbe([(-.47,.972,-.10),(-.25,.975,.0),(-.03,.972,.10)],.005,IVO,ÉTOFFE,10,lisser=True)
    m.taille_douce((.36,.892,-.04),(.23,.062,.27),ROUIL,BOIS,k=0,coupe=.017)
    m.disque(.36,.891,.104,.018,OR,LAITON,16,.014)

def rideau_repos(m):
    # Rideau intérieur de repos diurne, pas de modification de façade.
    m.courbe([(-.80,2.50,-.01),(-.42,2.50,-.01),(0,2.50,-.01),(.42,2.50,-.01),(.80,2.50,-.01)],.022,N,BOIS,10,lisser=True)
    for x in (-.77,.77):
      # Auparavant .432 laissait 118 mm d'air avant le pan intérieur z=-.20.
      # Tige complète au flasque, arrière 3 mm dans le mur (fixation volontaire).
      m.fut((x,2.50,-.01),(x,2.50,.534),.017,.017,OR,LAITON,14)
      m.fut((x,2.50,.527),(x,2.50,.553),.043,.043,OR,LAITON,28)
      for yy in (2.50-.028,2.50+.028):
        m.fut((x,yy,.523),(x,yy,.528),.006,.007,N,FER,12)
    for side in (-1,1):
      rows=[(.83,side*.39,.69,.038),(1.12,side*.39,.71,.043),(1.47,side*.38,.72,.020),(1.83,side*.38,.73,.021),(2.14,side*.37,.72,.008),(2.46,side*.37,.70,.001)]
      a,b=panneau_plisse(m,rows,NUIT,NUIT2,amplitude=.060,n=32,ep=.020,phase=side)
      m.courbe([(x,y,z+.004) for x,y,z in a[0]],.005,OR,ÉTOFFE,8,lisser=True)
      for k in range(4):
        x=side*.12+side*.18*k;m.courbe([(x,2.45,.02),(x,2.484,.025),(x,2.506,-.009)],.009,OR,LAITON,8,lisser=True)

def ameu(d):
    for a in [
      ('Vestiaire69',vestiaire,-2.72,-2.75,0,HERO_ANGLE),('Ecritoire69',ecritoire,-5.45,-2.10,0,0),('BancDepart69',banc_depart,-4.30,-4.12,0,0),
      ('Desserte69',desserte,5.95,-1.85,0,0),('Repas69',repas,4.23,-4.05,0,0),('Chaise69',chaise,2.93,-4.05,0,-pi/2),('Chaise69',chaise,5.53,-4.05,0,pi/2),
      ('Lit69',lit_repos,-4.55,-3.60,H,0),('Chevet69',chevet,-6.00,-4.51,H,0),('Armoire69',armoire,-6.39,-1.07,H,pi),
      ('TablePrivee69',table_privee,2.70,-2.22,H,0),('Banquette69',banquette,5.55,-3.00,H,0),('Coffre69',coffre,5.63,-5.08,H,0)]:
      poser_auto(d,*a)
    # Mounted curtain is an explicit decorative series, no collision box; stays within opaque/window recess.
    accroche(d,'Rideau69',rideau_repos,-3.119075654,-.75,H,0)
    m=d.lot('Textiles69')
    for x,y,z,w,l,ton,c in ((-2.72,0,-2.75,3.4,2.6,NUIT,LIN),(4.23,0,-4.05,3.5,2.33,ROUIL,IVO),(-4.55,H,-3.60,2.95,2.8,SAUGE,NUIT),(2.70,H,-2.22,2.3,2.1,ROUIL,LIN),(5.55,H,-3.,2.15,1.45,NUIT,IVO)):
      m.taille_douce((x,y+.014,z),(w,.028,l),ton,ÉTOFFE,k=0,coupe=.026)
      for zz in (z-l*.44,z+l*.44):couture(m,(x-w*.44,y+.031,zz),(x+w*.44,y+.031,zz),c,ÉTOFFE,intervalle=.061,longueur=.021)
    for y,c,poses in ((0,H-.23,[(-2.72,-2.75,'ffce91',2.10,5.0),(-5.45,-2.10,'ffedd1',1.50,4.4),(4.23,-4.05,'ffe0b0',1.85,4.6),(5.95,-1.85,'fff0d6',1.1,3.9)]),(H,H+U-.23,[(-4.55,-3.60,'ffd9a8',1.2,4.4),(2.70,-2.22,'e8e8d4',1.45,4.7),(5.55,-3.,'ffdfbc',1.30,4.9)])):
      for x,z,ton,energia,rayon in poses:suspension(d,x,z,c-.39,c,taille=.43,teinte=ton,niveau=energia,rayon=rayon,mouvement=.38)

def construire(cle=CLE):
    d=Interieur(ID,'Le foyer des rondes de nuit','Porte de l’allumeur des lanternes',SEUIL,DEHORS,ambiance='logis',recul=2.10)
    d.plan.update(superpose=True,court='Rondes de nuit',largeur_entree=1.40,largeur_sortie=1.40,portee=3.2,accueil=1.68,orientation_accueil=math.atan2(-hero_point(-.52416666349,1.34666665395,.05645668755)[0],-(hero_point(-.52416666349,1.34666665395,.05645668755)[2]+1.68)),regard=math.atan2(1.34666665395-1.67,math.hypot(hero_point(-.52416666349,1.34666665395,.05645668755)[0],hero_point(-.52416666349,1.34666665395,.05645668755)[2]+1.68)),eclairage={'fond':'beb4a4','ambiant':'e5d0ae','energie':.29,'brume':'d8d1c9','densite':.0014,'lueur':.34})
    architecture(d);ameu(d)
    entries=[('Départ de la ronde','entree',0,-1.68,0,hero_point(-.52416666349,1.34666665395,.05645668755)),
             ('Manteau et lanterne','vestiaire',hero_point(0,0,1.98)[0],hero_point(0,0,1.98)[2],0,hero_point(-.52416666349,1.34666665395,.05645668755)),
             ('Carnet de veille','ecritoire',-5.45,-.83,0,(-5.45,.93,-2.10)),
             ('Banc de départ','banc',-4.30,-2.88,0,(-4.30,.59,-4.12)),
             ('Desserte','desserte',4.68,-1.85,0,(5.95,.98,-1.85)),
             ('Repas avant la ronde','repas',4.23,-2.68,0,(4.23,.98,-4.05)),
             ('Assise repas','chaise',2.93,-2.87,0,(2.93,.60,-4.05)),
             ('Repos diurne', 'lit',-3.04,-3.60,H,(-4.55,H+.98,-3.60)),
             ('Chevet', 'chevet',-6.02,-3.51,H,(-6.0,H+.86,-4.51)),
             ('Armoire privée',  'armoire',-6.39,-2.82,H,(-6.39,H+1.15,-1.51)),
             ('Rideau occultant','rideau',-3.10,-1.70,H,(-3.47,H+1.61,-.73)),
             ('Couture et souvenirs','table',2.70,-.90,H,(2.70,H+.93,-2.22)),
             ('Banquette familiale','banquette',4.23,-3.05,H,(5.55,H+.62,-3.0)),
             ('Linge','coffre',4.43,-5.08,H,(5.63,H+.90,-5.08))]
    chemin(d,entries,VOLS)
    v=d.plan['vues']['armoire'];d.vue('armoire',tuple(v[:3]),(-6.39,H+1.15,-1.51),72,v[7])
    for key,base,target,fov in [
        ('detail_manteau','vestiaire',hero_point(-.52416666349,1.34666665395,.05645668755),54),('detail_lanterne','vestiaire',hero_point(.64,1.29,.03),39),('detail_bottes','vestiaire',hero_point(.27,.53,.02),44),
        ('detail_carnet','ecritoire',(-5.45,.93,-2.10),45),('detail_banc','banc',(-4.30,.60,-4.12),47),('detail_desserte','desserte',(5.95,1.18,-1.85),48),('detail_repas','repas',(4.23,.98,-4.05),46),('detail_chaise','chaise',(2.93,.60,-4.05),48),
        ('detail_lit','lit',(-4.55,H+.98,-3.60),52),('detail_chevet','chevet',(-6.0,H+.86,-4.51),47),('detail_armoire','armoire',(-6.39,H+1.40,-1.50),48),('detail_rideau','rideau',(-3.47,H+1.61,-.73),55),('detail_souvenirs','table',(2.70,H+.93,-2.22),47),('detail_banquette','banquette',(5.55,H+.62,-3.0),48),('detail_coffre','coffre',(5.63,H+.90,-5.08),48)]:
        v=d.plan['vues'][base];d.vue(key,tuple(v[:3]),target,fov,v[7])
    d.vue('detail_fixation_rideau',(-3.10,H+1.67,-1.70),(-3.889075654,H+2.50,-.39),44,1)
    return d

if __name__=="__main__":main()
