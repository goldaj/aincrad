"""L0224 — recette originale non canonique."""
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

# Primitive tressage_artisanal.py SHA256 2d71b44aee62b7c368a08986bf59719175978148b11397377bd3193346d093c2
"""Independent geometric rods for wicker work, no texture-only simulation.
Coordinates X,Y-up,Z in metres. Crossings alternate via explicit envelope.
Not a structural/physics solver; inspect joins, spacing and material in game.
"""
import math as _tr_math

def _tr_sub(a,b):return tuple(x-y for x,y in zip(a,b))
def _tr_add(a,b):return tuple(x+y for x,y in zip(a,b))
def _tr_mul(a,x):return tuple(v*x for v in a)
def _tr_norm(a):
    n=_tr_math.sqrt(sum(x*x for x in a))
    if n<1e-10:raise ValueError('zero direction')
    return _tr_mul(a,1/n)
def _tr_cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])

def tige_tressee(m,points,r,ton,mat,*,reference=(0,1,0),n=8,fermee=False):
    """Tube lissé, section métrique constante ; fermeture sans anneau doublé.

    La référence doit être transverse aux tangentes; en cas de tangence
    parallèle, le domaine est refusé (pas de normale arbitraire).
    """
    if not 6<=n<=32 or not _tr_math.isfinite(r) or r<=0 or len(points)<(3 if fermee else 2):raise ValueError('tige hors domaine')
    if any(not all(_tr_math.isfinite(c) for c in p) or len(p)!=3 for p in points):raise ValueError('coordonnees')
    count=len(points);rings=[];norms=[];lengths=[0.]
    for i,p in enumerate(points):
      prev=points[(i-1)%count] if fermee else points[max(0,i-1)];nxt=points[(i+1)%count] if fermee else points[min(i+1,count-1)]
      axis=_tr_norm(_tr_sub(nxt,prev));a=_tr_norm(_tr_cross(reference,axis));b=_tr_cross(axis,a)
      normals=[_tr_add(_tr_mul(a,_tr_math.cos(_tr_math.tau*j/n)),_tr_mul(b,_tr_math.sin(_tr_math.tau*j/n))) for j in range(n)]
      rings.append([_tr_add(p,_tr_mul(v,r)) for v in normals]);norms.append(normals)
      if i:lengths.append(lengths[-1]+_tr_math.dist(p,points[i-1]))
    end=count if fermee else count-1
    total=lengths[-1]+(_tr_math.dist(points[-1],points[0]) if fermee else 0)
    for i in range(end):
      k=(i+1)%count;s0=lengths[i];s1=lengths[k] if k else total
      for j in range(n):
        q=(j+1)%n;m.face([rings[i][j],rings[i][q],rings[k][q],rings[k][j]],ton,mat,
          uv=[(j/n,s0),((j+1)/n,s0),((j+1)/n,s1),(j/n,s1)],normales=[norms[i][j],norms[i][q],norms[k][q],norms[k][j]])
    if not fermee:
      m.face(list(reversed(rings[0])),ton,mat);m.face(rings[-1],ton,mat)
    return {'rings':count,'faces':end*n+(0 if fermee else 2),'length':total}

def profils_vannerie(profil,y):
    """Profil d'ellipse (hauteur, rayon x, rayon z), linéaire par tronçon."""
    if len(profil)<2 or any(len(p)!=3 or not all(_tr_math.isfinite(c) for c in p) or min(p[1:])<=0 for p in profil) or any(b[0]<=a[0] for a,b in zip(profil,profil[1:])):raise ValueError('profil elliptique hors domaine')
    if not profil[0][0]-1e-10<=y<=profil[-1][0]+1e-10:raise ValueError('hauteur hors profil')
    for a,b in zip(profil,profil[1:]):
      if y<=b[0]+1e-10:
        t=(y-a[0])/(b[0]-a[0]);return (a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t)
    return profil[-1][1:]

