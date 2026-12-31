"""E00919 — recette originale non canonique."""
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

# Primitive tessellation_artisanale.py SHA256 83785f1e5ec058445f5fe8ff5f10f05fca697922bfda402e0c9dea28629c9b70
"""Tesselles métriques: plans convexes, joints distincts, relief et chanfreins.

Primitives génériques pour Lot natif; aucun motif historique ou canonique
repris. L'auteur détermine dessin, palette, mortier, contexte et finition.
"""
import math as _mos_math
import random as _mos_random


def aire_tesselle(p):
    return .5*sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(p,p[1:]+p[:1]))


def _mos_cross(a,b):return a[0]*b[1]-a[1]*b[0]


def _mos_sub(a,b):return (a[0]-b[0],a[1]-b[1])


def _mos_convexe(p):
    return len(p)>=3 and aire_tesselle(p)>1e-10 and all(_mos_cross(_mos_sub(b,a),_mos_sub(c,b))>1e-12 for a,b,c in zip(p,p[1:]+p[:1],p[2:]+p[:2]))


def retrait_polygone(p,d):
    """Retrait parallèle métrique des arêtes convexes (orientation x,z positive)."""
    if not _mos_convexe(p) or not _mos_math.isfinite(d) or d<0:raise ValueError("Polygone convexe et retrait positif requis")
    if d==0:return list(p)
    lines=[]
    for a,b in zip(p,p[1:]+p[:1]):
        u,v=_mos_sub(b,a);L=_mos_math.hypot(u,v)
        n=(-v/L,u/L);lines.append((n[0],n[1],n[0]*a[0]+n[1]*a[1]+d))
    r=[]
    for a,b in zip(lines[-1:]+lines[:-1],lines):
        i,j,k=a;u,v,w=b;D=i*v-j*u
        if abs(D)<1e-10:raise ValueError("Arêtes quasi parallèles")
        r.append(((k*v-j*w)/D,(i*w-k*u)/D))
    if not _mos_convexe(r) or any(i*x+j*z<k-1e-10 for x,z in r for i,j,k in lines):raise ValueError("Retrait trop grand pour cette tesselle")
    return r


def poser_tesselle(m,p,y,e,biseau,ton,mat,*,uv_scale=(2.7,2.7)):
    """Bloc fermé à relief réel; le dessus et le chanfrein ne sont pas peints."""
    if not 0<biseau<e or not _mos_math.isfinite(y) or any(x<=0 for x in uv_scale):raise ValueError("Profondeur/biseau hors domaine")
    top=retrait_polygone(p,biseau)
    lo=[(x,y,z) for x,z in p];mi=[(x,y+e-biseau,z) for x,z in p];hi=[(x,y+e,z) for x,z in top]
    for a,b in ((lo,mi),(mi,hi)):
        for i in range(len(p)):
            j=(i+1)%len(p);m.face([a[i],b[i],b[j],a[j]],ton,mat)
    m.face(lo,ton,mat);t=list(reversed(hi));m.face(t,ton,mat,uv=[(x/uv_scale[0],z/uv_scale[1]) for x,yy,z in t])
    return {'top_area':aire_tesselle(top),'foot_area':aire_tesselle(p),'height':y+e}


def trame_briques(w,l,nx,nz,joint,*,decalage=True,graine=0,irr=.0):
    """Rectangles tronqués aux bords, rangées décalées, joints sans recouvrement.

    Retourne les polygones + indices sémantiques. `irr` retranche un faible
    angle, jamais n'ajoute de matière hors cellule. Les variantes visuelles
    nécessitent une palette/dessin auteur, pas un simple aléa de couleur.
    """
    if min(w,l,joint)<=0 or not 1<=nx<=80 or not 1<=nz<=80 or not 0<=irr<=.22:raise ValueError("Trame hors domaine")
    dx=w/nx;dz=l/nz
    if joint>=min(dx,dz)*.20:raise ValueError("Joint trop large")
    rng=_mos_random.Random(graine);rows=[]
    for j in range(nz):
        z0=-l/2+j*dz+joint/2;z1=z0+dz-joint;shift=dx*.5 if decalage and j%2 else 0.
        for i in range(-1,nx+1):
            a=max(-w/2,-w/2+i*dx+shift)+joint/2;b=min(w/2,-w/2+(i+1)*dx+shift)-joint/2
            if b<=a:continue
            p=[(a,z0),(b,z0),(b,z1),(a,z1)]
            if irr>0:
                x=min(b-a,z1-z0)*irr*rng.uniform(.25,1.);p=[(a+x,z0),(b,z0),(b,z1),(a,z1),(a,z0+x)]
            rows.append({'p':p,'col':i,'row':j,'edge':a<-w/2+joint or b>w/2-joint})
    return rows


def trame_rayonnante(rayons,secteurs,joint,*,decalage=True):
    """Anneaux de trapèzes tessellés autour d'une rosace, vrais interstices.

    Le rayon intérieur est corrigé du creux de la corde polygonale afin
    d'éviter le chevauchement avec l'anneau précédent malgré secteurs distincts.
    Le motif de couleurs et l'ornement central appartiennent au concepteur.
    """
    if len(rayons)!=len(secteurs)+1 or len(secteurs)<1 or len(secteurs)>25 or joint<=0 or rayons[0]<=0 or any(b<=a for a,b in zip(rayons,rayons[1:])):raise ValueError("Rayons croissants requis")
    rows=[]
    for j,(r0,r1,n) in enumerate(zip(rayons,rayons[1:],secteurs)):
        if not 6<=n<=256:raise ValueError("Secteurs hors domaine")
        pas=_mos_math.tau/n;ra=(r0+joint/2)/_mos_math.cos(pas/2);rb=r1-joint/2
        if ra>=rb:raise ValueError("Anneau trop mince")
        da=joint/(2*ra)
        if da>=pas*.20:raise ValueError("Joint angulaire trop grand")
        for i in range(n):
            a=(i+.5*(j%2 if decalage else 0))*pas+da;b=a+pas-2*da
            p=[(ra*_mos_math.cos(a),ra*_mos_math.sin(a)),(rb*_mos_math.cos(a),rb*_mos_math.sin(a)),(rb*_mos_math.cos(b),rb*_mos_math.sin(b)),(ra*_mos_math.cos(b),ra*_mos_math.sin(b))]
            assert _mos_convexe(p);rows.append({'p':p,'ring':j,'sector':i,'sectors':n})
    return rows

