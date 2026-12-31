"""E00107 — recette native originale, non canonique."""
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

def chemin(d,entries,vols):
    # Recherche de trajectoires horizontales bornée sur les boîtes de plan,
    # rayon conservateur .28 m (le contrôle native demeure obligatoire).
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
CLE="e00107";SCENE="E00107";ID=100107;VARIANTE=0
SEUIL=(2245.710266113,1247.701610413);DEHORS=(.523688593,-.851909771)
W=23.508621593;D=11.687724171;H=3.891314878;U=3.160613546
SX=1.412777740;SY=1.016274452;SZ=1.141379314;DW=3.192877692;DH=2.786624548
X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=-X+.12;XR=X-.12;ZL=BACK+.12;ZR=FRONT-.12
LEVELS=(0,H);VOLS=((-6.15,.85,-9.20,1.56),)
CHENE="b68e59";OAK="795040";DARK="513b32";SAGE="a3ad88";SAND="e5cdaa";BLUE="6c8c9e"
TERRA="aa624f";CREAM="f1dfbf";BRASS="c2a15d";IRON="655c56";BOIS_FENETRE=SAGE

def architecture(d):
    enveloppe(d,("e7d2b2","d5e0d1"),SAGE)
    # Enfilade latérale: salon et alcôve de jeux à droite, cuisine et
    # table familiale à gauche. Vestibule en chicane, pas hall central
    # symétrique. Escalier sur l'aile ouest, sortie sur palier médian.
    sol(d,XL,-4.15,ZL,-5.80,teintes=("b2a08a","c5b194","d0bfa1"),mat=GRÈS,module=(.60,.43))
    sol(d,XL,-4.15,-5.80,ZR,teintes=("bda581","c3a97b","ab865c"),module=(1.5,.20))
    sol(d,-4.15,1.80,ZL,ZR,teintes=("caad82","dec39a","b99b71"),mat=GRÈS,module=(.72,.45))
    sol(d,1.80,XR,ZL,ZR,teintes=("c6ad83","bb9670","d0b184"),module=(1.6,.25))
    mur(d,-4.15,-3.15,4.91,H-.25,a=pi/2,cloison=True,ep=.19,ton="eadec2",bois=SAGE,lambris=.86,
        baies=[huis(.13,1.88,2.45,modele="Table")])
    mur(d,(XL-4.15)/2,-5.85,-4.15-XL,H-.25,cloison=True,ep=.18,ton="e5cfad",bois=TERRA,lambris=.80,
        baies=[huis(-.32,1.80,2.42,modele="Cuisine")])
    mur(d,1.80,-3.22,5.08,H-.24,a=pi/2,cloison=True,ep=.19,ton="d9e0ca",bois=SAGE,lambris=.87,
        baies=[huis(-.10,1.93,2.45,modele="Salon")])
    mur(d,(1.8+XR)/2,-6.18,XR-1.8,H-.25,cloison=True,ep=.18,ton="d2dbcd",bois=SAGE,lambris=.82,
        baies=[huis(.70,1.85,2.43,modele="Jeux")])
    sol_avec_tremie(d,VOLS[0],H,("c4ad8b","aa8b65","c9aa83"))
    vol_et_garde(d,VOLS[0],0,H,SAGE,20)
    # Intimité parents et enfant, salle de couture/lecture communicante.
    mur(d,-3.25,-3.48,5.65,U-.21,y=H,a=pi/2,cloison=True,ep=.18,ton="e2d4c0",bois=BLUE,lambris=.73,
        baies=[huis(.37,1.62,2.32,modele="Parents")])
    mur(d,3.98,-3.59,5.90,U-.21,y=H,a=pi/2,cloison=True,ep=.18,ton="d9dfc5",bois=SAGE,lambris=.77,
        baies=[huis(.22,1.65,2.31,modele="Enfant")])
    mur(d,(3.98+XR)/2,-6.89,XR-3.98,U-.22,y=H,cloison=True,ep=.18,ton="c8d3c8",bois=BLUE,lambris=.68,
        baies=[huis(.2,1.68,2.31,modele="Couture")])
    p,q,z,w=VOLS[0]
    poutres(d,XL,XR,z+w/2+.24,ZR,H-.26,fermer=False,ton=OAK,portee=2.1,aisseliers=False)
    poutres(d,XL,XR,ZL,ZR,H+U-.24,ton=OAK,portee=1.9,aisseliers=False)

