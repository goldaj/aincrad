"""E00663 — le brossier du quartier, décor original."""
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

from maillage import FRUIT
# Adresse réservée E00663, inventaire exact 13dddea25b115a56b95c4da86991ee0341736230.
CLE='e00663';SCENE='E00663';ID=100663;VARIANTE=4
SEUIL=(3912.964866333,1437.050137939);DEHORS=(.539064840,-.842264269)
W=13.182577726;D=12.632275509;H=3.751050944;U=3.046688022
SX=.792222219;SY=.979642451;SZ=1.233620655;DW=1.790422215;DH=2.686179600
X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=-X+.12;XR=X-.12;ZL=BACK+.12;ZR=FRONT-.12
LEVELS=(0,H);VOLS=((-4.75,2.1,-10.65,1.56),)
WAL='4c3525';CHE='846345';CLA='ad8b5a';PALE='c9ac78';ROUGE='973f37';OLIVE='69734b';OLIVE2='596844';LIN='d1bd87';IVO='e8d8ba';POT='ad7350';FERN='393c32';OR='af8c4f';CU='76523c';BOIS_FENETRE='a13d39'
HERO=(-2.62,-2.62,-.43)
def hero_point(x,y,z):
 c,s=cos(HERO[2]),sin(HERO[2]);return HERO[0]+c*x-s*z,y,HERO[1]+s*x+c*z

def architecture(d):
    enveloppe(d,('e0cba6','e5d7b8'),WAL)
    sol(d,XL,XR,ZL,ZR,teintes=('a69b83','b7a688','958d77'),mat=GRÈS,module=(.66,.47))
    # Salle d'achat puis atelier profond : refend longitudinal décalé, passage ouvert.
    mur(d,.65,-6.8,4.40,H-.25,a=pi/2,cloison=True,ep=.19,ton='d3bd96',bois=WAL,lambris=.92,baies=[huis(.13,1.88,2.24,modele='AccesBrins')])
    sol_avec_tremie(d,VOLS[0],H,('ba9c74','a68a64','c3a77d'));vol_et_garde(d,VOLS[0],0,H,WAL,20)
    mur(d,.90,-4.55,5.45,U-.20,y=H,a=pi/2,cloison=True,ep=.19,ton='e0d1b3',bois=OLIVE,lambris=.83,baies=[huis(-.32,1.86,2.16,modele='LogisBrossier')])
    poutres(d,XL,XR,-8.70,ZR,H-.28,fermer=False,ton=WAL,portee=1.72,aisseliers=True)
    # Intersection mur/plafond volontaire et contrôlée au prévol : mur H+U-.04, solive H+U-.25.
    poutres(d,XL,XR,ZL,ZR,H+U-.25,ton=CHE,portee=1.66,aisseliers=True)

# Tiges et fibres uniques : silhouettes de balais et brosses conçues pour ce métier.
def broom(m,x,z,base,*,length,fan,seed,colour=LIN,lean=.16):
    import random
    rng=random.Random(seed)
    neck=base+.43
    # Manche galbé, raccord enfoncé dans ligature; brins tassés et évasés.
    m.fut((x,neck-.045,z),(x,neck+.06,z-.009),.043,.034,CLA,BOIS,18)
    m.courbe([(x,neck+.02,z),(x+.012,neck+.45,z-lean*.31),(x-.008,length-.09,z-lean*.92),(x,length,z-lean)],.026,CHE,BOIS,18,lisser=True)
    m.boule((x,length-.01,z-lean),(.031,.035,.031),PALE,BOIS,16,8)
    for i in range(68):
        t=(i+0.5)/68;u=(t-.5)*2;xs=x+u*.049;zs=z+.011*sin(i*2.399)
        xe=x+u*fan*.5+(.008*sin(i*3.1));ze=z+.062*sin(i*2.399)+rng.uniform(-.018,.018);ye=base+(.002 if i%7==0 else .015+.018*abs(u)+rng.uniform(0,.026))
        m.fut((xs,neck+.018,zs),(xe*.55+xs*.45,base+.23,ze*.67+zs*.33),.0105,.0085,[colour,'b89b63','d0b77b'][i%3],BOIS,7)
        m.fut((xe*.55+xs*.45,base+.23,ze*.67+zs*.33),(xe,ye,ze),.0085,.0048,[colour,'b89b63','d0b77b'][i%3],BOIS,7)
    # Trois tours de corde véritable autour du faisceau au col, pas de bande peinte.
    for j in range(3):
        yy=neck-.022+j*.016;pts=[(x+.063*cos(tau*i/28),yy,z+.042*sin(tau*i/28))for i in range(29)]
        m.courbe(pts,.006,WAL,ÉTOFFE,8,lisser=True)
    m.courbe([(x-.043,neck+.018,z+.031),(x-.09,neck-.035,z+.052),(x-.04,neck-.10,z+.026)],.006,CU,ÉTOFFE,8,lisser=True)

