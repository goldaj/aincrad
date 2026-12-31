"""E05219 — atelier des jeux décoratifs fictifs, aucune règle ni mise."""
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
    # Same historic conservative collision envelope after lowering cloth; the
    # seam changes its outer z bound by only 3.9 micrometres. Refuse real drift.
    if nom=="Banc5219":
        lo,hi=-6.396703624010086,-5.6029999918937685
        if mn[2]<lo-1e-8 or mx[2]>hi+1e-8:raise ValueError("Banc hors enveloppe historique")
        mn[2],mx[2]=lo,hi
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


def textile_drape(m, centre, w,l, couleur,matiere, *, largeur_support, longueur_support, amplitude=.012, chute=.10, nx=24,nz=24,ep=.012, graine=0, support_top=None):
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
        height=cy+fold-chute*max(tx,tz)**1.35
        # A thin solid textile must not levitate over its real support.
        # Constrain only vertices above the plateau; the exterior drape remains free.
        if support_top is not None and px==0 and pz==0:
            # A padded textile can have a wavy top while its underside rests
            # on the flat support. Vary thickness rather than levitate the cloth.
            height=support_top-.001 if bas else max(height,support_top+ep-.001)
        else:height-=bas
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

# Primitive jeux_plateaux.py SHA256 8298fc216202958aa7d4c8d6fc263424dc15a8acfd6046794d7ddbe352c95910
"""Original, non-functional ornamental board and token geometries (metric Y up)."""
from math import sin,cos,pi,tau,sqrt,isfinite
import random

def grille_hexagonale(r,anneaux,jeu):
    if not (isfinite(r) and isfinite(jeu) and .02<=r<=.5 and 0<jeu<r*.25 and type(anneaux) is int and 1<=anneaux<=5):raise ValueError("Grille hors domaine")
    # Axial hex grid; six vertices rotated point-up. Centers retain gap jeu.
    points=[];pas=r+jeu/sqrt(3)
    for q in range(-anneaux,anneaux+1):
      for s in range(-anneaux,anneaux+1):
        if max(abs(q),abs(s),abs(q+s))>anneaux:continue
        x=sqrt(3)*pas*(q+s/2);z=1.5*pas*s
        points.append((q,s,x,z,[(x+r*cos(pi/6+tau*i/6),z+r*sin(pi/6+tau*i/6)) for i in range(6)]))
    return points

def palets_origines(r,h,*,lobes=3,phase=0,n=48):
    if not (all(isfinite(v) for v in (r,h,phase)) and .015<=r<=.20 and .006<=h<=.20 and type(lobes) is int and 3<=lobes<=9 and type(n) is int and 24<=n<=96 and n%4==0):raise ValueError("Palet hors domaine")
    v=[];f=[]
    for y,k in ((0,.91),(.15*h,1),(.72*h,1),(h,.84)):
       for i in range(n):
        a=tau*i/n;d=k*r*(1+.07*cos(lobes*a+phase));v.append((d*cos(a),y,d*sin(a)))
    for j in range(3):
      for i in range(n):
       k=(i+1)%n;f.append([j*n+i,(j+1)*n+i,(j+1)*n+k,j*n+k])
    b=len(v);v.append((0,0,0));t=len(v);v.append((0,h,0))
    for i in range(n):
      k=(i+1)%n;f.extend(([b,i,k],[t,3*n+k,3*n+i]))
    return v,f

def ajouter_palet(m,o,r,h,ton,mat,**kw):
    v,f=palets_origines(r,h,**kw);x,y,z=o
    for face in f:m.face([(x+v[i][0],y+v[i][1],z+v[i][2]) for i in face],ton,mat)

from maillage import PATE
CLE='e05219';SCENE='E05219';ID=105219;VARIANTE=11
SEUIL=(4613.724648743,2345.077365723);DEHORS=(.256289364,-.966600105)
W=19.662933938;D=11.820138042;H=3.970732284;U=3.438868673;T=H+U
SX=1.181666703;SY=1.105745554;SZ=1.154310356;DW=2.670566749;DH=3.031954309
X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=-X+.12;XR=X-.12;ZL=BACK+.12;ZR=FRONT-.12
LEVELS=(0,H,T);VOLS=((-7.55,-.28,-9.60,1.56),(7.55,1.19,-2.36,1.56))
N='463a35';CH='887057';M='ad8a66';F='694e3e';OR='b89d64';IVO='dfd2ad';LIN='d0c3a6';NUIT='334f64';VERT='596e60';ROUGE='914e3b';SAUGE='87968a';POT='aa7455';BOIS_FENETRE=NUIT
TEINTES=(NUIT,ROUGE,VERT,OR,N,IVO)