# 12 modèles de vie familiale, formes propres, dimensions appuis automatiques.
def jarre(m,x,y,z,r,h,col):
    profil(m,x,y,z,[(0,r*.58),(.04*h,r*.72),(.18*h,r*.92),(.42*h,r),(.70*h,r*.89),(.91*h,r*.53),(h,r*.59)],col,ÉMAIL,26)
    m.fut((x,y+h,z),(x,y+h+.035,z),r*.59,r*.62,OAK,BOIS,18)

def console_cuisine(m):
    # Îlot à pans de terre cuite, plan de travail marbré et égouttoir.
    m.taille_douce((0,.43,0),(2.18,.86,.89),TERRA,BLOC,coupe=.07)
    for x in (-.77,-.27,.26,.77):
        m.taille_douce((x,.51,.46),(.42,.60,.075),OAK,BOIS,coupe=.032)
        m.fut((x,.59,.505),(x,.59,.54),.032,.032,BRASS,LAITON,12)
    m.taille_douce((0,.92,0),(2.35,.17,1.02),CREAM,GRÈS,coupe=.055)
    # Bassin décoratif en véritable profil et robinet stylisé non fonctionnel.
    profil(m,-.55,1.01,0,[(0,.16),(.025,.25),(.09,.30),(.15,.32),(.17,.295)],SAGE,ÉMAIL,28)
    m.fut((-.55,1.089,0),(-.55,1.094,0),.24,.24,BLUE,VITRE,24)
    m.courbe([(-.86,1.02,-.23),(-.86,1.28,-.23),(-.73,1.34,-.13),(-.60,1.34,-.08),(-.60,1.23,-.08)],.030,BRASS,LAITON,9)
    for x,z,r in ((.25,-.24,.13),(.65,-.21,.11),(.86,.06,.085)):jarre(m,x,1.013,z,r,.23,TERRA)
    m.taille_douce((.45,1.025,.22),(.64,.025,.32),CHENE,BOIS,coupe=.035)

def dressoir(m):
    # Corps bas à portes sculptées, niche vaisselle, épis en relief.
    m.taille_douce((0,.43,0),(1.91,.86,.69),OAK,BOIS,coupe=.04)
    for x in (-.54,.54):
        m.taille_douce((x,.47,.357),(.82,.61,.056),SAGE,BOIS,coupe=.034)
        m.bloc((x*.70,.49,.397),(.065,.065,.037),BRASS,LAITON)
        for k in range(3):
            xx=x+(k-1)*.18
            m.face([(xx,.25,.392),(xx+.065,.42,.398),(xx,.57,.405),(xx-.065,.42,.398)],CREAM,BOIS)
    m.taille_douce((0,.91,0),(2.03,.12,.76),CHENE,BOIS,coupe=.05)
    for x in (-.87,.87):
        m.poutre((x,.97,-.23),(x,2.05,-.23),.095,OAK,BOIS)
    m.taille_douce((0,1.49,0),(1.91,.09,.46),CHENE,BOIS,coupe=.026)
    m.taille_douce((0,2.04,0),(2.02,.12,.50),OAK,BOIS,coupe=.034)
    for i,x in enumerate((-.68,-.22,.25,.68)):jarre(m,x,1.55,0,.13,.29,(BLUE,CREAM,TERRA,SAGE)[i])
    for i,x in enumerate((-.58,0,.58)):
        profil(m,x,.98,.12,[(0,.08),(.04,.17),(.11,.23),(.13,.21)],CREAM,ÉMAIL,24)

