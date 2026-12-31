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


# Added parameterized adapter to historical capsule-exact tronc E69 V7. All units metres.
# User-facing recipes embed this code; no shared runtime change.
from math import ceil
from dataclasses import dataclass
import random, re

@dataclass(frozen=True)
class MaisonSpec:
    origin:str; id:int; model:str; sx:float; sy:float; sz:float
    w:float; d:float; ground:float; upper:float; count:int
    dw:float; dh:float; door_x:float; seuil:tuple; dehors:tuple
    @classmethod
    def from_row(cls,r):
        n=lambda k:float(r[k]); s=cls(r['origin'],int(r['entrance_id']),r['model'],n('sx'),n('sy'),n('sz'),n('shell_width'),n('shell_depth'),n('ground_storey_height'),n('upper_storey_height'),int(r['storeys']),n('door_width'),n('door_height'),n('door_local_x'),(n('threshold_x'),n('threshold_z')),(n('outward_x'),n('outward_z')))
        if not re.fullmatch(r'(?:Cite|Rue)\d+',s.model):raise ValueError('Adapter facade currently only explicit Cite/Rue model: '+s.model)
        if not (s.count in (2,3) and min(s.w,s.d,s.ground,s.upper,s.dw,s.dh)>0 and abs(sum(x*x for x in s.dehors)-1)<1e-4):raise ValueError('Invalid shell')
        return s


def configurer_coque(s,seed,colors,bois,layout='axes'):
    global CLE,SCENE,ID,VARIANTE,SEUIL,DEHORS,W,D,H,U,SX,SY,SZ,DW,DH,X,FRONT,BACK,XL,XR,ZL,ZR,LEVELS,VOLS,BOIS_FENETRE,CX,LAYOUT,MODEL
    MODEL=s.model; CLE=s.origin.lower();SCENE=s.origin.upper();ID=s.id;VARIANTE=int(re.search(r'\d+$',s.model).group());SEUIL=s.seuil;DEHORS=s.dehors
    W,D,H,U,SX,SY,SZ,DW,DH=s.w,s.d,s.ground,s.upper,s.sx,s.sy,s.sz,s.dw,s.dh;CX=-s.door_x;LAYOUT=layout
    X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=CX-X+.091;XR=CX+X-.091;ZL=BACK+.091;ZR=FRONT-.091
    LEVELS=tuple([0.,H]+([H+U] if s.count==3 else []));BOIS_FENETRE=bois
    vols=[]
    for i,y in enumerate(LEVELS[:-1]):
        h=LEVELS[i+1]-y; run=max(5.5,h*1.78); maxrun=XR-XL-2.6
        if run>maxrun:raise ValueError('Insufficient horizontal run for shell slope')
        z=ZL+1.55 if i==0 else ZR-min(3.25,max(2.0,(ZR-ZL)*.32))
        if i and z-vols[0][2]<2.65:z=vols[0][2]+2.65
        if z>ZR-1.10:raise ValueError('Not enough width for separated stair flights')
        # Alternate direction, leave clear endpoints. Offset a little from centre.
        mid=CX+(-.3 if seed%2 else .3);p,q=mid-run/2,mid+run/2
        if (seed+i)%2:p,q=q,p
        vols.append((p,q,z,1.48 if W<14 else 1.56))
    VOLS=tuple(vols)
    return {'level_y':LEVELS,'vols':VOLS,'interior':(XL,XR,ZL,ZR),'layout':layout}