def architecture(d):
    enveloppe(d,('d7c8ae','e0d1b3','e5d6be'),NUIT)
    sol(d,XL,XR,ZL,ZR,teintes=('9d8b72','ac9b83','b7a58d'),mat=GRÈS,module=(.66,.47))
    mur(d,2.85,-5.42,5.25,H-.26,a=pi/2,cloison=True,ep=.19,ton='d3c3a7',bois=N,lambris=.86,baies=[huis(.35,2.42,2.28,modele='AccesAtelier')])
    sol_avec_tremie(d,VOLS[0],H,('ba9f82','9c8668','c5a98b'));vol_et_garde(d,VOLS[0],0,H,N,20)
    # Cloison limitée au fond, entre salon de découverte et rangements.
    mur(d,1.55,-7.10,4.35,U-.22,y=H,a=pi/2,cloison=True,ep=.19,ton='e0d1b3',bois=VERT,lambris=.73,baies=[huis(.10,1.90,2.16,modele='VersSalon')])
    sol_avec_tremie(d,VOLS[1],T,('c3ae91','baa184','a48c70'));vol_et_garde(d,VOLS[1],H,T,N,18)
    mur(d,-1.65,-7.0,6.20,U-.22,y=T,a=pi/2,cloison=True,ep=.19,ton='e5d6be',bois=CH,lambris=.75,baies=[huis(.5,2.0,2.1,modele='VersLogis')])
    poutres(d,XL,XR,-7.65,ZR,H-.28,fermer=False,ton=N,portee=1.86,aisseliers=True)
    poutres(d,XL,XR,ZL,-4.20,T-.26,fermer=False,ton=CH,portee=1.9,aisseliers=True)
    poutres(d,XL,XR,ZL,ZR,T+U-.25,ton=N,portee=1.92,aisseliers=True)

def hex_tile(m,poly,y,h,ton):
    x=sum(x for x,z in poly)/6;z=sum(z for x,z in poly)/6
    rs=[[(x+(a-x)*k,y+b,z+(c-z)*k) for a,c in poly] for b,k in ((0,.91),(.002,1),(.72*h,1),(h,.94))]
    for a,b in zip(rs,rs[1:]):
      for i in range(6):j=(i+1)%6;m.face([a[i],b[i],b[j],a[j]],ton,BOIS)
    m.face(rs[0],ton,BOIS);m.face(list(reversed(rs[-1])),ton,BOIS)

def pion_sculpte(m,r,forme,ton):
    # Trois silhouettes de jetons sculptés originales, sans référence à un jeu réel.
    ajouter_palet(m,(0,0,0),r*.48,.023,ton,BOIS,lobes=5,phase=forme,n=48)
    c=[(cos(tau*i/48),sin(tau*i/48)) for i in range(48)]
    if forme%3==0:pts=[(.023,r*.28,r*.28),(.035,r*.30,r*.30),(.070,r*.20,r*.20),(.105,r*.34,r*.34),(.115,r*.19,r*.19)]
    elif forme%3==1:pts=[(.023,r*.33,r*.24),(.036,r*.28,r*.28),(.061,r*.30,r*.30),(.080,r*.38,r*.26),(.091,r*.31,r*.21)]
    else:pts=[(.023,r*.28,r*.28),(.036,r*.25,r*.25),(.064,r*.33,r*.33),(.088,r*.24,r*.24),(.101,r*.13,r*.13)]
    rings=coquille_galbee(m,c,pts,ton,BOIS,lisser=True)
    fermer_dos(m,rings[0],ton,BOIS);fermer_dos(m,list(reversed(rings[-1])),ton,BOIS)
    m.courbe(rings[1]+[rings[1][0]],.0018,OR,LAITON,8,lisser=True)

def cadre_plateau(m,x,y,z,*,r=.084,n=3,seed=1):
    g=grille_hexagonale(r,n,.003);low=min(p[2] for p in g)-r-.07;high=-low
    # Plateau octogonal en gabarit métrique, tuiles dans relief distinct.
    with m.repere(x,y,z):
      m.taille_douce((0,.027,0),(2*high,.054,2*high),N,BOIS,k=0,coupe=.047)
      for q,s,xx,zz,p in g:
        v=max(abs(q),abs(s),abs(q+s));ton=IVO if (q+s)%2 else M
        if v==n:ton=NUIT if (q-s)%2 else VERT
        elif v==0:ton=OR
        hex_tile(m,p,.054,.014,ton)
      for q,s,xx,zz,p in g:
        if (q,s) in ((-n,1),(-1,-1),(0,1),(n-1,-1),(1,1)):
          with m.repere(xx,.068,zz):
             pion_sculpte(m,r,(q-s)%3,ROUGE if q<0 else NUIT)
      for xx,zz in ((low+.035,low+.035),(high-.035,low+.035),(low+.035,high-.035),(high-.035,high-.035)):m.fut((xx,.025,zz),(xx,.058,zz),.014,.011,OR,LAITON,12)