def trame_vannerie(profil,nb_montants,nb_rangs,r_montant,r_brins,*,amplitude=None,segments=4):
    """Génère les axes des montants et brins. Le sinus est échantillonné aux
    crossings exacts, alternance de parité entre rangs. Le déplacement
    au centre est radial sur la normale elliptique locale.
    """
    if not 8<=nb_montants<=64 or nb_montants%2 or not 3<=nb_rangs<=40 or not 4<=segments<=12:raise ValueError('rang/montant hors domaine')
    y0,y1=profil[0][0],profil[-1][0];profils_vannerie(profil,y0)
    amp=r_montant+r_brins if amplitude is None else amplitude
    pitch=(y1-y0)/(nb_rangs+1)
    if not (0<r_montant<=.05 and 0<r_brins<=.05 and r_montant+r_brins-1e-10<=amp<=2.0*(r_montant+r_brins) and pitch>=2.02*r_brins):raise ValueError('gabarit tressage incompatible')
    if min(min(p[1:]) for p in profil)<3*amp:raise ValueError('rayon trop court')
    stakes=[];rows=[];step=_tr_math.tau/nb_montants
    for k in range(nb_montants):
      a=step*k;stakes.append([(rx*_tr_math.cos(a),y,rz*_tr_math.sin(a)) for y,rx,rz in profil])
    for j in range(nb_rangs):
      y=y0+(j+1)*pitch;rx,rz=profils_vannerie(profil,y);pts=[]
      for k in range(nb_montants*segments):
        a=(k/(segments*nb_montants))*_tr_math.tau;c,s=_tr_math.cos(a),_tr_math.sin(a);v=_tr_norm((c/rx,0,s/rz));delta=amp*_tr_math.cos(_tr_math.pi*k/segments+j*_tr_math.pi)
        pts.append((rx*c+delta*v[0],y,rz*s+delta*v[2]))
      rows.append(pts)
    return {'montants':stakes,'rangs':rows,'pitch':pitch,'amplitude':amp,'segments':segments}

def poser_vannerie(m,profil,nb_montants,nb_rangs,r_montant,r_brins,palette,mat,*,segments=4):
    q=trame_vannerie(profil,nb_montants,nb_rangs,r_montant,r_brins,segments=segments);tot=0
    for i,s in enumerate(q['montants']):
      a=_tr_math.tau*i/nb_montants;tot+=tige_tressee(m,s,r_montant,palette[i%len(palette)],mat,reference=(_tr_math.cos(a),0,_tr_math.sin(a)),n=8)['faces']
    for j,s in enumerate(q['rangs']):tot+=tige_tressee(m,s,r_brins,palette[(j+1)%len(palette)],mat,n=8,fermee=True)['faces']
    for y,rx,rz in (profil[0],profil[-1]):
      s=[(rx*_tr_math.cos(_tr_math.tau*i/64),y,rz*_tr_math.sin(_tr_math.tau*i/64)) for i in range(64)];tot+=tige_tressee(m,s,1.7*max(r_montant,r_brins),palette[0],mat,n=10,fermee=True)['faces']
    return tot

CLE='l0224';SCENE='L0224';ID=300224;VARIANTE=5
SEUIL=(2389.991001098,3897.539537483);DEHORS=(.792927890,.609315486)
W=11.691315718;D=8.383450192;H=3.983406176;U=3.257361780
SX=1.253357174;SY=.983799994;SZ=1.329862023;DW=2.313697343;DH=2.830392583
CX=-3.768845022;X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=CX-X+.12;XR=CX+X-.12;ZL=BACK+.12;ZR=FRONT-.12
LEVELS=(0,H);VOLS=((-7.90,-1.30,-6.32,1.56),)
NOYER='56432e';MIEL='b18a52';OSIER='c2a565';ROTIN='99743e';PALE='d8bf82';LIN='d7c8aa';SABLE='ad9570';SAUGE='799078';BLEU='58677a';OCRE='b8804c';FERNOIR='53544c';BRONZE='ac8d55';BOIS_FENETRE=SAUGE
TRAME=(OSIER,ROTIN,PALE,MIEL)

def logette5(d):
    # Cotes de la famille Logette5 : 3 baies sur les grands côtés et 2 sur les
    # courts, porte frontale à droite, centre de coque déporté par rapport au seuil.
    for lev,y in enumerate(LEVELS):
      h=H if lev==0 else U;ton=('d8c6a9','dfc9aa')[lev]
      for cote in range(4):
        cols=(-3.007,0,3.007) if cote%2==0 else (-1.566,1.566)
        baies=[]
        for i,u in enumerate(cols):
          if cote==0 and lev==0 and i==2:continue
          sc=SX if cote%2==0 else SZ;wy=2.013*SY if lev==0 else (2.31+3.287)*SY-H
          typ='depoli' if (lev+5+cote+i)%3 else 'clos'
          baies.append(BaieLocale(-u*sc,1.235*sc,wy,1.59*SY,typ,f'Local0224{lev}{cote%2}{typ.title()}',SAUGE))
        if cote==0 and lev==0:baies.append(huis(CX,DW,DH,ferme=True,modele='PorteLocale',couleur=SAUGE))
        ox,oz,largeur,a=((CX,FRONT,2*X,pi),(CX+X,(FRONT+BACK)/2,FRONT-BACK,pi/2),(CX,BACK,2*X,0),(CX-X,(FRONT+BACK)/2,FRONT-BACK,-pi/2))[cote]
        mur(d,ox,oz,largeur,h-.045,y=y,a=a,baies=baies,ton=ton,ep=.19,bois=SAUGE,lambris=.78)

