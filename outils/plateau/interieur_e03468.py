"""E03468 — recette native originale, non canonique."""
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
from maillage import FRUIT
CLE="e03468";SCENE="E03468";ID=103468;VARIANTE=5
SEUIL=(2155.205481949,2030.649069824);DEHORS=(.178287030,-.983978524)
W=19.755378431;D=9.595586050;H=3.967028540;U=3.130540158
SX=1.187222261;SY=1.006604552;SZ=.937068950;DW=2.205858962;DH=2.686627550
X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=-X+.12;XR=X-.12;ZL=BACK+.12;ZR=FRONT-.12
LEVELS=(0,H);VOLS=((-6.15,.85,-7.65,1.58),)
OLIVE="607449";BOIS_FENETRE=OLIVE;BRUN="60432b";MIEL="c3984d";LIN="ead6a1";IVO="ede0ae";VIEUX="a96835";POM="b8453d";PEAR="8ea64d";PLUM="755a89";OCHRE="dfac58";GREEN="496b3a"
def devanture(d):
    # Rue5 : facade au RDC deux vitrines asymétriques (travées -2,-1 et +2),
    # porte centrale, unique volet +1. Les panneaux intérieurs sont dépolis.
    pas=W/5
    baies=[huis(0,DW,DH,ferme=True,modele="PorteLocale",couleur=OLIVE),
           BaieLocale(1.5*pas,2*pas-.498*SX,1.78*SY,1.53*SY,"depoli","FruitDouble",OLIVE),
           BaieLocale(-2*pas,pas-.498*SX,1.78*SY,1.53*SY,"depoli","FruitSimple",OLIVE),
           BaieLocale(-pas,1.37*SX,1.937*SY,1.481*SY,"clos","FruitVolet",OLIVE)]
    mur(d,0,FRONT,2*X,H-.04,a=pi,baies=baies,ton="f2d594",ep=.20,bois=OLIVE,lambris=.83)
    for lev,y in enumerate(LEVELS):
        h=H if lev==0 else U; color="f3deab" if lev==0 else "d8d8ae"
        for side,sgn in ((0,0),(2,0),(1,1),(3,-1)):
            if side==0 and lev==0:continue
            if side==0:mur(d,0,FRONT,2*X,h-.04,y=y,a=pi,baies=fenetres(lev,0),ton=color,ep=.20,bois=OLIVE,lambris=.83)
            elif side==2:mur(d,0,BACK,2*X,h-.04,y=y,baies=fenetres(lev,2),ton=color,ep=.20,bois=OLIVE,lambris=.83)
            else:mur(d,sgn*X,(FRONT+BACK)/2,FRONT-BACK,h-.04,y=y,a=sgn*pi/2,baies=fenetres(lev,side),ton=color,ep=.20,bois=OLIVE,lambris=.83)
def architecture(d):
    devanture(d)
    sol(d,XL,XR,-5.45,ZR,teintes=("c8ad84","dcc6a2","c5b087"),mat=GRÈS,module=(.55,.44))
    sol(d,XL,XR,ZL,-5.45,teintes=("8a7656","a58c64","9e8860"),module=(1.34,.19))
    # Grande halle publique en façade; arrière service et reserve ventilée.
    mur(d,-3.3,-4.95,6.45,H-.22,cloison=True,ep=.20,ton="e3cda1",bois=OLIVE,lambris=.92,baies=[huis(.6,2.1,2.35,modele="Reserve")])
    mur(d,5.25,-5.88,3.8,H-.22,a=pi/2,cloison=True,ep=.18,ton="e2ce9f",bois=OLIVE,lambris=.86,baies=[huis(.65,1.9,2.34,modele="Service")])
    sol_avec_tremie(d,VOLS[0],H,("c0ae86","ceb990","b8a47f"));vol_et_garde(d,VOLS[0],0,H,OLIVE,20)
    # Logis étage partageant une large salle de préparation au milieu.
    mur(d,-3.25,-4.15,7.25,U-.22,y=H,a=pi/2,cloison=True,ep=.18,ton="ded5aa",bois=OLIVE,lambris=.84,baies=[huis(.35,1.83,2.31,modele="Chambre")])
    mur(d,3.65,-4.0,6.1,U-.22,y=H,a=pi/2,cloison=True,ep=.18,ton="e7d6a8",bois=BRUN,lambris=.84,baies=[huis(-.45,1.75,2.3,modele="Repas")])
    poutres(d,XL,XR,-7.0,ZR,H-.28,fermer=False,ton=BRUN,portee=1.8,aisseliers=False)
    poutres(d,XL,XR,ZL,ZR,H+U-.25,ton=BRUN,portee=1.73,aisseliers=False)