def brush(m,x,z,top,*,w=.54,l=.30,seed=1,handle=True,tone=CHE):
    import random
    rng=random.Random(seed);y=top+.153
    # Un manche et une tête convexe, brins intégrés et supportés au plan réel.
    contour=contour_galbe(w,l,exposant=3.0,poire=.08,n=40)
    rings=coquille_galbee(m,contour,[(y,.94,.94),(y+.023,1.,1.),(y+.083,.96,.96),(y+.107,.81,.81)],tone,BOIS,lisser=True)
    # Translation par repère assurée par l'appelant.
    fermer_dos(m,rings[0],WAL,BOIS);fermer_dos(m,list(reversed(rings[-1])),CLA,BOIS)
    for i in range(8):
      for j in range(4):
        u=(i-3.5)*w/9;v=(j-1.5)*l/5
        for k in range(5):
          a=tau*k/5;xx=u+.009*cos(a);zz=v+.008*sin(a);dx=.016*cos(a);dz=.012*sin(a)
          m.fut((xx,y+.009,zz),(xx+dx,top+(-.001 if (i+j+k)%9==0 else .001+rng.uniform(0,.012)),zz+dz),.007,.003,[LIN,PALE,WAL,CU][(i+j+k)%4],BOIS,6)
    if handle:
      # Manche court en forme de poire, raccord dans la tête.
      m.courbe([(w*.30,y+.06,0),(w*.55,y+.06,.005),(w*.80,y+.037,.012),(w*1.12,y+.030,.012)],.046,tone,BOIS,18,lisser=True)
      m.boule((w*1.12,y+.03,.012),(.073,.035,.045),CLA,BOIS,24,12)
      m.courbe([(w*.68,y+.04,-.043),(w*.91,y+.04,-.05),(w*1.04,y+.04,-.039)],.004,PALE,BOIS,8,lisser=True)

def hero_bench(m):
    # Patins robustes et tenons traversants, traverses obliques, plateau de travail usé.
    for x in (-.81,.81):
      for z in (-.40,.40):
        m.taille_douce((x,.095,z),(.20,.19,.19),WAL,BOIS,k=0,coupe=.035)
        m.poutre((x,.11,z),(x*.91,.805,z*.88),.125,CHE,BOIS)
      m.poutre((x,.32,-.36),(x,.32,.36),.10,WAL,BOIS)
      m.poutre((x,.22,.33),(x,.64,-.33),.075,CHE,BOIS)
    for z in (-.40,.40):m.taille_douce((0,.70,z),(1.72,.15,.11),WAL,BOIS,k=1,coupe=.02)
    m.taille_douce((0,.845,0),(2.06,.13,1.10),CLA,BOIS,k=0,coupe=.045)
    for x in (-.76,.76):chevilles_joint(m,[(x,.910,-.36),(x,.910,.36)],.018,.031,WAL,BOIS)
    # Patine de surface à marques non chevauchantes, pas de plans concurrents.
    import random
    rng=random.Random(663);rects=[]
    for _ in range(500):
      if len(rects)==27:break
      x=-.13+rng.uniform(-1.25*.38,1.25*.38);z=-.23+rng.uniform(-.33*.38,.33*.38)
      dx=rng.uniform(.012,.065)*1.25;dz=rng.uniform(.004,.012)*.33
      r=(x-dx-.001,z-dz-.001,x+dx+.001,z+dz+.001)
      if any(r[0]<q[2] and r[2]>q[0] and r[1]<q[3] and r[3]>q[1] for q in rects):continue
      rects.append(r);m.face([(x+dx*cos(tau*i/8),.9115,z+dz*sin(tau*i/8))for i in reversed(range(8))],'9f8052',BOIS)
    assert len(rects)==27
    # Brosse finie sur brins, une seconde forme en cours d'assemblage.
    with m.repere(-.48,0,.15,-.17):brush(m,0,0,.91,w=.48,l=.31,seed=6631,tone=CHE)
    with m.repere(.50,.91,-.18,.24):
      m.taille_douce((0,.067,0),(.62,.134,.33),WAL,BOIS,k=0,coupe=.026)
      # Trous en cours de garnissage : cellules bordées qui ont une cavité réelle entre baguettes.
      for i in range(8):
        for j in range(3):
          xx=(i-3.5)*.064;zz=(j-1)*.075
          ring=[(xx+.020*cos(tau*k/16),.143,zz+.020*sin(tau*k/16))for k in range(17)]
          m.courbe(ring,.006,CLA,BOIS,8,lisser=True)
          if i<4:
            for k in range(5):
              a=tau*k/5;m.fut((xx+.01*cos(a),.135,zz+.01*sin(a)),(xx+.016*cos(a),.253+.017*sin(i*2.1+j),zz+.016*sin(a)),.007,.004,[LIN,PALE,CU][k%3],BOIS,6)
      # Petit manche d'ébauche en bois, réellement ancré dans la tête.
      m.courbe([(.20,.068,0),(.34,.078,.01),(.49,.054,.03)],.045,CLA,BOIS,16,lisser=True)
    # Fibres de rechange liées avant garnissage, au fond de la table.
    fiber_bundle(m,-.10,.986,-.35,.36,6638)
    # Presse manuelle d'établi, bloc serre-joint avec vis traversante et poignée.
    m.taille_douce((-.72,.986,-.36),(.28,.152,.27),WAL,BOIS,k=0,coupe=.025)
    m.taille_douce((-.72,1.16,-.36),(.10,.26,.23),CHE,BOIS,k=0,coupe=.023)
    m.fut((-.91,1.16,-.36),(-.58,1.16,-.36),.018,.018,FERN,FER,16)
    m.fut((-.91,1.07,-.36),(-.91,1.25,-.36),.013,.013,FERN,FER,12)
    for y in (1.07,1.25):m.boule((-.91,y,-.36),(.023,.023,.023),OR,LAITON,14,8)