from maillage import PATE
CLE="e00919";SCENE="E00919";ID=100919;VARIANTE=2
SEUIL=(2538.400232239,1509.534879761);DEHORS=(.497276863,-.867591910)
W=23.443910767;D=7.803586170;H=3.911493453;U=3.017798223
SX=1.408888868;SY=.970353127;SZ=.762068962;DW=3.184088842;DH=2.660708273
X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=-X+.12;XR=X-.12;ZL=BACK+.12;ZR=FRONT-.12
LEVELS=(0,H);VOLS=((-8.35,-1.15,-6.10,1.56),)
NOYER="604632";BOIS_P="ad8254";LIN="e1ceb0";GRES_C="bcb29f";ARDO="65726e";TERRE="b56e52";OCRE="d5aa5e";BLANC="ede4c9";VERT="6d9181";BLEU="526e85";FERNOIR="515957";BRONZE="b08a54";GRIS="8d938b";BOIS_FENETRE=VERT
PALETTE=(ARDO,TERRE,OCRE,BLANC,VERT,BLEU,GRIS)
def architecture(d):
    enveloppe(d,("ddd1b9","e5d4b8"),VERT)
    # Coque très large et peu profonde : galerie publique d'échantillons à
    # gauche, place centrale de démonstration, atelier de taille à droite.
    sol(d,XL,-4.05,ZL,ZR,teintes=("c2b9a2","c5b7a0","d4c6ad"),mat=GRÈS,module=(.56,.39))
    sol(d,-4.05,4.0,ZL,ZR,teintes=("a9947a","bdad92","a89886"),mat=GRÈS,module=(.72,.44))
    sol(d,4.0,XR,ZL,ZR,teintes=("9c8873","a99b84","bba890"),mat=GRÈS,module=(.48,.46))
    mur(d,-4.05,-2.20,3.8,H-.25,a=pi/2,cloison=True,ep=.19,ton="e1d7be",bois=VERT,lambris=.92,baies=[huis(.13,2.1,2.35,modele="Galerie")])
    mur(d,4.0,-4.74,4.5,H-.25,a=pi/2,cloison=True,ep=.19,ton="d5c6ad",bois=NOYER,lambris=.92,baies=[huis(.13,2.21,2.36,modele="Coupe")])
    sol_avec_tremie(d,VOLS[0],H,("c1ac89","cbb390","bcaa86"));vol_et_garde(d,VOLS[0],0,H,NOYER,21)
    # Étage familial : trois espaces transversaux reliés par une coursive
    # en façade; chambre parentale large à gauche, salon et petit logis central.
    mur(d,-4.15,-2.65,4.7,U-.22,y=H,a=pi/2,cloison=True,ep=.18,ton="e2cfad",bois=VERT,lambris=.78,baies=[huis(.34,1.8,2.18,modele="Parents")])
    mur(d,3.7,-2.55,4.55,U-.22,y=H,a=pi/2,cloison=True,ep=.18,ton="e1d6b8",bois=NOYER,lambris=.78,baies=[huis(-.32,1.73,2.17,modele="Enfant")])
    poutres(d,XL,XR,-4.73,ZR,H-.28,fermer=False,ton=NOYER,portee=1.66,aisseliers=True)
    poutres(d,XL,XR,ZL,ZR,H+U-.25,ton=NOYER,portee=1.81,aisseliers=True)

def teinte_tesselle(col,seed):
    rng=_fin_random.Random(seed);fac=rng.uniform(.90,1.055)
    return ''.join(f'{max(0,min(255,round(int(col[i:i+2],16)*fac))):02x}' for i in (0,2,4))
def tesselle(m,row,y,e,col,mat,seed):
    p=row['p'];c=teinte_tesselle(col,seed)
    poser_tesselle(m,p,y,e+((seed%5)-2)*.0004,.0015,c,mat,uv_scale=(2.7,2.7))
def rosace(m,origine,*,rayon=0.56,style=0,inacheve=False):
    # Motif géométrique inventé: cinq anneaux alternés. Bord extérieur,
    # secteur non posé visible si c'est un chantier et mortier incisé.
    with m.repere(*origine):
        c=contour_galbe(2*rayon,2*rayon,n=64);r=coquille_galbee(m,c,[(0,.96,.96),(.032,1,1),(.045,1,1)],GRES_C,GRÈS,uv_scale=(2.7,2.7),lisser=True)
        fermer_dos(m,r[0],GRES_C,GRÈS);fermer_dos(m,list(reversed(r[-1])),GRIS,GRÈS)
        joint=.0045;rayons=[rayon*x for x in (.12,.28,.45,.63,.81,1)]
        rangs=trame_rayonnante(rayons,[8,12,16,24,32] if style==0 else [6,12,18,24,30],joint,decalage=(style==0))
        # Centre polygonal indépendant, le joint visible reste intact.
        centre=[(rayons[0]*.89*cos(tau*i/8),rayons[0]*.89*sin(tau*i/8)) for i in range(8)]
        poser_tesselle(m,centre,.045,.009,.0015,teinte_tesselle(OCRE,919),ÉMAIL)
        for r in rangs:
            j,i,n=r['ring'],r['sector'],r['sectors']
            if inacheve and j>=3 and (i/n<.19 or i/n>.91):
                # Incisions sur mortier du motif qui reste à poser.
                q=r['p'];m.courbe([(x,.046,z) for x,z in q]+[(q[0][0],.046,q[0][1])],.0018,"726e63",GRÈS,6)
                continue
            if style==0:
                c=(BLANC,VERT,OCRE,ARDO,TERRE)[j] if i%2 else (TERRE,BLEU,BLANC,VERT,BLANC)[j]
                if j==2 and i%4==0:c=OCRE
            else:
                c=(BLEU,BLANC,TERRE,OCRE,VERT)[j] if (i+j)%3 else ARDO
            tesselle(m,r,.045,.009,c,ÉMAIL if (i+j)%3 else GRÈS,919+style*1000+j*101+i)
        filet_surface(m,[(rayon*.99*cos(tau*i/64),.053,rayon*.99*sin(tau*i/64)) for i in range(64)],.0018,NOYER,GRÈS,hauteur=0)