def architecture(d):
    logette5(d)
    sol(d,XL,XR,ZL,ZR,teintes=('b49f83','c6b59b','bda58e'),mat=GRÈS,module=(.66,.47))
    # Large atelier ouvert, cloison haute à droite de la chambre à l'étage.
    sol_avec_tremie(d,VOLS[0],H,('b39975','baac83','ab9979'));vol_et_garde(d,VOLS[0],0,H,NOYER,21)
    mur(d,-4.75,-2.36,4.35,U-.22,y=H,a=pi/2,cloison=True,ep=.18,ton='e0caab',bois=SAUGE,lambris=.70,baies=[huis(.29,1.72,2.18,modele='Chambre')])
    poutres(d,XL,XR,-4.88,ZR,H-.28,fermer=False,ton=NOYER,portee=1.65,aisseliers=True)
    poutres(d,XL,XR,ZL,ZR,H+U-.25,ton=NOYER,portee=1.77,aisseliers=True)

def wicker(m,x,y,z,w,l,h,style=0,handle=True):
    # Quatre profils hétérogènes, base fermée, ouverture et tressage réels.
    profiles=(((0,.58,.67),(.35,.91,.94),(.82,1.,1.),(1,.95,.94)),((0,.63,.62),(.44,.94,.94),(.78,1.,1.),(1,.85,.85)),((0,.70,.70),(.35,.93,.93),(.9,1.,1.),(1,.98,.98)))
    prof=[(.025+a*h,w*.5*b,l*.5*c) for a,b,c in profiles[style%3]]
    count=(16,20,24)[style%3];r=.008 if h<.35 else .010;rr=.007 if h<.35 else .009
    rows=max(3,min(23,int(h/(.020 if style%3==0 else .024 if style%3==1 else .032))))
    with m.repere(x,y,z):
      base=contour_galbe(w*profiles[style%3][0][1]*1.03,l*profiles[style%3][0][2]*1.03,n=48)
      q=coquille_galbee(m,base,[(0,.90,.90),(.018,1,1),(.029,1,1)],MIEL,BOIS,uv_scale=(1.35,1.35),lisser=True)
      fermer_dos(m,q[0],NOYER,BOIS);fermer_dos(m,list(reversed(q[-1])),ROTIN,BOIS)
      poser_vannerie(m,prof,count,rows,r,rr,TRAME[style%len(TRAME):]+TRAME[:style%len(TRAME)],BOIS,segments=4)
      # Anse à deux brins évalués séparément, tiges arrondies non pointues.
      if handle:
        ytop=prof[-1][0];rx=prof[-1][1]*.97
        for k in (-1,1):
          pts=[(rx*cos(pi*i/32),ytop-.018+sin(pi*i/32)*h*.72,k*.020) for i in range(33)]
          tige_tressee(m,pts,.014,OSIER if k>0 else ROTIN,BOIS,reference=(0,0,1),n=10)
        # ligatures brèves autour des pieds d'anse.
        for sign in (-1,1):
          for j in range(3):m.courbe([(sign*rx-.023,ytop-j*.023,-.031),(sign*rx,ytop-j*.023-.013,0),(sign*rx+.023,ytop-j*.023,.031)],.006,PALE,BOIS,8,lisser=True)

def chevalet(m):
    # Présentoir ouvert en corps de noyer, trois niveaux de paniers distincts.
    for x in (-.68,.68):
      m.taille_douce((x,.035,-.08),(.20,.07,.85),NOYER,BOIS,k=0,coupe=.019)
      m.poutre((x,.07,.27),(x*.95,1.82,-.21),.11,NOYER,BOIS)
      m.poutre((x,.07,-.39),(x*.95,1.56,-.21),.09,MIEL,BOIS)
    for y,z in ((.33,.06),(.92,-.06),(1.41,-.19)):
      m.taille_douce((0,y,z),(1.40,.085,.58),MIEL,BOIS,k=0,coupe=.019)
      m.taille_douce((0,y-.045,z-.20),(1.37,.12,.08),NOYER,BOIS,k=1,coupe=.012)
      chevilles_joint(m,[(-.60,y+.043,z),(.60,y+.043,z)],.012,.013,NOYER,BOIS)
    wicker(m,-.37,.374,.07,.57,.45,.28,0,True)
    wicker(m,.35,.374,.07,.59,.39,.21,2,False)
    wicker(m,0,.965,-.06,.80,.48,.28,1,True)
    wicker(m,-.32,1.454,-.19,.46,.32,.18,2,False)
    wicker(m,.31,1.454,-.19,.43,.32,.18,0,False)