def broom_rack(m):
    for x in (-.99,.99):
      m.taille_douce((x,.075,0),(.24,.15,.73),WAL,BOIS,k=0,coupe=.035)
      m.taille_douce((x,1.053,-.14),(.13,2.10,.14),CHE,BOIS,k=0,coupe=.025)
      m.poutre((x,.15,.30),(x,.67,-.14),.09,WAL,BOIS)
      m.boule((x,2.10,-.14),(.072,.072,.072),CLA,BOIS,20,10)
    m.taille_douce((0,.12,.02),(2.12,.12,.68),CLA,BOIS,k=0,coupe=.040)
    m.taille_douce((0,1.35,-.10),(1.98,.14,.12),WAL,BOIS,k=0,coupe=.024)
    m.taille_douce((0,1.92,-.16),(1.98,.12,.12),CHE,BOIS,k=0,coupe=.020)
    for x,fan,l,col in [(-.68,.46,1.97,LIN),(0,.37,1.79,PALE),(.65,.50,2.02,'c5a16e')]:broom(m,x,.075,.176,length=l,fan=fan,seed=663+int((x+1)*100),colour=col)
    for x in (-.36,.33):m.fut((x,1.33,-.10),(x,1.44,.04),.018,.014,OR,LAITON,14)

def fiber_bundle(m,x,y,z,length,seed):
    import random
    rng=random.Random(seed)
    for i in range(54):
      a=i*2.399;r=.066*sqrt((i+.5)/54);yy=y+r*cos(a);zz=z+r*sin(a)
      m.fut((x-length/2+rng.uniform(0,.02),yy,zz),(x+length/2-rng.uniform(0,.04),yy+.009*sin(i),zz+.013*cos(i)),.0068,.0048,[LIN,PALE,CU][i%3],BOIS,6)
    for xx in (x-length*.28,x+length*.28):
      pts=[(xx,y+.076*cos(tau*i/28),z+.076*sin(tau*i/28))for i in range(29)];m.courbe(pts,.005,WAL,ÉTOFFE,8)

def fiber_shelf(m):
    for x in (-.88,.88):
      for z in (-.25,.25):m.taille_douce((x,.78,z),(.13,1.56,.13),CHE,BOIS,k=0,coupe=.018)
    for y in (.16,.73,1.31):
      m.taille_douce((0,y,0),(1.90,.10,.65),CLA,BOIS,k=0,coupe=.028)
      m.taille_douce((0,y-.095,-.16),(1.65,.11,.11),WAL,BOIS,k=0,coupe=.016)
    for y,z,l,seed in [(.276,-.14,1.48,61),(.276,.12,1.36,62),(.846,-.16,1.46,63),(.846,.13,1.12,64),(1.426,0,1.55,65)]:fiber_bundle(m,0,y,z,l,seed)
    # Étiquettes bois de lots, relief et ficelle ; signes décoratifs non texte.
    for x,y,z in [(-.65,.746,.34),(.57,1.325,.34)]:
      m.taille_douce((x,y-.03,z),(.27,.12,.030),PALE,BOIS,k=0,coupe=.016)
      m.courbe([(x-.085,y-.05,z+.018),(x,y+.004,z+.018),(x+.085,y-.05,z+.018)],.004,ROUGE,BOIS,6)

def basket_tray(m):
    # Bac de copeaux, fabrication à planches rainurées et côtés inclinés, non vannerie.
    for x in (-.64,.64):
      for z in (-.30,.30):m.taille_douce((x,.10,z),(.16,.20,.16),WAL,BOIS,k=0,coupe=.025)
    m.taille_douce((0,.22,0),(1.44,.125,.79),CHE,BOIS,k=0,coupe=.025)
    for x in (-.70,.70):m.taille_douce((x,.40,0),(.12,.32,.77),CLA,BOIS,k=1,coupe=.019)
    for z in (-.36,.36):m.taille_douce((0,.39,z),(1.36,.32,.12),CLA,BOIS,k=1,coupe=.019)
    for i in range(13):
      xx=-.55+i*.087;zz=.14*sin(i*1.8);m.courbe([(xx,.291,zz),(xx+.08,.327,zz+.03),(xx+.13,.30,zz+.09)],.014,PALE,BOIS,8,lisser=True)
    for x in (-.50,.50):chevilles_joint(m,[(x,.55,-.36),(x,.55,.36)],.014,.016,WAL,BOIS)