def panneau_brique(m,origine,*,w=.94,l=1.26,style=0):
    with m.repere(*origine):
      m.taille_douce((0,.028,0),(w+.08,.056,l+.08),GRES_C,GRÈS,k=2,coupe=.012)
      for r in trame_briques(w,l,10,14,.004,decalage=True,graine=919+style,irr=.09):
        i,j=r['col'],r['row'];col=(VERT,BLANC,OCRE,ARDO)[(i+j//2+style)%4]
        if abs(i-4)<2 and abs(j-6)<3:col=TERRE if (i+j)%2 else BLANC
        tesselle(m,r,.056,.010,col,ÉMAIL if (i+j)%3 else GRÈS,919+j*17+i+style*100)

def mallet(m,x,y,z,a):
    with m.repere(x,y,z,a):
      m.fut((-.18,.026,0),(.11,.026,0),.023,.031,BOIS_P,BOIS,16)
      m.fut((-.18,.026,0),(-.145,.026,0),.026,.026,NOYER,BOIS,16)
      m.taille_douce((.125,.055,0),(.13,.11,.21),NOYER,BOIS,k=2,coupe=.022)
      for z in (-.08,.08):m.taille_douce((.125,.055,z),(.14,.12,.028),BRONZE,LAITON,k=2,coupe=.009)
def ciseau_pierre(m,x,y,z,a):
    with m.repere(x,y,z,a):
      m.fut((-.18,.023,0),(-.06,.023,0),.022,.026,BOIS_P,BOIS,16)
      m.fut((-.06,.023,0),(.035,.023,0),.022,.015,BRONZE,LAITON,14)
      m.taille_douce((.12,.025,0),(.19,.035,.038),FERNOIR,FER,k=0,coupe=.007)
      m.taille_douce((.22,.023,0),(.045,.018,.039),"929f9d",FER,k=0,coupe=.004)
def tesselles_loose(m,x,y,z,seed,n=8,mat=GRÈS):
    rng=_fin_random.Random(seed)
    for i in range(n):
      a=i%4;b=i//4;sz=.046+rng.uniform(-.004,.003);px=x+(a-1.5)*.064;pz=z+(b-.5)*.064
      p=[(px-sz/2,pz-sz/2),(px+sz/2,pz-sz/2),(px+sz/2,pz+sz/2),(px-sz/2,pz+sz/2)]
      poser_tesselle(m,p,y,.008,.0012,teinte_tesselle(PALETTE[(i+seed)%len(PALETTE)],seed+i),mat)
def table_travail(m):
    # Établi robuste, mortaises, planches biseautées et palette de tesselles.
    for x in (-.88,.88):
      for z in (-.46,.46):
        m.taille_douce((x,.45,z),(.16,.90,.16),NOYER,BOIS,k=1,coupe=.027)
        m.taille_douce((x,.24,z),(.20,.10,.20),BOIS_P,BOIS,k=1,coupe=.016)
      m.taille_douce((x,.29,0),(.16,.16,.94),BOIS_P,BOIS,k=2,coupe=.025)
    for z in (-.46,.46):m.taille_douce((0,.72,z),(1.72,.19,.15),NOYER,BOIS,k=0,coupe=.025)
    for j in range(4):
      z=(j-1.5)*.315;m.taille_douce((0,.98,z),(2.32,.16,.312),teinte_tesselle(BOIS_P,919+j),BOIS,k=0,coupe=.025)
      chevilles_joint(m,[(-.95,1.06,z),(.95,1.06,z)],.013,.018,NOYER,BOIS)
    patine_zone(m,(-.69,1.06,-.18),.60,.53,"9a7349",BOIS,graine=919,n=32)
    rosace(m,(.13,1.061,.0),rayon=.55,style=0,inacheve=True)
    mallet(m,-.80,1.061,-.36,.21);ciseau_pierre(m,-.72,1.061,.09,-.18)
    tesselles_loose(m,.91,1.061,.34,919,n=8,mat=ÉMAIL)
    tesselles_loose(m,-.78,1.061,.41,920,n=8)
    # Récipient de mortier ouvert et truelle: outil posé, aucune animation.
    revolution_ouverte(m,[(0,0),(0,.065),(.020,.085),(.09,.105),(.115,.105),(.124,.093),(.112,.084),(.035,.055),(.018,0)],(-.76,1.061,-.09),GRIS,GRÈS,n=32)
    m.fut((-.48,1.075,.44),(-.30,1.075,.40),.018,.021,NOYER,BOIS,12)
    m.face([(-.30,1.08,.38),(-.12,1.081,.32),(-.16,1.082,.47)],FERNOIR,FER)

class VerticalMosaique:
    def __init__(self,m):self.m=m
    @staticmethod
    def v(p):x,y,z=p;return (x,-z,y)
    def face(self,points,*a,**kw):
      if kw.get('normales'):kw['normales']=[self.v(v) for v in kw['normales']]
      return self.m.face([self.v(p) for p in points],*a,**kw)
    def courbe(self,points,*a,**kw):return self.m.courbe([self.v(p) for p in points],*a,**kw)
    def fut(self,a,b,*args,**kw):return self.m.fut(self.v(a),self.v(b),*args,**kw)
    def taille_douce(self,p,taille,col,mat,**kw):
      from mathutils import Vector
      kw['axes']=[Vector(self.v(v)) for v in ((1,0,0),(0,1,0),(0,0,1))]
      return self.m.taille_douce(self.v(p),taille,col,mat,**kw)
    def repere(self,x=0,y=0,z=0,a=0):
      # Les panneaux sont construits dans leur origine, sans rotation interne.
      assert a==0
      return self.m.repere(*self.v((x,y,z)))
def galerie_panneau(m):
    # Chevalet de démonstration: trois appuis, traverses et butées recevables.
    for x in (-.65,.65):
      m.taille_douce((x,.07,0),(.18,.14,.82),NOYER,BOIS,k=2,coupe=.024)
      m.poutre((x,.13,.10),(x*.88,1.81,.06),.13,BOIS_P,BOIS)
      m.poutre((x,.12,-.36),(x*.88,1.58,.04),.11,NOYER,BOIS)
      chevilles_joint(m,[(x,.152,.10)],.015,.025,NOYER,BOIS)
    m.taille_douce((0,.52,.11),(1.44,.15,.25),NOYER,BOIS,k=0,coupe=.021)
    m.taille_douce((0,1.68,.06),(1.33,.16,.16),NOYER,BOIS,k=0,coupe=.025)
    with m.repere(0,1.15,.18):
      panneau_brique(VerticalMosaique(m),(0,0,0),w=1.04,l=1.18,style=1)
    for x in (-.48,.48):m.bloc((x,.61,.27),(.065,.14,.06),BRONZE,LAITON)
def pupitre_rose(m):
    for x in (-.57,.57):
       for z in (-.30,.30):m.poutre((x,.02,z),(x*.91,.72,z*.82),.100,NOYER,BOIS)
       m.taille_douce((x,.31,0),(.16,.16,.71),BOIS_P,BOIS,k=2,coupe=.025)
    m.taille_douce((0,.79,0),(1.58,.18,1.36),BOIS_P,BOIS,k=0,coupe=.037)
    m.taille_douce((0,.90,0),(1.44,.07,1.22),LIN,ÉTOFFE,k=0,coupe=.026)
    rosace(m,(0,.936,0),rayon=.53,style=1)
    for x in (-.66,.66):
      for z in (-.53,.53):m.boule((x,.933,z),(.019,.019,.019),BRONZE,LAITON,10,6)
def casier(m):
    # Casiers ouverts à rabats; petites pierres calibrées, couleurs en groupes.
    for x in (-.79,.79):
      m.taille_douce((x,1.03,-.08),(.17,2.06,.69),NOYER,BOIS,k=1,coupe=.026)
      for y in (.16,.75,1.33,1.91):m.taille_douce((x,y,-.08),(.21,.17,.71),BOIS_P,BOIS,k=2,coupe=.021)
    for y in (.18,.77,1.35,1.93):m.taille_douce((0,y,-.09),(1.67,.124,.72),BOIS_P,BOIS,k=0,coupe=.021)
    for j in range(3):
      for i in range(3):
        x=(i-1)*.52;y=.244+j*.58;z=-.05
        m.taille_douce((x,y+.055,z),(.46,.104,.51),NOYER,BOIS,k=0,coupe=.02)
        for sign in (-1,1):m.taille_douce((x+sign*.22,y+.18,z),(.045,.23,.50),BOIS_P,BOIS,k=2,coupe=.01)
        for sign in (-1,1):m.taille_douce((x,y+.142,z+sign*.23),(.43,.17,.045),BOIS_P,BOIS,k=0,coupe=.01)
        tesselles_loose(m,x,y+.11,z,919+j*3+i,n=8,mat=ÉMAIL if j%2 else GRÈS)
        m.bloc((x,y+.145,z+.262),(.18,.064,.012),PALETTE[(i+j)%len(PALETTE)],ÉMAIL)

def coupe_pierre(m):
    # Table de tailleur de tesselles, plateau pierre biseauté et cale de serrage.
    for x in (-.76,.76):
      for z in (-.37,.37):m.taille_douce((x,.46,z),(.17,.92,.17),NOYER,BOIS,k=1,coupe=.024)
      m.taille_douce((x,.31,0),(.17,.15,.82),BOIS_P,BOIS,k=2,coupe=.022)
    m.taille_douce((0,.94,0),(1.91,.17,.89),BOIS_P,BOIS,k=0,coupe=.028)
    m.taille_douce((0,1.071,0),(1.80,.095,.79),GRES_C,GRÈS,k=0,coupe=.026)
    patine_zone(m,(.05,1.119,.10),.61,.43,"999787",GRÈS,graine=920,n=26)
    m.taille_douce((-.30,1.18,-.07),(.41,.121,.32),ARDO,GRÈS,k=0,coupe=.019)
    for x in (-.48,-.16):m.taille_douce((x,1.16,-.08),(.075,.12,.45),NOYER,BOIS,k=2,coupe=.016)
    m.fut((-.53,1.18,-.30),(-.53,1.18,-.48),.035,.035,FERNOIR,FER,16)
    m.courbe([(-.75,1.18,-.48),(-.53,1.18,-.48),(-.32,1.18,-.48)],.013,FERNOIR,FER,12,lisser=True)
    mallet(m,.48,1.120,-.08,-.28);ciseau_pierre(m,.36,1.120,.20,.25)
    tesselles_loose(m,-.15,1.120,.29,922,n=8);tesselles_loose(m,.69,1.120,.24,923,n=8)
    # Toile de travail sur le plateau : petite pièce haute, plis très modérés.
    for i in range(7):
      for j in range(7):
       def q(a,b):return (-.90+a*.055,1.138+.009*cos(a*1.6)-max(0.,-.42+b*.048-.43)*.5,-.4+b*.048)
       m.face([q(i,j),q(i,j+1),q(i+1,j+1),q(i+1,j)],LIN,ÉTOFFE)

def mortier(m):
    for x in (-.44,.44):
      m.taille_douce((x,.36,0),(.13,.72,.56),NOYER,BOIS,k=1,coupe=.026)
      m.taille_douce((x,.70,0),(.17,.15,.67),BOIS_P,BOIS,k=2,coupe=.021)
    m.taille_douce((0,.77,0),(1.12,.15,.76),BOIS_P,BOIS,k=0,coupe=.029)
    revolution_ouverte(m,[(0,0),(0,.20),(.035,.27),(.14,.34),(.23,.36),(.26,.35),(.265,.33),(.23,.31),(.10,.24),(.05,.17),(.045,0)],(0,.847,0),GRES_C,GRÈS,n=48,bande=lambda j:ARDO if j in (4,5) else GRES_C)
    # Mortier de couleur neutre, palette et mélangeur immobilisés.
    m.boule((0,.925,0),(.24,.045,.24),"a9a69a",CHAUX,24,10)
    m.courbe([(-.14,.94,.06),(.02,1.05,.06),(.18,1.23,.07),(.29,1.38,.10)],.027,BOIS_P,BOIS,12,lisser=True)
    m.taille_douce((-.35,.92,.12),(.15,.16,.22),VERT,ÉMAIL,k=2,coupe=.036)

def banc(m):
    # Banc à dossier ajouré, charpente lourde et tissu cousu, non tabouret.
    for x in (-.65,.65):
      for z in (-.25,.25):m.taille_douce((x,.27,z),(.13,.54,.13),NOYER,BOIS,k=1,coupe=.022)
      m.poutre((x,.48,-.24),(x,1.04,-.30),.078,BOIS_P,BOIS)
    m.taille_douce((0,.54,0),(1.52,.16,.63),BOIS_P,BOIS,k=0,coupe=.035)
    m.taille_douce((0,.68,0),(1.41,.12,.55),TERRE,ÉTOFFE,k=0,coupe=.052)
    for z in (-.24,.24):couture(m,(-.61,.745,z),(.61,.745,z),LIN,ÉTOFFE,intervalle=.043,longueur=.016,rayon=.002)
    m.courbe([(-.65,1.04,-.30),(0,1.15,-.32),(.65,1.04,-.30)],.063,NOYER,BOIS,12,lisser=True)
    for x in (-.46,-.23,0,.23,.46):m.poutre((x,.61,-.25),(x,1.12-abs(x)*.13,-.31),.037,BOIS_P,BOIS)

def lit_double(m):
    for x in (-.77,.77):
      for z in (-.97,.97):
        m.taille_douce((x,.34,z),(.17,.68,.17),NOYER,BOIS,k=1,coupe=.027)
        profil(m,x,.68,z,[(0,.085),(.04,.10),(.10,.05),(.14,.045)],BOIS_P,BOIS,20)
      m.taille_douce((x,.39,0),(.17,.23,2.10),NOYER,BOIS,k=2,coupe=.028)
    m.taille_douce((0,.55,0),(1.70,.20,2.19),BOIS_P,BOIS,k=2,coupe=.045)
    m.taille_douce((0,.74,0),(1.61,.22,2.08),LIN,ÉTOFFE,k=2,coupe=.082)
    b=textile_drape(m,(0,.89,.26),1.81,1.47,TERRE,ÉTOFFE,largeur_support=1.61,longueur_support=1.30,amplitude=.015,chute=.12,nx=24,nz=24,ep=.014,graine=919)
    for bord in (b[1],b[2],b[3]):m.courbe(bord,.005,LIN,ÉTOFFE,8,lisser=True)
    for x in (-.40,.40):
      with m.repere(x,.85,-.75):
        c=contour_galbe(.65,.39,exposant=3.7,n=48);r=coquille_galbee(m,c,[(0,.8,.82),(.025,1,1),(.085,.94,.96),(.16,.72,.74),(.19,.28,.38)],BLANC,ÉTOFFE,uv_scale=(1.3,1.3),lisser=True);fermer_dos(m,r[0],BLANC,ÉTOFFE);fermer_dos(m,list(reversed(r[-1])),BLANC,ÉTOFFE);filet_surface(m,r[1],.0045,LIN,ÉTOFFE,hauteur=0.)
    # Dossier à panneau ajouré en losange, sans dupliquer le lit luthier.
    m.taille_douce((0,1.05,-1.02),(1.72,.65,.14),NOYER,BOIS,k=0,coupe=.039)
    for x in (-.55,0,.55):
      m.face([(x-.14,1.05,-.94),(x,1.22,-.94),(x+.14,1.05,-.94),(x,.87,-.94)],OCRE,BOIS)
      pts=[(x-.14,1.05,-.933),(x,1.22,-.933),(x+.14,1.05,-.933),(x,.87,-.933)]
      for a,b in zip(pts,pts[1:]+pts[:1]):m.fut(a,b,.006,.006,BOIS_P,BOIS,8,cap=False)
      for q in pts:m.boule(q,(.007,.007,.007),BOIS_P,BOIS,10,5)
def lit_enfant(m):
    for x in (-.41,.41):
      for z in (-.76,.76):m.taille_douce((x,.30,z),(.13,.60,.13),BOIS_P,BOIS,k=1,coupe=.024)
      m.taille_douce((x,.36,0),(.13,.19,1.62),BOIS_P,BOIS,k=2,coupe=.027)
    m.taille_douce((0,.51,0),(.97,.16,1.71),NOYER,BOIS,k=2,coupe=.035)
    m.taille_douce((0,.66,0),(.91,.18,1.61),LIN,ÉTOFFE,k=2,coupe=.066)
    b=textile_drape(m,(0,.79,.19),1.05,1.12,VERT,ÉTOFFE,largeur_support=.91,longueur_support=1.0,amplitude=.013,chute=.10,nx=20,nz=20,ep=.012,graine=920)
    for bord in (b[1],b[2],b[3]):m.courbe(bord,.004,BLANC,ÉTOFFE,8,lisser=True)
    with m.repere(0,.75,-.56):
      c=contour_galbe(.65,.32,exposant=3.4,n=40);r=coquille_galbee(m,c,[(0,.8,.82),(.025,1,1),(.10,.90,.94),(.15,.38,.50)],BLANC,ÉTOFFE,uv_scale=(1.3,1.3),lisser=True);fermer_dos(m,r[0],BLANC,ÉTOFFE);fermer_dos(m,list(reversed(r[-1])),BLANC,ÉTOFFE)
    m.courbe([(-.46,.60,-.79),(-.46,.88,-.79),(0,1.02,-.79),(.46,.88,-.79),(.46,.60,-.79)],.052,NOYER,BOIS,12,lisser=True)
    for x in (-.28,-.14,0,.14,.28):m.poutre((x,.60,-.79),(x,.91,-.79),.027,BOIS_P,BOIS)
def coffre_famille(m):
    m.taille_douce((0,.37,0),(1.39,.74,.72),BOIS_P,BOIS,k=0,coupe=.055)
    for x in (-.58,.58):m.taille_douce((x,.40,0),(.15,.78,.76),NOYER,BOIS,k=1,coupe=.032)
    m.taille_douce((0,.793,0),(1.48,.11,.78),NOYER,BOIS,k=0,coupe=.038)
    m.taille_douce((0,.86,0),(1.35,.032,.67),LIN,ÉTOFFE,k=0,coupe=.011)
    for z in (-.29,.29):couture(m,(-.61,.88,z),(.61,.88,z),TERRE,ÉTOFFE,intervalle=.046,longueur=.017)
    for x in (-.42,.42):
      m.taille_douce((x,.47,.38),(.09,.55,.033),BRONZE,LAITON,k=1,coupe=.010)
      for y in (.24,.65):m.boule((x,y,.403),(.019,.019,.013),FERNOIR,FER,10,5)
    m.disque(0,.62,.38,.073,BRONZE,LAITON,18,.024)
    m.bloc((0,.62,.397),(.018,.048,.010),FERNOIR,FER)
def coffre_parents(m):
    coffre_famille(m)
    # Coffret de famille en bois sombre, couvercle à incrustation et attaches.
    m.taille_douce((-.37,.935,.01),(.40,.116,.34),NOYER,BOIS,k=0,coupe=.027)
    m.taille_douce((-.37,1.008,.01),(.425,.031,.36),BOIS_P,BOIS,k=0,coupe=.013)
    m.disque(-.37,.978,.195,.026,BRONZE,LAITON,16,.012)
    for x in (-.48,-.26):m.taille_douce((x,1.027,.01),(.038,.008,.26),BRONZE,LAITON,k=0,coupe=.003)
    # Deux lettres pliées dont une retenue d'un simple fil rouge.
    for j in range(2):
      with m.repere(.30,.876+j*.015,.02+j*.020,.11+j*.09):
        m.taille_douce((0,.009,0),(.31,.018,.23),BLANC,ÉTOFFE,k=0,coupe=.005)
        m.courbe([(-.145,.019,-.10),(0,.021,0),(.145,.019,-.10)],.0025,'ae946e',BOIS,8,lisser=True)
    m.courbe([(.20,.910,-.09),(.30,.911,-.10),(.40,.913,-.08),(.44,.916,.02),(.31,.916,.12),(.20,.911,.10)],.004,TERRE,ÉTOFFE,8,lisser=True)

def coffre_enfant(m):
    coffre_famille(m)
    # Chariot jouet en bois et cube de formes rangées, distincts des pierres du bureau.
    # Roues cylindriques avec essieux, leur bord inférieur touche la toile.
    for x in (-.53,-.17):
      m.fut((x,.937,-.146),(x,.937,.146),.019,.019,NOYER,BOIS,12)
      for sign in (-1,1):
        m.fut((x,.937,sign*.138),(x,.937,sign*.176),.061,.061,BOIS_P,BOIS,22)
        m.fut((x,.937,sign*.177),(x,.937,sign*.183),.022,.022,TERRE,BOIS,12)
    m.taille_douce((-.35,.965,0),(.43,.055,.25),VERT,BOIS,k=0,coupe=.017)
    m.taille_douce((-.333,1.025,-.105),(.366,.09,.037),BOIS_P,BOIS,k=0,coupe=.012)
    m.taille_douce((-.333,1.028,.105),(.366,.095,.037),BOIS_P,BOIS,k=0,coupe=.012)
    m.taille_douce((-.54,1.026,0),(.037,.095,.20),BOIS_P,BOIS,k=1,coupe=.011)
    m.courbe([(-.14,.99,0),(-.035,.967,.01),(.014,.903,.012)],.006,LIN,ÉTOFFE,8,lisser=True)
    # Mini coffre à formes colorées à côté du jouet, matière bois non répétée.
    m.taille_douce((.34,.919,.03),(.39,.085,.29),NOYER,BOIS,k=0,coupe=.018)
    # Cadre monobloc creux, section biseautée, quatre côtés vraiment continus.
    # Pas de coins superposés : anneaux extérieur, feuillure et intérieur.
    c=contour_galbe(.39,.29,exposant=6.,n=32)
    prof=((.960,.94,.93),(.966,1,1),(1.000,1,1),(1.005,.96,.96),(1.005,.84,.80),(.999,.80,.75),(.966,.80,.75),(.960,.84,.80))
    r=[[(.34+x*sx,y,.03+z*sz) for x,z in c] for y,sx,sz in prof]
    for i in range(len(r)):
      a=r[i];b=r[(i+1)%len(r)]
      for j in range(len(c)):
        k=(j+1)%len(c);m.face([a[j],b[j],b[k],a[k]],BOIS_P,BOIS)
    for x,z,col in ((.23,0,OCRE),(.39,-.02,BLEU),(.34,.10,TERRE)):
        m.taille_douce((x,.995,z),(.092,.074,.094),col,BOIS,k=0,coupe=.016)

def repas(m):
    # Repas familial à quatre places, plateau allongé et assiettes de terre émaillée.
    for x in (-.82,.82):
      for z in (-.38,.38):m.taille_douce((x,.42,z),(.145,.84,.145),NOYER,BOIS,k=1,coupe=.024)
      m.taille_douce((x,.68,0),(.155,.14,.83),BOIS_P,BOIS,k=2,coupe=.021)
    m.taille_douce((0,.87,0),(2.05,.18,1.03),BOIS_P,BOIS,k=0,coupe=.043)
    m.taille_douce((0,.977,0),(.36,.034,.89),LIN,ÉTOFFE,k=2,coupe=.017)
    for x in (-.15,.15):couture(m,(x,.998,-.40),(x,.998,.40),TERRE,ÉTOFFE,intervalle=.043,longueur=.017)
    for x in (-.64,.64):
      for z in (-.23,.23):revolution_ouverte(m,[(0,0),(0,.09),(.014,.12),(.036,.16),(.055,.175),(.067,.17),(.055,.153),(.021,.09),(.019,0)],(x,.962,z),BLANC,ÉMAIL,n=36,bande=lambda j:VERT if j==4 else BLANC)
    revolution_ouverte(m,[(0,0),(0,.08),(.038,.14),(.16,.14),(.26,.08),(.29,.09),(.30,.075),(.27,.064),(.17,.115),(.032,.068),(.026,0)],(0,.998,-.22),TERRE,ÉMAIL,n=40)
    m.courbe([(.10,1.23,-.22),(.19,1.23,-.22),(.21,1.13,-.22),(.14,1.08,-.22)],.019,TERRE,ÉMAIL,12,lisser=True)
    m.boule((0,1.048,.20),(.14,.050,.09),"b27a46",PATE,22,10)
    for x in (-.07,0,.07):m.courbe([(x,1.089,.15),(x+.030,1.098,.20),(x+.008,1.087,.25)],.006,"d1a26d",PATE,8)
    for x in (-.32,.32):
      for z in (-.27,.27):
        revolution_ouverte(m,[(0,0),(0,.043),(.022,.065),(.11,.072),(.13,.068),(.14,.062),(.12,.052),(.030,.035),(.018,0)],(x,.962,z),VERT if x*z>0 else BLEU,ÉMAIL,n=32)
    # Écuelles occupées, parts différentes, couverts et linge par place.
    for x in (-.64,.64):
      for z in (-.23,.23):
        m.fut((x+(.215 if x>0 else -.215),.974,z-.075),(x+(.215 if x>0 else -.215),.974,z+.105),.009,.008,NOYER,BOIS,10)
        if x*z>0:
          m.taille_douce((x-.031,.999,z),(.112,.042,.085),BLANC,PATE,k=0,coupe=.010)
        else:
          m.boule((x+.035,.998,z),(.071,.030,.049),'c08d5b',PATE,16,8)
    m.taille_douce((.92,.976,.06),(.122,.026,.13),LIN,ÉTOFFE,k=0,coupe=.009)
    for j in range(2):couture(m,(.87,.992,.025+j*.045),(.97,.992,.025+j*.045),TERRE,ÉTOFFE,intervalle=.034,longueur=.013,rayon=.002)

def bureau_enfant(m):
    for x in (-.54,.54):
      m.taille_douce((x,.42,0),(.12,.84,.59),NOYER,BOIS,k=1,coupe=.020)
      m.taille_douce((x,.84,0),(.15,.13,.64),BOIS_P,BOIS,k=2,coupe=.019)
    m.taille_douce((0,.90,0),(1.28,.15,.71),BOIS_P,BOIS,k=0,coupe=.035)
    # Petit travail familial: mosaïque de formes, grille de matière et couleurs
    # originales, dessiné à la main au plan et non le même motif que l'atelier.
    m.taille_douce((-.18,.986,-.03),(.51,.022,.38),LIN,ÉTOFFE,k=0,coupe=.010)
    for i in range(5):
      for j in range(4):
        x=-.38+i*.10;z=-.16+j*.10
        if (i+j)%3==1:continue
        p=[(x-.036,z-.036),(x+.036,z-.036),(x+.036,z+.036),(x-.036,z+.036)]
        poser_tesselle(m,p,.998,.012,.002,PALETTE[(i*2+j)%len(PALETTE)],ÉMAIL)
    revolution_ouverte(m,[(0,0),(0,.05),(.020,.08),(.15,.075),(.17,.07),(.16,.057),(.03,.036),(.015,0)],(.40,.98,-.10),VERT,ÉMAIL,n=32)
    m.fut((.20,.988,.18),(.39,.99,.04),.012,.013,BOIS_P,BOIS,10)

def ameu(d):
    for a in [("Table919",table_travail,1.85,-2.62,0,0),("Panneau919",galerie_panneau,-7.75,-1.91,0,-pi/2),("Rose919",pupitre_rose,-5.70,-3.95,0,-.08),("Casier919",casier,8.75,-1.55,0,pi/2),("Coupe919",coupe_pierre,6.20,-3.77,0,0),("Mortier919",mortier,9.78,-5.73,0,0),("Banc919",banc,4.2,-1.55,0,pi),
              ("Double919",lit_double,-8.25,-2.50,H,0),("CoffreParents919",coffre_parents,-5.55,-4.74,H,0),("Repas919",repas,0,-2.10,H,0),("Banc919",banc,0,-.82,H,0),("Banc919",banc,0,-3.52,H,pi),("Enfant919",lit_enfant,7.85,-2.50,H,0),("Bureau919",bureau_enfant,6.15,-5.34,H,0),("CoffreEnfant919",coffre_enfant,9.40,-4.93,H,pi/2)]:poser_auto(d,*a)
    # Luminaire focal au médaillon, tons plus froids à la taille et chauds au logement.
    for y,c,poses in ((0,H-.23,[(1.85,-2.62,"ffe1b3",2.0,5.0),(-7.75,-1.91,"f9ecdc",1.55,4.8),(-5.70,-3.95,"f3e8cd",1.4,4.7),(6.20,-3.77,"e3ecdf",1.65,4.6),(9.78,-5.73,"f3e1c4",1.1,4.0)]),(H,H+U-.23,[(-8.25,-2.5,"ffe3bf",1.25,4.2),(0,-2.10,"ffdfaf",1.65,4.8),(7.85,-2.5,"ffe2bc",1.25,4.0),(6.15,-5.34,"e4ecdd",1.3,3.7)])):
      for x,z,ton,energie,rayon in poses:suspension(d,x,z,c-.39,c,taille=.43,teinte=ton,niveau=energie,rayon=rayon,mouvement=.38)
    # Medaillon de sol très bas, uniquement espace galerie sans trajectoire obligatoire.
    m=d.lot("TapisEchantillons919")
    m.taille_douce((-7.70,.016,-3.29),(3.68,.032,2.70),VERT,ÉTOFFE,k=0,coupe=.037)
    for z in (-4.53,-2.05):couture(m,(-9.31,.036,z),(-6.09,.036,z),LIN,ÉTOFFE,intervalle=.061,longueur=.023)
    # Tapis de chambre différenciés : petite bordure tissée, absence de plateaux bloquants.
    m=d.lot('TextilesFamille919')
    for x,z,w,l,ton,c in ((-8.20,-2.14,2.50,2.70,TERRE,LIN),(7.65,-2.05,1.80,2.30,VERT,OCRE)):
      m.taille_douce((x,H+.014,z),(w,.028,l),ton,ÉTOFFE,k=0,coupe=.030)
      for zz in (z-l*.44,z+l*.44):couture(m,(x-w*.44,H+.031,zz),(x+w*.44,H+.031,zz),c,ÉTOFFE,intervalle=.052,longueur=.018)
    # Panneaux originaux de souvenirs, fixés au mur par entretoises, entre les baies.
    # Plan local front −.10, face intérieure −.20 ; dos affleurant à −.20.
    m=d.lot('SouvenirsFamille919')
    for x,kind in ((-7.03,0),(7.03,1)):
      y=H+1.62;z=-.29
      m.taille_douce((x,y,z),(.65,.52,.085),NOYER,BOIS,k=0,coupe=.021)
      for xx in (x-.22,x+.22):m.taille_douce((xx,y,-.217),(.075,.085,.035),NOYER,BOIS,k=0,coupe=.006)
      m.taille_douce((x,y,z-.047),(.53,.40,.012),LIN,ÉTOFFE,k=0,coupe=.006)
      if kind==0:
        # Deux collines stylisées et le souvenir d'une maison: compositions de bois et tesselles.
        for k in range(5):
          xx=x-.20+k*.10; yy=y-.11+.065*sin(k*1.4);m.taille_douce((xx,yy,z-.059),(.087,.084,.013),VERT if k%2 else BLEU,BOIS,k=0,coupe=.012)
        m.taille_douce((x+.12,y+.028,z-.061),(.14,.14,.016),BOIS_P,BOIS,k=0,coupe=.010)
        m.face([(x+.025,y+.09,z-.072),(x+.215,y+.09,z-.072),(x+.12,y+.17,z-.072)],TERRE,BOIS)
      else:
        # Trois formes apprises par l'enfant, coloris différents du jeu de table.
        for k,col in enumerate((OCRE,TERRE,BLEU)):
          xx=x-.16+k*.16;yy=y+.018*sin(k*2);m.disque(xx,yy,z-.064,.046+.010*k,col,BOIS,10,.014)
          m.courbe([(xx-.045,yy-.105,z-.066),(xx,yy-.13,z-.066),(xx+.045,yy-.105,z-.066)],.005,NOYER,BOIS,6,lisser=True)

def macro_depuis_station(d,nom,base,but,fov):
    v=d.plan['vues'][base]
    # Contrat joueur : même station vérifiée, œil à 1.67m du sol. Le détail
    # dépend de la visée/FOV, jamais d'un déplacement dans un meuble.
    d.vue(nom,tuple(v[:3]),but,fov,v[7])
def construire(cle=CLE):
    d=Interieur(ID,"La maison aux tesselles vertes","Porte du mosaïste",SEUIL,DEHORS,ambiance="boutique",recul=2.1)
    d.plan.update(superpose=True,court="Tesselles",largeur_entree=1.40,largeur_sortie=1.40,portee=3.3,accueil=1.75,orientation_accueil=math.atan2(-1.85,.87),regard=math.atan2(-.56,math.hypot(1.85,.87)),eclairage={"fond":"adbdb2","ambiant":"e8d9bf","energie":.28,"brume":"d2dbcf","densite":.0015,"lueur":.33})
    architecture(d);ameu(d)
    entries=[("Mosaïque en cours","entree",0,-1.75,0,(1.85,1.11,-2.62)),("Assemblage","table",.22,-2.62,0,(1.85,1.11,-2.62)),("Panneau dressé","panneau",-6.37,-1.91,0,(-7.75,1.14,-1.91)),("Rosace finie","rose",-5.70,-2.50,0,(-5.70,.99,-3.95)),("Casiers","casier",7.45,-1.55,0,(8.75,1.08,-1.55)),("Taille","coupe",6.20,-2.40,0,(6.20,1.18,-3.77)),("Mortier","mortier",8.40,-5.73,0,(9.78,1.06,-5.73)),("Banc visiteurs","banc",4.65,-2.79,0,(4.2,.72,-1.55)),
             ("Chambre parents","double",-6.92,-2.50,H,(-8.25,H+.9,-2.50)),("Coffre parents","coffre",-5.55,-3.53,H,(-5.55,H+.85,-4.74)),("Repas famille","repas",1.58,-2.10,H,(0,H+1.06,-2.10)),("Banc famille","bancF",1.36,-.82,H,(0,H+.72,-.82)),("Chambre enfant","enfant",6.60,-2.50,H,(7.85,H+.82,-2.50)),("Jeu de formes","bureau",6.15,-4.15,H,(6.15,H+1.02,-5.34)),("Coffre enfant","coffreE",8.16,-4.93,H,(9.40,H+.85,-4.93))]
    chemin(d,entries,VOLS)
    for id,base,but,fov in [("detail_tesselles","table",(1.98,1.11,-2.62),42),("detail_panneau","panneau",(-7.75,1.14,-1.91),55),("detail_rose","rose",(-5.7,.989,-3.95),42),("detail_casier","casier",(8.75,1.12,-1.55),57),("detail_coupe","coupe",(6.20,1.18,-3.77),43),("detail_mortier","mortier",(9.78,1.06,-5.73),45),("detail_banc","banc",(4.2,.72,-1.55),44),("detail_double","double",(-8.25,H+.9,-2.50),45),("detail_coffre","coffre",(-5.55,H+.85,-4.74),44),("detail_repas","repas",(0,H+1.06,-2.10),43),("detail_enfant","enfant",(7.85,H+.82,-2.50),45),("detail_bureau","bureau",(6.15,H+1.02,-5.34),43)]:macro_depuis_station(d,id,base,but,fov)
    macro_depuis_station(d,"detail_souvenir_parents","coffre",(-5.55,H+.935,-4.74),44)
    macro_depuis_station(d,"detail_jouet_enfant","coffreE",(9.40,H+.97,-4.93),44)
    return d

if __name__=="__main__":main()
