"""E00651 — recette originale non canonique."""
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

# Primitives finition_artisanale SHA256 43495f5bd5e04effdabc0122ec0b3603c78304d738875475af889ba2d3be29b9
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

CLE="e00651";SCENE="E00651";ID=100651;VARIANTE=8
SEUIL=(1953.531908569,1442.128171387);DEHORS=(-.481753672,.876306681)
W=12.692622709;D=8.668689668;H=4.436406189;U=3.603348981
SX=.762777807;SY=1.158633113;SZ=.846551725;DW=1.723877844;DH=3.176971996
X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=-X+.12;XR=X-.12;ZL=BACK+.12;ZR=FRONT-.12
LEVELS=(0,H);VOLS=((-3.9,3.55,-6.83,1.56),)
NOYER="66452c";CHENE="986c40";ERABLE="d1ac6d";LIN="d9c9ae";BRONZE="a87d45";ACIER="727a7a";VERT="596c5c";BOIS_FENETRE=VERT;GRAV="6e4c32";CIEL="7e9990";IVOIRE="e8d9b8";CERISE="ac6c48";ENCRE="424c4c";BORDEAUX="844f48"
from maillage import PATE, FRUIT
MATERIAUX_BOIS=(2.8,1.35)
def architecture(d):
    enveloppe(d,("ddd0ac","e4d7b6"),VERT)
    sol(d,XL,XR,-3.9,ZR,teintes=("c2ad8a","b8a382","d0bd9b"),mat=GRÈS,module=(.48,.44))
    sol(d,XL,XR,ZL,-3.9,teintes=("9c7854","a9835e","b2946a"),module=(1.34,.19))
    # Salle d'exposition au seuil, atelier en biais, sans traverser l'étal.
    mur(d,2.0,-4.75,2.85,H-.25,a=pi/2,cloison=True,ep=.19,ton="d9c8a9",bois=VERT,lambris=.98,
      baies=[huis(.13,1.58,2.45,modele="Atelier")])
    sol_avec_tremie(d,VOLS[0],H,("c9ad84","bc9d76","caa77c"));vol_et_garde(d,VOLS[0],0,H,NOYER,23)
    # Haut : coin privé en façade et bureau de dessins, alcôve couche à gauche.
    mur(d,-1.7,-2.62,4.69,U-.25,y=H,a=pi/2,cloison=True,ep=.18,ton="e3d4b8",bois=VERT,lambris=.78,
      baies=[huis(.32,1.65,2.25,modele="Chambre")])
    poutres(d,XL,XR,-5.7,ZR,H-.28,fermer=False,ton=NOYER,portee=1.57,aisseliers=True)
    poutres(d,XL,XR,ZL,ZR,H+U-.25,ton=NOYER,portee=1.63,aisseliers=True)

