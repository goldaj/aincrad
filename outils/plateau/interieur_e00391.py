"""E00391 — recette native originale, non canonique."""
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
CLE="e00391";SCENE="E00391";ID=100391;VARIANTE=0
SEUIL=(3816.632221298,1354.378875732);DEHORS=(.158330397,-.987386189)
W=20.716800760;D=12.155586577;H=4.494443652;U=3.650488315
SX=1.245000046;SY=1.173790455;SZ=1.187069002;DW=2.813700103;DH=3.218533427
X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=-X+.12;XR=X-.12;ZL=BACK+.12;ZR=FRONT-.12
LEVELS=(0,H);VOLS=((6.95,-.65,-10.16,1.56),)
WALNUT="8a6250";BURG="8a5456";TEAL="567f80";DARK="4c4340";LINEN="e2d6be";BLUE="8595aa";ROSE="c69683";BRASS="c5a873";BOIS_FENETRE=BURG
def architecture(d):
    enveloppe(d,("ddd0bc","d8c4c6"),BURG)
    # Enfilade atelier et conservation sur aile gauche, accès ouvert au hall,
    # table d'albums au premier plan; salon en diagonale à droite, réserve arrière.
    sol(d,XL,XR,-5.35,ZR,teintes=("c4ad94","bb9e86","cfb69a"),module=(1.68,.22))
    sol(d,XL,-1.45,-8.55,-5.35,teintes=("a7a5a1","b7b0a7","c7bcac"),mat=GRÈS,module=(.82,.47))
    sol(d,-1.45,XR,-8.55,-5.35,teintes=("aea594","c5b29d","b8ac98"),module=(1.45,.24))
    sol(d,XL,XR,ZL,-8.55,teintes=("bda68f","ac9a84","a89e91"),module=(1.27,.20))
    mur(d,(-1.45+XL)/2,-5.35,-1.45-XL,H-.25,cloison=True,ep=.19,ton="d9c6b8",bois=BURG,lambris=.86,
        baies=[huis(.35,2.1,2.50,modele="Reliure")])
    mur(d,(-1.45+XL)/2,-8.55,-1.45-XL,H-.25,cloison=True,ep=.19,ton="d4c6bb",bois=TEAL,lambris=.80,
        baies=[huis(.65,1.95,2.51,modele="Albums")])
    mur(d,4.2,-6.50,3.54,H-.25,a=pi/2,cloison=True,ep=.18,ton="d3d5ca",bois=TEAL,lambris=.86,
        baies=[huis(-.4,1.95,2.50,modele="Salon")])
    sol_avec_tremie(d,VOLS[0],H,("c9af92","bda29b","b9a694"))
    vol_et_garde(d,VOLS[0],0,H,TEAL,24)
    # Intimité haute: chambre et salle textile sur aile ouest; bureau de
    # lecture et repas séparés par un seul refend longitudinal à droite.
    mur(d,-3.15,-3.45,5.84,U-.22,y=H,a=pi/2,cloison=True,ep=.18,ton="e4ccbd",bois=BURG,lambris=.79,
        baies=[huis(.30,1.82,2.39,modele="Chambre")])
    mur(d,(XL-3.15)/2,-6.44,-3.15-XL,U-.22,y=H,cloison=True,ep=.18,ton="cfceda",bois=BLUE,lambris=.77,
        baies=[huis(.32,1.85,2.35,modele="Linge")])
    mur(d,3.05,-4.55,8.35,U-.22,y=H,a=pi/2,cloison=True,ep=.18,ton="d8c8bc",bois=TEAL,lambris=.82,
        baies=[huis(-1.75,1.82,2.38,modele="Lecture"),huis(1.62,1.86,2.40,modele="Repas")])
    poutres(d,XL,XR,-9.02,ZR,H-.28,fermer=False,ton=WALNUT,portee=1.97,aisseliers=False)
    poutres(d,XL,XR,ZL,ZR,H+U-.25,ton=WALNUT,portee=1.92,aisseliers=False)
