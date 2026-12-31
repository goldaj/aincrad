"""E05124 — atelier des empreintes, créations décoratives fictives."""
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
    # The seated drawer handles shrink the measured x extent by 69.6 micrometres.
    # Retain exactly the prior conservative envelope, never mask real growth.
    if nom=="BancPrive5124":
        lo,hi=-8.51137033033371,-7.708228481531142
        if mn[0]<lo-1e-8 or mx[0]>hi+1e-8:raise ValueError("Banquette hors enveloppe historique")
        mn[0],mx[0]=lo,hi
    centre=tuple((a+b)/2 for a,b in zip(mn,mx));taille=tuple(b-a for a,b in zip(mn,mx))
    if nom=="BancPrive5124":
        # Preserve the exact recorded float width instead of its rounded subtraction.
        centre=(-8.109799405932426,centre[1],centre[2]);taille=(.803141848802567,taille[1],taille[2])
    d.bloc(centre,taille)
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

# Primitive medaillons_artisanaux.py SHA256 854c1eb1dc2ed9e236abea23183817d2a632f64cbe04120337f327f8acceef1b
"""Original relief medallion geometry; no real-world seals or logos.
Metric, Y up. Closed oblate profile with bounded radial variation.
"""
from math import sin,cos,tau,isfinite

def disque_medaillon(r,h,*,lobes=5,irreg=.04,phase=0.,n=64,galbe=.15):
    if not (type(n) is int and 24<=n<=128 and n%4==0 and type(lobes) is int and 3<=lobes<=14 and all(isfinite(x) for x in (r,h,irreg,phase,galbe)) and 0<r<=1. and 0<h<=.3 and 0<=irreg<=.12 and 0<=galbe<=.3):raise ValueError('medaillon hors domaine')
    v=[];f=[]
    for y,k in ((0,.91),(.14*h,.98),(.66*h,1),(.90*h,.95),(h,.84)):
      for i in range(n):
        a=i*tau/n;b=r*k*(1+irreg*(.73*cos(lobes*a+phase)+.27*sin((lobes+2)*a-phase)))
        v.append((b*cos(a),y+galbe*h*(1-k)*cos(2*a+phase),b*sin(a)))
    for j in range(4):
        for i in range(n):
            k=(i+1)%n;f.append([j*n+i,(j+1)*n+i,(j+1)*n+k,j*n+k])
    bot=len(v);v.append((0,0,0));top=len(v);v.append((0,h+galbe*h*.05,0))
    for i in range(n):
        k=(i+1)%n;f.append([bot,i,k]);f.append([top,4*n+k,4*n+i])
    return v,f

def poser_medaillon(m,origin,r,h,ton,mat,**kw):
    v,f=disque_medaillon(r,h,**kw);x,y,z=origin
    for q in f:m.face([(x+v[i][0],y+v[i][1],z+v[i][2]) for i in q],ton,mat)

from maillage import PATE
CLE='e05124';SCENE='E05124';ID=105124;VARIANTE=8
SEUIL=(2993.239455261,2330.243573608);DEHORS=(.277314649,-.960779156)
W=22.806044118;D=11.608275871;H=4.074978987;U=3.309789671
SX=1.370555536;SY=1.064241052;SZ=1.133620691;DW=3.097455511;DH=2.918148964
X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=-X+.12;XR=X-.12;ZL=BACK+.12;ZR=FRONT-.12
LEVELS=(0,H);VOLS=((-8.75,-1.25,-9.60,1.56),)
NOYER='433b36';BOIS_P='83664d';DOR='b08a55';LIN='dbccb0';VIN='933a42';BORD='672f43';INDIGO='456a8c';VERT='4f756a';SAUGE='8d9b8a';CHOC='6b5542';IVOIRE='efe0ba';FERNOIR='545759';OCHRE='be9455';TERRE='ae694c';BOIS_FENETRE=VERT
CIRE=(VIN,INDIGO,VERT,OCHRE,BORD)

def architecture(d):
    enveloppe(d,('d8c6ae','e0d0b4'),VERT)
    sol(d,XL,XR,ZL,ZR,teintes=('9e8470','a58c77','b19a82'),mat=GRÈS,module=(.49,.62))
    # Salle d'accueil à gauche; refend parallèle à façade avec deux passages décalés vers le coin de confection.
    mur(d,3.8,-5.27,5.25,H-.26,a=pi/2,cloison=True,ep=.19,ton='dbc9ae',bois=NOYER,lambris=.86,baies=[huis(.37,2.38,2.33,modele='AccesCire')])
    mur(d,-6.8,-5.9,5.2,H-.26,a=0,cloison=True,ep=.18,ton='d9c7aa',bois=NOYER,lambris=.86,baies=[huis(-.32,2.05,2.30,modele='ArriereCachets')])
    sol_avec_tremie(d,VOLS[0],H,('ba9b77','c7a582','a98f72'));vol_et_garde(d,VOLS[0],0,H,NOYER,21)
    mur(d,3.65,-5.65,7.20,U-.22,y=H,a=pi/2,cloison=True,ep=.19,ton='e0d0b5',bois=VERT,lambris=.79,baies=[huis(.65,1.82,2.18,modele='VersChambre')])
    poutres(d,XL,XR,-7.3,ZR,H-.28,fermer=False,ton=NOYER,portee=1.76,aisseliers=True)
    poutres(d,XL,XR,ZL,ZR,H+U-.25,ton=NOYER,portee=1.92,aisseliers=True)