def plateau_jouet(m):
    # Table de démonstration à piètement croisé et traverse clavée, plateau long galbé.
    for x in (-.70,.70):
      m.poutre((x-.29,.061,-.48),(x+.27,.73,.43),.12,N,BOIS);m.poutre((x+.29,.065,.48),(x-.27,.73,-.43),.14,CH,BOIS)
      m.taille_douce((x,.25,0),(.58,.14,.12),OR,BOIS,k=2,coupe=.018)
    m.taille_douce((0,.39,0),(1.6,.135,.14),N,BOIS,k=0,coupe=.02)
    c=contour_galbe(2.30,1.62,exposant=3.1,poire=.09,n=64);r=coquille_galbee(m,c,[(.75,.95,.95),(.80,1,1),(.89,1,1),(.92,.97,.96)],M,BOIS,lisser=True,uv_scale=(1.,1.));fermer_dos(m,r[0],N,BOIS);fermer_dos(m,list(reversed(r[-1])),CH,BOIS)
    cadre_plateau(m,-.30,.920,0,r=.082,n=3,seed=5219)
    # Étui ouvert visible à droite, son contenu n'est pas fonctionnel.
    m.taille_douce((.72,.943,.12),(.39,.046,.64),N,BOIS,k=0,coupe=.016)
    for x in (.534,.906):m.taille_douce((x,1.01,.12),(.035,.088,.64),M,BOIS,k=1,coupe=.012)
    for z in (-.178,.418):m.taille_douce((.72,1.01,z),(.32,.088,.035),M,BOIS,k=1,coupe=.012)
    for j in range(4):ajouter_palet(m,(.72,.966,-.10+j*.132),.054,.035+(.013 if j%2 else 0),TEINTES[j],BOIS,lobes=3+j,phase=j,n=48)
    patine_zone(m,(.80,.921,-.43),.26,.24,'9c7d60',BOIS,n=20,graine=5219)

def chevalet(m):
    # Démonstrateur frontal de casse-tête, socles triangulaires et panneau en relief.
    for x in (-.62,.62):
      m.poutre((x,.035,-.39),(x,1.98,-.10),.12,N,BOIS)
      m.poutre((x,.055,.40),(x,1.32,-.12),.10,CH,BOIS)
      m.taille_douce((x,.07,0),(.20,.14,.86),CH,BOIS,k=0,coupe=.034)
    m.taille_douce((0,.63,-.12),(1.36,.16,.13),N,BOIS,k=2,coupe=.018)
    m.taille_douce((0,1.36,-.105),(1.55,1.24,.12),N,BOIS,k=2,coupe=.054)
    # Hexagonal facets on a vertical plane, physically separated by thin joints.
    for q,s,x,z,pol in grille_hexagonale(.094,2,.005):
      points=[(a,b+1.36) for a,b in pol]
      col=NUIT if (q+s)%2 and max(abs(q),abs(s),abs(q+s))==2 else OR if q==s==0 else IVO if (q-s)%2 else VERT
      back=[(a,b,-.044) for a,b in points];front=[(a,b,-.025) for a,b in points]
      m.face(front,col,BOIS);m.face(list(reversed(back)),col,BOIS)
      for j in range(6):k=(j+1)%6;m.face([back[j],back[k],front[k],front[j]],col,BOIS)
    for x in (-.60,.60):
      for y in (.82,1.90):m.disque(x,y,-.041,.021,OR,LAITON,20,.034)
    m.taille_douce((0,.70,.065),(1.38,.12,.43),M,BOIS,k=0,coupe=.032)
    for j in range(4):ajouter_palet(m,(-.42+j*.28,.760,.12),.07,.041,TEINTES[j],BOIS,lobes=3+j,n=48)

def meuble_exposition(m):
    # Casier asymétrique à étagères obliques, réserves en bas.
    for x in (-.83,.83):
      for z in (-.27,.27):m.taille_douce((x,.09,z),(.15,.18,.15),N,BOIS,k=1,coupe=.026)
      m.taille_douce((x,1.17,0),(.16,2.03,.62),CH,BOIS,k=1,coupe=.028)
    m.taille_douce((0,1.19,-.30),(1.53,2.00,.10),N,BOIS,k=0,coupe=.018)
    for y in (.22,.84,1.47,2.22):m.taille_douce((0,y,0),(1.58,.105,.585),M,BOIS,k=0,coupe=.025)
    for i,x in enumerate((-.43,.33)):
       m.taille_douce((x,.51,0),(.64,.42,.55),TEINTES[i],BOIS,k=0,coupe=.025);m.courbe([(x-.09,.52,.279),(x,.45,.335),(x+.09,.52,.279)],.013,OR,LAITON,14,lisser=True)
    for i,x in enumerate((-.48,.02,.49)):
       for h in (.893,1.523):
          with m.repere(x,h,.03):
            m.taille_douce((0,.034,0),(.42,.068,.40),TEINTES[(i+2)%6],BOIS,k=0,coupe=.021)
            for j in range(3):ajouter_palet(m,((j-1)*.107,.068,.0),.044,.027+i*.008,TEINTES[(j+i+3)%6],BOIS,lobes=3+j,phase=i,n=32)
    for x in (-.83,.83):
      for y in (.30,1.44,2.18):m.fut((x,y,.30),(x,y,.327),.018,.016,OR,LAITON,14)