def album(m,x,y,z,w,l,h,col,ouvert=False):
    if ouvert:
        for i in (-1,1):
            xx=x+i*w*.25
            m.taille_douce((xx,y+.024,z),(w*.48,.048,l),col,ÉTOFFE,coupe=.022)
            m.taille_douce((xx,y+.054,z),(w*.45,.025,l*.93),LINEN,ÉTOFFE,coupe=.017)
            # vignettes abstraites de souvenirs, sans réutiliser images officielles
            for j in range(2):
                zz=z+(j-.5)*l*.43
                m.bloc((xx,y+.070,zz),(w*.34,.008,l*.34),BLUE if i==1 else ROSE,BOIS)
                pts=[(xx-w*.15,y+.076,zz+l*.13),(xx-w*.055,y+.077,zz-l*.09),(xx+w*.03,y+.076,zz+l*.04),(xx+w*.15,y+.076,zz-l*.08),(xx+w*.15,y+.076,zz+l*.13)]
                m.face(pts,TEAL,BOIS)
                m.fut((xx+w*.09,y+.078,zz-l*.09),(xx+w*.09,y+.084,zz-l*.09),l*.035,l*.035,BRASS,LAITON,10)
        m.courbe([(x,y+.055,z-l*.47),(x,y+.064,z),(x,y+.055,z+l*.47)],.014,WALNUT,BOIS,8)
    else:
        m.taille_douce((x,y+.028,z),(w,.056,l),col,ÉTOFFE,coupe=.021)
        m.taille_douce((x,y+.061+h/2,z),(w*.94,h,l*.95),LINEN,ÉTOFFE,coupe=.021)
        m.taille_douce((x,y+.088+h,z),(w,.058,l),col,ÉTOFFE,coupe=.023)
        m.courbe([(x-w*.44,y+.07,z-l*.44),(x-w*.44,y+.08+h/2,z-l*.44),(x-w*.44,y+.09+h,z-l*.44)],.009,BRASS,LAITON,7)
        m.face([(x-.12*w,y+.122+h,z),(x,y+.122+h,z-.16*l),(x+.12*w,y+.122+h,z),(x,y+.122+h,z+.16*l)],BRASS,LAITON)
def table_souvenirs(m):
    # Table à grands albums ouverts et souvenirs miniatures en géométrie.
    for x in (-.81,.81):
        m.taille_douce((x,.42,0),(.18,.84,.83),DARK,BOIS,coupe=.05)
    m.taille_douce((0,.93,0),(2.18,.18,1.15),WALNUT,BOIS,coupe=.092)
    album(m,-.48,1.025,.07,.87,.61,.09,BURG,True)
    album(m,.57,1.025,-.08,.54,.67,.085,TEAL,False)
    album(m,.61,1.20,-.08,.48,.56,.05,BLUE,False)
    for x,z in ((-.86,-.39),(.23,.36)):
        m.fut((x,1.02,z),(x,1.17,z),.066,.049,BRASS,LAITON,14)
def presse_reliure(m):
    for x in (-.53,.53):
        for z in (-.30,.30):m.poutre((x,.025,z),(x,.80,z),.082,DARK,BOIS)
    m.taille_douce((0,.85,0),(1.38,.14,.88),WALNUT,BOIS,coupe=.045)
    album(m,0,.92,0,.86,.54,.13,BURG,False)
    m.taille_douce((0,1.16,0),(1.02,.16,.71),WALNUT,BOIS,coupe=.04)
    for x in (-.46,.46):
        m.fut((x,.84,0),(x,1.60,0),.038,.036,BRASS,LAITON,12)
        m.poutre((x-.12,1.6,0),(x+.12,1.6,0),.046,DARK,BOIS)
    m.poutre((-.54,1.48,0),(.54,1.48,0),.075,WALNUT,BOIS)