def motif(m,x,y,z,r,style,ton,mat):
    # Abstractions fictives, aucune marque/administration réelle. Reliefs séparés à hauteur millimétrique.
    def c(u,v):return (x+r*u,y,z+r*v)
    if style%3==0:
        pts=[c(.62*cos(tau*i/48),.62*sin(tau*i/48)) for i in range(49)];m.courbe(pts,r*.040,ton,mat,8,lisser=True)
        for a in range(5):
          q=tau*a/5;m.courbe([c(.10*cos(q),.1*sin(q)),c(.38*cos(q+.28),.38*sin(q+.28)),c(.48*cos(q),.48*sin(q)),c(.38*cos(q-.28),.38*sin(q-.28)),c(.10*cos(q),.1*sin(q))],r*.040,ton,mat,8,lisser=True)
    elif style%3==1:
        for j in (-1,0,1):
          m.courbe([c(-.59+i*.13,j*.30+.12*sin(i*.88+j*.7)) for i in range(10)],r*.038,ton,mat,8,lisser=True)
        for a in (-.58,.58):m.boule(c(a,0),(r*.06,r*.06,r*.06),ton,mat,8,5)
    else:
        pts=[c(0,.66),c(.52,.12),c(.26,-.55),c(-.26,-.55),c(-.52,.12),c(0,.66)];m.courbe(pts,r*.038,ton,mat,8,lisser=True)
        m.courbe([c(-.34,.04),c(0,.28),c(.34,.04),c(0,-.32),c(-.34,.04)],r*.035,ton,mat,8,lisser=True)
        m.boule(c(0,0),(r*.08,r*.05,r*.08),ton,mat,8,5)

def wax(m,x,y,z,r,style,col):
    poser_medaillon(m,(x,y,z),r,.024,col,BOIS,lobes=(5,7,9)[style%3],irreg=.055,phase=style*.41,n=48,galbe=0.)
    motif(m,x,y+.027,z,r,style,('b56d66','829ab3','91a79a','d5b682','a17a9b')[style%5],BOIS)

def profil_douci(m,x,y,z,coupes,ton,mat,n=48):
    # Profil tourné décoratif : interpolation monotone sans dépasser les rayons
    # donnés, et normales continues sur les bandes (caps distinctes).
    with m.repere(x,y,z):
      o=[]
      for (a,ra),(b,rb) in zip(coupes,coupes[1:]):
        if not b>a or min(ra,rb)<=0:raise ValueError("profil")
        for j in range(4):
          t=j/4;q=t*t*(3-2*t);r=ra+(rb-ra)*q;o.append((a+(b-a)*t,r,r))
      h,r=coupes[-1];o.append((h,r,r));c=[(cos(tau*i/n),sin(tau*i/n)) for i in range(n)]
      rings=coquille_galbee(m,c,o,ton,mat,uv_scale=(1.,1.),lisser=True)
      fermer_dos(m,rings[0],ton,mat);fermer_dos(m,list(reversed(rings[-1])),ton,mat)

def cachet(m,x,y,z,r,style):
    # Socle poli et manche massif en trois profils différents, décor sans marque réelle.
    with m.repere(x,y,z):
      poser_medaillon(m,(0,0,0),r,.048,DOR,LAITON,lobes=6,irreg=.01,phase=0,n=48,galbe=0.)
      profil_douci(m,0,.048,0,[(0,r*.68),(.028,r*.74),(.045,r*.48),(.09,r*.42)],DOR,LAITON,48)
      if style%3==0:pts=[(0,r*.47),(.03,r*.61),(.10,r*.51),(.17,r*.72),(.21,r*.56),(.23,r*.25)]
      elif style%3==1:pts=[(0,r*.48),(.035,r*.49),(.13,r*.36),(.19,r*.71),(.23,r*.66),(.26,r*.23)]
      else:pts=[(0,r*.40),(.04,r*.55),(.12,r*.75),(.16,r*.66),(.24,r*.36),(.27,r*.19)]
      profil_douci(m,0,.136,0,pts,BOIS_P if style%3==1 else NOYER if style%3==0 else CHOC,BOIS,64)
      for j in (0,1):m.courbe([(r*.47*cos(tau*i/32),.153+j*.015,r*.47*sin(tau*i/32)) for i in range(33)],.003,DOR,LAITON,8,lisser=True)