def table_ovale(m):
    # Ovale véritable par couronne elliptique, deux consoles cintrées.
    for x in (-.65,.65):
        m.courbe([(x-.22,.035,0),(x-.20,.25,0),(x,.45,0),(x+.25,.76,0)],.135,OAK,BOIS,9)
        m.courbe([(x+.22,.035,0),(x+.20,.25,0),(x,.45,0),(x-.25,.76,0)],.125,OAK,BOIS,9)
        m.poutre((x,.23,-.45),(x,.23,.45),.10,CHENE,BOIS)
    m.poutre((-.72,.30,0),(.72,.30,0),.12,OAK,BOIS)
    for y in (.76,.91):
        pts=[(1.38*cos(i*tau/44),y,.70*sin(i*tau/44)) for i in range(44)]
        m.face(pts if y>.8 else pts[::-1],CHENE,BOIS)
    for i in range(44):
        a,b=i*tau/44,(i+1)*tau/44
        m.face([(1.38*cos(a),.76,.70*sin(a)),(1.38*cos(b),.76,.70*sin(b)),(1.38*cos(b),.91,.70*sin(b)),(1.38*cos(a),.91,.70*sin(a))],OAK,BOIS)
    m.taille_douce((0,.927,0),(1.40,.017,.37),BLUE,ÉTOFFE,coupe=.041)
    for x,z in ((-.86,-.25),(.78,-.27),(0,.39)):
        profil(m,x,.916,z,[(0,.07),(.018,.14),(.049,.18),(.059,.16)],CREAM,ÉMAIL,18)
    jarre(m,.11,.939,-.07,.15,.23,TERRA)

def chaise_hirondelle(m):
    # Dossier ovalisé à motif d'arc et barreaux rayonnants ; assise nouée.
    for x in (-.24,.24):
        for z in (-.25,.25):m.poutre((x,.035,z),(x*.95,.52,z*.94),.077,OAK,BOIS)
        m.poutre((x,.50,-.25),(x*.94,.50,.25),.069,CHENE,BOIS)
    m.taille_douce((0,.55,0),(.60,.105,.60),SAGE,ÉTOFFE,coupe=.058)
    m.courbe([(.25*cos(a*tau/26),1.04+.27*sin(a*tau/26),-.28-.025*abs(sin(a*tau/26))) for a in range(27)],.047,OAK,BOIS,7)
    for i in range(5):
        a=(i-2)*.28;m.poutre((a*.30,.82,-.28),(a*.45,1.23-.13*abs(a),-.28),.026,CHENE,BOIS)
    for x in (-.22,.22):m.poutre((x,.58,-.25),(x,1.02,-.28),.063,OAK,BOIS)

def divan(m):
    # Méridienne familiale à bras d'un côté, coussins assemblés.
    for x in (-.96,.96):
        for z in (-.36,.36):m.taille_douce((x,.25,z),(.15,.50,.15),OAK,BOIS,coupe=.03)
    m.taille_douce((0,.51,0),(2.17,.16,.87),CHENE,BOIS,coupe=.07)
    m.taille_douce((0,.67,.04),(2.05,.21,.76),CREAM,ÉTOFFE,coupe=.081)
    for x in (-.55,.14,.67):
        m.taille_douce((x,.98,-.34),(.65,.46,.23),SAGE if x<0 else BLUE,ÉTOFFE,coupe=.074)
    m.courbe([(-1.07,.58,.38),(-1.10,.86,.26),(-1.06,1.08,-.28),(-1,1.14,-.38)],.088,OAK,BOIS,9)
    m.taille_douce((.83,.81,.21),(.37,.14,.38),TERRA,ÉTOFFE,coupe=.068)

def jouets(m):
    # Coffre ouvert, jouets en bois : cubes arrondis, chariot à quatre roues.
    m.taille_douce((0,.09,0),(1.35,.18,.77),CHENE,BOIS,coupe=.033)
    for x in (-.62,.62):m.taille_douce((x,.35,0),(.10,.52,.70),OAK,BOIS,coupe=.022)
    for z in (-.33,.33):m.taille_douce((0,.35,z),(1.25,.52,.095),SAGE,BOIS,coupe=.027)
    m.taille_douce((0,.64,-.33),(1.32,.08,.105),OAK,BOIS,coupe=.019)
    for i in range(4):
        x=-.40+i*.23;m.taille_douce((x,.28,.05),(.19,.19,.19),[TERRA,BLUE,CREAM,SAGE][i],BOIS,coupe=.03)
    with m.repere(.10,.18,-.10,.14):
        m.taille_douce((0,.13,0),(.38,.17,.22),TERRA,BOIS,coupe=.03)
        for x in (-.14,.14):
            for z in (-.15,.15):m.fut((x,.08,z-.025),(x,.08,z+.025),.067,.067,OAK,BOIS,14)
    # Petits cubes de forme en couvercle, aucune texture de marque.

