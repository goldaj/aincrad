"""E00186 — recette native originale, non canonique."""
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
CLE="e00186";SCENE="E00186";ID=100186;VARIANTE=8
SEUIL=(2723.072879181,1290.946948242);DEHORS=(-.291370111,.956610400)
W=22.667378099;D=12.747034072;H=3.764052762;U=3.057248391
SX=1.362222242;SY=.983038068;SZ=1.244827546;DW=3.078622266;DH=2.695490382
X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=-X+.12;XR=X-.12;ZL=BACK+.12;ZR=FRONT-.12
LEVELS=(0,H);VOLS=((-7.45,-.58,-10.65,1.52),)
PLUM="855d6d";OAK="98704b";DARK="5a4339";CREAM="e3d4b8";COPPER="be875c";TURQ="659286";RUST="a76552";BOIS_FENETRE=PLUM

def architecture(d):
    enveloppe(d,("e1cbb1","d1c4cf"),PLUM)
    # Couloir longitudinal décalé à droite, ateliers indépendants et accès arrière.
    sol(d,XL,4.35,-4.65,ZR,teintes=("b49b85","c2a992","b59a86"),mat=GRÈS,module=(.66,.47))
    sol(d,XL,4.35,-8.7,-4.65,teintes=("bb9b72","c5a981","a98c65"),module=(1.49,.22))
    sol(d,XL,4.35,ZL,-8.7,teintes=("b09377","c4ab90","c0a184"),mat=GRÈS,module=(.56,.36))
    sol(d,4.35,XR,ZL,ZR,teintes=("a58f86","bfa69c","c2ac9f"),module=(1.38,.26))
    mur(d,4.35,-4.5,8.35,H-.25,a=pi/2,cloison=True,ep=.19,ton="e3c9b4",bois=PLUM,lambris=.86,
        baies=[huis(-2.2,1.90,2.4,modele="Accueil"),huis(1.95,1.85,2.4,modele="Reparation")])
    mur(d,(-3.2+XL)/2,-4.65,-3.2-XL,H-.25,cloison=True,ep=.20,ton="d9c0a7",bois=RUST,lambris=.95,baies=[huis(.6,1.78,2.40,modele="Remise")])
    mur(d,(4.35+XL)/2,-8.7,4.35-XL,H-.25,cloison=True,ep=.19,ton="d6bc9d",bois=PLUM,lambris=.88,baies=[huis(.95,1.9,2.40,modele="Reserve")])
    sol_avec_tremie(d,VOLS[0],H,("c9b290","be9f80","ba9d84"))
    vol_et_garde(d,VOLS[0],0,H,PLUM,19)
    # Enfilade haute transversale, portes latérales de chambres.
    mur(d,(XL-2.6)/2,-5.55,-2.6-XL,U-.22,y=H,cloison=True,ep=.18,ton="dcc9d6",bois=PLUM,lambris=.78,baies=[huis(.42,1.72,2.26,modele="Chambre")])
    mur(d,2.68,-3.22,5.90,U-.22,y=H,a=pi/2,cloison=True,ep=.18,ton="d7d1b4",bois=TURQ,lambris=.76,baies=[huis(-.4,1.7,2.26,modele="Cuisine")])
    mur(d,(2.68+XR)/2,-6.8,XR-2.68,U-.22,y=H,cloison=True,ep=.18,ton="e1c8b3",bois=PLUM,lambris=.78,baies=[huis(.30,1.80,2.31,modele="Repos")])
    poutres(d,XL,XR,-9.55,ZR,H-.28,fermer=False,ton=DARK,portee=2.18,aisseliers=False)
    poutres(d,XL,XR,ZL,ZR,H+U-.25,ton=DARK,portee=2.18,aisseliers=False)