def instrument(m,w,l,e,poire,taille,seed,cordes,vernis,*,fini=True):
    # Corps creux galbé; segmentation et filet de luxe calculés sur vrai contour.
    c=contour_galbe(w,l,poire=poire,taille=taille,n=64)
    ring=coquille_galbee(m,c,[(0,.40,.55),(e*.11,.66,.77),(e*.28,.87,.91),(e*.57,.97,.98),(e*.82,1,1),(e,.998,.998)],vernis,BOIS,
       bandes=lambda i,j: [vernis,CHENE,NOYER,ERABLE][(i//8+seed)%4] if j<4 else vernis,uv_scale=MATERIAUX_BOIS,lisser=True)
    fermer_dos(m,ring[0],NOYER,BOIS,uv_scale=MATERIAUX_BOIS)
    centre=(0,-l*.13);h=table_ajouree(m,ring[-1],centre,w*.125,ERABLE,BOIS,segments_intermediaires=4,uv_scale=MATERIAUX_BOIS,
       bande=lambda i,j: ERABLE if j>0 else "c2a06a")
    # Filets concentriques autour du bord et de l'ouïe; vrai vide laissé au centre.
    filet_surface(m,ring[-1],.0025,NOYER,BOIS)
    filet_surface(m,[(x*.965,y+.0003,z*.965) for x,y,z in ring[-1]],.0018,IVOIRE,BOIS)
    filet_surface(m,h,.0020,NOYER,BOIS)
    rosette=[(centre[0]+(x-centre[0])*1.14,y+.0009,centre[1]+(z-centre[1])*1.14) for x,y,z in h]
    filet_surface(m,rosette,.0015,BRONZE,LAITON)
    # Marqueterie radiale originale, légèrement affleurante autour de l'ouïe.
    for i in range(24):
      a=i*tau/24;b=a+tau/24*.82;r1=w*.147;r2=w*.181;cx,cz=centre
      pts=[(cx+r1*cos(a),e+.0017,cz+r1*sin(a)),(cx+r1*cos(b),e+.0017,cz+r1*sin(b)),(cx+r2*cos(b),e+.0017,cz+r2*sin(b)),(cx+r2*cos(a),e+.0017,cz+r2*sin(a))]
      m.face(pts,NOYER if i%2 else CERISE,BOIS,uv=[(x/2.8,z/1.35) for x,y,z in pts])
    # Traces d'encollage, chevillage visible et symétrie du joint du manche.
    neck=.42*l/.56;z0=-l*.46;zn=z0-neck
    m.taille_douce((0,e-.013,(z0+zn)/2),(.065,e*.60,neck),NOYER,BOIS,k=2,coupe=.012)
    m.taille_douce((0,e+.013,(z0+zn)/2),(.058,.018,neck),ENCRE,BOIS,k=2,coupe=.005)
    m.fut((0,e+.002,z0-.023),(0,e+.009,z0+.055),.026,.037,NOYER,BOIS,24)
    m.taille_douce((0,e+.020,z0+.020),(.062,.020,.071),ENCRE,BOIS,k=2,coupe=.009)
    m.taille_douce((0,e+.015,zn-.015),(.082,.045,.089),ERABLE,BOIS,k=2,coupe=.009)
    for i in range(10):
       q=zn+neck*.085+neck*.86*(i/10)**.81
       m.courbe([(-.028,e+.024,q),(0,e+.026,q+.0008),(.028,e+.024,q)],.0019,BRONZE,LAITON,8)
    # Chevalet à deux pieds, arête et têtes de chevilles réellement en volume.
    zb=l*.24
    for x in (-.049,.049):m.taille_douce((x,e+.007,zb),(.034,.014,.025),NOYER,BOIS,coupe=.004)
    m.taille_douce((0,e+.025,zb),(.139,.033,.027),NOYER,BOIS,k=0,coupe=.006)
    m.poutre((-.07,e+.040,zb),(.07,e+.040,zb),.007,IVOIRE,BOIS)
    chevilles_joint(m,[(-.043,e+.014,z0+.016),(.043,e+.014,z0+.016)],.006,.010,ERABLE,BOIS)
    for j in range(cordes):
      x=(j-(cordes-1)/2)*.010;zz=zn-.022-abs(j-(cordes-1)/2)*.012
      if fini:
        m.courbe([(x,e+.038,zb),(x*.78,e+.029,0),(x*.70,e+.028,zn),(x*.70,e+.020,zz)],.00085+j*.00008,LIN,ÉTOFFE,6)
      sign=1 if j%2 else -1;py=e+.017;px=sign*.045
      m.fut((0,py,zz),(px,py,zz),.007,.005,BRONZE,LAITON,12)
      m.taille_douce((px,py,zz),(.015,.023,.025),NOYER,BOIS,coupe=.005)
    if not fini:
      # Corde en attente et copeaux, ni morceau musical ni simulation sonore.
      m.courbe([(.08,e+.018,zb),(.13,e+.034,zb+.035),(.15,e+.03,zb+.09),(.22,e+.02,zb+.10)],.0016,LIN,ÉTOFFE,8)

def plane(m,x,y,z):
    with m.repere(x,y,z):
      m.taille_douce((0,.026,0),(.30,.052,.11),NOYER,BOIS,k=0,coupe=.014)
      m.taille_douce((0,.063,-.004),(.18,.029,.08),ACIER,FER,k=0,coupe=.006)
      m.courbe([(-.08,.06,0),(-.07,.15,0),(.04,.16,0),(.08,.08,0)],.034,CHENE,BOIS,14,lisser=True)
      m.face([(-.018,.057,-.039),(.04,.057,-.039),(.069,.092,-.039),(-.018,.092,-.039)],ACIER,FER)
      chevilles_joint(m,[(-.11,.056,0),(.11,.056,0)],.008,.009,BRONZE,LAITON)
def ciseau(m,x,y,z,a):
    with m.repere(x,y,z,a):
      m.fut((-.18,.023,0),(-.06,.023,0),.021,.028,CHENE,BOIS,16)
      m.fut((-.18,.023,0),(-.165,.023,0),.023,.023,BRONZE,LAITON,12)
      m.fut((-.06,.023,0),(.02,.023,0),.026,.018,BRONZE,LAITON,12)
      m.taille_douce((.10,.022,0),(.20,.013,.047),ACIER,FER,k=0,coupe=.005)
      m.taille_douce((.19,.018,0),(.033,.007,.047),"b0b3ac",FER,k=0,coupe=.002)
def copeau(m,x,y,z,a,seed):
    rng=_fin_random.Random(seed);large=rng.uniform(.012,.029);r=rng.uniform(.018,.035)
    with m.repere(x,y,z,a):
      rings=[[(r*cos(t),r*sin(t)+r,z0) for z0 in (-large/2,large/2)] for t in (tau*i/20 for i in range(16))]
      for p,q in zip(rings,rings[1:]):m.face([p[0],q[0],q[1],p[1]],ERABLE,BOIS)

def etabli(m):
    # Tréteaux robustes, jambes biseautées, traverses mortaisées et clavettes.
    for x in (-.83,.83):
      for z in (-.38,.38):
        m.taille_douce((x,.43,z),(.15,.86,.15),NOYER,BOIS,k=1,coupe=.025)
        for yy in (.18,.69):m.taille_douce((x,yy,z),(.184,.07,.184),CHENE,BOIS,k=1,coupe=.012)
      m.taille_douce((x,.27,0),(.13,.15,.76),CHENE,BOIS,k=2,coupe=.018)
      m.taille_douce((x,.69,0),(.17,.14,.82),CHENE,BOIS,k=2,coupe=.022)
    m.taille_douce((0,.27,0),(1.72,.15,.13),NOYER,BOIS,k=0,coupe=.019)
    # Quatre planches distinctes; joint affleurant et arête arrondie.
    for j in range(4):
      z=(j-1.5)*.255
      m.taille_douce((0,.955,z),(2.14,.18,.251),[CHENE,"9f7546","a27b4c",CHENE][j],BOIS,k=0,coupe=.024)
      chevilles_joint(m,[(-.89,1.045,z),(.89,1.045,z)],.013,.018,NOYER,BOIS)
    # Étau en bois à vis, poignée brunie, pièce d'appoint.
    m.taille_douce((-.72,.84,.59),(.52,.25,.16),NOYER,BOIS,k=0,coupe=.022)
    m.taille_douce((-.72,.87,.72),(.53,.19,.12),CHENE,BOIS,k=0,coupe=.018)
    m.fut((-.72,.85,.77),(-.72,.85,.88),.035,.035,ACIER,FER,16)
    m.courbe([(-.92,.85,.88),(-.72,.85,.88),(-.52,.85,.88)],.015,ACIER,FER,10,lisser=True)
    for x in (-.94,-.50):m.boule((x,.85,.88),(.035,.035,.035),NOYER,BOIS,12,7)
    patine_zone(m,(-.31,1.045,-.08),.80,.51,"977045",BOIS,graine=651,n=28)
    with m.repere(.24,1.047,-.06,.10):instrument(m,.38,.53,.105,.28,.09,1,6,CERISE,fini=False)
    plane(m,-.62,1.047,-.30)
    for j in range(3):ciseau(m,-.58+j*.09,1.047,.18+j*.05,.25+j*.09)
    for i in range(8):copeau(m,-.36+.07*i,1.048,-.13+.028*sin(i*1.1),i*.44,651+i)
    # Linge tombant du bord, réelle ondulation et plis, zone de travail usée.
    def drap(i,j):
      x=-.94+i*.052;z=.39+j*.048
      y=1.064+.010*cos(i*1.48)-max(0.,z-.512)*.78
      return (x,y,z)
    for i in range(8):
      for j in range(7):m.face([drap(i,j),drap(i,j+1),drap(i+1,j+1),drap(i+1,j)],LIN,ÉTOFFE,uv=[(i*.052/1.3,j*.048/1.3),(i*.052/1.3,(j+1)*.048/1.3),((i+1)*.052/1.3,(j+1)*.048/1.3),((i+1)*.052/1.3,j*.048/1.3)])
    for i in (0,8):m.courbe([drap(i,j) for j in range(8)],.005,BORDEAUX,ÉTOFFE,8,lisser=True)

def vitrine_luth(m):
    # Présentation en inclinaison douce simulée par deux coussins de hauteurs
    # différentes; géométrie instrument distincte entièrement terminée.
    for x in (-.65,.65):
      for z in (-.32,.32):
        profil(m,x,.014,z,[(0,.073),(.055,.105),(.115,.069),(.27,.055),(.43,.076),(.59,.064),(.65,.097)],NOYER,BOIS,24)
        chevilles_joint(m,[(x,.645,z)],.011,.016,ERABLE,BOIS)
      m.taille_douce((x,.62,0),(.15,.16,.78),CHENE,BOIS,k=2,coupe=.023)
    for z in (-.31,.31):m.taille_douce((0,.63,z),(1.36,.135,.12),NOYER,BOIS,k=0,coupe=.024)
    m.taille_douce((0,.69,0),(1.58,.17,.89),NOYER,BOIS,k=0,coupe=.035)
    m.taille_douce((0,.80,0),(1.45,.065,.75),VERT,ÉTOFFE,k=0,coupe=.026)
    for z in (-.345,.345):couture(m,(-.67,.8376,z),(.67,.8376,z),LIN,ÉTOFFE,intervalle=.044,longueur=.016,rayon=.0017)
    with m.repere(-.25,.838,.05):
      c=contour_galbe(.52,.46,poire=.02,taille=0,n=48)
      r=coquille_galbee(m,c,[(0,.75,.80),(.028,1,1),(.083,.96,.96),(.123,.80,.83)],BORDEAUX,ÉTOFFE,uv_scale=(1.3,1.3),lisser=True)
      fermer_dos(m,r[0],BORDEAUX,ÉTOFFE,uv_scale=(1.3,1.3));fermer_dos(m,list(reversed(r[-1])),BORDEAUX,ÉTOFFE,uv_scale=(1.3,1.3))
      filet_surface(m,r[1],.0045,LIN,ÉTOFFE,hauteur=0,segments=8)
    with m.repere(-.20,.962,-.03,-.74):instrument(m,.33,.46,.085,.12,.26,3,4,NOYER,fini=True)
    with m.repere(.43,.837,-.12,.15):
      # Petits accessoires groupés, étui de corde et deux plectres.
      m.taille_douce((0,.046,0),(.23,.092,.38),CHENE,BOIS,k=2,coupe=.033)
      m.taille_douce((0,.105,0),(.21,.03,.35),LIN,ÉTOFFE,k=2,coupe=.017)
      m.courbe([(.05,.13,-.11),(-.04,.138,-.10),(-.06,.132,.025),(.04,.13,.09),(.07,.135,-.02)],.004,ENCRE,ÉTOFFE,10)
      for z in (-.11,.10):m.face([(-.035,.127,z),(.035,.127,z+.015),(0,.127,z+.085)],IVOIRE,BOIS)

class VerticalLot:
    """Adaptation de repère local orthonormal: hauteur du manche vers +y."""
    def __init__(self,m):self.m=m
    @staticmethod
    def v(p):x,y,z=p;return (x,-z,y)
    def face(self,points,*a,**kw):
      if kw.get('normales'):kw['normales']=[self.v(v) for v in kw['normales']]
      return self.m.face([self.v(p) for p in points],*a,**kw)
    def courbe(self,points,*a,**kw):return self.m.courbe([self.v(p) for p in points],*a,**kw)
    def fut(self,a,b,*args,**kw):return self.m.fut(self.v(a),self.v(b),*args,**kw)
    def poutre(self,a,b,*args,**kw):return self.m.poutre(self.v(a),self.v(b),*args,**kw)
    def taille_douce(self,p,taille,col,mat,**kw):
      from mathutils import Vector
      kw['axes']=[Vector(self.v(v)) for v in ((1,0,0),(0,1,0),(0,0,1))]
      return self.m.taille_douce(self.v(p),taille,col,mat,**kw)

def support_luth(m):
    # Porte-instrument élancé, montants galbés, traverses et fond ajouré.
    for x in (-.52,.52):
      m.taille_douce((x,.07,0),(.18,.14,.68),NOYER,BOIS,k=2,coupe=.03)
      m.courbe([(x,.14,-.12),(x*.95,.52,-.13),(x*.84,1.16,-.12),(x*.79,1.76,-.10)],.064,CHENE,BOIS,14,lisser=True)
      m.courbe([(x,.16,.22),(x*.90,.42,.12),(x*.83,.77,-.06)],.048,NOYER,BOIS,12,lisser=True)
      profil(m,x*.79,1.76,-.1,[(0,.07),(.06,.085),(.125,.05)],BRONZE,LAITON,18)
    m.taille_douce((0,.46,.05),(1.06,.12,.44),NOYER,BOIS,k=0,coupe=.022)
    m.taille_douce((0,.55,.09),(.63,.09,.38),BORDEAUX,ÉTOFFE,k=0,coupe=.042)
    m.taille_douce((0,1.54,-.11),(.91,.13,.12),NOYER,BOIS,k=0,coupe=.024)
    for x in (-.20,.20):m.courbe([(x,1.18,-.08),(x*.45,1.18,.14),(x*.25,1.22,.18)],.025,BRONZE,LAITON,10,lisser=True)
    # Dos repose sur le support; manche levé vers la traverse, caisse entière.
    with m.repere(0,.865,.02):instrument(VerticalLot(m),.37,.54,.11,.34,.06,0,6,"ab7347",fini=True)
    for x in (-.38,.38):chevilles_joint(m,[(x,.524,.09)],.010,.012,ERABLE,BOIS)

def etagere(m):
    # Cadres à tenons et tablettes réellement épaisses, morceaux courbés de bois,
    # formes de cintrage et petits pots de colle. Pas mobilier recoloré.
    for x in (-.69,.69):
      m.taille_douce((x,1.08,-.13),(.15,2.16,.60),NOYER,BOIS,k=1,coupe=.026)
      for y in (.22,.88,1.50,2.02):m.taille_douce((x,y,-.15),(.184,.15,.63),CHENE,BOIS,k=2,coupe=.018)
    for y in (.22,.88,1.50,2.02):
      m.taille_douce((0,y,-.13),(1.49,.12,.60),CHENE,BOIS,k=0,coupe=.020)
      m.taille_douce((0,y+.045,.19),(1.51,.075,.08),NOYER,BOIS,k=0,coupe=.014)
    # Formes épaisses, rayons variés et pièces de travail réellement posées.
    for j,(xx,w,l,rot) in enumerate(((-.43,.30,.40,-.11),(0,.31,.34,.07),(.43,.28,.47,.12))):
      with m.repere(xx,.29,-.10,rot):
        c=contour_galbe(w,l,poire=.23+j*.06,taille=.11,n=32)
        q=coquille_galbee(m,c,[(0,.94,.94),(.025,1,1),(.075,.98,.98)],ERABLE,BOIS,uv_scale=(2.8,1.35),lisser=True)
        fermer_dos(m,q[0],NOYER,BOIS);fermer_dos(m,list(reversed(q[-1])),CHENE,BOIS)
        filet_surface(m,q[-1],.005,NOYER,BOIS)
        for gx in (-.06,.06):m.boule((gx,.079,.03),(.012,.009,.012),BRONZE,LAITON,10,5)
    for i,(x,rx,ry,z) in enumerate(((-.49,.14,.21,-.15),(-.12,.10,.15,-.06),(.17,.14,.24,-.15),(.47,.105,.17,-.04))):
      pts=[(x+rx*cos(pi*j/28),.946+ry*sin(pi*j/28),z) for j in range(29)]
      m.courbe(pts,.017,ERABLE if i%2 else CHENE,BOIS,12,lisser=True)
      m.taille_douce((x,.956,z),(.20,.026,.13),NOYER,BOIS,k=0,coupe=.008)
      m.fut((x,.973,z-.06),(x,.973,z+.06),.010,.010,BRONZE,LAITON,10)
    # Trois récipients aux usages distincts : bol de colle avec pinceau,
    # pot à vernis fermé et bouteille mince à stopper. Les creux sont réels.
    revolution_ouverte(m,[(0,0),(0,.068),(.019,.10),(.10,.125),(.145,.115),(.15,.102),(.11,.087),(.025,.050),(.021,0)],(-.46,1.56,-.08),CIEL,ÉMAIL,n=40)
    m.boule((-.46,1.615,-.08),(.055,.014,.055),'9f7650',ÉMAIL,26,12)
    m.courbe([(-.48,1.62,-.09),(-.41,1.72,-.06),(-.33,1.86,-.02)],.010,ERABLE,BOIS,10,lisser=True)
    revolution_ouverte(m,[(0,0),(0,.07),(.028,.115),(.14,.12),(.23,.077),(.25,.067),(.25,.054),(.16,.092),(.025,.055),(.019,0)],(0,1.56,-.10),BORDEAUX,ÉMAIL,n=36)
    profil(m,0,1.81,-.10,[(0,.076),(.023,.077),(.042,.051),(.059,.025),(.075,.018)],NOYER,BOIS,24)
    revolution_ouverte(m,[(0,0),(0,.054),(.018,.083),(.18,.086),(.24,.044),(.36,.040),(.37,.034),(.34,.027),(.19,.035),(.028,.038),(.021,0)],(.45,1.56,-.08),ERABLE,ÉMAIL,n=36,bande=lambda j:CIEL if j==3 else ERABLE)
    m.fut((.45,1.93,-.08),(.45,1.965,-.08),.035,.030,NOYER,BOIS,16)

def coffre_etui(m):
    # Coffre de transport long, ferrures, charnières et fermeture individualisées.
    m.taille_douce((0,.335,0),(1.46,.67,.67),NOYER,BOIS,k=0,coupe=.064)
    m.taille_douce((0,.685,0),(1.54,.08,.72),CHENE,BOIS,k=0,coupe=.030)
    m.taille_douce((0,.754,0),(1.49,.105,.68),BORDEAUX,ÉTOFFE,k=0,coupe=.049)
    for x in (-.54,.54):
      m.taille_douce((x,.40,.343),(.085,.60,.041),BRONZE,LAITON,k=1,coupe=.012)
      m.taille_douce((x,.829,0),(.086,.045,.67),BRONZE,LAITON,k=2,coupe=.012)
      for y in (.15,.45,.65):m.boule((x,y,.368),(.019,.019,.015),ACIER,FER,10,5)
    m.courbe([(-.16,.49,.365),(-.12,.41,.42),(.12,.41,.42),(.16,.49,.365)],.022,BRONZE,LAITON,12,lisser=True)
    m.disque(0,.63,.36,.076,BRONZE,LAITON,16,.028)
    m.bloc((0,.625,.377),(.020,.050,.009),ENCRE,FER)

def tabouret(m):
    # Siège rond de travail, tour, trois pieds à courbes et assemblage par chevilles.
    for i in range(3):
      a=i*tau/3;r=.39
      m.courbe([(r*cos(a),.025,r*sin(a)),(.32*cos(a),.20,.32*sin(a)),(.22*cos(a),.45,.22*sin(a))],.059,NOYER,BOIS,12,lisser=True)
      m.poutre((.30*cos(a),.19,.30*sin(a)),(0,.23,0),.042,CHENE,BOIS)
    profil(m,0,.49,0,[(0,.35),(.035,.40),(.11,.40),(.145,.36)],CHENE,BOIS,36)
    profil(m,0,.63,0,[(0,.34),(.04,.36),(.08,.32)],LIN,ÉTOFFE,36)
    for i in range(3):
      a=i*tau/3;chevilles_joint(m,[(.29*cos(a),.631,.29*sin(a))],.009,.015,NOYER,BOIS)
    for i in range(36):
      a=i*tau/36;b=a+.035
      m.courbe([(.353*cos(a),.676,.353*sin(a)),(.353*cos(b),.677,.353*sin(b))],.0026,"a99373",ÉTOFFE,6)

def bureau(m):
    # Planche inclinée façon pupitre bas, tracés de formes géométriques propres.
    for x in (-.55,.55):
      m.taille_douce((x,.45,0),(.13,.90,.64),NOYER,BOIS,k=1,coupe=.025)
      m.taille_douce((x,.87,0),(.16,.15,.70),CHENE,BOIS,k=2,coupe=.024)
    m.taille_douce((0,.96,0),(1.41,.16,.75),CHENE,BOIS,k=0,coupe=.033)
    m.taille_douce((0,1.047,-.02),(.67,.015,.50),IVOIRE,ÉTOFFE,k=0,coupe=.006)
    c=contour_galbe(.30,.39,poire=.23,taille=.15,n=48)
    m.courbe([(x,1.058,z-.02) for x,z in c]+[(c[0][0],1.058,c[0][1]-.02)],.0018,GRAV,BOIS,6)
    for x in (-.21,.21):m.courbe([(x,1.056,-.23),(x,1.056,.20)],.0014,GRAV,BOIS,6)
    m.courbe([(-.26,1.056,-.21),(.26,1.056,-.21)],.0014,GRAV,BOIS,6)
    m.fut((.48,1.05,.08),(.60,1.05,-.10),.011,.011,NOYER,BOIS,10)
    m.taille_douce((-.49,1.064,.15),(.055,.027,.29),ERABLE,BOIS,k=2,coupe=.008)
    for j in range(9):m.bloc((-.49+(.017 if j%2 else .009),1.079,.024+j*.027),(.027 if j%2==0 else .015,.003,.003),GRAV,BOIS)
    m.courbe([(.47,1.072,.19),(.40,1.10,.13),(.36,1.09,-.02)],.008,ACIER,FER,10,lisser=True)
    m.courbe([(.47,1.072,.19),(.53,1.10,.12),(.59,1.08,-.03)],.008,ACIER,FER,10,lisser=True)
    m.boule((.47,1.08,.19),(.021,.017,.021),BRONZE,LAITON,10,5)
    revolution_ouverte(m,[(0,0),(0,.043),(.022,.061),(.085,.061),(.103,.051),(.097,.041),(.025,.026),(.018,0)],(-.53,1.05,-.17),CIEL,ÉMAIL,n=32)
    m.boule((-.53,1.087,-.17),(.025,.008,.025),ENCRE,ÉMAIL,18,8)
    # Carnet à feuilles décalées, relevé discret de manche, et plume rangée.
    with m.repere(.47,1.04,-.22,.13):
      m.taille_douce((0,.018,0),(.30,.035,.23),BORDEAUX,BOIS,k=0,coupe=.009)
      for j in range(5):m.taille_douce(((-1)**j*.005,.038+j*.006,j*.003),(.28,.007,.21),LIN,ÉTOFFE,k=0,coupe=.003)
      for j in range(5):m.courbe([(-.106,.075,-.075+j*.035),(.09-(j%2)*.04,.075,-.075+j*.035)],.0015,GRAV,BOIS,6)
    m.courbe([(-.47,1.09,-.17),(-.40,1.165,-.22),(-.33,1.235,-.27)],.0058,NOYER,BOIS,8,lisser=True)
    for j in range(11):
      a=j/10;x=-.40+.072*a;y=1.165+.070*a;z=-.22-.05*a
      m.fut((x,y,z),(x+.035*sin(pi*a),y+.033,z+.018),.0025,.0012,LIN,ÉTOFFE,6)
    # Ébauches de petites incrustations, posées devant le tracé principal.
    for j in range(3):
      x=.10+.095*j;z=.26;m.taille_douce((x,1.058,z),(.073,.022,.10),ERABLE if j%2 else NOYER,BOIS,k=2,coupe=.006)
      m.bloc((x,1.071,z),(.017,.004,.046),BORDEAUX,BOIS)


def lit(m):
    # Dossiers courbes et traverses, tissu tendu, coutures et plis à l'extrémité.
    for x in (-.52,.52):
      for z in (-1.0,1.0):
        m.taille_douce((x,.38,z),(.13,.76,.13),NOYER,BOIS,k=1,coupe=.025)
        profil(m,x,.76,z,[(0,.073),(.041,.085),(.074,.05),(.118,.035)],CHENE,BOIS,16)
      m.taille_douce((x,.41,0),(.14,.20,2.1),NOYER,BOIS,k=2,coupe=.024)
    m.taille_douce((0,.53,0),(1.20,.17,2.18),CHENE,BOIS,k=2,coupe=.036)
    m.taille_douce((0,.72,0),(1.15,.22,2.05),LIN,ÉTOFFE,k=2,coupe=.082)
    bords=textile_drape(m,(0,.899,.24),1.35,1.43,VERT,ÉTOFFE,largeur_support=1.15,longueur_support=1.28,amplitude=.030,chute=.139,nx=32,nz=28,ep=.017,graine=651)
    for bord in (bords[1],bords[2],bords[3]):m.courbe(bord,.0048,LIN,ÉTOFFE,8,lisser=True)
    with m.repere(0,.83,-.76):
      c=contour_galbe(.78,.38,exposant=3.8,n=48)
      r=coquille_galbee(m,c,[(0,.82,.79),(.025,1,1),(.09,.95,.94),(.155,.73,.77),(.19,.28,.40)],IVOIRE,ÉTOFFE,uv_scale=(1.3,1.3),lisser=True)
      fermer_dos(m,r[0],IVOIRE,ÉTOFFE,uv_scale=(1.3,1.3));fermer_dos(m,list(reversed(r[-1])),IVOIRE,ÉTOFFE,uv_scale=(1.3,1.3))
      filet_surface(m,r[1],.0042,LIN,ÉTOFFE,hauteur=0)
    # Étoffe du soir pliée en bande au pied, coutures et gros plis lisibles.
    # Deux plis du tissu retourné : contours souples superposés, ourlets et
    # rides resserrées aux extrémités, au lieu d'un parallélépipède rigide.
    with m.repere(0,.943,.77):
      for j in range(2):
        c=contour_galbe(1.19-j*.025,.296-j*.03,exposant=4.2,poire=.065*(1-2*j),n=48)
        q=coquille_galbee(m,c,[(j*.043,.90,.88),(j*.043+.016,1,1),(j*.043+.044,.96,.96),(j*.043+.063,.83,.80)],BORDEAUX if j else "75433b",ÉTOFFE,uv_scale=(1.3,1.3),lisser=True)
        fermer_dos(m,q[0],BORDEAUX,ÉTOFFE);fermer_dos(m,list(reversed(q[-1])),BORDEAUX,ÉTOFFE)
        filet_surface(m,q[2],.0042,LIN,ÉTOFFE,hauteur=0)
      for x in (-.43,-.35,.35,.43):
        m.courbe([(x-.009,.100,-.085),(x,.105,-.045),(x+.013,.105,.05),(x-.006,.096,.091)],.0031,"a38262",ÉTOFFE,8,lisser=True)
    m.courbe([(-.55,.80,-1.0),(-.55,1.19,-1.0),(-.27,1.38,-1.0),(0,1.42,-1.0),(.27,1.38,-1.0),(.55,1.19,-1.0),(.55,.80,-1.0)],.055,NOYER,BOIS,12,lisser=True)
    for i in range(5):
      x=(i-2)*.17;m.poutre((x,.84,-1.0),(x,1.33-abs(x)*.20,-1.0),.034,CHENE,BOIS)

def table_repas(m):
    for i in range(3):
      a=i*tau/3;m.courbe([(.39*cos(a),.02,.39*sin(a)),(.28*cos(a),.27,.28*sin(a)),(0,.60,0)],.092,NOYER,BOIS,14,lisser=True)
    profil(m,0,.59,0,[(0,.13),(.09,.21),(.15,.24),(.22,.14)],CHENE,BOIS,24)
    profil(m,0,.78,0,[(0,.68),(.07,.75),(.13,.70)],CHENE,BOIS,48)
    for i in range(2):
      x=-.27+i*.54
      revolution_ouverte(m,[(0,0),(0,.12),(.012,.14),(.032,.19),(.055,.22),(.069,.22),(.075,.204),(.052,.185),(.023,.126),(.020,0)],(x,.92,-.03),IVOIRE,ÉMAIL,n=48,bande=lambda j:CIEL if j==5 else IVOIRE)
    # Repas simple à la fin de la journée : un petit pain brun et cuillère bois.
    with m.repere(-.28,.946,-.03):
      c=contour_galbe(.264,.181,exposant=2.6,n=48)
      b=coquille_galbee(m,c,[(0,.74,.72),(.023,1,1),(.066,.90,.91),(.107,.65,.66),(.126,.27,.25)],"b27a46",PATE,uv_scale=(.25,.25),lisser=True)
      fermer_dos(m,b[0],"9e6439",PATE);fermer_dos(m,list(reversed(b[-1])),"c9874c",PATE)
    # Fromage de table : secteur triangulaire fermé; croûte et cœur palis.
    q=[(.16,.962,.015),(.34,.962,-.13),(.44,.962,.045)];t=[(x,y+.065,z) for x,y,z in q]
    m.face(q,"b5a16c",PATE);m.face(list(reversed(t)),"f0d7a2",PATE)
    for i in range(3):j=(i+1)%3;m.face([q[i],t[i],t[j],q[j]],"d0b779" if i else "b49755",PATE)
    for x,z in ((.27,.005),(.34,-.045),(.38,.022)):m.boule((x,1.029,z),(.010,.002,.009),"c8b07b",PATE,10,5)

    for x in (-.34,-.29,-.24):m.courbe([(x,1.045,-.07),(x+.025,1.068,-.030),(x+.004,1.047,.01)],.008,"d8a76a",PATE,8,lisser=True)
    m.fut((.18,.938,.29),(.34,.939,.15),.012,.013,ERABLE,BOIS,12)
    m.boule((.34,.943,.15),(.056,.013,.036),ERABLE,BOIS,18,8)
    m.taille_douce((0,.946,.25),(.43,.032,.24),LIN,ÉTOFFE,k=0,coupe=.016)
    couture(m,(-.19,.965,.16),(.19,.965,.16),BORDEAUX,ÉTOFFE,intervalle=.037,longueur=.015)
    revolution_ouverte(m,[(0,0),(0,.085),(.04,.13),(.16,.13),(.29,.075),(.32,.073),(.33,.062),(.30,.055),(.16,.11),(.035,.075),(.025,0)],(0,.92,-.27),CIEL,ÉMAIL,n=48,bande=lambda j:IVOIRE if j==5 else CIEL)
    m.courbe([(.11,1.17,-.27),(.17,1.18,-.27),(.19,1.10,-.27),(.17,1.01,-.27),(.12,1.01,-.27)],.017,CIEL,ÉMAIL,12,lisser=True)
    # Deux gobelets différents, cuillère complémentaire, fruits et étoffe pliée.
    for x,h in ((-.40,.15),(.40,.12)):
      revolution_ouverte(m,[(0,0),(0,.036),(.019,.050),(h-.025,.067),(h,.063),(h,.050),(.03,.034),(.025,0)],(x,.919,-.30),BORDEAUX if x<0 else IVOIRE,ÉMAIL,n=32)
    for j,(x,z) in enumerate(((-.50,.19),(-.39,.27))):
      m.boule((x,.978,z),(.062,.063,.064),"a7724c" if j else "8f6839",FRUIT,32,16)
      m.fut((x,1.038,z),(x+.010,1.07,z+.008),.006,.005,NOYER,BOIS,8)
    m.fut((-.18,.938,.33),(-.39,.942,.13),.011,.012,ERABLE,BOIS,12)
    m.boule((-.39,.947,.13),(.048,.011,.036),ERABLE,BOIS,20,10)


def chaise_bureau(m):
    # Siège haut, dossier à panneau incurvé, quatre pieds et fixations, distinct du tabouret.
    for x in (-.24,.24):
      for z in (-.24,.24):m.taille_douce((x,.27,z),(.084,.54,.091),NOYER,BOIS,k=1,coupe=.013)
      m.taille_douce((x,.25,0),(.095,.09,.54),ERABLE,BOIS,k=2,coupe=.012)
      m.poutre((x,.47,-.25),(x,1.08,-.29),.075,NOYER,BOIS)
    m.taille_douce((0,.56,0),(.62,.10,.59),CHENE,BOIS,k=0,coupe=.029)
    m.taille_douce((0,.638,0),(.54,.075,.50),CIEL,ÉTOFFE,k=2,coupe=.034)
    m.courbe([(-.25,1.07,-.29),(0,1.16,-.32),(.25,1.07,-.29)],.055,CHENE,BOIS,16,lisser=True)
    for x in (-.17,0,.17):m.poutre((x,.66,-.28),(x,1.07,-.30),.034,NOYER,BOIS)
    for x in (-.20,.20):chevilles_joint(m,[(x,.692,.15)],.009,.012,NOYER,BOIS)
    couture(m,(-.23,.68,.21),(.23,.68,.21),LIN,ÉTOFFE,intervalle=.042,longueur=.016)

def chaise_repas(m):
    # Assise domestique plus basse, dossier tissé et pieds tournés.
    for x in (-.23,.23):
      for z in (-.20,.20):profil(m,x,0,z,[(0,.042),(.038,.060),(.10,.043),(.44,.05),(.49,.062)],CHENE,BOIS,24)
      m.poutre((x,.48,.21),(x,.92,.28),.065,NOYER,BOIS)
    m.taille_douce((0,.52,0),(.59,.10,.52),ERABLE,BOIS,k=0,coupe=.026)
    m.taille_douce((0,.61,0),(.51,.095,.46),BORDEAUX,ÉTOFFE,k=2,coupe=.041)
    for y in (.70,.86):m.taille_douce((0,y,.265),(.49,.10,.065),NOYER,BOIS,k=0,coupe=.012)
    for i in range(9):m.poutre((-.19+.048*i,.64,.235),(-.19+.048*i,.91,.26),.018,ERABLE,BOIS)
    for y in (.72,.77,.82):m.courbe([(-.22+.025*j,y,.27+.010*cos(pi*j/2)) for j in range(19)],.008,LIN,ÉTOFFE,8,lisser=True)

def coffre_prive(m):
    # Mobilier privé à trois panneaux, poignées et linge plié. Pas un étui du métier recoloré.
    m.taille_douce((0,.32,0),(1.38,.64,.66),CHENE,BOIS,k=0,coupe=.048)
    for x in (-.56,.56):m.taille_douce((x,.36,.33),(.10,.59,.07),NOYER,BOIS,k=2,coupe=.018)
    for i in (-1,0,1):
      x=i*.34;m.taille_douce((x,.36,.36),(.29,.43,.030),ERABLE,BOIS,k=0,coupe=.021)
      m.taille_douce((x,.36,.378),(.18,.30,.012),CHENE,BOIS,k=2,coupe=.008)
    m.taille_douce((0,.703,0),(1.46,.13,.70),NOYER,BOIS,k=0,coupe=.031)
    m.disque(0,.61,.364,.051,BRONZE,LAITON,18,.022);m.bloc((0,.61,.379),(.016,.040,.01),ENCRE,FER)
    for i,(c,x,z) in enumerate(((LIN,-.28,-.05),(CIEL,-.26,-.04),(IVOIRE,.28,.05))):
      y=.80+(i if i<2 else 0)*.061;m.taille_douce((x,y,z),(.51,.065,.39),c,ÉTOFFE,k=2,coupe=.023)
      couture(m,(x-.21,y+.035,z+.15),(x+.21,y+.035,z+.15),NOYER,ÉTOFFE,intervalle=.044,longueur=.016)

def chevet(m):
    # Table de chevet à tiroir, petit document et bol creux de la vie quotidienne.
    for x in (-.25,.25):
      for z in (-.20,.20):profil(m,x,0,z,[(0,.042),(.035,.058),(.11,.044),(.56,.054)],NOYER,BOIS,24)
    m.taille_douce((0,.58,0),(.61,.20,.49),CHENE,BOIS,k=1,coupe=.030)
    m.taille_douce((0,.72,0),(.68,.087,.55),ERABLE,BOIS,k=0,coupe=.025)
    m.taille_douce((0,.58,.253),(.52,.14,.034),NOYER,BOIS,k=2,coupe=.012)
    m.boule((0,.58,.292),(.039,.039,.028),BRONZE,LAITON,16,8)
    revolution_ouverte(m,[(0,0),(0,.04),(.02,.07),(.095,.083),(.12,.078),(.117,.066),(.03,.038),(.023,0)],(-.16,.767,-.03),CIEL,ÉMAIL,n=32)
    with m.repere(.14,.767,.05,-.17):
      m.taille_douce((0,.028,0),(.25,.056,.29),BORDEAUX,BOIS,k=0,coupe=.010)
      for j in range(4):m.taille_douce((j*.003,.059+j*.007,0),(.235,.008,.27),LIN,ÉTOFFE,k=0,coupe=.003)
      for j in range(5):m.courbe([(-.084,.086,-.10+j*.047),(.067,.086,-.10+j*.047)],.0018,GRAV,BOIS,6)

def ameu(d):
    # Composition : objet vedette très proche de l'entrée, métier lisible par
    # deux instruments non identiques, atelier de fabrication derrière.
    for a in [("Vitrine651",vitrine_luth,2.25,-2.44,0,0),("Etabli651",etabli,-2.48,-4.14,0,0),("Etagere651",etagere,-4.83,-2.65,0,pi/2),("Etui651",coffre_etui,4.20,-4.92,0,pi/2),("Support651",support_luth,4.78,-1.62,0,pi/2),("Tabouret651",tabouret,-2.48,-2.72,0,0),
              ("Lit651",lit,-3.89,-2.75,H,0),("CoffrePrive651",coffre_prive,-4.15,-5.37,H,0),("Bureau651",bureau,.8,-3.20,H,0),("ChaiseBureau651",chaise_bureau,.76,-4.29,H,0),("Repas651",table_repas,4.45,-2.89,H,0),("ChaiseRepas651",chaise_repas,4.45,-1.64,H,0),("Chevet651",chevet,-5.32,-1.58,H,0)]:poser_auto(d,*a)
    # Lumières chaudes focales au-dessus des œuvres et plus neutres au bureau;
    # laisser dans l'ombre le corridor d'arrière, accroître profondeur.
    for y,c,poses in ((0,H-.23,[(2.25,-2.44,"ffe0ab",1.9,4.1),(-2.48,-4.14,"f7d8ab",1.8,4.4),(-4.83,-2.65,"ffe1bd",.9,3.5),(4.20,-4.92,"ded7b5",.9,3.7)]),(H,H+U-.23,[(-3.89,-2.75,"ffe2bc",1.15,3.6),(.8,-3.2,"e8eedb",1.6,4.1),(4.45,-2.89,"fce2b0",1.3,4.4)])):
      for x,z,ton,energie,rayon in poses:suspension(d,x,z,c-.39,c,taille=.44,teinte=ton,niveau=energie,rayon=rayon,mouvement=.38)
    # Petits panneaux originaux de gabarits entre les baies, sans emblème canonique.
    m=d.lot("GabaritsMuraux651")
    for x,z,y,a in ((6.04,-3.95,1.78,pi/2),(-6.04,-4.24,1.91,-pi/2)):
      with m.repere(x,y,z,a):
        m.taille_douce((0,0,0),(.69,1.03,.095),NOYER,BOIS,k=1,coupe=.027)
        m.taille_douce((0,0,.057),(.56,.88,.028),ERABLE,BOIS,k=1,coupe=.014)
        for xx in (-.29,.29):
          for yy in (-.44,.44):m.boule((xx,yy,.078),(.018,.018,.012),BRONZE,LAITON,10,5)
        c=contour_galbe(.36,.58,poire=.23,taille=.14,n=48)
        pts=[(u,v,.079) for u,v in c];m.courbe(pts+pts[:1],.0045,GRAV,BOIS,8)
        m.courbe([(0,-.34,.08),(0,.39,.08)],.0024,GRAV,BOIS,6)
        for yy in (-.24,0,.24):m.courbe([(-.23,yy,.08),(.23,yy,.08)],.0024,GRAV,BOIS,6)
    # Échantillons fixés sur le flanc fermé de la volée (z=-6.108, planche
    # extérieure z=-6.085). Le relief dépasse de moins de 5 cm, sans nouvel appui.
    m=d.lot("EclissesFlanc651")
    for x,y,w,h in ((-.36,.70,.65,.91),(1.02,1.0,.74,1.43),(2.28,1.48,.76,1.70)):
      z=-6.063;m.taille_douce((x,y,z),(w,h,.041),CHENE,BOIS,k=0,coupe=.014)
      for bx in (-w*.38,w*.38):
        for by in (-h*.42,h*.42):m.boule((x+bx,y+by,z+.024),(.013,.013,.008),BRONZE,LAITON,10,5)
      for i in range(5):
        xx=x+(i-2)*w*.15;lo=y-h*.34;hi=y+h*.34
        m.courbe([(xx,lo,z+.028),(xx+.035*sin(i),y,z+.034),(xx,hi,z+.028)],.013,ERABLE if i%2 else NOYER,BOIS,10,lisser=True)
        m.fut((xx-.035,y,z+.03),(xx+.035,y,z+.03),.005,.005,BRONZE,LAITON,8)
    # Tapis, patine et tissu de vie dans le logement, zones différentes du commerce.
    m=d.lot("TapisPrives651")
    for x,z,w,dep,ton in ((-3.57,-1.25,2.38,.78,CIEL),(4.38,-2.89,2.38,1.72,BORDEAUX)):
      m.taille_douce((x,H+.014,z),(w,.028,dep),ton,ÉTOFFE,k=0,coupe=.023)
      for ss in (-1,1):
        zz=z+ss*(dep/2-.07);m.bloc((x,H+.030,zz),(w-.12,.004,.032),LIN,ÉTOFFE)
        couture(m,(x-w/2+.11,H+.035,zz),(x+w/2-.11,H+.035,zz),NOYER,ÉTOFFE,intervalle=.052,longueur=.017)
    # Tapis feutré sous table d'exposition; bordure cousue sans surépaisseur de collision.
    m=d.lot("TapisLuthier651")
    m.taille_douce((2.25,.017,-2.44),(2.54,.034,1.87),BORDEAUX,ÉTOFFE,k=0,coupe=.037)
    for z in (-3.29,-1.59):couture(m,(1.08,.037,z),(3.42,.037,z),LIN,ÉTOFFE,intervalle=.054,longueur=.021)

def construire(cle=CLE):
    d=Interieur(ID,"La table aux cordes d'érable","Porte du luthier",SEUIL,DEHORS,ambiance="boutique",recul=2.1)
    d.plan.update(superpose=True,court="Cordes d'érable",largeur_entree=1.13,largeur_sortie=1.13,portee=3.2,accueil=1.65,orientation_accueil=-1.24,regard=-.26,eclairage={"fond":"aab5a8","ambiant":"dfcfad","energie":.26,"brume":"d9d4af","densite":.0015,"lueur":.33})
    architecture(d);ameu(d)
    entries=[("Instrument terminé","entree",0,-1.65,0,(2.25,1.05,-2.44)),("Ouïe et filets","vitrine",2.25,-1.26,0,(2.05,1.06,-2.47)),("Instrument sur support","support",3.68,-1.62,0,(4.78,.98,-1.62)),("Outils et instrument en cours","etabli",-.72,-4.14,0,(-2.48,1.12,-4.14)),("Formes de cintrage","etagere",-3.52,-2.65,0,(-4.83,1.04,-2.65)),("Tabouret","tabouret",-2.48,-1.62,0,(-2.48,.68,-2.72)),("Étui","etui",3.10,-4.92,0,(4.20,.72,-4.92)),
             ("Chambre","chambre",-2.53,-2.75,H,(-3.89,H+.87,-2.75)),("Coffre privé","coffre",-2.80,-5.37,H,(-4.15,H+.73,-5.37)),("Plans et tracés","bureau",.80,-2.08,H,(.8,H+1.05,-3.22)),("Siège bureau","siege",.76,-5.34,H,(.76,H+.68,-4.29)),("Repas","repas",3.05,-2.89,H,(4.45,H+.96,-2.89)),("Siège repas","siegeR",3.30,-1.64,H,(4.45,H+.65,-1.64))]
    chemin(d,entries,VOLS)
    # Réutiliser le parcours V2 validé natif, recontrôlé intégralement sur V3.
    d.plan["parcours"]=[[0, -1.65, 0], [2.25, -1.26, 0], [3.68, -1.62, 0], [2.73, -1.56, 0], [1.3, -1.56, 0], [0.13, -2.73, 0], [-0.72, -4.14, 0], [-1.04, -2.99, 0], [-1.69, -1.9500000000000002, 0], [-2.6, -1.82, 0], [-3.12, -1.9500000000000002, 0], [-3.38, -2.21, 0], [-3.52, -2.65, 0], [-3.25, -2.08, 0], [-2.8600000000000003, -1.69, 0], [-2.48, -1.62, 0], [-1.56, -2.08, 0], [2.21, -4.55, 0], [3.1, -4.92, 0], [-1.04, -5.2, 0], [-1.56, -5.46, 0], [-4.42, -5.46, 0], [-4.68, -6.890000000000001, 0], [-4.62, -6.83, 0], [-3.9, -6.83, 0], [3.55, -6.83, 4.436406189], [4.27, -6.83, 4.436406189], [4.16, -5.59, 4.436406189], [4.03, -5.46, 4.436406189], [0.26, -5.2, 4.436406189], [-1.17, -3.77, 4.436406189], [-1.17, -2.99, 4.436406189], [-1.4300000000000002, -2.73, 4.436406189], [-2.21, -2.6, 4.436406189], [-2.53, -2.75, 4.436406189], [-2.8, -5.37, 4.436406189], [-2.21, -2.8600000000000003, 4.436406189], [-1.9500000000000002, -2.73, 4.436406189], [0.8, -2.08, 4.436406189], [0.0, -2.34, 4.436406189], [-0.26, -2.47, 4.436406189], [-0.39, -3.12, 4.436406189], [-0.39, -3.77, 4.436406189], [0.0, -4.94, 4.436406189], [0.26, -5.2, 4.436406189], [0.76, -5.34, 4.436406189], [1.4300000000000002, -5.07, 4.436406189], [2.6, -3.77, 4.436406189], [3.05, -2.89, 4.436406189], [3.3, -1.64, 4.436406189], [3.25, -3.38, 4.436406189], [3.38, -4.8100000000000005, 4.436406189], [4.16, -5.59, 4.436406189], [4.27, -6.83, 4.436406189], [3.55, -6.83, 4.436406189], [-3.9, -6.83, 0], [-4.62, -6.83, 0], [-4.55, -5.59, 0], [-4.42, -5.46, 0], [-1.17, -5.33, 0], [-0.91, -4.94, 0], [0, -1.65, 0]]
    for key,eye,cible,fov,niv in [
      ("detail_ouie",(2.25,1.67,-1.26),(2.05,1.05,-2.47),45,0),
      ("detail_assemblage",(-.72,1.67,-4.14),(-2.24,1.12,-4.20),44,0),
      ("detail_outils",(-3.52,1.67,-2.65),(-3.05,1.10,-4.22),48,0),
      ("detail_support",(3.68,1.67,-1.62),(4.78,1.12,-1.62),45,0),
      ("detail_etagere",(-3.52,1.67,-2.65),(-4.83,1.02,-2.65),48,0),
      ("detail_etui",(3.10,1.67,-4.92),(4.20,.72,-4.92),45,0),
      ("detail_siege",(-2.48,1.67,-1.62),(-2.48,.67,-2.72),48,0),
      ("detail_lit",(-2.53,H+1.67,-2.75),(-3.89,H+.88,-2.75),48,1),
      ("detail_bureau",(.8,H+1.67,-2.08),(.8,H+1.05,-3.22),42,1),
      ("detail_repas",(3.05,H+1.67,-2.89),(4.45,H+.96,-2.89),45,1),
      ("detail_chevet",(-4.87,H+1.67,-.68),(-5.32,H+.72,-1.58),52,1),
      ("detail_coffre_prive",(-5.35,H+1.67,-4.28),(-4.15,H+.64,-5.21),54,1),
      ("detail_chaise_bureau",(.76,H+1.67,-5.34),(.76,H+.82,-4.29),48,1),
      ("detail_chaise_repas",(3.30,H+1.67,-1.64),(4.45,H+.75,-1.64),48,1)]:
        d.vue(key,eye,cible,fov,niv)
    d.vue("detail_eclisses",(1.02,1.67,-4.66),(1.02,1.0,-6.063),55,0)
    return d

if __name__=="__main__":main()