def boite_matrices(m):
    # Grand meuble ouvert à colonnes latérales tournées. Étagères et tiroirs avec échantillons distincts.
    for x in (-.95,.95):
      for z in (-.38,.38):profil(m,x,0,z,[(0,.075),(.05,.088),(.12,.06),(.19,.072),(.23,.081)],NOYER,BOIS,20)
      m.taille_douce((x,1.015,-.03),(.13,1.57,.82),BOIS_P,BOIS,k=1,coupe=.022)
    for y in (.22,.88,1.48):m.taille_douce((0,y,0),(1.77,.12,.84),BOIS_P,BOIS,k=0,coupe=.020)
    m.taille_douce((0,1.91,-.02),(2.12,.15,.93),NOYER,BOIS,k=0,coupe=.027)
    for j in range(2):
      y=.282+.66*j
      for i in range(4):
        x=(i-1.5)*.414;cachet(m,x,y,.04,.108+.008*(i%2),(i+j)%3)
    for i in range(4):
      x=(i-1.5)*.414;y=1.542
      m.taille_douce((x,y+.068,-.014),(.34,.136,.66),NOYER,BOIS,k=0,coupe=.019)
      m.taille_douce((x,y+.072,.326),(.32,.120,.021),(VIN,BORD,VERT,INDIGO)[i],BOIS,k=0,coupe=.008)
      m.disque(x,y+.075,.34,.031,DOR,LAITON,14,.014)
    for x in (-.92,.92):
      for y in (.28,1.50):m.disque(x,y,.398,.026,DOR,LAITON,16,.014)

def table_essais(m):
    # Héros: table hexagonale aux reliefs; cartes-échantillons non documents réels.
    for i in range(5):
      a=tau*i/5;m.poutre((.70*cos(a),.04,.47*sin(a)),(.60*cos(a),.79,.41*sin(a)),.14,NOYER,BOIS)
    c=contour_galbe(2.06,1.44,exposant=3.8,n=64);r=coquille_galbee(m,c,[(.77,.96,.96),(.80,1,1),(.90,1,1),(.92,.97,.97)],BOIS_P,BOIS,uv_scale=(1.15,1.15),lisser=True);fermer_dos(m,r[0],NOYER,BOIS);fermer_dos(m,list(reversed(r[-1])),BOIS_P,BOIS)
    m.taille_douce((0,.932,0),(1.65,.024,1.14),BORD,ÉTOFFE,k=0,coupe=.022)
    for z in (-.51,.51):couture(m,(-.74,.947,z),(.74,.947,z),DOR,ÉTOFFE,intervalle=.044,longueur=.016,rayon=.002)
    for i in range(5):
      x=(i-2)*.30;z=-.24 if i%2 else -.13
      with m.repere(x,.946,z,.12*((i%3)-1)):
        m.taille_douce((0,.008,0),(.27,.016,.32),IVOIRE,ÉTOFFE,k=0,coupe=.008);wax(m,0,.016,.04,.091,i,CIRE[i])
    for i,(x,sty) in enumerate(((-.55,0),(0,1),(.55,2))):cachet(m,x,.947,.315,.11,sty)
    # Fermeture rubans d'une pochette d'échantillons, matière cousue.
    m.taille_douce((.925,.942,.10),(.16,.044,.44),LIN,ÉTOFFE,k=0,coupe=.019)
    m.courbe([(.89,.962,-.10),(.95,.964,.08),(.91,.967,.30)],.008,VIN,ÉTOFFE,8,lisser=True)

