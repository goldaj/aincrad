"""E05109 — composition florale originale, non canonique."""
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

# Primitive botanique_artisanale.py SHA256 663b4df7f0102a963ea187a2dae0dc80cae34bee8387e4c50871a5a10b9116a7
# Original geometry generator: no asset library or copyrighted source.
from math import sin,cos,pi,tau,sqrt,isfinite
import random as _bot_random

def petale_maillage(longueur,largeur,cambrure,epaisseur,*,n=8,k=6,base=.18,pointe=.06,angle=0.,inclinaison=0.,seed=0):
    """Closed volumetric petal, dimensions metres. No collapsed tip.
    Returns positions, oriented quads. Distinct axes and shape per petal.
    Long axis radial X rotated about Y, thickness/curvature chiefly Y.
    """
    if not (all(isfinite(v) for v in (longueur,largeur,cambrure,epaisseur,base,pointe,angle,inclinaison)) and longueur>0 and largeur>0 and 0<epaisseur<largeur*.25 and n>=3 and k>=3 and 0<base<1 and 0<pointe<1):raise ValueError('invalid petal parameters')
    vs=[];faces=[];rng=_bot_random.Random(seed);asym=rng.uniform(-.07,.07)
    for layer in (1,-1):
        for i in range(n+1):
            t=i/n; envelope=(base*(1-t)+pointe*t)+(1-max(base,pointe))*sin(pi*t)**.65
            for j in range(k+1):
                v=2*j/k-1; x=longueur*t; z=largeur*.5*envelope*v + largeur*asym*sin(pi*t)
                y=cambrure*(.48*t*t+ .30*sin(pi*t)+.25*(v*v)*sin(pi*t))+layer*epaisseur*.5
                xr=x*cos(inclinaison)-y*sin(inclinaison);yr=x*sin(inclinaison)+y*cos(inclinaison)
                vs.append((xr*cos(angle)-z*sin(angle),yr,xr*sin(angle)+z*cos(angle)))
    stride=(n+1)*(k+1);ix=lambda i,j:i*(k+1)+j
    for i in range(n):
        for j in range(k):
            q=[ix(i,j),ix(i,j+1),ix(i+1,j+1),ix(i+1,j)];faces.append(q);faces.append([v+stride for v in reversed(q)])
    edges=[ix(0,j) for j in range(k+1)]+[ix(i,k) for i in range(1,n+1)]+[ix(n,j) for j in range(k-1,-1,-1)]+[ix(i,0) for i in range(n-1,0,-1)]
    for a,b in zip(edges,edges[1:]+edges[:1]):faces.append([b,a,a+stride,b+stride])
    return vs,faces

def poser_petale(m,origin,longueur,largeur,cambrure,epaisseur,col,mat,**kw):
    v,f=petale_maillage(longueur,largeur,cambrure,epaisseur,**kw)
    x,y,z=origin
    for q in f:m.face([(x+v[i][0],y+v[i][1],z+v[i][2]) for i in q],col,mat)

def fleur_ouverte(m,centre,rayon,*,anneaux,coeur,palette,mat,graine=0):
    """Several rings of individually profiled solid petals. Ring parameters
    (count,length ratio,width ratio,cup ratio,vertical offset ratio)."""
    rng=_bot_random.Random(graine);x,y,z=centre
    for j,ring in enumerate(anneaux):
        count,l,w,c,dy,*tilt=ring
        inc=tilt[0] if tilt else 0.
        if count<3:raise ValueError('petal ring must have at least three petals')
        for i in range(count):
            a=tau*(i+.48*j)/count+rng.uniform(-.025,.025);rad=rayon*.12
            poser_petale(m,(x+rad*cos(a),y+rayon*dy,z+rad*sin(a)),rayon*l*rng.uniform(.91,1.05),rayon*w*rng.uniform(.94,1.06),rayon*c,rayon*.026,palette[(i+j)%len(palette)],mat,angle=a,inclinaison=inc,n=7,k=5,seed=graine+i*17+j*97)
    m.boule((x,y+rayon*.065,z),(rayon*.22,rayon*.12,rayon*.22),coeur,mat,16,8)
    for i in range(9):
        a=i*tau/9;m.boule((x+rayon*.13*cos(a),y+rayon*.16,z+rayon*.13*sin(a)),(rayon*.035,rayon*.055,rayon*.035),coeur,mat,8,5)