def outils_vannerie(m):
    for x in (-.79,.79):
      for z in (-.38,.38):m.taille_douce((x,.41,z),(.14,.82,.14),NOYER,BOIS,k=1,coupe=.025)
      m.taille_douce((x,.26,0),(.16,.14,.83),MIEL,BOIS,k=2,coupe=.019)
    for z in (-.28,.0,.28):
      m.taille_douce((0,.86,z),(1.88,.15,.278),MIEL,BOIS,k=0,coupe=.018)
      chevilles_joint(m,[(-.82,.937,z),(.82,.937,z)],.012,.014,NOYER,BOIS)
    patine_zone(m,(-.5,.937,.07),.64,.42,'997343',BOIS,graine=224,n=31)
    # Un panier entrouvert sur gabarit : brins montants au-dessus des rangs.
    wicker(m,.39,.937,-.04,.63,.47,.23,1,False)
    for i in range(8):
      a=tau*i/8;x=.39+.285*cos(a);z=-.04+.205*sin(a)
      m.courbe([(x,1.18,z),(x+.062*cos(a),1.31,z+.042*sin(a)),(x+.11*cos(a),1.42,z+.075*sin(a))],.007,PALE,BOIS,8,lisser=True)
    # Crochets arrondis, alêne émoussée et règle de hauteur (objets inertes).
    m.fut((-.91,.967,.16),(-.58,.968,.16),.026,.018,NOYER,BOIS,12)
    m.courbe([(-.58,.968,.16),(-.45,.968,.16),(-.37,.98,.11),(-.40,1.01,.06)],.008,FERNOIR,FER,10,lisser=True)
    m.taille_douce((-.47,.963,-.27),(.63,.052,.09),PALE,BOIS,k=0,coupe=.010)
    for i in range(11):m.bloc((-.75+i*.057,.991,-.27),(.004,.004,.039 if i%5==0 else .024),NOYER,BOIS)
    for i in range(7):
      y=.96+i*.018;z=.22+i*.021;m.courbe([(-.56,y,z),(-.28,y+.008,z+.010),(-.04,y-.004,z+.017)],.008,TRAME[i%4],BOIS,8,lisser=True)

def fascines(m):
    # Caisse ajourée avec quatre faisceaux de brins souples de tailles distinctes.
    m.taille_douce((0,.07,0),(1.47,.14,.72),NOYER,BOIS,k=0,coupe=.025)
    for s in (-1,1):
      for z in (-.28,.28):m.taille_douce((s*.66,.27,z),(.09,.54,.09),MIEL,BOIS,k=1,coupe=.015)
      for y in (.22,.40):m.taille_douce((0,y,s*.31),(1.42,.09,.07),MIEL,BOIS,k=2,coupe=.014)
    for k in range(4):
      x=-.49+k*.32;h=1.38+k*.18
      for i in range(14):
        a=tau*i/14;rad=.09 if i else 0;px=x+rad*cos(a);pz=rad*sin(a)
        m.courbe([(px,.14,pz),(px+.030*sin(a),h*.6,pz+.014*cos(a)),(px+.07*sin(a),h+.08*cos(a),pz+.06*cos(a))],.008+((i+k)%3)*.001,TRAME[(i+k)%4],BOIS,8,lisser=True)
      for y in (.51,1.16):
        tige_tressee(m,[(x+.108*cos(tau*i/28),y,.108*sin(tau*i/28)) for i in range(28)],.012,NOYER,ÉTOFFE,n=8,fermee=True)

def claie(m):
    # Natte dressée sur cadre, deux directions de brins réellement alternées.
    for x in (-.51,.51):
      m.taille_douce((x,.07,-.07),(.145,.14,.61),NOYER,BOIS,k=2,coupe=.025)
      m.poutre((x,.05,.10),(x,1.67,-.1),.105,MIEL,BOIS)
    for y in (.31,1.51):m.taille_douce((0,y,.06),(1.08,.12,.16),NOYER,BOIS,k=0,coupe=.021)
    for i in range(19):
      x=-.43+.0478*i;m.courbe([(x,.35,.057),(x,.91,.06),(x,1.45,.057)],.009,OSIER,BOIS,8,lisser=True)
    for j in range(21):
      y=.36+j*.052;p=[]
      for i in range(19*4-3):
        v=i/4;x=-.43+.0478*v;p.append((x,y,.057+.016*cos(pi*v+pi*j)))
      tige_tressee(m,p,.009,TRAME[j%4],BOIS,reference=(0,1,0),n=8)
    for y in (.385,1.41):m.taille_douce((0,y,.06),(.94,.060,.07),NOYER,BOIS,k=0,coupe=.009)

def paniers_au_sol(m):
    wicker(m,-.39,0,-.08,.66,.54,.47,1,True)
    wicker(m,.40,0,.09,.83,.58,.29,2,False)
    # Linge réellement drapé dans le panier large (ne bouche pas l'anse).
    b=textile_drape(m,(.40,.305,.12),.66,.41,LIN,ÉTOFFE,largeur_support=.59,longueur_support=.34,amplitude=.020,chute=.085,nx=16,nz=16,ep=.008,graine=224)
    for bord in (b[1],b[2]):m.courbe(bord,.004,SAUGE,ÉTOFFE,8,lisser=True)