def table_couture(m):
    # Pupitre de patron, pied central à trois branches, tissus et bobines.
    for k in range(3):
        a=k*tau/3;m.poutre((.54*cos(a),.04,.47*sin(a)),(0,.60,0),.12,OAK,BOIS)
    m.fut((0,.32,0),(0,.76,0),.16,.19,CHENE,BOIS,12)
    m.taille_douce((0,.82,0),(1.55,.14,1.02),OAK,BOIS,coupe=.06)
    m.taille_douce((-.30,.90,.04),(.73,.016,.60),CREAM,ÉTOFFE,coupe=.03)
    for i in range(8):
        x=-.58+i*.075
        m.poutre((x,.917,.29),(x+.025,.917,.25),.008,BLUE,ÉTOFFE)
    for i in range(4):
        x=.32+i*.12
        m.fut((x,.90,-.20),(x,.923,-.20),.043,.043,OAK,BOIS,14)
        m.fut((x,.924,-.20),(x,1.027,-.20),.032,.032,(TERRA,SAGE,BLUE,CREAM)[i],ÉTOFFE,14)
        m.fut((x,1.028,-.20),(x,1.051,-.20),.043,.043,OAK,BOIS,14)
    m.taille_douce((.43,.934,.18),(.48,.060,.30),BLUE,ÉTOFFE,coupe=.035)

def lit_parents(m):
    # Double lit à tête festonnée, couette matelassée originale.
    for x in (-.85,.85):
        for z in (-.98,.98):m.taille_douce((x,.37,z),(.15,.74,.15),OAK,BOIS,coupe=.027)
    m.taille_douce((0,.44,0),(1.91,.19,2.20),CHENE,BOIS,coupe=.042)
    m.taille_douce((0,.66,0),(1.86,.24,2.10),CREAM,ÉTOFFE,coupe=.09)
    m.taille_douce((0,.84,.30),(1.88,.15,1.58),SAGE,ÉTOFFE,coupe=.048)
    for i in range(7):
        z=-.34+i*.22
        for j in range(5):
            x=(j-2)*.33
            m.face([(x-.14,.918,z),(x,.92,z+.10),(x+.14,.918,z),(x,.92,z-.10)],BLUE if (i+j)%2 else CREAM,ÉTOFFE)
    for x in (-.46,.46):m.taille_douce((x,.86,-.75),(.72,.19,.44),CREAM,ÉTOFFE,coupe=.081)
    m.taille_douce((0,1.04,-1.02),(1.97,.50,.11),OAK,BOIS,coupe=.034)
    m.courbe([(-.94+1.88*i/36,1.30+.13*cos((i/36-.5)*pi),-1.02) for i in range(37)],.053,CHENE,BOIS,8)
    for i in range(9):
        x=(i-4)*.20;m.face([(x-.07,1.02,-.952),(x,1.18,-.943),(x+.07,1.02,-.952),(x,.93,-.951)],BRASS,LAITON)

def lit_enfant(m):
    # Petit lit bas à bords arrondis et tête en arche, couverture rayée.
    for x in (-.48,.48):
        for z in (-.83,.83):m.taille_douce((x,.21,z),(.15,.42,.15),CHENE,BOIS,coupe=.033)
    m.taille_douce((0,.36,0),(1.10,.18,1.83),SAGE,BOIS,coupe=.065)
    m.taille_douce((0,.56,0),(1.07,.21,1.73),CREAM,ÉTOFFE,coupe=.071)
    m.taille_douce((0,.72,.24),(1.10,.14,1.24),BLUE,ÉTOFFE,coupe=.055)
    for i in range(5):
        z=-.28+i*.21;m.bloc((0,.793,z),(1.01,.010,.051),CREAM,ÉTOFFE)
    m.taille_douce((0,.76,-.60),(.80,.15,.36),CREAM,ÉTOFFE,coupe=.065)
    m.taille_douce((0,.79,-.88),(1.16,.54,.11),SAGE,BOIS,coupe=.04)
    m.courbe([(-.54+i*1.08/24,1.05+.14*sin(i*pi/24),-.88) for i in range(25)],.042,CHENE,BOIS,8)