def pupitre_couture(m):
    for x in (-.75,.75):
        for z in (-.28,.28):m.poutre((x,.025,z),(x*.9,.84,z*.88),.09,DARK,BOIS)
    m.taille_douce((0,.89,0),(1.92,.17,.89),WALNUT,BOIS,coupe=.046)
    album(m,-.30,.98,.08,.56,.50,.052,TEAL,False)
    for i in range(5):
        x=.26+i*.13;m.fut((x,.98,-.25),(x,1.21,-.25),.049,.049,[BURG,BLUE,LINEN][i%3],ÉTOFFE,16)
        m.courbe([(x-.035,1.18,-.25),(x,1.14,-.202),(x+.035,1.18,-.25)],.009,BRASS,LAITON,6)
    m.courbe([(-.38,1.18,.11),(-.21,1.29,.22),(.09,1.12,.23),(.31,1.16,.19)],.012,LINEN,ÉTOFFE,7)
def casier_albums(m):
    for x in (-.73,.73):m.taille_douce((x,.96,0),(.15,1.92,.67),DARK,BOIS,coupe=.036)
    for j in range(5):
        y=.18+.35*j;m.taille_douce((0,y,0),(1.57,.087,.73),WALNUT,BOIS,coupe=.028)
        for i in range(3):album(m,-.48+i*.48,y+.044,-.02,.40,.48,.10,[BURG,TEAL,BLUE,ROSE][(j+i)%4])
    m.taille_douce((0,1.97,0),(1.60,.14,.75),BURG,BOIS,coupe=.043)
def bahut_ecrins(m):
    m.taille_douce((0,.47,0),(1.57,.94,.75),TEAL,BOIS,coupe=.06)
    m.taille_douce((0,.99,0),(1.66,.14,.82),WALNUT,BOIS,coupe=.05)
    for x in (-.38,.38):
        m.taille_douce((x,.45,.399),(.66,.65,.054),BURG,BOIS,coupe=.037)
        m.courbe([(x-.12,.49,.43),(x,.43,.45),(x+.12,.49,.43)],.024,BRASS,LAITON,8)
    for i in range(3):
        x=-.53+i*.53
        m.taille_douce((x,1.12,.04),(.43,.17,.48),[ROSE,TEAL,BLUE][i],ÉTOFFE,coupe=.04)
        m.face([(x-.13,1.208,.04),(x,1.208,-.10),(x+.13,1.208,.04),(x,1.208,.18)],BRASS,LAITON)
def fauteuil_album(m):
    for x in (-.37,.37):
        for z in (-.31,.31):m.poutre((x,.025,z),(x*.92,.47,z*.94),.077,DARK,BOIS)
    m.taille_douce((0,.54,0),(.84,.20,.74),BURG,ÉTOFFE,coupe=.087)
    m.taille_douce((0,.94,-.32),(.85,.66,.17),BLUE,ÉTOFFE,coupe=.074)
    for x in (-.42,.42):m.courbe([(x,.48,.29),(x,.79,.27),(x,.83,-.27),(x,.60,-.33)],.048,WALNUT,BOIS,9)
    for i in range(3):m.taille_douce(((i-1)*.23,.97,-.219),(.11,.29,.03),TEAL,ÉTOFFE,coupe=.024)
def tabouret_creme(m):
    for x in (-.23,.23):
        for z in (-.23,.23):m.poutre((x,.02,z),(x*.80,.47,z*.80),.063,DARK,BOIS)
    m.taille_douce((0,.52,0),(.66,.17,.66),LINEN,ÉTOFFE,coupe=.11)
    for i in range(4):
        xx=(i-1.5)*.13;m.courbe([(xx,.61,-.23),(xx,.62,0),(xx,.61,.23)],.013,ROSE,ÉTOFFE,6)