def lit_jour(m):
    # Lit clos bas, pieds tournés et deux montants différents des autres logis.
    for x in (-.72,.72):
      for z in (-.94,.94):
        profil(m,x,0,z,[(0,.075),(.065,.102),(.11,.072),(.38,.063),(.50,.084)],NOYER,BOIS,24)
      m.taille_douce((x,.43,0),(.13,.21,2.03),MIEL,BOIS,k=2,coupe=.025)
    m.taille_douce((0,.54,0),(1.55,.18,2.11),NOYER,BOIS,k=0,coupe=.035)
    m.taille_douce((0,.69,0),(1.48,.21,2.04),LIN,ÉTOFFE,k=2,coupe=.07)
    b=textile_drape(m,(0,.83,.14),1.67,1.47,BLEU,ÉTOFFE,largeur_support=1.48,longueur_support=1.40,chute=.14,amplitude=.019,nx=24,nz=24,ep=.014,graine=1224)
    for bord in (b[1],b[2],b[3]):m.courbe(bord,.006,LIN,ÉTOFFE,8,lisser=True)
    for x in (-.37,.37):
      with m.repere(x,.81,-.70):
        c=contour_galbe(.62,.44,exposant=3.6,n=44);r=coquille_galbee(m,c,[(0,.80,.8),(.025,1,1),(.13,.84,.83),(.17,.55,.49),(.18,.20,.21)],LIN,ÉTOFFE,uv_scale=(1.3,1.3),lisser=True);fermer_dos(m,r[0],LIN,ÉTOFFE);fermer_dos(m,list(reversed(r[-1])),LIN,ÉTOFFE)
    m.taille_douce((0,.99,-.98),(1.57,.54,.13),MIEL,BOIS,k=0,coupe=.032)
    for i in range(12):
      x=-.62+i*.113;m.poutre((x,.82,-.902),(x,1.17,-.902),.021,NOYER,BOIS)
    for i in range(7):
      p=[(-.64+.057*k,.85+i*.045,-.884+.014*cos(pi*k+pi*i)) for k in range(23)];tige_tressee(m,p,.011,PALE,BOIS,reference=(0,1,0),n=8)

def coffre_foyer(m):
    m.taille_douce((0,.37,0),(1.18,.74,.62),MIEL,BOIS,k=0,coupe=.042)
    m.taille_douce((0,.78,0),(1.28,.14,.69),NOYER,BOIS,k=0,coupe=.039)
    for x in (-.45,.45):
      m.taille_douce((x,.34,.32),(.10,.60,.028),BRONZE,LAITON,k=2,coupe=.01)
      for y in (.14,.51):m.boule((x,y,.34),(.017,.017,.011),FERNOIR,FER,10,5)
    m.disque(0,.61,.32,.052,BRONZE,LAITON,18,.021)
    m.bloc((0,.61,.335),(.015,.041,.013),FERNOIR,FER)
    # Panier de rangement bas, couché sur le coffre, anse boisée.
    wicker(m,0,.851,-.04,.67,.42,.15,2,False)
    for i in range(3):
      z=-.12+i*.09;m.taille_douce((0,1.055,z),(.39,.085,.082),BLEU if i==0 else LIN,ÉTOFFE,k=2,coupe=.030)