from maillage import PATE
CLE='e05109';SCENE='E05109';ID=105109;VARIANTE=0
SEUIL=(3569.834722900,2328.957398682);DEHORS=(-.454145996,-.890927278)
W=20.208355110;D=10.107586436;H=4.042362726;U=3.283298010
SX=1.214444418;SY=1.055722833;SZ=.987068988;DW=2.744644384;DH=2.894792007
X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=-X+.12;XR=X-.12;ZL=BACK+.12;ZR=FRONT-.12
LEVELS=(0,H);VOLS=((-7.70,-.35,-8.02,1.56),)
NOYER='55433a';CHENE='ab825f';PALE='cbb18a';LIN='e1d3bb';ROSE='a55370';VIN='884356';CREME='e4d4a0';OR='d6ad61';SAUGE='718474';VERT='456c48';VERTP='799451';INDIGO='526d88';FERNOIR='454949';BRONZE='b29364';TERRE='a8664c';BOIS_FENETRE=SAUGE

def architecture(d):
    enveloppe(d,('e0d1b4','e7d6ba'),SAUGE)
    sol(d,XL,-.60,ZL,ZR,teintes=('c8b7a0','d1c1a8','bda991'),mat=GRÈS,module=(.55,.47))
    sol(d,-.60,XR,ZL,ZR,teintes=('b69472','c0a184','caad8c'),mat=BOIS,module=(.93,.32))
    # Décalage de l'axe du passage; recueil des commandes devant et table de préparation derrière.
    mur(d,2.50,-5.75,4.35,H-.25,a=pi/2,cloison=True,ep=.19,ton='dfcdb1',bois=NOYER,lambris=.86,baies=[huis(.25,2.12,2.34,modele='AtelierBouquets')])
    sol_avec_tremie(d,VOLS[0],H,('ba9b79','c3a78a','b49672'));vol_et_garde(d,VOLS[0],0,H,NOYER,21)
    # Chambre et séjour distribués par passage décentré, espace de conservation en retrait sans volet canonique.
    mur(d,3.8,-5.8,5.25,U-.22,y=H,a=pi/2,cloison=True,ep=.18,ton='e0cba9',bois=SAUGE,lambris=.77,baies=[huis(-.32,1.76,2.16,modele='ChambreFlorale')])
    poutres(d,XL,XR,-6.15,ZR,H-.28,fermer=False,ton=NOYER,portee=1.74,aisseliers=True)
    poutres(d,XL,XR,ZL,ZR,H+U-.25,ton=NOYER,portee=1.83,aisseliers=True)