def tablette_portraits(m):
    m.fut((0,.025,0),(0,.14,0),.43,.37,DARK,BOIS,10)
    m.fut((0,.14,0),(0,.76,0),.17,.23,WALNUT,BOIS,10)
    m.fut((0,.76,0),(0,.87,0),.47,.45,TEAL,BOIS,10)
    for i in range(2):
        x=-.23+i*.45;m.taille_douce((x,1.10,-.02),(.38,.47,.12),BURG,BOIS,coupe=.039)
        m.bloc((x,1.10,.049),(.29,.37,.017),ROSE if i==0 else BLUE,BOIS)
        m.face([(x-.13,1.0,.061),(x-.05,1.20,.062),(x+.04,1.03,.061),(x+.13,1.18,.062),(x+.13,.93,.062),(x-.13,.93,.062)],TEAL,BOIS)
        for j in range(2):m.poutre((x-.10+j*.20,.87,-.03),(x-.10+j*.20,.89,.06),.039,BRASS,LAITON)
def lit_passeport(m):
    for x in (-.61,.61):
        for z in (-.88,.88):m.fut((x,.025,z),(x,.49,z),.079,.070,DARK,BOIS,10)
    m.taille_douce((0,.45,0),(1.43,.21,2.07),WALNUT,BOIS,coupe=.066)
    m.taille_douce((0,.67,0),(1.30,.23,1.94),LINEN,ÉTOFFE,coupe=.084)
    m.taille_douce((0,.83,.21),(1.32,.13,1.40),BLUE,ÉTOFFE,coupe=.048)
    for i in range(7):
        x=(i-3)*.17;m.face([(x-.06,.901,.20),(x,.902,.30),(x+.06,.901,.20),(x,.902,.10)],ROSE,ÉTOFFE)
    m.taille_douce((0,.84,-.73),(.91,.18,.35),BURG,ÉTOFFE,coupe=.075)
    m.taille_douce((0,.88,-1.02),(1.45,.59,.13),TEAL,BOIS,coupe=.065)
    m.courbe([(-.65,.85,-.94),(-.26,1.10,-.94),(0,1.16,-.94),(.26,1.10,-.94),(.65,.85,-.94)],.045,BRASS,LAITON,9)
def table_couple(m):
    for x in (-.60,.60):
        m.taille_douce((x,.43,0),(.18,.86,.61),DARK,BOIS,coupe=.043)
    m.taille_douce((0,.94,0),(1.67,.17,.88),WALNUT,BOIS,coupe=.082)
    for x in (-.40,.40):profil(m,x,1.025,0,[(0,.13),(.035,.22),(.08,.23)],TEAL,ÉMAIL,26)
    m.fut((0,1.025,-.26),(0,1.29,-.26),.125,.085,ROSE,ÉMAIL,20)
def armoire_linge(m):
    for x in (-.59,.59):m.taille_douce((x,.81,0),(.13,1.62,.65),DARK,BOIS,coupe=.035)
    for j in range(4):
        y=.18+j*.42;m.taille_douce((0,y,0),(1.30,.09,.69),WALNUT,BOIS,coupe=.027)
        for i in range(3):m.taille_douce((-.37+i*.37,y+.16,.03),(.31,.22,.46),[LINEN,ROSE,BLUE][(j+i)%3],ÉTOFFE,coupe=.042)