def table_foyer(m):
    # Plateau ovale sur piétement tréteaux, partage du repas et lecture.
    for x in (-.51,.51):
      for z in (-.35,.35):m.poutre((x,.04,z),(x*.73,.82,z*.75),.11,NOYER,BOIS)
      m.taille_douce((x,.30,0),(.14,.15,.82),MIEL,BOIS,k=2,coupe=.022)
    c=contour_galbe(1.71,1.10,exposant=2.9,n=48);r=coquille_galbee(m,c,[(.82,.86,.86),(.87,1,1),(.95,1,1),(.99,.97,.97)],MIEL,BOIS,uv_scale=(2.8,1.35),lisser=True);fermer_dos(m,r[0],NOYER,BOIS);fermer_dos(m,list(reversed(r[-1])),MIEL,BOIS)
    for x in (-.45,.43):
      revolution_ouverte(m,[(0,0),(0,.065),(.013,.09),(.044,.144),(.07,.135),(.065,.118),(.022,.067),(.017,0)],(x,.99,.08),LIN,ÉMAIL,n=32)
    revolution_ouverte(m,[(0,0),(0,.07),(.031,.115),(.17,.12),(.25,.07),(.29,.084),(.30,.067),(.25,.055),(.15,.10),(.036,.054),(.03,0)],(.03,.99,-.22),OCRE,ÉMAIL,n=40)
    m.courbe([(.12,1.21,-.22),(.19,1.24,-.22),(.24,1.10,-.22),(.14,1.11,-.22)],.021,OCRE,ÉMAIL,12,lisser=True)
    wicker(m,.47,.99,-.27,.38,.26,.08,2,False)
    # Tranche de pain et fruit stylisé; scènes vécues, pas d'animation.
    from maillage import PATE,FRUIT
    with m.repere(.47,1.065,-.27):
      c=contour_galbe(.23,.16,exposant=2.8,n=40);r=coquille_galbee(m,c,[(0,.72,.72),(.025,1,1),(.065,.87,.88),(.103,.52,.57),(.111,.20,.21)],'b58045',PATE,uv_scale=(.25,.25),lisser=True);fermer_dos(m,r[0],'9b653b',PATE);fermer_dos(m,list(reversed(r[-1])),'c9975b',PATE)
    for i in range(3):
      x=.43+i*.038;m.courbe([(x,1.15,-.3),(x+.012,1.174,-.27),(x-.007,1.15,-.24)],.0045,'d9b178',PATE,8,lisser=True)
    for x,z in ((-.37,-.24),(-.49,-.29)):
      m.boule((x,1.055,z),(.067,.067,.067),'9b6b34',FRUIT,24,12);m.fut((x,1.119,z),(x+.01,1.151,z-.004),.006,.005,NOYER,BOIS,8)
    # Repas du soir déjà entamé : deux cuillères, gobelets, morceau de fromage
    # posé réellement dans l'assiette proche, linge plié entre les assiettes.
    for x,z in ((-.49,.27),(.51,.28)):
      with m.repere(x,.994,z):
        m.fut((-.10,.009,0),(.066,.011,.04),.010,.012,NOYER,BOIS,12)
        m.boule((-.10,.014,0),(.045,.012,.030),MIEL,BOIS,20,10)
    for x,z,h in ((-.66,-.02,.13),(.65,-.04,.105)):
      revolution_ouverte(m,[(0,0),(0,.035),(.021,.048),(h-.025,.056),(h,.054),(h,.043),(.027,.030),(.022,0)],(x,.991,z),SAUGE,ÉMAIL,n=32)
    q=[(.36,1.015,.026),(.53,1.015,.042),(.40,1.015,.155)];t=[(x,y+.055,z) for x,y,z in q]
    m.face(q,'c19455',PATE);m.face(list(reversed(t)),'efcf94',PATE)
    for i in range(3):j=(i+1)%3;m.face([q[i],t[i],t[j],q[j]],'d6b077',PATE)
    with m.repere(.003,.992,.22,.21):
      c=contour_galbe(.30,.39,exposant=4.2,n=36);r=coquille_galbee(m,c,[(0,.9,.9),(.018,1,1),(.038,.92,.92)],LIN,ÉTOFFE,uv_scale=(1.3,1.3),lisser=True);fermer_dos(m,r[0],LIN,ÉTOFFE);fermer_dos(m,list(reversed(r[-1])),LIN,ÉTOFFE);filet_surface(m,r[2],.004,SAUGE,ÉTOFFE,hauteur=0)


def siege_tresse(m):
    for x in (-.27,.27):
      for z in (-.24,.24):m.taille_douce((x,.255,z),(.09,.51,.09),NOYER,BOIS,k=1,coupe=.016)
      m.taille_douce((x,.50,0),(.10,.095,.57),MIEL,BOIS,k=2,coupe=.018)
    for z in (-.24,.24):m.taille_douce((0,.50,z),(.61,.10,.08),NOYER,BOIS,k=2,coupe=.016)
    for i in range(13):
      x=-.23+i*.039;m.courbe([(x,.546,-.22),(x,.55,0),(x,.546,.22)],.012,OSIER,BOIS,8,lisser=True)
    for j in range(12):
      z=-.22+j*.04;p=[(-.23+.039*k/4,.546+.021*cos(pi*k/4+pi*j),z) for k in range(49)];tige_tressee(m,p,.010,PALE,BOIS,n=8,reference=(0,0,1))