def etabli_reparation(m):
    # Établi sur deux tréteaux obliques, petite presse et outils domestiques stylisés.
    for x in (-.87,.87):
        for s in (-1,1):m.poutre((x,.025,s*.41),(x*.83,.89,s*.22),.12,DARK,BOIS)
        m.poutre((x,.33,-.28),(x,.33,.28),.09,OAK,BOIS)
    m.taille_douce((0,.93,0),(2.20,.17,.98),OAK,BOIS,coupe=.042)
    m.taille_douce((-.72,1.11,.02),(.38,.17,.37),PLUM,BOIS,coupe=.03)
    m.taille_douce((-.72,1.27,.15),(.39,.13,.09),DARK,BOIS,coupe=.018)
    m.fut((-.72,1.27,.19),(-.72,1.27,.36),.033,.033,COPPER,LAITON,12)
    m.courbe([(-.72,1.40,.36),(-.72,1.14,.36)],.022,COPPER,LAITON,8)
    for k in range(3):
        x=.08+.27*k;m.taille_douce((x,1.045,-.06),(.115,.05,.31),RUST,BOIS,coupe=.016)
        m.fut((x,1.04,-.23),(x,1.055,-.295),.065,.044,COPPER,LAITON,10)
def casier_pieces(m):
    m.taille_douce((0,.86,0),(1.72,1.72,.59),DARK,BOIS,coupe=.045)
    for k in range(5):
        for i in range(4):
            x=-.60+.40*i;y=.21+.31*k
            m.taille_douce((x,y,.318),(.35,.25,.058),[OAK,PLUM,TURQ][(k+i)%3],BOIS,coupe=.021)
            m.fut((x,y,.351),(x,y,.395),.029,.025,COPPER,LAITON,10)
def portant_balais(m):
    m.fut((0,.025,0),(0,.14,0),.46,.40,DARK,BOIS,8)
    m.poutre((0,.14,0),(0,1.95,0),.10,OAK,BOIS)
    for i in range(5):
        a=i*tau/5;x=.33*cos(a);z=.33*sin(a)
        m.poutre((x,.30,z),(x*.46,1.90,z*.46),.055,OAK,BOIS)
        m.fut((x,.035,z),(x,.25,z),.13,.09,CREAM,ÉTOFFE,8)
        m.courbe([(0,1.7,0),(x,1.65,z)],.035,COPPER,LAITON,8)
def tonneau_linge(m):
    profil(m,0,.0,0,[(.025,.32),(.12,.42),(.42,.46),(.72,.42),(.85,.37)],OAK,BOIS,28)
    for y,r in ((.13,.42),(.66,.44),(.84,.375)):m.fut((0,y,0),(0,y+.045,0),r,r,DARK,FER,28)
    for i in range(3):
        x=(i-1)*.19;m.taille_douce((x,.90,.05),(.19,.13,.42),[CREAM,PLUM,TURQ][i],ÉTOFFE,coupe=.04)
def comptoir_courbe(m):
    for i in range(5):
        a=-.69+.345*i;x=1.52*sin(a);z=1.52*cos(a)-1.4
        with m.repere(x,0,z,a):
            m.taille_douce((0,.47,0),(.59,.94,.46),PLUM,BOIS,coupe=.04)
            m.taille_douce((0,1.02,0),(.65,.15,.57),OAK,BOIS,coupe=.055)
            m.taille_douce((0,.63,.257),(.42,.35,.035),TURQ,BOIS,coupe=.035)
def tabouret_tresse(m):
    for k in range(4):
        a=k*tau/4;m.poutre((.32*cos(a),.02,.32*sin(a)),(.22*cos(a),.54,.22*sin(a)),.067,DARK,BOIS)
    m.fut((0,.54,0),(0,.65,0),.36,.40,OAK,BOIS,24)
    for i in range(6):
        x=(i-2.5)*.11;z=sqrt(max(.01,.37**2-x*x));m.courbe([(x,.66,-z),(x,.68,0),(x,.66,z)],.025,CREAM,ÉTOFFE,7)
def sechoir(m):
    for x in (-.73,.73):
        m.poutre((x,.025,-.32),(x,1.57,-.25),.074,OAK,BOIS)
        m.poutre((x,.025,.32),(x,1.57,.25),.074,OAK,BOIS)
    for z in (-.22,0,.22):
        m.poutre((-.72,1.57,z),(.72,1.57,z),.048,DARK,BOIS)
        m.taille_douce((.08,1.15,z),(.98,.77,.038),[CREAM,TURQ,PLUM][int((z+.23)/.22)%3],ÉTOFFE,coupe=.028)