def fruit(m,x,y,z,c,kind):
    if kind==1:
        m.boule((x,y+.10,z),(.14,.19,.12),c,FRUIT,13,7);m.boule((x,y+.24,z),(.09,.10,.08),c,FRUIT,10,5)
    elif kind==2:m.boule((x,y+.13,z),(.12,.15,.13),c,FRUIT,13,6)
    else:m.boule((x,y+.13,z),(.16,.15,.15),c,FRUIT,14,7)
    m.poutre((x,y+.24,z),(x+.018,y+.34,z-.015),.013,BRUN,BOIS);m.face([(x,y+.29,z),(x+.13,y+.315,z+.01),(x+.05,y+.30,z+.09)],GREEN,FRUIT)
def caisse(m,x,y,z,w,l,kind):
    for u in (-w/2+.055,w/2-.055):m.taille_douce((x+u,y+.18,z),(.11,.35,l),BRUN,BOIS,coupe=.022)
    for v in (-l/2+.055,l/2-.055):m.taille_douce((x,y+.18,z+v),(w-.08,.35,.11),MIEL,BOIS,coupe=.022)
    m.taille_douce((x,y+.035,z),(w,.07,l),MIEL,BOIS,coupe=.018)
    colors=(POM,PEAR,PLUM,OCHRE);nx=max(2,int(w/.36));nz=max(2,int(l/.34))
    for i in range(nx):
        for j in range(nz):fruit(m,x+(i-(nx-1)/2)*.30,y+.07,z+(j-(nz-1)/2)*.28,colors[kind%4],kind%3)
def etal(m):
    for x in (-1.0,1.0):
      for z in (-.43,.43):m.poutre((x,.025,z),(x*.95,.83,z*.86),.10,BRUN,BOIS)
    m.taille_douce((0,.9,0),(2.62,.16,1.16),MIEL,BOIS,coupe=.052)
    for i in range(3):caisse(m,-.83+i*.83,1.0,0,.79,1.0,i)
    m.taille_douce((0,.38,0),(2.28,.10,.90),OLIVE,BOIS,coupe=.028)
    for i in (-1,1):caisse(m,i*.55,.44,.03,.95,.75,3)
def paniers(m):
    for x,z,k in ((-.36,0,1),(.37,.1,0)):
      profil(m,x,0,z,[(.025,.24),(.08,.31),(.42,.36),(.48,.33)],MIEL,BOIS,18)
      for i in range(14):
        a=i*tau/14;m.courbe([(x+.24*cos(a),.04,z+.24*sin(a)),(x+.34*cos(a+.1),.43,z+.34*sin(a+.1))],.018,BRUN,BOIS,6)
      for i in range(7):fruit(m,x+.19*cos(i*tau/7),.43,z+.19*sin(i*tau/7),(PEAR,POM)[k],k)
      m.courbe([(x+.35*cos(i*pi/20),.47+.40*sin(i*pi/20),z) for i in range(21)],.043,MIEL,BOIS,8)