def private_bed(m):
    # Couchage étroit : tête de lit en lattes rayonnantes, matelas arrondi, édredon cousu.
    for x in (-.67,.67):
      for z in (-.98,.98):m.taille_douce((x,.19,z),(.17,.38,.17),WAL,BOIS,k=0,coupe=.031)
    for x in (-.69,.69):m.taille_douce((x,.36,0),(.16,.24,2.12),CHE,BOIS,k=1,coupe=.027)
    m.taille_douce((0,.40,0),(1.34,.14,2.10),WAL,BOIS,k=0,coupe=.025)
    for x in (-.68,.68):m.taille_douce((x,.79,-1.02),(.17,1.39,.17),CHE,BOIS,k=1,coupe=.026)
    m.courbe([(-.68,1.31,-1.02),(-.36,1.43,-1.02),(0,1.50,-1.02),(.36,1.43,-1.02),(.68,1.31,-1.02)],.061,CLA,BOIS,18,lisser=True)
    # Traverse basse du panneau de tête, jointe aux montants et aux sept lattes.
    m.taille_douce((0,.565,-1.02),(1.30,.155,.145),WAL,BOIS,k=1,coupe=.022)
    for i in range(7):
      x=(i-3)*.17;m.poutre((x,.58,-1.02),(x*.92,1.47-.16*abs(x)/.68,-1.02),.073,CHE,BOIS)
    m.taille_douce((0,.58,0),(1.36,.22,2.04),IVO,ÉTOFFE,k=0,coupe=.085)
    # Couverture de 14 mm, tissu continu arrondi autour des bords réels du matelas.
    # Le gabarit externe existant du lit est préservé: x±.77, z<=1.065.
    nx,nz=40,40;mid=[]
    for j in range(nz+1):
      v=j/nz;tz=max(0.,(v-.85)/.15)
      z=-.49+1.432*min(v/.85,1.)+.103*sin(pi*.5*tz)
      row=[]
      for i in range(nx+1):
        u=2*i/nx-1;tx=max(0.,(abs(u)-.80)/.20);sign=1 if u>=0 else -1
        x=sign*(.665*min(abs(u)/.80,1.)+.074*sin(pi*.5*tx))
        # Bords irréguliers millimétriques, plis centrés sur le tombé, sans damier de normales.
        edge=max(tx,tz);x+=.004*sin(tau*v*2.35+.4)*tx;zz=z+.004*sin(tau*u*1.7+.3)*tz
        dx=.190*(1-cos(pi*.5*tx));dz=.160*(1-cos(pi*.5*tz));drop=dx+dz-dx*dz/.20
        waves=.021*(.5+.5*sin(16*x+2.4*zz+.7))*(.62+.38*sin(pi*v))
        waves+=.007*(.5+.5*cos(24*zz-3*x+.6))
        waves+=.013*edge*sin(16*zz+3*x+.8)*sin(pi*.5*edge)
        yy=.696+waves-drop
        row.append((x,yy,zz))
      mid.append(row)
    def normal(i,j):
      X=tuple(b-a for a,b in zip(mid[j][max(0,i-1)],mid[j][min(nx,i+1)]))
      Z=tuple(b-a for a,b in zip(mid[max(0,j-1)][i],mid[min(nz,j+1)][i]))
      n=(Z[1]*X[2]-Z[2]*X[1],Z[2]*X[0]-Z[0]*X[2],Z[0]*X[1]-Z[1]*X[0]);l=math.sqrt(sum(v*v for v in n));assert l>1e-10
      return tuple(v/l for v in n)
    ns=[[normal(i,j) for i in range(nx+1)]for j in range(nz+1)]
    # Face supérieure lissée et dessous orienté, épaisseur mesurée le long de la normale.
    top=[[tuple(a+.007*b for a,b in zip(mid[j][i],ns[j][i]))for i in range(nx+1)]for j in range(nz+1)]
    bot=[[tuple(a-.007*b for a,b in zip(mid[j][i],ns[j][i]))for i in range(nx+1)]for j in range(nz+1)]
    for j in range(nz):
      for i in range(nx):
        ij=[(i,j),(i,j+1),(i+1,j+1),(i+1,j)];c=OLIVE2 if (i//7+j//8)%2 else OLIVE
        uv=[(u/nx*1.48/.65,v/nz*1.72/.65)for u,v in ij]
        m.face([top[v][u]for u,v in ij],c,ÉTOFFE,uv=uv,normales=[ns[v][u]for u,v in ij])
        rev=list(reversed(ij));m.face([bot[v][u]for u,v in rev],OLIVE2,ÉTOFFE,uv=list(reversed(uv)),normales=[tuple(-a for a in ns[v][u]) for u,v in rev])
    edges=[[(i,0)for i in range(nx+1)],[(nx,j)for j in range(nz+1)],[(i,nz)for i in range(nx,-1,-1)],[(0,j)for j in range(nz,-1,-1)]]
    for edge in edges:
      for (i,j),(u,v) in zip(edge,edge[1:]):m.face([top[j][i],top[v][u],bot[v][u],bot[j][i]],OLIVE2,ÉTOFFE)
      # Ourlet secondaire suit réellement les trois côtés retombants et le bord haut.
      pts=[tuple(a+.003*b for a,b in zip(top[j][i],ns[j][i]))for i,j in edge]
      m.courbe(pts,.0032,LIN,ÉTOFFE,8,lisser=True)
    # Deux bandes de couture fines le long des côtés, dans le tissu plutôt qu'une plaque.
    for i in (2,nx-2):
      pts=[tuple(a+.0015*b for a,b in zip(top[j][i],ns[j][i]))for j in range(nz+1)]
      m.courbe(pts,.0019,OLIVE2,ÉTOFFE,8,lisser=True)
    # Oreiller au profil arrondi, couture bord; posé à partir de y=.69 sans vide.
    with m.repere(0,0,-.70):
      c=contour_galbe(.95,.50,exposant=3.2,poire=.05,n=48);r=coquille_galbee(m,c,[(.690,.86,.84),(.713,1,1),(.792,.96,.94),(.836,.72,.68),(.844,.42,.40)],IVO,ÉTOFFE,lisser=True);fermer_dos(m,r[0],LIN,ÉTOFFE);fermer_dos(m,list(reversed(r[-1])),IVO,ÉTOFFE)
      m.courbe(list(r[1])+[r[1][0]],.004,LIN,ÉTOFFE,7,lisser=True)

def keepsake_chest(m):
    for x in (-.55,.55):
      for z in (-.26,.26):m.taille_douce((x,.10,z),(.16,.20,.14),WAL,BOIS,k=0,coupe=.025)
    m.taille_douce((0,.43,0),(1.24,.47,.69),CHE,BOIS,k=1,coupe=.042)
    m.taille_douce((0,.72,0),(1.29,.125,.73),CLA,BOIS,k=0,coupe=.045)
    for x in (-.47,.47):
      m.taille_douce((x,.43,.344),(.052,.37,.025),OR,LAITON,k=0,coupe=.008)
      for yy in (.29,.56):m.boule((x,yy,.368),(.018,.018,.012),FERN,FER,12,8)
    m.taille_douce((0,.48,.355),(.18,.18,.029),WAL,BOIS,k=0,coupe=.021);m.courbe([(-.09,.51,.38),(0,.43,.425),(.09,.51,.38)],.012,OR,LAITON,12,lisser=True)
    # Affaires personnelles : lettre pliée, peigne épais et tissu roulé séparé.
    m.taille_douce((-.33,.802,.10),(.36,.039,.25),IVO,ÉTOFFE,k=0,coupe=.009)
    m.courbe([(-.49,.823,.21),(-.33,.823,.04),(-.16,.823,.21)],.004,LIN,ÉTOFFE,7)
    m.taille_douce((.27,.813,-.13),(.36,.06,.12),WAL,BOIS,k=0,coupe=.020)
    for i in range(13):
      x=.10+i*.027;m.fut((x,.815,-.073),(x,.815,.035),.009,.006,CLA,BOIS,7)
    m.courbe([(.12,.812,.14),(.25,.812,.17),(.38,.812,.20)],.032,ROUGE,ÉTOFFE,16,lisser=True)
    for x,z in ((.17,.151),(.33,.188)):m.courbe([(x,.812+.035*cos(tau*i/24),z+.035*sin(tau*i/24))for i in range(25)],.0035,LIN,ÉTOFFE,8,lisser=True)

def morning_table(m):
    # Table à tréteaux en A, plateau épais ovale et traverse basse, deux places réelles.
    for x in (-.62,.62):
      for z in (-.29,.29):m.poutre((x,.025,z),(x*.85,.77,z*.58),.12,CHE,BOIS)
      m.poutre((x,.25,-.24),(x,.25,.24),.09,WAL,BOIS)
    m.poutre((-.55,.27,0),(.55,.27,0),.10,WAL,BOIS)
    c=contour_galbe(1.70,.86,exposant=2.35,poire=.035,n=48);r=coquille_galbee(m,c,[(.77,.92,.92),(.796,1,1),(.89,.97,.97),(.906,.90,.90)],CLA,BOIS,lisser=True);fermer_dos(m,r[0],WAL,BOIS);fermer_dos(m,list(reversed(r[-1])),PALE,BOIS)
    m.taille_douce((0,.915,0),(.29,.018,.62),LIN,ÉTOFFE,k=0,coupe=.01)
    for x in (-.48,.48):
      with m.repere(x,.906,0):
        revolution_ouverte(m,[(0,0),(0,.13),(.022,.145),(.073,.17),(.082,.154),(.033,.12),(.018,0)],(0,0,0),IVO,ÉMAIL,n=32)
        if x<0:
          # Gruau et petites graines irrégulières ancrées à la surface, pas une assiette vide.
          m.boule((0,.035,0),(.105,.025,.105),POT,FRUIT,24,10)
          for i in range(13):
            a=i*2.399;r=.069*sqrt((i+.5)/13);m.boule((r*cos(a),.053,r*sin(a)),(.011,.010,.008),LIN,FRUIT,12,8)
        else:
          # Fruits cuits et morceaux distincts, sur le fond réel de la coupelle.
          for xx,zz,r,col in [(-.048,-.025,.040,ROUGE),(.035,-.028,.039,POT),(.045,.044,.034,OLIVE),(-.035,.053,.041,POT)]:m.boule((xx,.017+r*.78,zz),(r,r*.78,r),col,FRUIT,20,10)
      with m.repere(x,.906,-.30):
        revolution_ouverte(m,[(0,0),(0,.055),(.018,.071),(.118,.067),(.126,.055),(.036,.048),(.016,0)],(0,0,0),ROUGE,ÉMAIL,n=32)
      m.courbe([(x-.115,.913,.25),(x+.12,.913,.25)],.008,WAL,BOIS,8)
    with m.repere(0,.921,.03):
      m.boule((0,.067,0),(.125,.067,.09),PALE,FRUIT,36,16)
      for z in (-.044,.003,.048):m.courbe([(-.08,.114,z),(-.03,.129,z),(.044,.12,z)],.004,LIN,FRUIT,7)

def chair_a(m):
    for x in (-.23,.23):
      for z in (-.23,.23):m.poutre((x,.025,z),(x*.87,.46,z*.87),.08,CHE,BOIS)
    m.taille_douce((0,.49,0),(.59,.12,.58),CLA,BOIS,k=0,coupe=.032)
    for x in (-.24,.24):m.poutre((x,.52,-.23),(x*.90,1.15,-.29),.084,WAL,BOIS)
    m.courbe([(-.24,1.09,-.28),(0,1.17,-.28),(.24,1.09,-.28)],.054,CHE,BOIS,16,lisser=True)
    for x in (-.12,0,.12):m.poutre((x,.56,-.23),(x,1.10,-.28),.045,CLA,BOIS)
    # Assise garnie: coussin de tissu gonflé suivant le siège, sans arêtes de bloc.
    with m.repere(0,0,.02):
      c=contour_galbe(.50,.48,exposant=3.0,poire=.045,n=48)
      r=coquille_galbee(m,c,[(.548,.88,.88),(.555,.97,.97),(.568,1.,1.),(.585,.96,.96),(.597,.79,.80),(.604,.49,.50),(.607,.18,.18)],ROUGE,ÉTOFFE,lisser=True)
      fermer_dos(m,r[0],ROUGE,ÉTOFFE);fermer_dos(m,list(reversed(r[-1])),ROUGE,ÉTOFFE)
      m.courbe(list(r[2])+[r[2][0]],.0022,'aa5146',ÉTOFFE,9,lisser=True)

def chair_b(m):
    # Trois pieds et assise ronde, tabouret privé distinct du dossier.
    for i in range(3):
      a=tau*i/3;m.poutre((.28*cos(a),.022,.28*sin(a)),(.19*cos(a),.47,.19*sin(a)),.09,WAL,BOIS)
    c=contour_galbe(.59,.56,exposant=2.0,n=40);r=coquille_galbee(m,c,[(.456,.86,.86),(.48,1.,1.),(.55,.96,.96),(.569,.88,.88)],CHE,BOIS,lisser=True);fermer_dos(m,r[0],WAL,BOIS);fermer_dos(m,list(reversed(r[-1])),CLA,BOIS)
    # Coussin circulaire légèrement asymétrique adapté au tabouret rond, à sommet .639.
    c=contour_galbe(.46,.43,exposant=2.1,poire=.035,n=48)
    r=coquille_galbee(m,c,[(.567,.86,.86),(.575,.97,.97),(.588,1.,1.),(.608,.96,.96),(.625,.78,.79),(.636,.49,.50),(.639,.16,.16)],OLIVE,ÉTOFFE,lisser=True)
    fermer_dos(m,r[0],OLIVE,ÉTOFFE);fermer_dos(m,list(reversed(r[-1])),OLIVE,ÉTOFFE)
    m.courbe(list(r[2])+[r[2][0]],.0022,'87916a',ÉTOFFE,9,lisser=True)

def washstand(m):
    # Petit meuble toilette, bassin véritable et serviette sur barre supportée.
    for x in (-.43,.43):
      for z in (-.28,.28):m.taille_douce((x,.41,z),(.13,.82,.13),CHE,BOIS,k=1,coupe=.023)
    m.taille_douce((0,.31,0),(.96,.10,.65),WAL,BOIS,k=0,coupe=.023)
    m.taille_douce((0,.83,0),(1.16,.13,.73),CLA,BOIS,k=0,coupe=.033)
    with m.repere(-.18,.895,0):revolution_ouverte(m,[(0,0),(0,.12),(.028,.16),(.101,.22),(.125,.226),(.126,.205),(.050,.14),(.017,0)],(0,0,0),IVO,ÉMAIL,n=44)
    with m.repere(.37,.895,-.10):revolution_ouverte(m,[(0,0),(0,.068),(.02,.088),(.12,.084),(.18,.040),(.22,.038),(.225,.026),(.058,.05),(.022,0)],(0,0,0),POT,ÉMAIL,n=32)
    for x in (-.31,.31):m.fut((x,.64,.34),(x,.64,.50),.013,.013,OR,LAITON,12)
    m.fut((-.31,.64,.50),(.31,.64,.50),.017,.017,WAL,BOIS,16)
    # Drapage sur barre : bande épaisse à pli, centre exactement au-dessus de la barre.
    x0=-.22;x1=.23;rows=[(.40,.54),(.55,.557),(.64,.526),(.655,.50),(.642,.474),(.53,.452),(.43,.445)]
    gr=[];low=[]
    for j,(y,z) in enumerate(rows):
      amount=.004 if j==3 else .012
      gr.append([(x0+(x1-x0)*i/16,y-.006*cos(tau*i/16)*(j!=3),z+amount*sin(tau*2*i/16))for i in range(17)])
      low.append([(x,yy,zz-.004) for x,yy,zz in gr[-1]])
    for j in range(len(rows)-1):
      for i in range(16):
        m.face([gr[j][i],gr[j][i+1],gr[j+1][i+1],gr[j+1][i]],LIN,ÉTOFFE)
        m.face([low[j][i],low[j+1][i],low[j+1][i+1],low[j][i+1]],LIN,ÉTOFFE)
      for i in (0,16):m.face([gr[j][i],low[j][i],low[j+1][i],gr[j+1][i]],LIN,ÉTOFFE)
    for j in (0,len(rows)-1):
      for i in range(16):m.face([gr[j][i],low[j][i],low[j][i+1],gr[j][i+1]],ROUGE,ÉTOFFE)
      m.courbe(gr[j],.004,ROUGE,ÉTOFFE,8,lisser=True)

def chevet(m):
    # Petit cabinet personnel à deux traverses, tiroir en retrait et coin de toilette.
    for x in (-.26,.26):
      for z in (-.22,.22):m.taille_douce((x,.25,z),(.11,.50,.11),WAL,BOIS,k=0,coupe=.022)
    m.taille_douce((0,.25,0),(.57,.085,.49),CHE,BOIS,k=1,coupe=.024)
    m.taille_douce((0,.46,0),(.62,.27,.54),CLA,BOIS,k=0,coupe=.032)
    m.taille_douce((0,.472,.279),(.48,.16,.026),CHE,BOIS,k=1,coupe=.018)
    m.courbe([(-.10,.473,.292),(0,.445,.323),(.10,.473,.292)],.011,OR,LAITON,10,lisser=True)
    m.taille_douce((0,.61,0),(.73,.09,.63),WAL,BOIS,k=0,coupe=.035)
    # Livret de comptes privé, couverture distincte et lanière en cuir.
    m.taille_douce((-.15,.67,.06),(.24,.030,.34),ROUGE,ÉTOFFE,k=0,coupe=.009)
    m.taille_douce((-.15,.692,.06),(.223,.018,.325),IVO,ÉTOFFE,k=0,coupe=.006)
    m.taille_douce((-.15,.709,.06),(.24,.018,.34),ROUGE,ÉTOFFE,k=0,coupe=.006)
    m.courbe([(-.23,.719,-.093),(-.23,.720,.06),(-.23,.719,.22)],.004,OR,ÉTOFFE,8)
    # Récipient à onguent, col fermé par bouchon en bois.
    with m.repere(.19,.654,-.09):
      revolution_ouverte(m,[(0,0),(0,.072),(.034,.091),(.12,.083),(.156,.042),(.181,.044),(.184,.036),(.06,.040),(.013,0)],(0,0,0),OLIVE,ÉMAIL,n=32)
      m.taille_douce((0,.179,0),(.073,.043,.073),CLA,BOIS,k=0,coupe=.010)
    # Linge plié en tablette basse, vraie épaisseur et bords cousus.
    for k in range(3):m.taille_douce((-.02,.312+k*.042,.02),(.37,.042,.32),[LIN,IVO,OLIVE][k],ÉTOFFE,k=0,coupe=.015)

def desserte(m):
    # Desserte du foyer, construction distincte (deux joues percées et traverse).
    for x in (-.38,.38):
      m.taille_douce((x,.10,0),(.17,.20,.63),WAL,BOIS,k=1,coupe=.028)
      m.taille_douce((x,.544,-.205),(.13,1.08,.14),CHE,BOIS,k=0,coupe=.022)
      m.poutre((x,.17,.22),(x,.91,-.205),.091,WAL,BOIS)
    for y in (.22,.59,.97):
      m.taille_douce((0,y,0),(.88,.09,.60),CLA,BOIS,k=0,coupe=.029)
      m.taille_douce((0,y-.078,-.23),(.75,.064,.08),CHE,BOIS,k=0,coupe=.016)
    # Pot de réserve ventru et couvercle légèrement convexe, panier et torchon plié.
    with m.repere(-.20,1.015,-.03):
      revolution_ouverte(m,[(0,0),(0,.112),(.035,.145),(.16,.18),(.27,.151),(.325,.083),(.338,.086),(.344,.072),(.10,.105),(.022,0)],(0,0,0),POT,ÉMAIL,n=48)
      m.boule((0,.344,0),(.094,.021,.094),WAL,BOIS,24,12);m.boule((0,.371,0),(.031,.029,.031),CLA,BOIS,20,10)
    with m.repere(.24,1.015,.08):
      revolution_ouverte(m,[(0,0),(0,.118),(.04,.137),(.095,.167),(.12,.168),(.12,.153),(.044,.109),(.014,0)],(0,0,0),LIN,BOIS,n=32)
      for x,z,r in [(-.06,.02,.048),(.022,-.043,.056),(.064,.05,.044)]:m.boule((x,.013+r,z),(r,r,r),[ROUGE,POT,OLIVE][int((x+.1)*10)%3],FRUIT,24,12)
    for y,c in [(.635,IVO),(.683,LIN),(.731,ROUGE)]:m.taille_douce((0,y+.024,.06),(.58,.048,.36),c,ÉTOFFE,k=0,coupe=.018)
    with m.repere(0,.265,0):
      revolution_ouverte(m,[(0,0),(0,.17),(.025,.19),(.17,.245),(.19,.24),(.19,.222),(.03,.16),(.013,0)],(0,0,0),CHE,BOIS,n=48)
    for y,r in ((.36,.215),(.395,.230),(.435,.245)):m.courbe([(r*cos(tau*i/48),y,r*sin(tau*i/48))for i in range(49)],.008,WAL,BOIS,8,lisser=True)

def ameu(d):
    for row in [('EtabliBrins663',hero_bench,HERO[0],HERO[1],0,HERO[2]),('Ratelier663',broom_rack,3.8,-2.9,0,0),('Fibres663',fiber_shelf,-4.2,-6.9,0,0),('BacCopeaux663',basket_tray,3.6,-7.2,0,.15),('Couche663',private_bed,-3.65,-3.65,H,0),('Coffre663',keepsake_chest,-4.55,-6.35,H,.35),('TablePetitDej663',morning_table,3.55,-3.65,H,0),('Chaise663',chair_a,2.30,-3.65,H,-pi/2),('Tabouret663',chair_b,4.77,-3.65,H,pi/2),('Toilette663',washstand,4.45,-7.25,H,0),('Chevet663',chevet,-5.15,-3.85,H,0),('Desserte663',desserte,5.8,-5.40,H,-pi/2)]:poser_auto(d,*row)
    m=d.lot('Textiles663')
    for x,y,z,w,l,ton,c in ((-2.6,0,-2.7,3.5,2.6,OLIVE,LIN),(3.8,0,-2.9,2.8,1.4,ROUGE,LIN),(-3.65,H,-3.65,2.95,2.8,ROUGE,IVO),(3.55,H,-3.65,3.5,2.6,OLIVE,LIN)):
      m.taille_douce((x,y+.012,z),(w,.024,l),ton,ÉTOFFE,k=0,coupe=.02)
      for zz in (z-l*.44,z+l*.44):couture(m,(x-w*.44,y+.027,zz),(x+w*.44,y+.027,zz),c,ÉTOFFE,intervalle=.067,longueur=.022)
    # Suspensions localisées sous les solives exactes du rez, pas dans le vide de trémie.
    z0=-8.70;z1=ZR;n=max(1,round((z1-z0)/1.72));zs=[z0+(i+.5)*(z1-z0)/n for i in range(n)]
    for x,z,energy in [(-2.6,-2.6,2.05),(3.8,-2.9,1.5),(-4.2,-6.9,1.75),(3.6,-7.2,1.45)]:
      zz=min(zs,key=lambda t:abs(t-z));c=H-.28-.093-.1095+.006;suspension(d,x,zz,c-.37,c,taille=.43,teinte='ffcf95',niveau=energy,rayon=5.0,mouvement=.38)
    for x,z,energy in [(-3.65,-3.65,1.45),(3.55,-3.65,1.9),(4.45,-7.25,1.2)]:
      c=H+U-.25+.004;suspension(d,x,z,c-.39,c,taille=.40,teinte='ffdeae',niveau=energy,rayon=4.8,mouvement=.32)

def construire(cle=CLE):
    d=Interieur(ID,'Le brossier des passages','Porte de l’atelier des balais et brosses',SEUIL,DEHORS,ambiance='logis',recul=2.12)
    target=hero_point(-.47,1.12,.17);accueil=1.65;dx=target[0];dz=target[2]+accueil
    d.plan.update(superpose=True,court='Brossier des passages',largeur_entree=1.40,largeur_sortie=1.40,portee=3.2,accueil=accueil,orientation_accueil=math.atan2(-dx,-dz),regard=math.atan2(target[1]-1.67,math.hypot(dx,dz)),eclairage={'fond':'c7b9a1','ambiant':'ebd3a9','energie':.31,'brume':'e2d9c9','densite':.0014,'lueur':.34})
    architecture(d);ameu(d)
    station=hero_point(.0,0,1.72)
    entries=[('Arrivée, brosses en cours','entree',0,-accueil,0,target),('Mise en brins','etabli',station[0],station[2],0,target),('Balais rangés','ratelier',3.80,-1.42,0,(3.80,1.0,-2.9)),('Fibres et ligatures','fibres',-4.20,-5.34,0,(-4.2,.92,-6.9)),('Bac de copeaux','copeaux',3.6,-5.90,0,(3.6,.43,-7.20)),('Repos du brossier','lit',-1.95,-3.65,H,(-3.65,H+.76,-3.65)),('Livret personnel','chevet',-5.15,-2.61,H,(-5.15,H+.70,-3.85)),('Linge et peigne privé','coffre',-5.25,-5.05,H,(-4.55,H+.80,-6.35)),('Repas du matin','repas',3.55,-2.10,H,(3.55,H+.97,-3.65)),('Siège dossier','chaise',2.30,-2.40,H,(2.30,H+.64,-3.65)),('Tabouret rond','tabouret',4.77,-2.40,H,(4.77,H+.605,-3.65)),('Réserves du petit déjeuner','desserte',4.46,-5.40,H,(5.8,H+1.10,-5.40)),('Toilette et essui-main','toilette',4.45,-5.87,H,(4.45,H+.97,-7.25))]
    chemin(d,entries,VOLS)
    for key,base,target,fov in [('detail_brins','etabli',hero_point(-.45,1.05,.14),46),('detail_presse','etabli',hero_point(-.72,1.15,-.36),47),('detail_manche','etabli',hero_point(.828,.988,-.089),47),('detail_balais','ratelier',(3.8,.58,-2.83),48),('detail_ratelier','ratelier',(3.8,1.35,-3.00),49),('detail_ligature','fibres',(-4.20,.858,-6.77),47),('detail_copeaux','copeaux',(3.6,.32,-7.20),49),('detail_lit','lit',(-3.65,H+.755,-3.60),52),('detail_oreiller','lit',(-3.65,H+.814,-4.35),48),('detail_chevet','chevet',(-5.15,H+.72,-3.85),48),('detail_desserte','desserte',(5.77,H+1.22,-5.20),48),('detail_coffre','coffre',(-4.55,H+.813,-6.35),50),('detail_repas','repas',(3.55,H+.96,-3.65),48),('detail_chaise','chaise',(2.30,H+.70,-3.65),50),('detail_tabouret','tabouret',(4.77,H+.604,-3.65),47),('detail_toilette','toilette',(4.27,H+.97,-7.25),47),('detail_serviette','toilette',(4.45,H+.57,-6.75),46)]:
        v=d.plan['vues'][base];d.vue(key,tuple(v[:3]),target,fov,0)
    # Tous les yeux natifs sont à 1.67m des pieds, sans dérogation caméra haute.
    for v in d.plan['vues'].values():v[7]=0
    return d
if __name__=='__main__':main()