def coffre_linge(m):
    # Casier à treillis de bois et linge roulé, coins biseautés.
    for x in (-.72,.72):m.taille_douce((x,.64,-.21),(.11,1.28,.13),OAK,BOIS,coupe=.025)
    for y in (.15,.58,1.10):m.taille_douce((0,y,0),(1.57,.11,.64),CHENE,BOIS,coupe=.028)
    for row,y in enumerate((.21,.64,1.16)):
        for i,x in enumerate((-.48,0,.48)):
            m.taille_douce((x,y+.12,.02),(.40,.24,.46),[CREAM,BLUE,SAGE][(i+row)%3],ÉTOFFE,coupe=.043)
            for s in (-1,1):m.bloc((x+s*.08,y+.244,.02),(.026,.013,.43),TERRA,ÉTOFFE)

def coiffeuse(m):
    # Miroir ovale géométrique et coiffeuse, verre diffus non spéculaire.
    for x in (-.65,.65):
        for z in (-.27,.27):m.poutre((x,.025,z),(x,.80,z),.11,OAK,BOIS)
    m.taille_douce((0,.84,0),(1.65,.13,.80),CHENE,BOIS,coupe=.047)
    m.taille_douce((0,.70,.25),(1.51,.19,.21),OAK,BOIS,coupe=.032)
    m.fut((0,.71,.362),(0,.71,.392),.036,.036,BRASS,LAITON,14)
    for x in (-.32,.32):m.poutre((x,.91,-.26),(x,1.70,-.31),.075,OAK,BOIS)
    pts=[(.50*cos(i*tau/40),1.51+.61*sin(i*tau/40),-.29) for i in range(40)]
    m.face(pts,"b8c5c6",VITRE);m.face(pts[::-1],"b8c5c6",VITRE)
    m.courbe(pts+[pts[0]],.045,BRASS,LAITON,8)
    jarre(m,-.46,.914,.16,.10,.20,TERRA)

def jardiniere(m):
    # Pied octogonal, petit bac, feuilles sculptées sans texture externe.
    m.fut((0,.03,0),(0,.16,0),.38,.34,OAK,BOIS,8)
    m.fut((0,.16,0),(0,.66,0),.18,.22,CHENE,BOIS,8)
    m.fut((0,.66,0),(0,.79,0),.39,.38,CHENE,BOIS,8)
    profil(m,0,.795,0,[(0,.20),(.10,.29),(.34,.34),(.39,.31)],TERRA,ÉMAIL,20)
    for i in range(7):
        a=tau*i/7;x=.30*cos(a);z=.30*sin(a)
        m.courbe([(0,1.12,0),(x*.45,1.35,z*.45),(x,1.65-.15*(i%2),z)],.018,SAGE,BOIS,6)
        for k in range(2):
            h=1.25+.13*k;f=.48+.22*k
            xx=x*f;zz=z*f
            m.face([(xx,h,zz),(xx+.14*cos(a+.8),h+.07,zz+.14*sin(a+.8)),(xx+.23*cos(a),h+.15,zz+.23*sin(a)),(xx+.13*cos(a-.8),h+.07,zz+.13*sin(a-.8))],SAGE,BOIS)
            m.face([(xx+.13*cos(a-.8),h+.07,zz+.13*sin(a-.8)),(xx+.23*cos(a),h+.15,zz+.23*sin(a)),(xx+.14*cos(a+.8),h+.07,zz+.14*sin(a+.8)),(xx,h,zz)],SAGE,BOIS)