def banc_rabote(m):
    for x in (-.75,.75):
        m.taille_douce((x,.25,0),(.21,.5,.5),DARK,BOIS,coupe=.055)
    m.taille_douce((0,.58,0),(1.95,.16,.63),OAK,BOIS,coupe=.065)
    for x in (-.63,.63):m.poutre((x,.65,.24),(x,1.08,.24),.076,DARK,BOIS)
    m.taille_douce((0,1.05,.27),(1.79,.15,.11),PLUM,BOIS,coupe=.031)
def table_haute(m):
    for x in (-.61,.61):
        for z in (-.33,.33):m.poutre((x,.025,z),(x*.87,.9,z*.87),.10,DARK,BOIS)
    m.taille_douce((0,.93,0),(1.66,.17,.94),OAK,BOIS,coupe=.048)
    for x,c in ((-.39,PLUM),(.35,TURQ)):
        profil(m,x,1.015,.01,[(0,.13),(.035,.22),(.09,.24),(.11,.23)],c,ÉMAIL,26)
    m.fut((0,1.02,-.26),(0,1.28,-.26),.125,.095,CREAM,ÉMAIL,20)
def lit_tresse(m):
    for x in (-.55,.55):
        for z in (-.89,.89):m.fut((x,.015,z),(x,.49,z),.074,.095,DARK,BOIS,12)
    m.taille_douce((0,.42,0),(1.28,.19,2.03),OAK,BOIS,coupe=.055)
    m.taille_douce((0,.65,0),(1.17,.23,1.92),CREAM,ÉTOFFE,coupe=.080)
    m.taille_douce((0,.81,.21),(1.19,.12,1.39),PLUM,ÉTOFFE,coupe=.04)
    m.taille_douce((0,.83,-.72),(.86,.17,.34),TURQ,ÉTOFFE,coupe=.072)
    for i in range(7):
        x=(i-3)*.17;m.courbe([(x,.36,-1.03),(x+.05,.72,-1.03),(x,1.10,-1.03)],.035,OAK,BOIS,8)
    m.courbe([(-.61,.60,-1.03),(-.55,1.12,-1.03),(0,1.18,-1.03),(.55,1.12,-1.03),(.61,.60,-1.03)],.048,DARK,BOIS,9)
def buffet_demi(m):
    for x in (-.63,.63):
        m.fut((x,.025,0),(x,.18,0),.125,.10,DARK,BOIS,10)
    m.taille_douce((0,.58,0),(1.63,.88,.62),TURQ,BOIS,coupe=.060)
    m.taille_douce((0,1.07,0),(1.72,.15,.73),OAK,BOIS,coupe=.042)
    for x in (-.4,.4):
        m.taille_douce((x,.56,.336),(.67,.66,.05),PLUM,BOIS,coupe=.038)
        m.courbe([(x-.14,.57,.37),(x,.49,.39),(x+.14,.57,.37)],.023,COPPER,LAITON,8)
def repose_chaussures(m):
    for x in (-.61,.61):
        m.taille_douce((x,.30,0),(.13,.60,.63),DARK,BOIS,coupe=.037)
    for y in (.16,.38,.61):m.taille_douce((0,y,0),(1.37,.095,.64),OAK,BOIS,coupe=.035)
    for i in range(3):
        x=-.42+i*.42
        for z in (-.10,.10):m.taille_douce((x,.48,z),(.28,.11,.34),[RUST,PLUM,TURQ][i],ÉTOFFE,coupe=.035)