def siege_atelier(m):
    # Siège de vannier, dossier courbe pour appui du dos; hors série des tabourets de repas.
    for x in (-.26,.26):
      for z in (-.23,.23):m.taille_douce((x,.27,z),(.096,.54,.091),NOYER,BOIS,k=1,coupe=.019)
      m.poutre((x,.47,.23),(x,1.13,.27),.075,MIEL,BOIS)
      m.taille_douce((x,.53,0),(.09,.10,.37),NOYER,BOIS,k=2,coupe=.014)
    for z in (-.23,.23):m.taille_douce((0,.53,z),(.62,.10,.08),MIEL,BOIS,k=2,coupe=.017)
    for x in (-.26,.26):
      for z in (-.23,.23):chevilles_joint(m,[(x,.582,z)],.011,.010,NOYER,BOIS)
    m.courbe([(-.27,1.13,.27),(0,1.19,.28),(.27,1.13,.27)],.048,NOYER,BOIS,16,lisser=True)
    for i in range(8):
      x=-.22+i*.063;m.poutre((x,.58,.23),(x,1.10,.26),.023,MIEL,BOIS)
    for j in range(9):m.courbe([(-.22+.031*k,.69+j*.04,.26+.014*cos(pi*k/2+pi*j)) for k in range(15)],.009,OSIER,BOIS,8,lisser=True)
    # Assise garnie de léger coussin en fibre, deux coutures, ton différent des sièges repas.
    with m.repere(0,.582,0):
      c=contour_galbe(.53,.44,exposant=3.8,n=40);r=coquille_galbee(m,c,[(0,.9,.9),(.029,1,1),(.081,.93,.92),(.095,.80,.80)],SAUGE,ÉTOFFE,uv_scale=(1.3,1.3),lisser=True);fermer_dos(m,r[0],SAUGE,ÉTOFFE);fermer_dos(m,list(reversed(r[-1])),SAUGE,ÉTOFFE);filet_surface(m,r[2],.004,LIN,ÉTOFFE,hauteur=0)

def table_appoint(m):
    # Petite desserte de chambre, piétement trapèze, tiroir et panier d'usage.
    for x in (-.24,.24):
      for z in (-.20,.20):m.poutre((x,.035,z),(x*.81,.60,z*.83),.09,NOYER,BOIS)
    m.taille_douce((0,.60,0),(.62,.17,.51),MIEL,BOIS,k=1,coupe=.026)
    m.taille_douce((0,.72,0),(.68,.085,.57),NOYER,BOIS,k=0,coupe=.022)
    m.taille_douce((0,.60,.267),(.51,.111,.022),MIEL,BOIS,k=0,coupe=.012)
    m.courbe([(-.11,.61,.284),(-.07,.59,.32),(.07,.59,.32),(.11,.61,.284)],.013,BRONZE,LAITON,10,lisser=True)
    wicker(m,-.08,.764,-.03,.39,.33,.13,2,False)
    m.taille_douce((-.08,.920,-.03),(.28,.071,.21),LIN,ÉTOFFE,k=2,coupe=.028)
    revolution_ouverte(m,[(0,0),(0,.035),(.020,.055),(.12,.063),(.14,.060),(.136,.05),(.027,.03),(.020,0)],(.23,.764,.13),SAUGE,ÉMAIL,n=32)
    # Une petite boîte à ouvrage en bois à côté du linge.
    m.taille_douce((.20,.79,-.19),(.17,.05,.22),MIEL,BOIS,k=1,coupe=.012)
    for j in range(3):m.courbe([(.14,.82,-.24+j*.05),(.25,.82,-.24+j*.05)],.0035,NOYER,BOIS,8)

def ameu(d):
    for a in [('Chevalet224',chevalet,-2.30,-1.79,0,-pi/2),('Outils224',outils_vannerie,-4.63,-3.66,0,-pi/2),('Fascines224',fascines,-8.44,-3.90,0,-pi/2),('Claie224',claie,.66,-4.3,0,pi/2),('Paniers224',paniers_au_sol,-7.42,-1.43,0,0),('SiegeAtelier224',siege_atelier,-4.15,-1.15,0,0),('Lit224',lit_jour,-7.12,-2.85,H,0),('Coffre224',coffre_foyer,-8.48,-1.36,H,-pi/2),('Appoint224',table_appoint,-8.48,-4.57,H,0),('Table224',table_foyer,-1.68,-3.17,H,0),('Siege224',siege_tresse,-1.74,-1.97,H,0),('Siege224',siege_tresse,-1.74,-4.41,H,pi)]:poser_auto(d,*a)
    for y,c,poses in [(0,H-.23,[(-2.3,-1.79,'ffe0a7',1.8,4.5),(-4.63,-3.66,'f0dfc0',1.9,5.0),(-7.42,-1.43,'e6d7b6',1.25,4.2),(.66,-4.3,'f3deb1',1.3,4.6)]),(H,H+U-.23,[(-7.12,-2.85,'ffd5a7',1.35,4.3),(-1.68,-3.17,'ffe1b6',1.42,4.6)])]:
      for x,z,ton,energie,rayon in poses:suspension(d,x,z,c-.39,c,taille=.43,teinte=ton,niveau=energie,rayon=rayon,mouvement=.38)

    # Échantillons de tressage des nattes exposés sur flanc fermé de l'escalier.
    m=d.lot('NattesFlanc224')
    for x,y,w,h in ((-3.70,.79,.78,.85),(-1.86,1.18,.87,1.18)):
      z=-5.557;m.taille_douce((x,y,z),(w,h,.035),NOYER,BOIS,k=0,coupe=.018)
      for i in range(16):
        xx=x-w*.40+i*w*.8/15;m.courbe([(xx,y-h*.39,z+.019),(xx,y,z+.022),(xx,y+h*.39,z+.019)],.008,OSIER,BOIS,8,lisser=True)
      for j in range(26):
        yy=y-h*.39+j*h*.78/25;pts=[(x-w*.4+k*w*.8/60,yy,z+.022+.015*cos(pi*k/4+pi*j)) for k in range(61)]
        tige_tressee(m,pts,.0075,SAUGE if j%9 in (0,1) else TRAME[j%4],BOIS,reference=(0,1,0),n=8)
      for yy in (y-h*.43,y+h*.43):m.poutre((x-w*.42,yy,z+.026),(x+w*.42,yy,z+.026),.025,MIEL,BOIS)
    # Nattes épaisses dans le logement, motifs rayés non copiés du flanc.
    m=d.lot('NattesFoyer224')
    for x,z,w,l,ton in ((-7.03,-1.42,2.25,.84,SAUGE),(-1.68,-3.19,2.27,1.72,SABLE)):
      m.taille_douce((x,H+.013,z),(w,.026,l),ton,ÉTOFFE,k=0,coupe=.031)
      for j in range(9):
        xx=x-w*.40+j*w*.1
        m.bloc((xx,H+.028,z),(max(.016,.043 if j%4==0 else .021),.004,l-.08),LIN if j%2 else BLEU,ÉTOFFE)
      for zz in (z-l/2+.055,z+l/2-.055):couture(m,(x-w/2+.08,H+.035,zz),(x+w/2-.08,H+.035,zz),NOYER,ÉTOFFE,intervalle=.047,longueur=.016)