def bouquet(m,x,y,z,*,tall=.57,style=0,seed=5109):
    rng=_bot_random.Random(seed);styles=[(('e2cab4','d8a4b0','c57692'),(7,.94,.71,.40,0,.24)),(('d9ba55','ead786','d4a245'),(10,.94,.37,.33,0,.08)),(('a05c92','b28cb6','c2a8d1'),(6,.90,.63,.54,0,.60))]
    for i in range(9):
        a=i*tau/8;rr=.15 if i else 0;h=tall*rng.uniform(.55,1.10);r=.118 if style==0 else .095 if style==1 else .089
        dx=rr*cos(a);dz=rr*sin(a);px=x+dx;py=y+h;pz=z+dz
        m.courbe([(x+dx*.20,y,z+dz*.20),(x+dx*.44,y+h*.45,z+dz*.44),(px,py,pz)],.0055,VERT,BOIS,8,lisser=True)
        for k in (0,1,2):
            ox=x+dx*(.4+k*.22);oy=y+h*(.27+k*.21);oz=z+dz*(.4+k*.22);ang=a+(k*2-1)*1.1
            poser_petale(m,(ox,oy,oz),.135,.059,.030,.002,VERTP if k else VERT,BOIS,angle=ang,inclinaison=.30 if k%2 else .12,n=6,k=4,base=.1,pointe=.03,seed=seed+i+k)
            m.courbe([(ox,oy+.001,oz),(ox+.065*cos(ang),oy+.014,oz+.065*sin(ang))],.0016,'91a56a',BOIS,6,lisser=True)
        pal,ring=styles[(style+i//5)%3];rings=(ring,(6,.65,.66,.47,.11,.73),(5,.39,.62,.48,.19,1.08)) if style==0 else (ring,)
        fleur_ouverte(m,(px,py,pz),r,anneaux=rings,coeur=OR if style!=1 else '755b3b',palette=pal,mat=ÉTOFFE,graine=seed+i*17)

def pot_fleurs(m,x,y,z,*,style=0,seed=5109):
    if style==0:
        profile=[(0,0),(0,.155),(.045,.182),(.16,.211),(.37,.154),(.45,.118),(.49,.129),(.51,.126),(.51,.107),(.46,.101),(.35,.133),(.04,.143),(.03,0)];c=INDIGO
    elif style==1:
        profile=[(0,0),(0,.17),(.035,.195),(.15,.265),(.30,.251),(.39,.21),(.405,.213),(.414,.196),(.39,.181),(.10,.211),(.03,.16),(.03,0)];c=TERRE
    else:
        profile=[(0,0),(0,.11),(.035,.133),(.15,.133),(.41,.102),(.48,.16),(.50,.161),(.50,.14),(.42,.083),(.05,.101),(.026,0)];c=SAUGE
    revolution_ouverte(m,profile,(x,y,z),c,ÉMAIL,n=48,bande=lambda i:CREME if i==4 and style==0 else c)
    top=max(v[0] for v in profile);bouquet(m,x,y+top-.095,z,tall=.62 if style==0 else .47 if style==1 else .55,style=style,seed=seed)

def presentoir(m):
    # Meuble vitrine bas à niveaux décalés, pieds tournés et double attache.
    for x in (-.90,.90):
      for z in (-.34,.34):
        profil(m,x,0,z,[(0,.068),(.06,.080),(.16,.048),(.34,.051),(.44,.070),(.52,.065)],NOYER,BOIS,20)
    m.taille_douce((0,.55,0),(2.14,.11,.95),CHENE,BOIS,k=0,coupe=.033)
    for x in (-.85,.85):m.poutre((x,.60,-.34),(x,1.17,-.37),.095,NOYER,BOIS)
    m.taille_douce((0,1.13,-.25),(1.85,.10,.46),CHENE,BOIS,k=0,coupe=.028)
    for x,z,sty in [(-.72,.16,0),(0,.18,1),(.72,.15,2)]:pot_fleurs(m,x,.606,z,style=sty,seed=5109+sty*23)
    for x,sty in [(-.45,2),(.48,1)]:pot_fleurs(m,x,1.183,-.25,style=sty,seed=5119+sty*31)
    # Joint tenon visible et garniture, non surface coplanaire.
    for x in (-.83,.83):m.disque(x,.53,.493,.033,BRONZE,LAITON,16,.014)

def comptoir(m):
    for x in (-.84,.84):
      for z in (-.28,.28):m.taille_douce((x,.41,z),(.15,.82,.16),NOYER,BOIS,k=1,coupe=.027)
    m.taille_douce((0,.43,-.29),(1.6,.59,.12),SAUGE,BOIS,k=1,coupe=.025)
    m.taille_douce((0,.85,0),(2.,.14,.79),CHENE,BOIS,k=0,coupe=.042)
    # Carnet de commande, ruban de mesure, petit vase bouquet témoin.
    m.taille_douce((-.37,.937,.04),(.56,.05,.38),VIN,BOIS,k=0,coupe=.025)
    m.taille_douce((-.37,.972,.04),(.51,.022,.34),LIN,ÉTOFFE,k=0,coupe=.008)
    for i in range(6):m.courbe([(-.58,.986,-.08+i*.035),(-.20,.986,-.08+i*.035)],.0018,'9c856f',CHAUX,6)
    m.fut((-.10,.995,.04),(.18,.995,.16),.007,.010,NOYER,BOIS,10)
    pot_fleurs(m,.62,.922,-.04,style=2,seed=5120)

def table_composition(m):
    for x in (-1.05,1.05):
      for z in (-.46,.46):m.taille_douce((x,.46,z),(.18,.92,.17),NOYER,BOIS,k=1,coupe=.033)
      m.taille_douce((x,.28,0),(.17,.14,.90),CHENE,BOIS,k=2,coupe=.023)
    for j in range(3):
      z=(j-1)*.39;m.taille_douce((0,.96,z),(2.60,.14,.384),CHENE if j%2 else PALE,BOIS,k=0,coupe=.023);chevilles_joint(m,[(-1.10,1.032,z),(1.10,1.032,z)],.013,.018,NOYER,BOIS)
    patine_zone(m,(-.45,1.033,.06),.65,.57,'987653',BOIS,graine=5109,n=32)
    pot_fleurs(m,.64,1.032,-.18,style=0,seed=5199)
    # Une composition à plat sur tissu et ruban texturé, volume non coplanaire.
    m.taille_douce((-.66,1.044,-.12),(.85,.024,.61),LIN,ÉTOFFE,k=0,coupe=.012)
    for i in range(5):
      q=i*.062; a=(-.91,1.065,q-.2);b=(-.25,1.09,q-.31);m.courbe([a,(-.61,1.077,q-.24),b],.006,VERT,BOIS,8,lisser=True)
      fleur_ouverte(m,b,.089,anneaux=((6,.83,.47,.3,0),(5,.50,.30,.40,.1)),coeur=OR,palette=('bb6b8c','c785a9','d6a5bd'),mat=ÉTOFFE,graine=5210+i)
    m.courbe([(-1.14,1.065,.31),(-.91,1.069,.34),(-.78,1.11,.39),(-.50,1.067,.31)],.012,VIN,ÉTOFFE,10,lisser=True)
    # Ciseaux artisanaux fermés, inertes et non arme : poignées, rivet, lames plates arrondies.
    for s in (-1,1):
      m.courbe([(-.15+.050*cos(tau*i/24),1.069,.32+s*.062+.039*sin(tau*i/24)) for i in range(25)],.008,FERNOIR,FER,10,lisser=True)
      m.taille_douce((.002,1.070,.32+s*.025),(.19,.012,.030),FERNOIR,FER,k=0,coupe=.006)
    m.boule((-.077,1.083,.32),(.013,.009,.013),BRONZE,LAITON,12,6)

def sechoir(m):
    # Échafaud de séchage autoportant, faisceaux de teintes desséchées et liens noués.
    for x in (-.88,.88):
      for z in (-.32,.32):m.taille_douce((x,.045,z),(.19,.09,.18),NOYER,BOIS,k=0,coupe=.025)
      m.poutre((x,.07,0),(x,2.51,0),.13,CHENE,BOIS);m.poutre((x,.08,-.32),(x,1.08,0),.085,NOYER,BOIS)
    m.taille_douce((0,2.40,0),(1.93,.14,.15),CHENE,BOIS,k=0,coupe=.024)
    for i in range(5):
      x=(i-2)*.34;y=2.31;h=.55+.065*(i%3);rng=_bot_random.Random(5109+i)
      m.courbe([(x,y,0),(x+.035,y-.09,.02),(x-.03,y-.12,0)],.008,LIN,ÉTOFFE,8,lisser=True)
      for j in range(7):
       dx=rng.uniform(-.10,.10);dz=rng.uniform(-.08,.08);yy=y-h*rng.uniform(.75,1.15);p=(x+dx,yy,dz)
       m.courbe([(x,y-.11,0),(x+dx*.6,y-.30,dz*.6),p],.0048,'827858',BOIS,8,lisser=True)
       fleur_ouverte(m,p,.068,anneaux=((5,.87,.61,-.39,0,-.60),(4,.55,.42,-.45,-.04,-.85)),coeur='a78a59',palette=('be9a73','ad7d79','c4aa85'),mat=ÉTOFFE,graine=5160+i*13+j)
       for k in (0,1):
        oy=y-.31-k*.12;ang=j*1.7+k*1.1;poser_petale(m,(x+dx*.5,oy,dz*.5),.09,.038,-.015,.002,'9f9870',BOIS,angle=ang,inclinaison=-.52,n=5,k=4,seed=5200+i*9+j)
      for k in range(2):m.courbe([(x+.046*cos(tau*j/24),y-.13-k*.014,.041*sin(tau*j/24)) for j in range(25)],.005,LIN,ÉTOFFE,8,lisser=True)

def etagere_emballage(m):
    for x in (-.75,.75):m.taille_douce((x,.93,0),(.13,1.86,.52),NOYER,BOIS,k=1,coupe=.025)
    for y in (.17,.79,1.41):m.taille_douce((0,y,0),(1.59,.105,.60),CHENE,BOIS,k=0,coupe=.020)
    for i in range(5):
      x=(i-2)*.27;y=.85
      m.fut((x,y+.12,-.20),(x,y+.12,.20),.108,.108,(LIN,PALE,ROSE,SAUGE,CREME)[i],ÉTOFFE,24)
      m.fut((x,y+.12,.201),(x,y+.12,.225),.044,.044,NOYER,BOIS,16)
    for i in range(3):
      x=(i-1)*.44;pot_fleurs(m,x,1.465,0,style=i,seed=5151+i)
    for i in range(3):m.taille_douce((-.52+i*.51,.32,0),(.43,.20,.51),PALE,BOIS,k=0,coupe=.023)

def lit(m):
    # Banquette-lit asymétrique à tête haute courbe, couette lourde sculptée.
    for x in (-.63,.63):
      for z in (-.91,.91):m.taille_douce((x,.28,z),(.15,.56,.15),NOYER,BOIS,k=1,coupe=.026)
      m.taille_douce((x,.43,0),(.16,.20,1.95),CHENE,BOIS,k=2,coupe=.036)
    m.taille_douce((0,.57,0),(1.43,.14,2.02),CHENE,BOIS,k=2,coupe=.047)
    m.taille_douce((0,.75,0),(1.35,.22,1.94),LIN,ÉTOFFE,k=2,coupe=.075)
    # V6 : sous-face sur le haut du matelas à ~1 mm au creux le plus bas (pas de lévitation).
    b=textile_drape(m,(0,.8982,.23),1.57,1.45,VIN,ÉTOFFE,largeur_support=1.38,longueur_support=1.45,amplitude=.016,chute=.15,nx=23,nz=24,ep=.016,graine=5109)
    for bord in b[1:]:m.courbe(bord,.004,ROSE,ÉTOFFE,8,lisser=True)
    with m.repere(0,.86,-.66):
      c=contour_galbe(.94,.40,exposant=3.0,n=48);r=coquille_galbee(m,c,[(0,.82,.83),(.03,1,1),(.12,.91,.89),(.19,.40,.48)],CREME,ÉTOFFE,lisser=True);fermer_dos(m,r[0],CREME,ÉTOFFE);fermer_dos(m,list(reversed(r[-1])),CREME,ÉTOFFE)
    m.taille_douce((0,1.12,-.92),(1.48,.67,.15),NOYER,BOIS,k=0,coupe=.041)
    m.courbe([(-.63,1.39,-.82),(0,1.57,-.82),(.63,1.39,-.82)],.046,CHENE,BOIS,12,lisser=True)
    # L'étole suit exactement l'ondulation douce de la couette en dessous.
    # Volume fermé, deux épaisseurs, aucun objet flottant au dessus.
    phase=_fin_random.Random(5109).uniform(0.,tau)
    def surface(x,z):
        zz=z-.23;tx=max(0.,abs(x)-1.38/2)/((1.57-1.38)/2);tz=max(0.,abs(zz)-1.45/2)/.00001
        return .8982+.016*(sin(x*16+zz*2+phase)+.35*sin(zz*12+x*5+phase))-.15*max(tx,tz)**1.35
    n=12;k=8
    def pt(i,j,upper):
        x=.035+i*.47/n;z=.54+j*.30/k
        return (x,surface(x,z)+.0015+upper*.045,z)
    for i in range(n):
      for j in range(k):
        q=[(i,j),(i,j+1),(i+1,j+1),(i+1,j)];m.face([pt(a,b,1) for a,b in q],SAUGE,ÉTOFFE);m.face([pt(a,b,0) for a,b in reversed(q)],SAUGE,ÉTOFFE)
    bord=[(0,j) for j in range(k+1)]+[(i,k) for i in range(1,n+1)]+[(n,j) for j in range(k-1,-1,-1)]+[(i,0) for i in range(n-1,0,-1)]
    for a,b in zip(bord,bord[1:]+bord[:1]):m.face([pt(*b,1),pt(*a,1),pt(*a,0),pt(*b,0)],SAUGE,ÉTOFFE)
    for j in (1,k-1):
      for i in range(0,n-1):
        a=pt(i,j,1);b=pt(i+1,j,1);m.fut((a[0],a[1]+.002,a[2]),((a[0]+b[0])/2,(a[1]+b[1])/2+.002,a[2]),.0015,.0015,LIN,ÉTOFFE,6)
    for i in range(5):
      x=(i-2)*.228;m.courbe([(x,.91,-.834),(x+.052,1.12,-.831),(x,1.33,-.834)],.011,PALE,BOIS,8,lisser=True)

def chevet(m):
    for x in (-.23,.23):
      for z in (-.19,.19):m.taille_douce((x,.31,z),(.09,.62,.09),NOYER,BOIS,k=1,coupe=.016)
    m.taille_douce((0,.62,0),(.65,.12,.58),CHENE,BOIS,k=0,coupe=.027)
    m.taille_douce((0,.43,0),(.54,.18,.44),SAUGE,BOIS,k=0,coupe=.018)
    m.disque(0,.43,.229,.027,BRONZE,LAITON,16,.013)
    m.taille_douce((-.13,.70,.08),(.20,.04,.16),VIN,BOIS,k=0,coupe=.015)
    m.taille_douce((-.13,.724,.08),(.18,.012,.14),LIN,ÉTOFFE,k=0,coupe=.006)
    for i in range(3):m.courbe([(-.20,.732,.04+i*.024),(-.06,.732,.04+i*.024)],.0014,'9a856f',CHAUX,6)
    # Souvenir privé sur page: tige séchée et fleur pressée, différente de l'album.
    m.courbe([(-.19,.735,.12),(-.13,.738,.09),(-.10,.738,.06)],.0024,'88916a',BOIS,8,lisser=True)
    poser_petale(m,(-.10,.74,.06),.039,.019,.004,.0015,ROSE,ÉTOFFE,angle=-.5,n=5,k=4,seed=5110)
    revolution_ouverte(m,[(0,0),(0,.052),(.02,.07),(.17,.062),(.19,.072),(.20,.069),(.18,.055),(.03,.044),(.018,0)],(.17,.682,-.03),INDIGO,ÉMAIL,n=32)

def table_repas(m):
    for x in (-.67,.67):
      for z in (-.33,.33):m.poutre((x,.025,z),(x*.91,.72,z*.89),.13,NOYER,BOIS)
    c=contour_galbe(1.86,1.07,exposant=2.8,n=48);r=coquille_galbee(m,c,[(.72,.94,.94),(.75,1,1),(.85,1,1),(.88,.96,.96)],CHENE,BOIS,lisser=True);fermer_dos(m,r[0],CHENE,BOIS);fermer_dos(m,list(reversed(r[-1])),CHENE,BOIS)
    for s in (-1,1):
      revolution_ouverte(m,[(0,0),(0,.075),(.02,.113),(.055,.175),(.067,.17),(.058,.148),(.026,.085),(.022,0)],(s*.54,.881,0),CREME,ÉMAIL,n=36,bande=lambda i:SAUGE if i==4 else CREME)
      m.fut((s*.54-.20,.895,.15),(s*.54+.12,.895,.25),.011,.010,NOYER,BOIS,10)
    m.boule((0,.956,-.25),(.17,.076,.12),'b6814b',PATE,26,13)
    for k in (-1,0,1):m.courbe([(k*.07-.016,1.027,-.30),(k*.07+.015,1.027,-.23)],.006,'ddb078',PATE,8)
    revolution_ouverte(m,[(0,0),(0,.065),(.027,.10),(.19,.10),(.26,.061),(.28,.071),(.29,.067),(.26,.051),(.03,.052),(.02,0)],(0,.882,.26),TERRE,ÉMAIL,n=36)

    for s in (-1,1):
      revolution_ouverte(m,[(0,0),(0,.037),(.018,.056),(.10,.063),(.125,.058),(.13,.054),(.116,.046),(.025,.028),(.016,0)],(s*.34,.881,-.27),SAUGE,ÉMAIL,n=32)
    # Fromages et pomme coupée, petit service privé à deux et non quatre places vides.
    m.taille_douce((-.24,.912,.24),(.15,.06,.12),CREME,PATE,k=0,coupe=.012)
    m.boule((-.35,.938,.13),(.057,.062,.060),'b17652',PATE,22,10)
    m.courbe([(-.35,.992,.13),(-.34,1.018,.13)],.004,NOYER,BOIS,8,lisser=True)
    m.taille_douce((.29,.892,.28),(.18,.022,.17),LIN,ÉTOFFE,k=0,coupe=.010)
    for k in range(3):m.courbe([(.22,.905,.22+k*.04),(.35,.905,.22+k*.04)],.002,VIN,ÉTOFFE,6,lisser=True)

def chaise(m):
    for x in (-.23,.23):
      for z in (-.21,.21):m.taille_douce((x,.25,z),(.09,.50,.09),NOYER,BOIS,k=1,coupe=.019)
      m.poutre((x,.49,-.21),(x,.95,-.31),.066,NOYER,BOIS)
    m.taille_douce((0,.50,0),(.57,.11,.57),CHENE,BOIS,k=0,coupe=.031)
    m.taille_douce((0,.58,.025),(.52,.055,.46),ROSE,ÉTOFFE,k=0,coupe=.024)
    for z in (-.16,.22):couture(m,(-.23,.61,z),(.23,.61,z),LIN,ÉTOFFE,intervalle=.043,longueur=.016,rayon=.002)
    m.courbe([(-.23,.95,-.31),(0,1.02,-.31),(.23,.95,-.31)],.047,CHENE,BOIS,12,lisser=True)
    for x in (-.13,0,.13):m.poutre((x,.56,-.23),(x,1.0-abs(x)*.20,-.31),.032,NOYER,BOIS)

def garde_robe(m):
    for x in (-.51,.51):
      for z in (-.25,.25):m.taille_douce((x,.08,z),(.13,.16,.13),NOYER,BOIS,k=0,coupe=.025)
    m.taille_douce((0,1.08,0),(1.25,1.89,.69),CHENE,BOIS,k=1,coupe=.029)
    for s in (-1,1):
      x=s*.29;m.taille_douce((x,1.08,.358),(.56,1.69,.035),SAUGE,BOIS,k=1,coupe=.015)
      for yy in (.70,1.44):
        m.taille_douce((x,yy,.382),(.42,.43,.027),CHENE,BOIS,k=1,coupe=.011)
        # Filets en relief, rosette gravée en 3D : loi différente à chaque vantail.
        for k in range(5):
          a=tau*k/5;cx=x+.071*cos(a);cy=yy+.071*sin(a)
          m.courbe([(x+.035*cos(a+t*.40),yy+.035*sin(a+t*.40),.398) for t in range(-2,3)]+[(cx,cy,.401)],.006,NOYER,BOIS,8,lisser=True)
        m.disque(x,yy,.403,.020,BRONZE,LAITON,14,.010)
      m.boule((s*.09,1.07,.409),(.023,.024,.023),BRONZE,LAITON,14,7)
    m.taille_douce((0,2.04,0),(1.35,.13,.78),NOYER,BOIS,k=0,coupe=.027)

def album_presse(m):
    # Table de loisir privée et album ouvert: fleurs séchées aplaties sur pages.
    for x in (-.58,.58):
      for z in (-.31,.31):m.poutre((x,.025,z),(x*.95,.78,z*.88),.098,NOYER,BOIS)
      m.taille_douce((x,.32,0),(.13,.11,.62),CHENE,BOIS,k=2,coupe=.019)
    m.taille_douce((0,.82,0),(1.54,.12,.87),CHENE,BOIS,k=0,coupe=.032)
    m.taille_douce((0,.695,-.06),(1.20,.14,.53),SAUGE,BOIS,k=0,coupe=.022)
    for x in (-.32,.32):m.disque(x,.70,.217,.024,BRONZE,LAITON,14,.014)
    m.taille_douce((-.30,.89,0),(.77,.025,.51),VIN,BOIS,k=0,coupe=.01)
    for sign in (-1,1):
      m.taille_douce((-.30+sign*.185,.92,0),(.34,.04,.47),LIN,ÉTOFFE,k=0,coupe=.01)
      for i in range(3):
        x=-.30+sign*.185;z=-.14+i*.12;a=sign*.55+.6;m.courbe([(x-.08,.943,z),(x,.947,z+.015),(x+.065,.95,z+.04)],.0026,'8a9266',BOIS,8,lisser=True)
        poser_petale(m,(x,.95,z),.075,.028,.004,.0015,'a67c7c',ÉTOFFE,angle=a,n=5,k=4,seed=5109+i+sign)
    m.courbe([(-.30,.945,-.24),(-.30,.943,0),(-.30,.941,.24)],.006,NOYER,ÉTOFFE,8,lisser=True)
    m.taille_douce((.40,.89,.10),(.38,.022,.28),PALE,ÉTOFFE,k=0,coupe=.01)
    for i in range(3):m.courbe([(.25,.905,.04+.04*i),(.53,.905,.04+.04*i)],.0018,'92806d',CHAUX,6)
    revolution_ouverte(m,[(0,0),(0,.035),(.02,.056),(.12,.051),(.14,.062),(.15,.06),(.13,.047),(.02,.03),(.012,0)],(.47,.882,-.21),INDIGO,ÉMAIL,n=32)
    m.fut((.20,.904,.21),(.49,.904,.27),.008,.009,NOYER,BOIS,10)

def pedestal(m):
    # Bouquet d'occasion sur un guéridon distinct, pieds galbés et piédouche.
    for i in range(3):
      a=tau*i/3;m.courbe([(.37*cos(a),.045,.37*sin(a)),(.22*cos(a),.17,.22*sin(a)),(.13*cos(a),.38,.13*sin(a))],.059,NOYER,BOIS,12,lisser=True)
    profil(m,0,.03,0,[(0,.13),(.12,.16),(.30,.11),(.60,.105),(.76,.19),(.81,.23)],CHENE,BOIS,24)
    c=contour_galbe(.98,.98,n=48);r=coquille_galbee(m,c,[(.81,.94,.94),(.835,1,1),(.89,1,1),(.90,.96,.96)],CHENE,BOIS,lisser=True);fermer_dos(m,r[0],CHENE,BOIS);fermer_dos(m,list(reversed(r[-1])),CHENE,BOIS)
    pot_fleurs(m,0,.901,0,style=0,seed=5520)

def ameu(d):
    for a in [('Presentoir5109',presentoir,-2.35,-2.6,0,0),('Comptoir5109',comptoir,-6.65,-2.75,0,0),('Table5109',table_composition,5.35,-4.75,0,0),('Sechoir5109',sechoir,7.20,-7.60,0,0),('Emballage5109',etagere_emballage,7.65,-2.2,0,pi/2),('Lit5109',lit,7.15,-6.10,H,0),('Chevet5109',chevet,5.95,-7.14,H,0),('Armoire5109',garde_robe,7.90,-2.95,H,0),('Repas5109',table_repas,.80,-2.50,H,0),('Chaise5109',chaise,.80,-1.30,H,0),('Chaise5109',chaise,.80,-3.70,H,pi),('Album5109',album_presse,-4.95,-3.10,H,0),('Pedestal5109',pedestal,.55,-4.05,0,0)]:poser_auto(d,*a)
    # Matière textile localisée, dessin de bord discret. L'atelier conserve une large zone de marche.
    m=d.lot('TapisFlorale5109');m.taille_douce((-2.5,.015,-2.60),(3.8,.030,2.20),VIN,ÉTOFFE,k=0,coupe=.039)
    for z in (-3.56,-1.64):couture(m,(-4.18,.032,z),(-.82,.032,z),LIN,ÉTOFFE,intervalle=.060,longueur=.022)
    m.taille_douce((-4.95,H+.014,-3.1),(2.65,.028,2.1),SAUGE,ÉTOFFE,k=0,coupe=.036)
    for z in (-4.03,-2.17):couture(m,(-6.14,H+.031,z),(-3.76,H+.031,z),LIN,ÉTOFFE,intervalle=.065,longueur=.025)
    for i in range(5):
      for j in (-1,1):
       x=-5.91+i*.48;z=-3.1+j*.82;m.courbe([(x-.10,H+.031,z),(x,H+.034,z+.075*j),(x+.10,H+.031,z)],.004,VIN,ÉTOFFE,6,lisser=True)
    for y,c,poses in ((0,H-.23,[(-2.35,-2.6,'fff0cd',1.8,5.2),(-6.65,-2.75,'ffe6c1',1.5,4.9),(5.35,-4.75,'f9eddb',1.9,5),(7.20,-7.60,'ffdfa9',1.3,4.2),(7.65,-2.2,'f2eddb',1.1,4.5)]),(H,H+U-.23,[(7.15,-6.10,'ffdfbb',1.45,4.6),(7.9,-2.95,'ffe6bc',1.1,4.0),(.80,-2.50,'ffe4b4',1.7,5.0),(-4.95,-3.10,'f7e7c6',1.1,4.6)])):
      for x,z,ton,energia,rayon in poses:suspension(d,x,z,c-.39,c,taille=.43,teinte=ton,niveau=energia,rayon=rayon,mouvement=.38)

def construire(cle=CLE):
    d=Interieur(ID,'Les fleurs du seuil','Porte de la compositrice florale',SEUIL,DEHORS,ambiance='boutique',recul=2.1)
    d.plan.update(superpose=True,court='Fleurs',largeur_entree=1.4,largeur_sortie=1.4,portee=3.3,accueil=1.75,orientation_accueil=math.atan2(2.35,.85),regard=math.atan2(-.30,math.hypot(2.35,.85)),eclairage={'fond':'c8d2bf','ambiant':'ead6b9','energie':.28,'brume':'d8dace','densite':.0015,'lueur':.34})
    architecture(d);ameu(d)
    entries=[('Bouquets du jour','entree',0,-1.75,0,(-2.35,1.37,-2.60)),('Présentoir','bouquets',-2.35,-1.03,0,(-2.35,.83,-2.42)),('Commandes','commandes',-6.65,-1.45,0,(-6.65,1.02,-2.75)),('Composition','composition',5.35,-3.25,0,(5.35,1.032,-4.75)),('Séchage','sechage',7.20,-6.17,0,(7.20,2.38,-7.60)),('Rubans et papiers','emballage',6.3,-2.20,0,(7.65,.91,-2.20)),('Repas','repas',2.30,-2.5,H,(.8,H+.95,-2.5)),('Siège','chaise',2.13,-1.3,H,(.8,H+.55,-1.3)),('Lit','lit',5.78,-5.70,H,(7.15,H+.92,-6.10)),('Chevet','chevet',5.78,-6.17,H,(5.95,H+.69,-7.14)),('Armoire','armoire',7.9,-1.61,H,(7.9,H+1.05,-2.95)),('Album de fleurs','livres',-4.95,-1.73,H,(-5.25,H+.94,-3.10)),('Bouquet de fête','fete',.55,-2.85,0,(.55,1.30,-4.05))]
    chemin(d,entries,VOLS)
    for key,base,target,fov in [('detail_petales','bouquets',(-2.35,.95,-2.42),45),('detail_commandes','commandes',(-7.02,.98,-2.72),42),('detail_composition','composition',(4.90,1.08,-4.75),44),('detail_faisceaux','sechage',(7.20,2.36,-7.60),58),('detail_emballage','emballage',(7.65,.91,-2.2),45),('detail_lit','lit',(7.15,H+.92,-6.1),48),('detail_chevet','chevet',(5.95,H+.71,-7.14),45),('detail_armoire','armoire',(7.9,H+1.13,-2.95),52),('detail_repas','repas',(.8,H+.94,-2.5),43),('detail_chaise','chaise',(.8,H+.55,-1.3),45),('detail_livres','livres',(-5.25,H+.94,-3.1),43),('detail_fete','fete',(.55,1.30,-4.05),45)]:
        v=d.plan['vues'][base];d.vue(key,tuple(v[:3]),target,fov,v[7])
    return d

if __name__=="__main__":main()