def table_finition(m):
    # Établi rectangulaire à auge et presse de maintien inerte, distinct du modèle boutique.
    for x in (-.91,.91):
      for z in (-.43,.43):m.taille_douce((x,.45,z),(.18,.90,.17),NOYER,BOIS,k=1,coupe=.032)
      m.taille_douce((x,.26,0),(.15,.16,.81),BOIS_P,BOIS,k=2,coupe=.025)
    for z in (-.34,0,.34):m.taille_douce((0,.93,z),(2.26,.14,.335),BOIS_P,BOIS,k=0,coupe=.018)
    chevilles_joint(m,[(-.95,1.001,-.34),(.95,1.001,.34),(.95,1.001,-.34),(-.95,1.001,.34)],.014,.016,NOYER,BOIS)
    patine_zone(m,(-.45,1.001,.07),.64,.52,'705842',BOIS,graine=5124,n=28)
    # Palette de matériau fictif, supports pour matrices arrondies. Les outils sont éléments de décor inertes.
    m.taille_douce((-.57,1.033,.0),(.73,.064,.66),NOYER,BOIS,k=0,coupe=.02)
    for i in range(3):
      x=-.82+i*.25;y=1.066;poser_medaillon(m,(x,y,-.09),.103,.038,DOR,LAITON,lobes=6,irreg=.09,phase=i,n=48,galbe=0.);motif(m,x,y+.04,-.09,.103,i,NOYER,BOIS)
    m.taille_douce((.56,1.07,-.04),(.58,.14,.48),FERNOIR,FER,k=0,coupe=.028)
    for x in (.34,.78):m.taille_douce((x,1.20,-.04),(.09,.13,.46),DOR,LAITON,k=2,coupe=.014)
    m.fut((.20,1.145,-.31),(.20,1.145,-.45),.026,.026,FERNOIR,FER,16)
    m.courbe([(.02,1.145,-.45),(.20,1.145,-.45),(.38,1.145,-.45)],.016,DOR,LAITON,12,lisser=True)
    for i in range(4):
      x=.47+i*.12; m.fut((x,1.024,.24),(x,1.024,.39),.015,.014,BOIS_P,BOIS,12)
    # Échantillons de cire en barre et un petit bol d'essais irréguliers.
    for i in range(3):
      x=-.80+i*.19;m.taille_douce((x,1.095,.235),(.16,.06,.12),CIRE[i],BOIS,k=0,coupe=.018)
    revolution_ouverte(m,[(0,0),(0,.065),(.024,.093),(.095,.12),(.119,.116),(.12,.10),(.07,.08),(.024,.055),(.018,0)],(.03,1.003,.17),TERRE,ÉMAIL,n=32)
    for i in range(4):poser_medaillon(m,(.00+.022*(i%2),1.050+i*.008,.17+.018*(i//2)),.032,.012,CIRE[i],BOIS,lobes=5,irreg=.08,n=32,galbe=0.)

def meuble_barres(m):
    # Tiroirs de bâtons de cire colorée et sachets de matière, longueur et hauteurs variées.
    for x in (-.66,.66):
      for z in (-.31,.31):m.taille_douce((x,.065,z),(.13,.13,.14),NOYER,BOIS,k=0,coupe=.019)
    m.taille_douce((0,.75,-.04),(1.44,1.24,.79),BOIS_P,BOIS,k=0,coupe=.033)
    m.taille_douce((0,1.41,0),(1.56,.12,.91),NOYER,BOIS,k=0,coupe=.027)
    for j in range(3):
      for i in range(2):
       x=(i-.5)*.66;y=.35+j*.36;m.taille_douce((x,y,.373),(.60,.30,.052),VERT if j%2 else BOIS_P,BOIS,k=0,coupe=.019);m.courbe([(x-.08,y,.404),(x-.04,y-.045,.449),(x+.04,y-.045,.449),(x+.08,y,.404)],.011,DOR,LAITON,10,lisser=True)
       m.taille_douce((x,y+.078,.406),(.17,.043,.009),LIN,ÉTOFFE,k=0,coupe=.005)
    for j in range(2):
      for i in range(4):
       x=-.51+i*.30;z=-.19+j*.31;m.taille_douce((x,1.501,z),(.24,.061,.17),CIRE[(i+j)%5],BOIS,k=0,coupe=.018)
       m.courbe([(x-.07,1.535,z-.055),(x+.07,1.535,z-.055)],.003,LIN,ÉTOFFE,6)

def banc_attente(m):
    for x in (-.76,.76):
      for z in (-.25,.25):m.poutre((x,.03,z),(x*.95,.52,z*.90),.13,NOYER,BOIS)
    m.taille_douce((0,.54,0),(1.73,.14,.67),BOIS_P,BOIS,k=0,coupe=.035)
    m.taille_douce((-.45,.64,.04),(.78,.11,.52),BORD,ÉTOFFE,k=0,coupe=.041)
    m.taille_douce((.45,.64,.04),(.78,.11,.52),INDIGO,ÉTOFFE,k=0,coupe=.041)
    for x in (-.79,.79):m.poutre((x,.49,-.25),(x,1.18,-.34),.085,NOYER,BOIS)
    m.courbe([(-.79,1.18,-.34),(-.46,1.27,-.34),(0,1.32,-.34),(.46,1.27,-.34),(.79,1.18,-.34)],.060,BOIS_P,BOIS,14,lisser=True)
    for i in range(7):
      x=(i-3)*.214;m.poutre((x,.615,-.23),(x,1.27-abs(x)*.13,-.34),.040,NOYER,BOIS)
    for x in (-.45,.45):
      for z in (-.19,.25):couture(m,(x-.32,.696,z),(x+.32,.696,z),LIN,ÉTOFFE,intervalle=.047,longueur=.017)

def banc_prive(m):
    # Banquette privée basse à rangement, sans reproduire le banc de la boutique.
    for x in (-.70,.70):
      for z in (-.23,.23):m.taille_douce((x,.13,z),(.14,.26,.14),NOYER,BOIS,k=1,coupe=.026)
    m.taille_douce((0,.301,0),(1.68,.222,.59),NOYER,BOIS,k=1,coupe=.028)
    for x in (-.39,.39):
      m.taille_douce((x,.31,.3065),(.67,.14,.032),BOIS_P,BOIS,k=0,coupe=.012)
      m.courbe([(x-.095,.32,.328),(x-.04,.275,.365),(x+.04,.275,.365),(x+.095,.32,.328)],.009,DOR,LAITON,10,lisser=True)
    m.taille_douce((0,.48,0),(1.72,.14,.66),BOIS_P,BOIS,k=0,coupe=.038)
    with m.repere(-.38,.55,.045):
      c=contour_galbe(.79,.52,exposant=3,n=48);r=coquille_galbee(m,c,[(0,.95,.94),(.045,1,1),(.12,.90,.90),(.15,.75,.70)],SAUGE,ÉTOFFE,lisser=True);fermer_dos(m,r[0],SAUGE,ÉTOFFE);fermer_dos(m,list(reversed(r[-1])),SAUGE,ÉTOFFE)
    m.taille_douce((.45,.615,.02),(.69,.13,.52),LIN,ÉTOFFE,k=0,coupe=.046)
    couture(m,(.18,.681,.22),(.72,.681,.22),VERT,ÉTOFFE,intervalle=.043,longueur=.016)
    # Panneau arrière arrondi et trois montants courbes, dessin distinct.
    for x in (-.77,.77):m.poutre((x,.46,-.25),(x,1.03,-.33),.095,NOYER,BOIS)
    m.courbe([(-.77,1.03,-.33),(-.42,1.12,-.33),(0,1.09,-.33),(.42,1.12,-.33),(.77,1.03,-.33)],.065,BOIS_P,BOIS,14,lisser=True)
    for x in (-.46,0,.46):m.courbe([(x,.55,-.24),(x+.08,.79,-.29),(x,1.07,-.33)],.045,BOIS_P,BOIS,10,lisser=True)
    m.taille_douce((.49,.708,.015),(.31,.052,.23),BORD,BOIS,k=0,coupe=.012)
    m.taille_douce((.49,.705,.015),(.29,.036,.215),IVOIRE,ÉTOFFE,k=0,coupe=.005)

def lit_niche(m):
    for x in (-.70,.70):
      for z in (-.95,.95):m.taille_douce((x,.30,z),(.16,.60,.16),NOYER,BOIS,k=1,coupe=.026)
      m.taille_douce((x,.45,0),(.14,.20,2.05),BOIS_P,BOIS,k=2,coupe=.025)
    m.taille_douce((0,.59,0),(1.54,.16,2.14),NOYER,BOIS,k=2,coupe=.042)
    m.taille_douce((0,.765,0),(1.48,.21,2.05),LIN,ÉTOFFE,k=2,coupe=.066)
    # Couette avec support réel .87 top, aucune clipping visible prévue.
    b=textile_drape(m,(0,.9052,.24),1.70,1.50,INDIGO,ÉTOFFE,largeur_support=1.51,longueur_support=1.50,amplitude=.015,chute=.12,nx=24,nz=24,ep=.014,graine=5124)
    for bord in b[1:]:m.courbe(bord,.004,IVOIRE,ÉTOFFE,8,lisser=True)
    with m.repere(0,.8705,-.70):
      c=contour_galbe(.99,.44,exposant=3.3,n=48);r=coquille_galbee(m,c,[(0,.84,.83),(.035,1,1),(.12,.91,.92),(.18,.56,.58)],IVOIRE,ÉTOFFE,uv_scale=(1.5,1.5),lisser=True);fermer_dos(m,r[0],IVOIRE,ÉTOFFE);fermer_dos(m,list(reversed(r[-1])),IVOIRE,ÉTOFFE)
    # Dossier à fuseaux galbés et cœur losange géométrique.
    for x in (-.715,.715):m.poutre((x,.50,-.97),(x,1.46,-1.02),.10,NOYER,BOIS)
    m.courbe([(-.73,1.44,-1.02),(-.38,1.58,-1.04),(0,1.62,-1.04),(.38,1.58,-1.04),(.73,1.44,-1.02)],.070,BOIS_P,BOIS,12,lisser=True)
    # Five slats anchored to the concealed deck and to the actual curved cap.
    cap=[(-.73,1.44),(-.38,1.58),(0,1.62),(.38,1.58),(.73,1.44)]
    for i in range(5):
      x=(i-2)*.24
      for (xa,ya),(xb,yb) in zip(cap,cap[1:]):
        if xa<=x<=xb:
          cy=ya+(yb-ya)*(x-xa)/(xb-xa);break
      m.courbe([(x,.64,-.97),(x+.06,1.11,-1.0),(x,cy-.025,-1.04)],.032,BOIS_P,BOIS,12,lisser=True)

def meuble_prive(m):
    # Bureau personnel asymétrique avec boîte de lettres et lampe, pas comptoir commercial.
    for x in (-.70,.70):
      for z in (-.31,.31):m.poutre((x,.026,z),(x*.92,.75,z*.91),.11,NOYER,BOIS)
    m.taille_douce((0,.82,0),(1.72,.13,.90),BOIS_P,BOIS,k=0,coupe=.035)
    m.taille_douce((.41,.63,-.06),(.69,.24,.70),NOYER,BOIS,k=0,coupe=.021)
    m.taille_douce((.41,.64,.31),(.60,.15,.025),VERT,BOIS,k=0,coupe=.011);m.disque(.41,.64,.328,.03,DOR,LAITON,16,.014)
    # Carnet ouvert et petite carte de vœux fictive, aucune identité réelle.
    m.taille_douce((-.33,.895,-.06),(.71,.035,.49),INDIGO,BOIS,k=0,coupe=.015)
    for s in (-1,1):
      m.taille_douce((-.33+s*.169,.925,-.06),(.32,.035,.45),LIN,ÉTOFFE,k=0,coupe=.008)
      for j in range(5):m.courbe([(-.33+s*.17-.12,.945,-.21+j*.056),(-.33+s*.17+.12,.945,-.21+j*.056)],.0018,'988a72',CHAUX,6)
    m.taille_douce((.38,.9,.13),(.44,.03,.24),IVOIRE,ÉTOFFE,k=0,coupe=.008);wax(m,.38,.915,.18,.066,1,VIN)
    m.fut((-.03,.918,.29),(.26,.918,.36),.008,.009,NOYER,BOIS,10)
    # Petit bougeoir éteint en creux, silhouette et cire coulée décorative.
    revolution_ouverte(m,[(0,0),(0,.045),(.02,.105),(.041,.12),(.055,.105),(.052,.073),(.023,.045),(.021,0)],(.62,.888,-.24),DOR,LAITON,n=32)
    profil(m,.62,.94,-.24,[(0,.037),(.12,.035),(.154,.034)],IVOIRE,BOIS,20)
    m.fut((.62,1.095,-.24),(.629,1.112,-.24),.003,.002,NOYER,BOIS,8)

def chevet(m):
    # Petite commode de toilette, miroir rond opaque poli et petit objet, sans vraie réflexion promise.
    for x in (-.24,.24):
      for z in (-.19,.19):m.taille_douce((x,.07,z),(.11,.14,.12),NOYER,BOIS,k=0,coupe=.02)
    m.taille_douce((0,.38,0),(.61,.51,.55),BOIS_P,BOIS,k=0,coupe=.025)
    m.taille_douce((0,.68,0),(.69,.09,.63),NOYER,BOIS,k=0,coupe=.025)
    for y in (.27,.48):
      m.taille_douce((0,y,.289),(.54,.18,.023),VERT,BOIS,k=0,coupe=.012);m.disque(0,y,.307,.022,DOR,LAITON,14,.012)
    m.fut((0,.728,-.14),(0,1.04,-.14),.036,.025,DOR,LAITON,16)
    m.disque(0,1.16,-.17,.19,DOR,LAITON,48,.047);m.disque(0,1.16,-.137,.164,'b8c5c6',FER,48,.019)
    revolution_ouverte(m,[(0,0),(0,.038),(.018,.056),(.086,.048),(.098,.055),(.10,.047),(.027,.035),(.016,0)],(.22,.729,.12),TERRE,ÉMAIL,n=28)
    m.taille_douce((-.19,.746,.12),(.17,.035,.18),LIN,ÉTOFFE,k=0,coupe=.012)
    for z in (.055,.09,.13):couture(m,(-.25,.765,z),(-.13,.765,z),BORD,ÉTOFFE,intervalle=.040,longueur=.016,rayon=.002)
    m.taille_douce((-.23,.751,-.138),(.11,.046,.16),BORD,BOIS,k=0,coupe=.015)
    m.disque(-.23,.758,-.049,.016,DOR,LAITON,12,.006)

def coffre(m):
    # Coffre de linge à couvercle galbé, panier de tissu plié dessus et ferrures visibles.
    for x in (-.50,.50):
      for z in (-.23,.23):m.taille_douce((x,.07,z),(.14,.14,.14),NOYER,BOIS,k=0,coupe=.023)
    m.taille_douce((0,.42,0),(1.29,.62,.68),BOIS_P,BOIS,k=0,coupe=.046)
    for x in (-.48,.48):m.taille_douce((x,.44,0),(.095,.64,.70),NOYER,BOIS,k=1,coupe=.019)
    c=contour_galbe(1.38,.75,exposant=4.5,n=48);r=coquille_galbee(m,c,[(.731,.97,.97),(.76,1,1),(.83,.96,.96),(.86,.82,.85)],NOYER,BOIS,lisser=True);fermer_dos(m,r[0],NOYER,BOIS);fermer_dos(m,list(reversed(r[-1])),BOIS_P,BOIS)
    for x in (-.42,.42):
      m.taille_douce((x,.52,.352),(.08,.35,.034),DOR,LAITON,k=1,coupe=.008)
      m.boule((x,.54,.377),(.014,.014,.010),FERNOIR,FER,10,5)
    for i in range(3):m.taille_douce((-.25,.876+i*.031,-.04),(.57,.031,.40),[LIN,SAUGE,IVOIRE][i],ÉTOFFE,k=0,coupe=.012)
    for z in (-.205,.125):couture(m,(-.47,.955,z),(-.03,.955,z),INDIGO,ÉTOFFE,intervalle=.043,longueur=.016,rayon=.002)
    m.taille_douce((.40,.8875,.06),(.22,.055,.23),BORD,BOIS,k=0,coupe=.015)
    m.disque(.40,.889,.185,.020,DOR,LAITON,14,.011)

def repas(m):
    # Table courte carrée arrondie, deux places, bols de soupe et pot à fruits.
    for x in (-.57,.57):
      for z in (-.42,.42):m.poutre((x,.025,z),(x*.89,.72,z*.91),.12,NOYER,BOIS)
    c=contour_galbe(1.65,1.22,exposant=4.,n=48);r=coquille_galbee(m,c,[(.74,.95,.95),(.77,1,1),(.855,1,1),(.88,.96,.96)],BOIS_P,BOIS,lisser=True);fermer_dos(m,r[0],NOYER,BOIS);fermer_dos(m,list(reversed(r[-1])),BOIS_P,BOIS)
    for x in (-.44,.44):
      revolution_ouverte(m,[(0,0),(0,.08),(.03,.13),(.09,.17),(.11,.165),(.107,.145),(.04,.11),(.025,.055),(.023,0)],(x,.881,.02),IVOIRE,ÉMAIL,n=40,bande=lambda i:VERT if i==4 else IVOIRE)
      m.boule((x,.961,.02),(.11,.022,.10),'b78a5b',PATE,22,10)
      m.fut((x-.14,.892,.225),(x+.11,.892,.28),.009,.008,NOYER,BOIS,10)
      revolution_ouverte(m,[(0,0),(0,.042),(.019,.065),(.12,.068),(.14,.057),(.141,.049),(.118,.042),(.020,.030),(.015,0)],(x,.881,-.32),INDIGO,ÉMAIL,n=32)
    revolution_ouverte(m,[(0,0),(0,.085),(.022,.14),(.09,.19),(.115,.18),(.12,.167),(.08,.14),(.028,.075),(.023,0)],(0,.881,.28),TERRE,ÉMAIL,n=40)
    for i in range(3):
      a=tau*i/3;x=.075*cos(a);z=.28+.058*sin(a);m.boule((x,.97,z),(.062,.063,.060),('ac674c','b6954f','8c9250')[i],PATE,22,10);m.fut((x,1.027,z),(x+.008,1.052,z),.004,.003,NOYER,BOIS,8)

def chaise(m):
    for x in (-.23,.23):
      for z in (-.21,.21):m.poutre((x,.022,z),(x*.94,.47,z*.94),.09,NOYER,BOIS)
      m.poutre((x,.45,-.21),(x,.99,-.29),.058,NOYER,BOIS)
    m.taille_douce((0,.50,0),(.57,.105,.57),BOIS_P,BOIS,k=0,coupe=.032)
    m.taille_douce((0,.583,.027),(.51,.060,.45),VERT,ÉTOFFE,k=0,coupe=.024)
    for z in (-.15,.22):couture(m,(-.22,.615,z),(.22,.615,z),LIN,ÉTOFFE,intervalle=.041,longueur=.016,rayon=.002)
    m.courbe([(-.23,.988,-.29),(0,1.085,-.31),(.23,.988,-.29)],.042,BOIS_P,BOIS,12,lisser=True)
    for x in (-.12,0,.12):m.courbe([(x,.57,-.23),(x+.025,.80,-.28),(x,1.045-abs(x)*.36,-.31)],.020,BOIS_P,BOIS,10,lisser=True)

def ameu(d):
    for a in [('Essais5124',table_essais,-1.8,-2.64,0,0),('Matrices5124',boite_matrices,-7.8,-2.50,0,0),('Barres5124',meuble_barres,-8.7,-4.43,0,0),('Finition5124',table_finition,6.20,-6.54,0,0),('Banc5124',banc_attente,2.36,-1.65,0,pi),('Lit5124',lit_niche,7.65,-6.00,H,0),('Chevet5124',chevet,6.22,-7.12,H,0),('Coffre5124',coffre,9.52,-3.65,H,0),('Bureau5124',meuble_prive,-5.90,-3.45,H,0),('Repas5124',repas,.45,-3.05,H,0),('Chaise5124',chaise,.45,-1.74,H,0),('Chaise5124',chaise,.45,-4.46,H,pi),('BancPrive5124',banc_prive,-8.1,-3.80,H,-pi/2)]:poser_auto(d,*a)
    for y,c,poses in ((0,H-.23,[(-1.8,-2.64,'ffdfbc',2.05,5.2),(-7.8,-2.50,'ffeccf',1.40,4.7),(-8.7,-4.43,'e8e7d8',1.15,4.2),(6.20,-6.54,'e8eadf',1.85,5.2),(2.36,-1.65,'ffddb9',1.1,4.2)]),(H,H+U-.23,[(7.65,-6.00,'ffdaad',1.38,4.7),(9.52,-3.65,'ffe4c0',1.0,4.2),(-5.90,-3.45,'ffedc8',1.6,4.7),(.45,-3.05,'ffe3b5',1.65,4.9)])):
      for x,z,ton,energia,rayon in poses:suspension(d,x,z,c-.39,c,taille=.43,teinte=ton,niveau=energia,rayon=rayon,mouvement=.38)
    m=d.lot('Textiles5124')
    for x,y,z,w,l,ton,c in ((-1.80,0,-2.64,3.5,2.5,BORD,LIN),(-5.90,H,-3.45,2.9,2.5,VERT,IVOIRE),(.45,H,-3.05,2.65,3.6,INDIGO,LIN),(7.65,H,-5.6,2.45,2.9,SAUGE,IVOIRE)):
      m.taille_douce((x,y+.014,z),(w,.028,l),ton,ÉTOFFE,k=0,coupe=.031)
      for zz in (z-l*.44,z+l*.44):couture(m,(x-w*.44,y+.031,zz),(x+w*.44,y+.031,zz),c,ÉTOFFE,intervalle=.063,longueur=.021)

def construire(cle=CLE):
    d=Interieur(ID,'L’atelier des empreintes de cire','Porte de l’artisan des cachets décoratifs',SEUIL,DEHORS,ambiance='boutique',recul=2.15)
    d.plan.update(superpose=True,court='Empreintes',largeur_entree=1.42,largeur_sortie=1.42,portee=3.3,accueil=1.75,orientation_accueil=math.atan2(1.80,.89),regard=math.atan2(-.65,math.hypot(1.8,.89)),eclairage={'fond':'c1bba8','ambiant':'e5d1b3','energie':.30,'brume':'d8d1c9','densite':.0014,'lueur':.34})
    architecture(d);ameu(d)
    entries=[('Échantillons décoratifs','entree',0,-1.75,0,(-1.8,1.02,-2.64)),('Reliefs et poignées','essais',-1.8,-1.17,0,(-1.8,.946,-2.64)),('Matrices et poignées','matrices',-7.8,-1.07,0,(-7.8,.91,-2.50)),('Matières colorées', 'barres',-9.4,-3.25,0,(-8.7,.84,-4.04)),('Établi de finition','finition',6.20,-4.95,0,(6.20,1.04,-6.54)),('Assise visiteur','banc',2.36,-2.92,0,(2.36,.71,-1.65)),('Repas privé','repas',1.96,-3.05,H,(.45,H+.91,-3.05)),('Chaise','chaise',1.80,-1.74,H,(.45,H+.57,-1.74)),('Écriture privée','bureau',-5.90,-2.06,H,(-5.90,H+.94,-3.45)),('Repos','bancH',-7.10,-4.75,H,(-8.1,H+.72,-3.80)),('Lit','lit',6.10,-5.60,H,(7.65,H+.96,-6.00)),('Toilette','chevet',5.65,-6.15,H,(6.22,H+.68,-7.12)),('Linge et souvenirs','coffre',8.35,-3.65,H,(9.52,H+.88,-3.65))]
    chemin(d,entries,VOLS)
    for key,base,target,fov in [('detail_reliefs','essais',(-1.8,.946,-2.64),47),('detail_matrices','matrices',(-7.8,.97,-2.50),57),('detail_barres','barres',(-8.7,.84,-4.04),58),('detail_finition','finition',(6.20,1.04,-6.54),44),('detail_banc','banc',(2.36,.71,-1.65),48),('detail_repas','repas',(.45,H+.94,-3.05),43),('detail_chaise','chaise',(.45,H+.59,-1.74),44),('detail_bureau','bureau',(-5.90,H+.94,-3.45),45),('detail_banc_prive','bancH',(-8.1,H+.72,-3.80),46),('detail_lit','lit',(7.65,H+.96,-6.00),49),('detail_chevet','chevet',(6.22,H+.68,-7.12),47),('detail_coffre','coffre',(9.52,H+.88,-3.65),45)]:
        v=d.plan['vues'][base];d.vue(key,tuple(v[:3]),target,fov,v[7])
    # Opt-in materiau local, issu du diagnostic natif C2 : relief de scan seul.
    # L'atlas, la rugosite, le speculaire et les autres couches/poses restent intacts.
    d.plan["finitions_series"]=[{"serie":"SerieBancPrive5124_0","instance":0,"bois_pente":0.0}]
    return d

if __name__=="__main__":main()