def balance(m):
    m.taille_douce((0,.09,0),(.66,.18,.50),BRUN,BOIS,coupe=.035);m.fut((0,.17,0),(0,1.02,0),.062,.043,MIEL,LAITON,14)
    m.poutre((-.61,.93,0),(.61,1.05,0),.055,BRUN,LAITON)
    for sign in (-1,1):
      for z in (-.17,.17):m.courbe([(sign*.58,1.0,0),(sign*.58,.56,z)],.014,MIEL,LAITON,6)
      profil(m,sign*.58,.48,0,[(0,.14),(.045,.23),(.07,.25)],OCHRE,LAITON,20)
    fruit(m,-.58,.53,0,POM,0)
def comptoir(m):
    for x in (-.91,.91):m.taille_douce((x,.46,0),(.22,.92,.78),BRUN,BOIS,coupe=.03)
    m.taille_douce((0,.93,0),(2.34,.16,.86),MIEL,BOIS,coupe=.049)
    m.taille_douce((0,.52,-.30),(2.07,.75,.11),OLIVE,BOIS,coupe=.02)
    with m.repere(-.47,1.02,0):balance(m)
    caisse(m,.72,1.02,-.04,.79,.69,3)
def armoire(m):
    for x in (-.73,.73):m.taille_douce((x,1.0,0),(.16,2,.66),BRUN,BOIS,coupe=.025)
    for y in (.16,.71,1.24,1.84):m.taille_douce((0,y,0),(1.54,.12,.72),MIEL,BOIS,coupe=.026)
    for j in range(3):caisse(m,0,.22+j*.54,0,1.32,.62,j)
def bac_lavage(m):
    for x in (-.49,.49):m.poutre((x,.02,-.33),(x,.77,.25),.11,BRUN,BOIS)
    m.taille_douce((0,.82,0),(1.29,.16,.80),MIEL,BOIS,coupe=.04)
    profil(m,0,.90,0,[(.02,.37),(.11,.52),(.27,.58),(.30,.57)],"7e8d80",ÉMAIL,26)
    m.boule((0,.97,0),(.39,.022,.28),"87aba3",VITRE,20,5)
    for x,z,k in ((-.29,-.1,0),(.1,.18,1)):
      fruit(m,x,1.01,z,(POM,PEAR)[k],k)
def table_repas(m):
    for x in (-.73,.73):m.taille_douce((x,.39,0),(.14,.78,.62),BRUN,BOIS,coupe=.042)
    m.taille_douce((0,.82,0),(1.83,.16,.92),MIEL,BOIS,coupe=.065)
    for x in (-.52,.52):profil(m,x,.91,0,[(0,.12),(.04,.19),(.06,.22)],IVO,ÉMAIL,22)
    m.taille_douce((0,.92,0),(.40,.05,.76),OLIVE,ÉTOFFE,coupe=.012)
    for i in range(3):fruit(m,-.19+i*.18,.965,.02,POM,0)
def banc(m):
    for x in (-.53,.53):m.taille_douce((x,.24,0),(.16,.48,.54),BRUN,BOIS,coupe=.035)
    m.taille_douce((0,.54,0),(1.38,.14,.62),MIEL,BOIS,coupe=.044)
    m.taille_douce((0,.66,0),(1.24,.12,.54),OLIVE,ÉTOFFE,coupe=.055)
def lit(m):
    for x in (-.55,.55):
      for z in (-1.03,1.03):m.taille_douce((x,.40,z),(.14,.8,.14),BRUN,BOIS,coupe=.032)
    m.taille_douce((0,.43,0),(1.29,.23,2.27),MIEL,BOIS,coupe=.05)
    m.taille_douce((0,.70,0),(1.16,.27,2.07),IVO,ÉTOFFE,coupe=.078)
    m.taille_douce((0,.88,.25),(1.20,.12,1.47),"a4a460",ÉTOFFE,coupe=.06)
    m.taille_douce((0,.93,-.78),(.80,.18,.36),LIN,ÉTOFFE,coupe=.072)
    for x in (-.3,0,.3):m.bloc((x,.949,.27),(.035,.013,1.2),OLIVE,ÉTOFFE)
    m.taille_douce((0,1.10,-1.05),(1.37,.59,.14),BRUN,BOIS,coupe=.046)