def ameu(d):
    for spec in [
      ("Ilot107",console_cuisine,-8.25,-7.95,0,0),("Dressoir107",dressoir,-10.07,-8.8,0,pi/2),
      ("TableOvale107",table_ovale,-7.87,-3.15,0,0),("Chaise107",chaise_hirondelle,-7.88,-1.94,0,pi),
      ("Chaise107",chaise_hirondelle,-7.88,-4.37,0,0),("Chaise107",chaise_hirondelle,-9.72,-3.15,0,pi/2),
      ("Divan107",divan,6.12,-2.14,0,pi),("Jardiniere107",jardiniere,8.35,-3.08,0,0),
      ("CoffreJeux107",jouets,7.44,-8.01,0,0),("TableCouture107",table_couture,4.72,-9.07,0,0),
      ("Chaise107",chaise_hirondelle,4.72,-8.08,0,pi),("Jardiniere107",jardiniere,-1.21,-4.63,0,0),
      ("LitParents107",lit_parents,-7.38,-2.79,H,0),("Coiffeuse107",coiffeuse,-9.64,-5.48,H,pi/2),
      ("Linge107",coffre_linge,-8.24,-7.82,H,0),("LitEnfant107",lit_enfant,7.10,-2.80,H,0),
      ("CoffreJeux107",jouets,9.12,-2.62,H,pi/2),("TableCouture107",table_couture,8.07,-8.39,H,0),
      ("Chaise107",chaise_hirondelle,8.07,-9.64,H,0),("Linge107",coffre_linge,5.31,-9.52,H,0),
      ("Divan107",divan,.62,-4.73,H,pi/2),("Jardiniere107",jardiniere,1.86,-6.67,H,0),
    ]:poser_auto(d,*spec)
    m=d.lot("TapisHirondelles")
    for x,z,y,w,l,col in ((-7.87,-3.15,0,4.46,3.05,"b5b28f"),(6.12,-2.14,0,3.50,2.64,"a4b199"),(7.44,-8.01,0,3.10,2.13,"cfb184"),(-7.38,-2.79,H,2.98,2.80,"a5bba9"),(7.10,-2.80,H,2.32,2.50,"b8c6b7")):
        m.taille_douce((x,y+.017,z),(w,.029,l),col,ÉTOFFE,coupe=.025)
        for i in range(8):
            xx=x-w*.40+i*w*.8/7
            m.face([(xx-.057,y+.034,z-l*.35),(xx,y+.035,z-l*.28),(xx+.057,y+.034,z-l*.35),(xx,y+.035,z-l*.42)],TERRA,ÉTOFFE)
    for y,ceil,poses in ((0,H-.23,[(-7.8,-3.15),(-8.1,-7.9),(5.9,-2.68),(7.5,-8.2),(-.8,-4.5)]),
                         (H,H+U-.23,[(-7.38,-2.79),(-8.3,-7.6),(7.1,-2.8),(8.07,-8.4),(.7,-4.7)])):
        for x,z in poses:suspension(d,x,z,ceil-.48,ceil,taille=.43,teinte="ffdc9b" if y==0 else "f1e0bb",niveau=1.66,rayon=5.1,mouvement=.42)

def construire(cle=CLE):
    d=Interieur(ID,"Maison des hirondelles","Porte des hirondelles",SEUIL,DEHORS,ambiance="boutique",recul=2.10)
    d.plan.update(superpose=True,court="Hirondelles",largeur_entree=1.25,largeur_sortie=1.25,portee=3.2,accueil=1.7,
                  eclairage={"fond":"c9c5ab","ambiant":"e7d5b9","energie":.26,"brume":"c2c2ad","densite":.002,"lueur":.32})
    architecture(d);ameu(d)
    entries=[
      ("Vestibule","entree",0,-1.70,0,(-7.87,1,-3.15)),("Repas familial","table",-5.95,-3.15,0,(-7.87,1.0,-3.15)),
      ("Cuisine","cuisine",-8.25,-6.56,0,(-8.25,1.1,-7.95)),("Dressoir","dressoir",-8.75,-9.0,0,(-10.07,1.1,-8.8)),
      ("Salon","salon",6.12,-3.65,0,(6.12,.8,-2.14)),("Jeux","jeux",7.44,-6.85,0,(7.44,.5,-8.01)),
      ("Couture","couture",3.47,-8.65,0,(4.72,.98,-9.07)),("Chambre parents","parents",-5.82,-2.79,H,(-7.38,H+.85,-2.79)),
      ("Coiffeuse","coiffeuse",-8.18,-5.48,H,(-9.64,H+1.3,-5.48)),("Linge","linge",-8.24,-6.45,H,(-8.24,H+.75,-7.82)),
      ("Chambre enfant","enfant",5.75,-2.80,H,(7.10,H+.8,-2.80)),("Jouets","jouets",9.12,-4.0,H,(9.12,H+.5,-2.62)),
      ("Couture haute","coutureH",6.74,-8.39,H,(8.07,H+.93,-8.39)),("Repos","repos",2.01,-4.73,H,(.62,H+.8,-4.73))]
    chemin(d,entries,VOLS);return d



if __name__=="__main__":main()