def etabli_plateaux(m):
    # Établi de marqueterie, petites pièces et formes assemblées, sans procédé réel.
    for x in (-1.0,1.0):
      for z in (-.40,.40):m.taille_douce((x,.44,z),(.16,.88,.16),N,BOIS,k=1,coupe=.034)
      m.taille_douce((x,.31,0),(.11,.14,.74),CH,BOIS,k=2,coupe=.019)
    m.taille_douce((0,.30,.0),(2.06,.08,.54),M,BOIS,k=0,coupe=.016)
    for z in (-.35,0,.35):m.taille_douce((0,.95,z),(2.38,.14,.34),CH,BOIS,k=0,coupe=.020)
    m.taille_douce((-.72,1.047,-.05),(.58,.054,.70),N,BOIS,k=0,coupe=.027)
    for k in range(4):
      m.taille_douce((-.90+k*.12,1.10,-.1),(.100,.052,.44),TEINTES[k],BOIS,k=0,coupe=.008)
    # Plateau témoin en cours, éléments hexagonaux séparés.
    cadre_plateau(m,.20,1.02,-.11,r=.061,n=2,seed=12)
    m.taille_douce((.91,1.051,.20),(.29,.062,.36),N,BOIS,k=0,coupe=.022)
    for j in range(4):
      x=.82+(j%2)*.13;z=.11+(j//2)*.18
      m.fut((x,1.095,z-.047),(x,1.098,z+.063),.022,.026,M,BOIS,24)
      m.fut((x,1.098,z+.063),(x,1.098,z+.107),.009,.008,OR,LAITON,16)
    patine_zone(m,(-.13,1.022,.38),.53,.18,'947d67',BOIS,n=22,graine=10)

def rangement(m):
    # Grande desserte à compartiments et poignées à anse, échantillons non répétitifs.
    for x in (-.70,.70):
      for z in (-.25,.25):m.taille_douce((x,.106,z),(.16,.212,.16),N,BOIS,k=1,coupe=.026)
    m.taille_douce((0,.69,0),(1.62,.93,.68),CH,BOIS,k=0,coupe=.033)
    m.taille_douce((0,1.20,0),(1.72,.11,.76),M,BOIS,k=0,coupe=.032)
    for k,(x,y) in enumerate(((-.39,.45),(.39,.45),(-.39,.86),(.39,.86))):
      m.taille_douce((x,y,.353),(.68,.35,.024),VERT if k in (0,3) else M,BOIS,k=0,coupe=.015)
      m.courbe([(x-.10,y,.372),(x-.06,y-.04,.422),(x+.06,y-.04,.422),(x+.10,y,.372)],.012,OR,LAITON,12,lisser=True)
    # Pochettes et boîtes de jeux de voyage, chacune distincte.
    for i,x in enumerate((-.55,.0,.55)):
      c=contour_galbe(.41,.44,exposant=4.5,n=48)
      with m.repere(x,1.255,0):
       r=coquille_galbee(m,c,[(0,.86,.92),(.04,1,1),(.13+i*.04,1,1),(.18+i*.04,.86,.89)],TEINTES[i],BOIS,lisser=True);fermer_dos(m,r[0],N,BOIS);fermer_dos(m,list(reversed(r[-1])),TEINTES[i],BOIS)
       m.taille_douce((0,.09,.221),(.105,.08,.026),OR,LAITON,k=0,coupe=.012)

def tabouret(m):
    # Assise tripode et coussin épais, bleu et bordure cousue.
    for i in range(3):
      a=tau*i/3;m.poutre((.28*cos(a),.02,.28*sin(a)),(.22*cos(a),.49,.22*sin(a)),.105,N,BOIS)
    c=contour_galbe(.66,.62,exposant=2.7,n=48);r=coquille_galbee(m,c,[(.49,.89,.92),(.52,1,1),(.61,1,1),(.64,.89,.90)],M,BOIS,lisser=True);fermer_dos(m,r[0],N,BOIS);fermer_dos(m,list(reversed(r[-1])),M,BOIS)
    r=coquille_galbee(m,c,[(.641,.87,.90),(.675,.95,.95),(.73,.88,.89),(.754,.80,.83)],NUIT,ÉTOFFE,lisser=True);fermer_dos(m,r[0],NUIT,ÉTOFFE);fermer_dos(m,list(reversed(r[-1])),NUIT,ÉTOFFE)
    m.courbe(r[-2]+[r[-2][0]],.004,IVO,ÉTOFFE,8,lisser=True)

def table_salon(m):
    # Salon haut : table ronde à pied en trois branches, autre plateau et pions.
    for i in range(3):
     a=tau*i/3;m.poutre((.57*cos(a),.025,.57*sin(a)),(.18*cos(a),.68,.18*sin(a)),.14,N,BOIS)
    m.taille_douce((0,.48,0),(.28,.65,.28),CH,BOIS,k=1,coupe=.048)
    contour=contour_galbe(1.69,1.69,n=64);r=coquille_galbee(m,contour,[(.79,.94,.94),(.82,1,1),(.91,1,1),(.94,.94,.94)],M,BOIS,lisser=True);fermer_dos(m,r[0],N,BOIS);fermer_dos(m,list(reversed(r[-1])),M,BOIS)
    # Jeu de parcours radial abstrait, sans règles ni jeu d'argent.
    for k in range(12):
      a=tau*k/12
      ajouter_palet(m,(.53*cos(a),.94,.53*sin(a)),.082,.021,IVO if k%2 else ROUGE,BOIS,lobes=3+(k%4),phase=a,n=32)
    m.taille_douce((0,.964,0),(.34,.048,.34),NUIT,BOIS,k=0,coupe=.04)
    for k in range(4):
      a=tau*k/4;ajouter_palet(m,(.108*cos(a),.988,.108*sin(a)),.043,.065,TEINTES[k],BOIS,lobes=5+k%3,n=32)

def fauteuil(m):
    # Fauteuil du salon de jeu : accoudoirs courbes et étoffe rayée.
    for x in (-.33,.33):
      for z in (-.30,.30):m.poutre((x,.025,z),(x*.93,.53,z*.90),.11,N,BOIS)
      m.courbe([(x,.55,-.29),(x,.93,-.33),(x,.98,-.21),(x,.86,.24),(x,.55,.25)],.065,CH,BOIS,12,lisser=True)
    m.taille_douce((0,.55,0),(.76,.14,.73),CH,BOIS,k=0,coupe=.043)
    m.taille_douce((0,.672,.015),(.68,.112,.62),ROUGE,ÉTOFFE,k=0,coupe=.045)
    m.taille_douce((0,.98,-.28),(.67,.54,.16),ROUGE,ÉTOFFE,k=2,coupe=.05)
    for z in (-.21,.23):couture(m,(-.28,.73,z),(.28,.73,z),IVO,ÉTOFFE,intervalle=.043,longueur=.016)

def banc_lecture(m):
    # Banc bas de la salle haute: soubassement plein, plaid et album.
    for x in (-.75,.75):
      for z in (-.29,.29):m.taille_douce((x,.08,z),(.14,.16,.14),N,BOIS,k=1,coupe=.029)
    m.taille_douce((0,.313,0),(1.78,.314,.66),N,BOIS,k=1,coupe=.05)
    m.taille_douce((0,.50,0),(1.86,.08,.70),M,BOIS,k=0,coupe=.029)
    m.taille_douce((-.40,.616,0),(.78,.15,.57),VERT,ÉTOFFE,k=0,coupe=.043)
    b=textile_drape(m,(.45,.568,0),.88,.749,LIN,ÉTOFFE,largeur_support=.88,longueur_support=.70,amplitude=.014,chute=.12,nx=24,nz=24,ep=.012,graine=5219,support_top=.54)
    for bord in b[1:]:m.courbe(bord,.004,NUIT,ÉTOFFE,8,lisser=True)
    m.taille_douce((-.38,.711,.01),(.40,.040,.29),NUIT,BOIS,k=0,coupe=.015)
    m.taille_douce((-.38,.729,.01),(.36,.035,.275),IVO,ÉTOFFE,k=0,coupe=.010)

def bureau(m):
    # Bureau en console, maquette de plateaux et carnet de projets privés.
    for x in (-.52,.52):
      for z in (-.29,.29):m.poutre((x,.025,z),(x*.91,.72,z*.92),.10,N,BOIS)
    m.taille_douce((0,.77,0),(1.32,.16,.78),CH,BOIS,k=0,coupe=.046)
    m.taille_douce((-.35,.65,.40),(.50,.15,.035),VERT,BOIS,k=0,coupe=.013)
    m.courbe([(-.42,.65,.421),(-.35,.61,.452),(-.28,.65,.421)],.012,OR,LAITON,10,lisser=True)
    m.taille_douce((-.28,.867,.0),(.52,.034,.53),NUIT,BOIS,k=0,coupe=.010)
    for x in (-.40,-.16):
      m.taille_douce((x,.890,0),(.22,.012,.48),IVO,ÉTOFFE,k=0,coupe=.004)
      for z in (-.16,-.08,0,.08,.16):m.taille_douce((x,.898,z),(.16,.002,.003),'8a806b',BOIS,k=0,coupe=.0005)
    for i in range(3):ajouter_palet(m,(.15+i*.13,.85,-.16),.044,.035,TEINTES[i+2],BOIS,lobes=3+i,n=32)
    m.fut((.20,.865,.21),(.49,.865,.28),.008,.006,N,BOIS,12)

def armoire(m):
    # Armoire du dernier étage, objets personnels et textile plié.
    for x in (-.66,.66):
      for z in (-.29,.29):m.taille_douce((x,.09,z),(.14,.18,.14),N,BOIS,k=0,coupe=.026)
      m.taille_douce((x,1.19,0),(.14,2.02,.64),CH,BOIS,k=1,coupe=.032)
    m.taille_douce((0,1.184,-.31),(1.26,1.992,.10),N,BOIS,k=0,coupe=.019)
    for y in (.22,.93,1.48,2.22):m.taille_douce((0,y,0),(1.28,.09,.65),M,BOIS,k=0,coupe=.026)
    for i,x in enumerate((-.32,.32)):
      m.taille_douce((x,.55,.334),(.55,.56,.035),NUIT if i else VERT,BOIS,k=0,coupe=.023)
      m.courbe([(x-.06,.56,.356),(x,.51,.405),(x+.06,.56,.356)],.011,OR,LAITON,10,lisser=True)
    for i in range(3):m.taille_douce((-.31,1.00+i*.055,.08),(.44,.055,.43),[IVO,ROUGE,LIN][i],ÉTOFFE,k=0,coupe=.016)
    m.taille_douce((.35,1.06,0),(.38,.17,.42),N,BOIS,k=0,coupe=.04)
    revolution_ouverte(m,[(0,0),(0,.065),(.04,.095),(.21,.10),(.25,.088),(.248,.075),(.08,.063),(.025,.045),(.0251,0)],(.36,1.525,.08),POT,ÉMAIL,n=32)
    m.taille_douce((-.29,1.575,.02),(.37,.10,.39),ROUGE,BOIS,k=0,coupe=.022)

def lit(m):
    # Lit du dernier étage, piètement mortaisé et tête basse avec motif bois en losange.
    for x in (-.74,.74):
      for z in (-1.00,1.0):m.taille_douce((x,.31,z),(.15,.62,.18),N,BOIS,k=1,coupe=.027)
      m.taille_douce((x,.48,0),(.14,.18,2.10),CH,BOIS,k=2,coupe=.023)
    m.taille_douce((0,.64,0),(1.58,.18,2.20),N,BOIS,k=2,coupe=.04)
    m.taille_douce((0,.84,0),(1.49,.22,2.12),IVO,ÉTOFFE,k=2,coupe=.053)
    # Bords cousus et couette drapée à support réel .95.
    b=textile_drape(m,(0,.979,.22),1.71,1.53,VERT,ÉTOFFE,largeur_support=1.49,longueur_support=1.53,amplitude=.012,chute=.14,nx=28,nz=28,ep=.014,graine=23,support_top=.95)
    for bord in b[1:]:m.courbe(bord,.004,IVO,ÉTOFFE,8,lisser=True)
    for x in (-.36,.36):
     with m.repere(x,.95,-.72):
      c=contour_galbe(.66,.44,exposant=3.7,n=48);r=coquille_galbee(m,c,[(0,.86,.86),(.034,1,1),(.10,.92,.92),(.16,.58,.60)],LIN,ÉTOFFE,lisser=True);fermer_dos(m,r[0],LIN,ÉTOFFE);fermer_dos(m,list(reversed(r[-1])),LIN,ÉTOFFE)
    for x in (-.71,.71):m.poutre((x,.58,-1.03),(x,1.49,-1.08),.10,N,BOIS)
    m.taille_douce((0,1.18,-1.06),(1.36,.58,.11),CH,BOIS,k=2,coupe=.06)
    for x in (-.38,0,.38):
      pts=[(x-.16,1.17,-.994),(x,1.38,-.994),(x+.16,1.17,-.994),(x,.98,-.994)]
      for a,b in zip(pts,pts[1:]+pts[:1]):m.fut(a,b,.012,.012,OR,BOIS,12)
      for a in pts:m.boule(a,(.012,.012,.012),OR,BOIS,12,8)

def chevet(m):
    for x in (-.25,.25):
      for z in (-.21,.21):m.taille_douce((x,.07,z),(.12,.14,.13),N,BOIS,k=0,coupe=.029)
    m.taille_douce((0,.395,0),(.63,.52,.59),M,BOIS,k=0,coupe=.035)
    m.taille_douce((0,.70,0),(.73,.10,.66),CH,BOIS,k=0,coupe=.028)
    m.taille_douce((0,.40,.309),(.50,.28,.027),VERT,BOIS,k=0,coupe=.015)
    m.courbe([(-.09,.40,.33),(0,.35,.38),(.09,.40,.33)],.011,OR,LAITON,12,lisser=True)
    revolution_ouverte(m,[(0,0),(0,.03),(.02,.08),(.04,.11),(.06,.099),(.058,.081),(.026,.05),(.021,0)],(-.15,.751,-.12),OR,LAITON,n=32)
    m.fut((-.15,.812,-.12),(-.15,1.028,-.12),.036,.033,IVO,BOIS,32)
    m.fut((-.15,1.028,-.12),(-.152,1.054,-.12),.004,.003,N,BOIS,10)
    m.taille_douce((.16,.779,.08),(.20,.056,.25),ROUGE,BOIS,k=0,coupe=.018)
    m.taille_douce((.16,.805,.08),(.18,.030,.23),IVO,ÉTOFFE,k=0,coupe=.009)

def repas(m):
    # Repas du foyer, table ovale et trois places sans jeu sur le plateau.
    for x in (-.76,.76):
      for z in (-.41,.41):m.poutre((x,.025,z),(x*.91,.765,z*.90),.125,N,BOIS)
    c=contour_galbe(2.03,1.32,exposant=2.8,n=64);r=coquille_galbee(m,c,[(.75,.94,.94),(.80,1,1),(.91,1,1),(.94,.95,.95)],CH,BOIS,lisser=True);fermer_dos(m,r[0],N,BOIS);fermer_dos(m,list(reversed(r[-1])),M,BOIS)
    for i,(x,z) in enumerate(((-.62,.02),(.50,.28),(.47,-.28))):
       revolution_ouverte(m,[(0,0),(0,.08),(.03,.13),(.082,.15),(.10,.145),(.098,.125),(.032,.09),(.025,.053),(.022,0)],(x,.941,z),IVO,ÉMAIL,n=40,bande=lambda j:VERT if j==4 else IVO)
       # Three distinct portions with bottoms conforming to the hollow bowl floor.
       # Their lower profile follows the measured inner ceramic slope within 1 mm.
       tops=(.070,.056,.064);tone=('b99260','7d8f56','b87743')[i];h=tops[i]
       revolution_ouverte(m,[(.022,0),(.024,.043),(.031,.080),(h-.006,.098),(h-.003,.093),(h,0)],(x,.941,z),tone,PATE,n=40)
       if i==0: # thick grain porridge, dry flecks partly seated in the surface
          for dx,dz in ((-.034,-.025),(.032,-.019),(-.009,.039),(.047,.031),(-.048,.020)):
             m.boule((x+dx,.941+h+.002,z+dz),(.013,.006,.010),'d6bd82',PATE,12,8)
       elif i==1: # green potage with root pieces
          for dx,dz,ton in ((-.037,.022,'b98a53'),(.023,-.026,'d2ab5d'),(.046,.025,'c18748')):
             m.taille_douce((x+dx,.941+h+.005,z+dz),(.026,.018,.024),ton,PATE,k=0,coupe=.004)
       else: # warm vegetable stew with unequal herb and pale root portions
          for dx,dz,ton in ((-.038,-.027,'d4b68a'),(.027,.037,'d9b36b'),(.035,-.028,'788950')):
             m.boule((x+dx,.941+h+.003,z+dz),(.018,.009,.014),ton,PATE,16,8)
       m.fut((x+.16,.952,z-.10),(x+.33,.952,z+.08),.009,.009,N,BOIS,12)
       revolution_ouverte(m,[(0,0),(0,.042),(.016,.06),(.115,.065),(.13,.051),(.126,.041),(.02,.032),(.015,0)],(x,.941,z-.24 if z<=0 else z+.24),NUIT,ÉMAIL,n=32)
    # Plateau central avec fruits, petit pain et tissu cousu.
    m.taille_douce((-.08,.954,0),(.44,.028,.55),LIN,ÉTOFFE,k=0,coupe=.019)
    revolution_ouverte(m,[(0,0),(0,.075),(.03,.125),(.077,.16),(.087,.15),(.080,.136),(.034,.086),(.023,0)],(-.08,.969,-.12),POT,ÉMAIL,n=48)
    for i in range(3):
      a=tau*i/3;m.boule((-.08+.055*cos(a),1.067,-.12+.05*sin(a)),(.056,.067,.057),['b88e4e','8f9c5e','b16d4d'][i],PATE,24,10)
    m.boule((-.08,1.015,.17),(.14,.048,.086),'b89461',PATE,28,12)
    # Cruche de service asymétrique et couverts au bord haut du plateau.
    revolution_ouverte(m,[(0,0),(0,.065),(.032,.096),(.14,.095),(.21,.068),(.26,.060),(.278,.069),(.276,.058),(.22,.047),(.065,.043),(.022,0)],(-.38,.941,-.37),POT,ÉMAIL,n=40)
    m.courbe([(-.38,1.175,-.30),(-.38,1.175,-.228),(-.38,1.095,-.208),(-.38,1.033,-.291)],.013,POT,ÉMAIL,12,lisser=True)

def chaise_table(m):
    for x in (-.23,.23):
      for z in (-.23,.23):m.poutre((x,.024,z),(x*.90,.47,z*.94),.09,N,BOIS)
    c=contour_galbe(.58,.58,exposant=3.0,n=48);r=coquille_galbee(m,c,[(.48,.9,.9),(.52,1,1),(.60,.95,.95)],M,BOIS,lisser=True);fermer_dos(m,r[0],N,BOIS);fermer_dos(m,list(reversed(r[-1])),M,BOIS)
    for x in (-.25,.25):m.poutre((x,.52,-.23),(x,1.03,-.31),.075,N,BOIS)
    m.courbe([(-.25,1.0,-.31),(0,1.10,-.31),(.25,1.0,-.31)],.056,CH,BOIS,12,lisser=True)
    m.courbe([(0,.60,-.23),(-.04,.80,-.28),(0,1.07,-.31)],.038,M,BOIS,10,lisser=True)

def ameu(d):
    for a in [
      ('Demo5219',plateau_jouet,-2.26,-2.70,0,0),('Expo5219',meuble_exposition,-7.4,-2.68,0,0),('Atelier5219',etabli_plateaux,5.7,-6.47,0,0),('Rangement5219',rangement,7.9,-2.70,0,0),('Tabouret5219',tabouret,.32,-3.65,0,0),('Chevalet5219',chevalet,.80,-6.12,0,0),
      ('Salon5219',table_salon,-4.5,-4.0,H,0),('Fauteuil5219',fauteuil,-5.95,-4.0,H,-pi/2),('Fauteuil5219',fauteuil,-3.05,-4.0,H,pi/2),('Banc5219',banc_lecture,6.45,-6.0,H,0),('Bureau5219',bureau,-7.25,-6.72,H,0),
      ('Armoire5219',armoire,-7.9,-2.1,T,0),('Lit5219',lit,-6.4,-6.9,T,0),('Chevet5219',chevet,-7.67,-7.95,T,0),('Repas5219',repas,4.55,-6.2,T,0),('Chaise5219',chaise_table,3.2,-6.2,T,-pi/2),('Chaise5219',chaise_table,4.85,-4.95,T,pi),('Chaise5219',chaise_table,4.85,-7.45,T,0)]:
      poser_auto(d,*a)
    m=d.lot('Textiles5219')
    for x,y,z,w,l,ton,c in ((-2.26,0,-2.7,3.47,2.48,NUIT,LIN),(-4.5,H,-4,4.02,2.68,ROUGE,IVO),(-7.25,H,-6.72,2.2,2.10,VERT,LIN),(-6.4,T,-6.7,2.4,2.69,LIN,NUIT),(4.55,T,-6.2,3.45,3.25,NUIT,IVO)):
      m.taille_douce((x,y+.014,z),(w,.028,l),ton,ÉTOFFE,k=0,coupe=.029)
      for zz in (z-l*.44,z+l*.44):couture(m,(x-w*.44,y+.031,zz),(x+w*.44,y+.031,zz),c,ÉTOFFE,intervalle=.064,longueur=.021)
    for y,c,poses in ((0,H-.23,[(-2.26,-2.7,'ffdfb4',2.15,5.4),(-7.4,-2.68,'ffedc8',1.45,4.9),(5.7,-6.47,'ffe8cf',2.05,5.3),(7.9,-2.7,'e9e9d3',1.3,4.),(.80,-6.12,'f8dfba',1.4,4.2)]),(H,T-.23,[(-4.5,-4,'ffddad',2.15,5.1),(6.45,-6.,'ffdcb4',1.4,4.5),(-7.25,-6.72,'ffe8c8',1.5,4.4)]),(T,T+U-.23,[(-6.4,-6.9,'ffdcb1',1.45,4.9),(-7.9,-2.1,'ecdfc8',1.15,4.1),(4.55,-6.2,'ffdaad',1.9,5.1)])):
      for x,z,ton,energia,rayon in poses:suspension(d,x,z,c-.39,c,taille=.43,teinte=ton,niveau=energia,rayon=rayon,mouvement=.38)

def construire(cle=CLE):
    d=Interieur(ID,'L’atelier des plateaux et des casse-têtes','Porte de l’artisan des jeux décoratifs',SEUIL,DEHORS,ambiance='boutique',recul=2.12)
    d.plan.update(superpose=True,court='Plateaux',largeur_entree=1.40,largeur_sortie=1.40,portee=3.3,accueil=1.72,orientation_accueil=math.atan2(2.26,.98),regard=math.atan2(-.65,math.hypot(2.26,.98)),eclairage={'fond':'beb6a5','ambiant':'e5d2b4','energie':.31,'brume':'d8d1c9','densite':.0014,'lueur':.34})
    architecture(d);ameu(d)
    entries=[
      ('Démonstration','entree',0,-1.72,0,(-2.26,1.02,-2.70)),('Plateaux miniatures','demo',-2.26,-1.20,0,(-2.26,.98,-2.70)),('Échantillons','expo',-7.4,-1.30,0,(-7.4,1.04,-2.68)),('Matières rangées','rangement',7.9,-1.37,0,(7.9,.86,-2.35)),('Établi','atelier',5.7,-4.95,0,(5.7,1.04,-6.47)),('Assise de travail','tabouret',.32,-2.55,0,(.32,.69,-3.65)),('Démonstrateur','chevalet',.80,-4.75,0,(.80,1.36,-6.12)),
      ('Salon de jeux','salon',-4.5,-2.52,H,(-4.5,H+.98,-4.0)),('Fauteuil','fauteuil',-5.95,-2.62,H,(-5.95,H+.69,-4.0)),('Banquette de lecture','banc',6.45,-4.74,H,(6.45,H+.63,-6.0)),('Carnet privé','bureau',-7.25,-5.4,H,(-7.25,H+.90,-6.72)),
      ('Linge familial','armoire',-7.9,-.85,T,(-7.9,T+1.0,-2.1)),('Repos','lit',-4.92,-6.9,T,(-6.4,T+1.04,-6.9)),('Objets personnels','chevet',-8.63,-6.80,T,(-7.67,T+.72,-7.95)),('Repas de famille','repas',6.05,-6.2,T,(4.55,T+.99,-6.2)),('Siège repas','chaise',6.13,-4.95,T,(4.85,T+.61,-4.95))]
    chemin(d,entries,VOLS)
    for key,base,target,fov in [
        ('detail_plateau','demo',(-2.56,.99,-2.70),43),('detail_expo','expo',(-7.4,1.04,-2.68),48),('detail_rangement','rangement',(7.9,.86,-2.35),51),('detail_outils','atelier',(5.7,1.06,-6.47),47),('detail_tabouret','tabouret',(.32,.70,-3.65),43),('detail_chevalet','chevalet',(.80,1.36,-6.12),58),
        ('detail_salon','salon',(-4.5,H+.98,-4.0),48),('detail_fauteuil','fauteuil',(-5.95,H+.69,-4.0),52),('detail_banc','banc',(6.45,H+.63,-6.0),47),('detail_bureau','bureau',(-7.25,H+.90,-6.72),46),
        ('detail_armoire','armoire',(-7.9,T+1.0,-2.1),50),('detail_lit','lit',(-6.4,T+1.04,-6.9),55),('detail_chevet','chevet',(-7.67,T+.72,-7.95),47),('detail_repas','repas',(4.55,T+.99,-6.2),49),('detail_chaise','chaise',(4.85,T+.61,-4.95),49)]:
        v=d.plan['vues'][base];d.vue(key,tuple(v[:3]),target,fov,v[7])
    return d

if __name__=="__main__":main()