def ameu(d):
    for a in [
      ("Souvenirs391",table_souvenirs,-2.62,-3.38,0,0),("Tabouret391",tabouret_creme,-2.62,-2.10,0,0),("Fauteuil391",fauteuil_album,6.12,-2.81,0,pi/2),("Portraits391",tablette_portraits,7.58,-3.45,0,0),
      ("Presse391",presse_reliure,-6.60,-6.67,0,0),("Couture391",pupitre_couture,-3.16,-6.89,0,0),("Casier391",casier_albums,-7.78,-10.22,0,0),("Ecrins391",bahut_ecrins,-4.46,-10.09,0,0),("Tabouret391",tabouret_creme,-1.0,-7.50,0,0),
      ("Lit391",lit_passeport,-6.25,-2.75,H,0),("Linge391",armoire_linge,-7.10,-7.97,H,0),("Souvenirs391",table_souvenirs,6.30,-3.34,H,0),("Fauteuil391",fauteuil_album,7.66,-4.69,H,pi/2),
      ("Portraits391",tablette_portraits,-.92,-3.15,H,0),("Couple391",table_couple,6.58,-7.40,H,0),("Tabouret391",tabouret_creme,6.58,-6.23,H,0),("Ecrins391",bahut_ecrins,8.44,-8.2,H,pi/2),
    ]:poser_auto(d,*a)
    m=d.lot("TapisSouvenirs")
    for x,z,y,w,l in ((-2.62,-3.38,0,3.35,3.35),(6.12,-2.81,0,2.87,2.8),(-6.25,-2.75,H,2.89,2.78),(6.3,-3.34,H,3.39,2.9),(6.58,-7.4,H,3.1,2.7)):
        m.taille_douce((x,y+.018,z),(w,.031,l),BLUE,ÉTOFFE,coupe=.06)
        for i in range(6):
            xx=x+(i-2.5)*w/7;m.face([(xx-.06,y+.036,z-l*.34),(xx,y+.036,z-l*.27),(xx+.06,y+.036,z-l*.34),(xx,y+.036,z-l*.42)],BURG,ÉTOFFE)
    for y,c,poses in ((0,H-.23,[(-2.62,-3.38),(6.12,-2.81),(-6.60,-6.67),(-3.16,-6.89),(-6.0,-10.1)]),(H,H+U-.23,[(-6.25,-2.75),(6.30,-3.34),(6.58,-7.4),(-7.1,-7.97)])):
        for x,z in poses:suspension(d,x,z,c-.47,c,taille=.43,teinte="f4dfc7",niveau=1.60,rayon=5.1,mouvement=.38)
def construire(cle=CLE):
    d=Interieur(ID,"Maison des albums de voyage","Porte des albums de voyage",SEUIL,DEHORS,ambiance="boutique",recul=2.1)
    d.plan.update(superpose=True,court="Albums de voyage",largeur_entree=1.25,largeur_sortie=1.25,portee=3.2,accueil=1.7,orientation_accueil=.999,regard=-.195,eclairage={"fond":"b4abb0","ambiant":"e1d0c0","energie":.27,"brume":"c6c0bb","densite":.002,"lueur":.32})
    architecture(d);ameu(d)
    entries=[
     ("Souvenirs","entree",0,-1.7,0,(-2.62,1.07,-3.38)),("Albums ouverts","albums",-1.02,-3.38,0,(-2.62,1.07,-3.38)),("Salon","salon",4.64,-2.81,0,(6.12,.85,-2.81)),("Portraits dessinés","portraits",7.58,-2.17,0,(7.38943,1.1053,-3.43811)),
     ("Presse domestique","presse",-5.18,-6.67,0,(-6.60,1.10,-6.67)),("Reliure","couture",-1.71,-6.89,0,(-3.16,1.08,-6.89)),("Albums rangés","casier",-6.38,-10.22,0,(-7.78,1.1,-10.22)),("Écrins","ecrins",-4.46,-9.12,0,(-4.46,1.1,-10.09)),
     ("Chambre","chambre",-4.76,-2.75,H,(-6.25,H+.83,-2.75)),("Linge","linge",-5.73,-7.97,H,(-7.1,H+.8,-7.97)),("Souvenirs haut","albumsH",4.73,-3.34,H,(6.3,H+1,-3.34)),("Lecture","lecture",6.26,-4.69,H,(7.66,H+.8,-4.69)),("Images","images",.35,-3.15,H,(-.92,H+1.1,-3.15)),
     ("Repas","repas",5.05,-7.40,H,(6.58,H+1,-7.4)),("Écrins haut","ecrinsH",7.09,-8.37,H,(8.44,H+1,-8.2))]
    chemin(d,entries,VOLS);return d

if __name__=="__main__":main()