def coffre(m):
    m.taille_douce((0,.34,0),(1.22,.68,.67),OLIVE,BOIS,coupe=.06)
    m.taille_douce((0,.75,0),(1.31,.20,.75),MIEL,BOIS,coupe=.053)
    for x in (-.48,.48):m.bloc((x,.38,.35),(.086,.48,.045),BRUN,LAITON)
    m.bloc((0,.49,.39),(.19,.16,.04),OCHRE,LAITON)
def ameu(d):
    for a in [("Etal3468",etal,2.6,-2.83,0,0),("Etal3468",etal,-5.6,-2.13,0,0),("Paniers3468",paniers,5.75,-1.9,0,0),("Comptoir3468",comptoir,7.15,-3.78,0,0),("Armoire3468",armoire,-7.7,-6.5,0,0),("Lavage3468",bac_lavage,7.45,-6.5,0,pi/2),("Paniers3468",paniers,2.8,-6.1,0,0),
              ("Lit3468",lit,-6.2,-2.75,H,0),("Coffre3468",coffre,-6.4,-5.65,H,0),("Repas3468",table_repas,6.2,-3.0,H,0),("Banc3468",banc,6.2,-1.67,H,0),("Banc3468",banc,6.2,-4.37,H,pi),("Comptoir3468",comptoir,.3,-3.9,H,0),("Paniers3468",paniers,2.5,-5.1,H,0)]:poser_auto(d,*a)
    for y,c,poses in ((0,H-.23,[(2.6,-2.83),(-5.6,-2.13),(7.15,-3.78),(7.45,-6.5),(-7.7,-6.5)]),(H,H+U-.23,[(-6.2,-2.75),(6.2,-3),(.3,-3.9)])):
      for x,z in poses:suspension(d,x,z,c-.39,c,taille=.43,teinte="f7d99c",niveau=1.55,rayon=5.1,mouvement=.38)
def construire(cle=CLE):
    d=Interieur(ID,"La corbeille du marché","Porte du fruitier de la corbeille",SEUIL,DEHORS,ambiance="boutique",recul=2.1)
    d.plan.update(superpose=True,court="Corbeille",largeur_entree=1.20,largeur_sortie=1.20,portee=3.2,accueil=1.7,orientation_accueil=-1.1608096332,regard=-.1539774217,eclairage={"fond":"afb9a0","ambiant":"ebd59d","energie":.29,"brume":"d7dbb2","densite":.002,"lueur":.33})
    architecture(d);ameu(d)
    entries=[("Fruits frais","entree",0,-1.7,0,(2.6,1.23,-2.83)),("Étal central","etal",.75,-2.83,0,(2.6,1.22,-2.83)),("Étal gauche","etalG",-5.6,-3.55,0,(-5.6,1.15,-2.13)),("Paniers","paniers",4.30,-1.9,0,(5.75,.65,-1.9)),("Pesée","balance",7.15,-2.64,0,(6.92352,1.17192,-3.66402)),("Réserve","reserve",-7.7,-5.3,0,(-7.7,1.18,-6.5)),("Lavage","lavage",6.04,-6.5,0,(7.45,1.1,-6.5)),("Panier de service","panierS",2.8,-4.9,0,(2.5923,.65135,-6.02326)),("Chambre","chambre",-4.9,-2.75,H,(-6.2,H+.9,-2.75)),("Coffre","coffre",-5.0,-5.65,H,(-6.4,H+.75,-5.65)),("Repas","repas",4.72,-3.0,H,(6.2,H+1,-3.0)),("Banc","banc",6.2,-5.65,H,(6.2,H+.63,-4.37)),("Comptes","comptes",.3,-2.65,H,(.3,H+1.12,-3.9)),("Goûter","gouter",1.1,-5.1,H,(2.5,H+.72,-5.1))]
    chemin(d,entries,VOLS);return d

if __name__=="__main__":main()