def ameu(d):
    for a in [
      ("Comptoir186",comptoir_courbe,-6.2,-2.30,0,pi),("Banc186",banc_rabote,-8.7,-2.32,0,pi/2),("Portant186",portant_balais,7.44,-2.2,0,0),
      ("Etabli186",etabli_reparation,-5.85,-6.35,0,0),("Casier186",casier_pieces,-8.82,-6.72,0,pi/2),("Tonneau186",tonneau_linge,1.46,-6.7,0,0),
      ("Sechoir186",sechoir,6.6,-7.60,0,0),("Tabouret186",tabouret_tresse,-4.40,-7.35,0,0),
      ("Casier186",casier_pieces,1.92,-10.91,0,0),("Portant186",portant_balais,7.85,-10.88,0,0),("Tonneau186",tonneau_linge,4.12,-10.8,0,0),
      ("Lit186",lit_tresse,-6.4,-7.55,H,0),("Chaussures186",repose_chaussures,-8.85,-7.3,H,pi/2),("Table186",table_haute,6.5,-3.42,H,0),
      ("Tabouret186",tabouret_tresse,6.5,-2.41,H,0),("Buffet186",buffet_demi,9.12,-3.54,H,pi/2),("Banc186",banc_rabote,6.62,-9.02,H,0),
      ("Sechoir186",sechoir,9.36,-9.18,H,pi/2),("Buffet186",buffet_demi,-7.0,-2.92,H,0)
    ]:poser_auto(d,*a)
    m=d.lot("TapisEntretien")
    for x,z,y,w,l in ((-6.2,-2.3,0,4.35,3.0),(6.5,-3.42,H,3.4,2.7),(-6.4,-7.55,H,3.0,2.8),(6.62,-9.02,H,3.25,2.5)):
        m.taille_douce((x,y+.018,z),(w,.03,l),RUST,ÉTOFFE,coupe=.032)
        for i in range(6):
            xx=x+(i-2.5)*w/6.5;m.bloc((xx,y+.036,z),(w*.035,.010,l*.84),CREAM,ÉTOFFE)
    for y,c,poses in ((0,H-.23,[(-6.2,-2.3),(-5.85,-6.35),(1.7,-6.6),(6.6,-7.6),(3.8,-10.8)]),(H,H+U-.23,[(-6.4,-7.55),(6.5,-3.42),(6.62,-9.02),(-7,-2.92)])):
        for x,z in poses:suspension(d,x,z,c-.39,c,taille=.43,teinte="fbe0bc",niveau=1.58,rayon=5.1,mouvement=.41)
def construire(cle=CLE):
    d=Interieur(ID,"Maison du quartier propre","Porte du quartier propre",SEUIL,DEHORS,ambiance="boutique",recul=2.1)
    d.plan.update(superpose=True,court="Quartier propre",largeur_entree=1.25,largeur_sortie=1.25,portee=3.2,accueil=1.7,eclairage={"fond":"bbafa1","ambiant":"e7cdb5","energie":.25,"brume":"c9b3b0","densite":.002,"lueur":.32})
    architecture(d);ameu(d)
    entries=[
     ("Accueil","entree",0,-1.7,0,(-6.2,1,-2.3)),("Comptoir","comptoir",-3.7,-2.25,0,(-6.2,1,-2.3)),("Attente","attente",-8.7,-3.85,0,(-8.7,.8,-2.32)),("Balais","balais",6.13,-2.2,0,(7.44,1,-2.2)),
     ("Réparation","reparation",-4.12,-6.35,0,(-5.85,1,-6.35)),("Petites pièces","pieces",-7.52,-6.72,0,(-8.82,1,-6.72)),("Linge","linge",.14,-6.7,0,(1.46,.8,-6.7)),("Séchage","sechage",6.6,-6.03,0,(6.6,1,-7.6)),("Réserve","reserve",1.92,-9.78,0,(1.92,1,-10.91)),
     ("Chambre","chambre",-5.05,-7.55,H,(-6.4,H+.7,-7.55)),("Rangement","rangement",-7.55,-7.3,H,(-8.85,H+.6,-7.3)),("Cuisine","cuisine",4.94,-3.42,H,(6.5,H+1,-3.42)),("Buffet","buffet",7.77,-3.54,H,(9.12,H+1,-3.54)),
     ("Repos","repos",6.62,-7.74,H,(6.62,H+.8,-9.02)),("Linge haut","lingeh",8.06,-9.18,H,(9.36,H+1,-9.18)),("Pièce privée","privee",-5.45,-2.92,H,(-7,H+.9,-2.92))]
    chemin(d,entries,VOLS);return d

if __name__=="__main__":main()