def fenetres_batch(level,side):
    # Native bati_maisons.maison metric bays: body dimension, not interior wall span.
    span=W if side%2==0 else D;scale=SX if side%2==0 else SZ
    n=max(2,round(span/scale/3.87));n+=int(side==0 and n%2==0)
    if side%2:n=2
    result=[]
    from bati_rues import dessin, baies_occupees
    prof=dessin(MODEL) if MODEL.startswith('Rue') else None
    occupied=baies_occupees(prof) if prof and side==0 and level==0 else set()
    for i in range(n):
        if prof and side==0 and ((level==0 and i-n//2 in occupied) or (level==1 and i==n//2 and prof.metier=='Cadran')):continue
        if level==0 and side==0 and i==n//2:
            result.append(huis(CX,DW,DH,ferme=True,modele='PorteLocale',couleur=BOIS_FENETRE));continue
        u=((i+.5-n/2)*span/n)*(-1 if side in (0,2) else 1)
        # Wall orientation transforms pre-existing exterior u sign.
        clos=(i+VARIANTE*4+side*5+level*3)%11==3 and not (prof and side==0)
        typ='clos' if clos else 'depoli';h=(1.481 if level==0 else 1.376)*SY
        result.append(BaieLocale(u,min(1.37*scale,span/n*.426),(1.937 if level==0 else 1.548)*SY,h,typ,f'Locale{level}{side}{typ.title()}',BOIS_FENETRE))
    if prof and side==0 and level==0:
        pas=span/n
        for a,count,what in prof.boutiques:
            # Native devanture: width count*pas-.498*Sx. Separate visual glazing from stock.
            result.append(BaieLocale(-a*pas,min(count*pas-.498*SX,span-.6),1.53*SY,1.78*SY,'depoli',f'Vitrine{int((a+n)*10)}',BOIS_FENETRE))
    return result


def coque_batch(d,colors,bois,floor,upper,*,lambris=.82,mat=GRÈS):
    for lev,y in enumerate(LEVELS):
        h=LEVELS[lev+1]-y if lev+1<len(LEVELS) else U
        hh=h-.145 if lev==len(LEVELS)-1 else h-.17
        for side,sgn in ((0,0),(2,0),(1,1),(3,-1)):
            w=2*X if side%2==0 else FRONT-BACK
            x=CX if not sgn else CX+sgn*X;z=FRONT if side==0 else BACK if side==2 else (FRONT+BACK)/2
            # Front wall centre CX. Under yaw pi, x_local maps via -u; world threshold x=0 => u=CX.
            a=pi if side==0 else 0 if side==2 else sgn*pi/2
            mur(d,x,z,w,hh,y=y,a=a,baies=fenetres_batch(lev,side),ton=colors[lev%len(colors)],ep=.20,bois=bois,lambris=lambris)
    sol(d,XL,XR,ZL,ZR,teintes=floor,mat=mat,joindre=.003)
    # Upper floor, remove only incoming staircase hole.
    for lev,y in enumerate(LEVELS[1:],1):
        vol=VOLS[lev-1];sol_avec_tremie(d,vol,y,upper);vol_et_garde(d,vol,LEVELS[lev-1],y,bois,ceil((y-LEVELS[lev-1])/.155))
    # Beam and ceiling continuous at top. Floor blocks already cover lower ceiling;
    # support members only on safe outer bands, avoid flights and thresholds.
    poutres(d,CX-X,CX+X,BACK,FRONT,LEVELS[-1]+U-.152,ton=bois,portee=1.7+(ID%5)*.11,aisseliers=True)
    # Closed walls explicitly overlap top ceiling. Lower levels have floor underside.


def libre_station(d,x,z,y,r=.48):
    if not any(abs(yy-y)<.02 and abs(x-cx)<w/2-.001 and abs(z-cz)<de/2-.001 for cx,cz,w,de,yy in d.plan['pieces']):return False
    for px,py,pz,qx,qy,qz,w in d.plan['volees']:
        if min(abs(y-py),abs(y-qy))<.02 and min(px,qx)-.55<x<max(px,qx)+.55 and min(pz,qz)-w/2-.55<z<max(pz,qz)+w/2+.55:return False
    for cx,cz,w,de,lo,h in d.plan['murs']:
        if lo+h>=y+.025 and lo<y+1.79 and max(abs(x-cx)-w/2,0)**2+max(abs(z-cz)-de/2,0)**2<r*r:return False
    return True


def emprise_libre(d,x,z,y,w,de,h,margin=.07,protected=()):
    if x-w/2<XL+.30 or x+w/2>XR-.30 or z-de/2<ZL+.30 or z+de/2>ZR-.30:return False
    if not all(any(abs(yy-y)<.02 and abs(xx-cx)<ww/2+.001 and abs(zz-cz)<dd/2+.001 for cx,cz,ww,dd,yy in d.plan['pieces']) for xx in (x-w/2,x+w/2) for zz in (z-de/2,z+de/2)):return False
    for px,py,pz,qx,qy,qz,vw in d.plan['volees']:
        if min(abs(y-py),abs(y-qy))<.02 and x+w/2>min(px,qx)-1.12 and x-w/2<max(px,qx)+1.12 and abs(z-pz)<de/2+vw/2+.66:return False
    for cx,cz,ww,dd,lo,hh in d.plan['murs']:
        if lo+hh>=y+.025 and lo<y+h and abs(x-cx)<(w+ww)/2+margin and abs(z-cz)<(de+dd)/2+margin:return False
    for xx,zz,yy in protected:
        if abs(yy-y)<.02 and max(abs(xx-x)-w/2,0)**2+max(abs(zz-z)-de/2,0)**2<.52**2:return False
    return True


def station_proche(d,x,z,y,w,de,preferred=0):
    # Nearby accessible viewpoint, exact real geometric dimensions + 0.6–1.2m clear eye position.
    cand=[]
    for off in (.82,1.04,1.30,1.60):
        for k in range(8):
            a=(k+preferred)*pi/4;vx=x+cos(a)*(w/2+off);vz=z+sin(a)*(de/2+off)
            if libre_station(d,vx,vz,y):cand.append((vx,vz))
        if cand:return cand[0]
    raise ValueError('No accessible nearby station')