def macro_depuis_station(d,nom,base,but,fov):
    v=d.plan['vues'][base];d.vue(nom,tuple(v[:3]),but,fov,v[7])

def construire(cle=CLE):
    d=Interieur(ID,'La logette aux brins de saule','Porte de la vannerie',SEUIL,DEHORS,ambiance='boutique',recul=1.74)
    x,z=0,-1.55;target=(-2.3,1.02,-1.79)
    d.plan.update(superpose=True,court='Saule',largeur_entree=1.37,largeur_sortie=1.37,portee=3.1,accueil=abs(z),orientation_accueil=math.atan2(-(target[0]-x),-(target[2]-z)),regard=math.atan2(target[1]-1.67,math.hypot(target[0]-x,target[2]-z)),eclairage={'fond':'b2bbaa','ambiant':'e5d5ba','energie':.28,'brume':'c4c6b5','densite':.0017,'lueur':.34})
    architecture(d);ameu(d)
    entries=[('Vannerie','entree',x,z,0,target),('Présentoir','presentoir',-.83,-1.79,0,(-2.30,1.15,-1.79)),('Travail en cours','outils',-2.95,-3.66,0,(-4.6260562,1.1512207,-3.7804304)),('Fascines','fascines',-7.03,-3.90,0,(-8.4366901,1.0315024,-3.793963)),('Paniers à linge','paniers',-5.91,-1.43,0,(-7.42,.55,-1.43)),('Claie de voyage','claie',-.83,-4.30,0,(.66,.91,-4.30)),('Siège tressé','siege',-3.68,-2.08,0,(-4.15,.54,-1.15)),('Repas foyer','table',-.15,-3.17,H,(-1.68,H+1.10,-3.17)),('Lit','lit',-5.79,-2.85,H,(-7.12,H+.86,-2.85)),('Coffre à linge','coffre',-6.64,-.97,H,(-8.48,H+.93,-1.36))]
    chemin(d,entries,VOLS)
    for nom,base,t,fov in [('detail_brins','presentoir',(-2.30,1.13,-1.79),47),('detail_pose','outils',(-4.6284105,1.1005393,-3.5828455),44),('detail_fascines','fascines',(-8.4384552,1.0307012,-3.8275369),47),('detail_panier','paniers',(-7.42,.55,-1.43),44),('detail_claie','claie',(.66,.91,-4.30),51),('detail_siege','siege',(-4.15,.54,-1.15),45),('detail_table','table',(-1.68,H+1.10,-3.17),45),('detail_lit','lit',(-7.12,H+.86,-2.85),48)]:macro_depuis_station(d,nom,base,t,fov)
    d.vue('detail_nattes',(-1.86,1.67,-4.40),(-1.86,1.18,-5.535),52,0)
    d.vue('detail_appoint',(-7.12,H+1.67,-4.57),(-8.48,H+.77,-4.57),51,1)
    d.vue('detail_coffre',(-6.72,H+1.67,-.52),(-8.48,H+.67,-1.36),55,1)
    d.vue('detail_siege_repas',(-.15,H+1.67,-1.97),(-1.74,H+.54,-1.97),51,1)
    return d

if __name__=="__main__":main()
