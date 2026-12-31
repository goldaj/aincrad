"""E00319 — recette native originale, non canonique."""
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
CLE="e00319";SCENE="E00319";ID=100319;VARIANTE=2
SEUIL=(2568.075488586,1330.227203979);DEHORS=(.575290820,-.817948942)
W=17.545955455;D=11.352275998;H=4.349267343;U=3.355549848
SX=1.054444438;SY=1.078954935;SZ=1.108620703;DW=2.383044431;DH=2.958494432
X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=-X+.12;XR=X-.12;ZL=BACK+.12;ZR=FRONT-.12
LEVELS=(0,H);VOLS=((-5.7,.95,-9.45,1.56),)
PLUM="72536f";NAVY="4a5578";GOLD="c7a568";WOOD="9a735c";DARK="483d48";LINEN="e4d4b8";RED="b26b61";TEAL="6b9390";BOIS_FENETRE=PLUM
def architecture(d):
    enveloppe(d,("ddd0c2","c8c0d0"),PLUM)
    # Petite salle de conte privée en façade droite, salon d'invités gauche.
    # Les coulisses ouvertes par la grande baie latérale communiquent avec atelier arrière.
    sol(d,XL,XR,-5.7,ZR,teintes=("bda797","ccb69c","b8a1a1"),module=(1.34,.23))
    sol(d,XL,XR,ZL,-5.7,teintes=("9d9a95","b0a7a4","a7a0a9"),mat=GRÈS,module=(.70,.47))
    mur(d,(-1.5+XL)/2,-5.70,-1.5-XL,H-.26,cloison=True,ep=.19,ton="d9c8b7",bois=PLUM,lambris=.86,
        baies=[huis(.3,1.93,2.52,modele="CoulisseG")])
    mur(d,(2.75+XR)/2,-5.7,XR-2.75,H-.26,cloison=True,ep=.19,ton="c9c4d6",bois=NAVY,lambris=.87,
        baies=[huis(.28,1.87,2.47,modele="CoulisseD")])
    sol_avec_tremie(d,VOLS[0],H,("c1a68b","b9a093","c9b396"))
    vol_et_garde(d,VOLS[0],0,H,PLUM,22)
    # Distribution à droite d'une alcôve d'écriture sur le palier; deux pièces
    # domestiques séparées à gauche. Grande ouverture centrale non symétrique.
    mur(d,-2.14,-3.52,5.93,U-.22,y=H,a=pi/2,cloison=True,ep=.18,ton="e2cfbd",bois=PLUM,lambris=.78,
        baies=[huis(.30,1.80,2.35,modele="Chambre")])
    mur(d,(XL-2.14)/2,-6.50,-2.14-XL,U-.22,y=H,cloison=True,ep=.18,ton="cfcbd7",bois=NAVY,lambris=.80,
        baies=[huis(.25,1.68,2.34,modele="Linge")])
    mur(d,3.8,-3.4,5.65,U-.22,y=H,a=pi/2,cloison=True,ep=.18,ton="d8c6ba",bois=TEAL,lambris=.78,
        baies=[huis(.2,1.86,2.35,modele="Repas")])
    poutres(d,XL,XR,-8.34,ZR,H-.28,fermer=False,ton=DARK,portee=1.9,aisseliers=False)
    poutres(d,XL,XR,ZL,ZR,H+U-.25,ton=DARK,portee=1.88,aisseliers=False)
def figurine(m,x,y,z,h,c,typ):
    # Figurines d'ombres PLATES, ajourées par les formes du contour,
    # baguette de commande, pas de mini sculpture ou personnage reconnaissable.
    templates=[
      [(-.42,.16),(-.21,.29),(-.17,.54),(-.34,.73),(-.22,.96),(-.04,.80),(.10,.98),(.22,.76),(.16,.54),(.34,.32),(.46,.20),(.15,.16),(.05,.0),(-.11,.16)],
      [(-.40,.01),(-.29,.43),(-.14,.55),(-.16,.77),(-.35,.83),(-.10,.88),(.02,1.0),(.16,.88),(.32,.82),(.18,.75),(.17,.55),(.39,.42),(.30,.01),(.09,.17),(-.10,.17)],
      [(-.47,.38),(-.23,.61),(-.08,.46),(.04,.69),(.18,.87),(.28,.65),(.49,.59),(.26,.46),(.34,.28),(.11,.18),(.05,.05),(-.08,.18),(-.34,.20)]
    ]
    pts=[(x+u*h,y+v*h,z) for u,v in templates[typ]]
    m.face(pts,DARK,BOIS);m.face(pts[::-1],DARK,BOIS)
    m.courbe([(x,y,z-.015),(x,y+.32*h,z-.015),(x,y+.64*h,z-.015)],.011,c,BOIS,7)
    m.poutre((x,y-.025,z-.015),(x,y+.22*h,z-.015),.018,WOOD,BOIS)
def theatre(m):
    # Écran vertical de théâtre d ombres sur tréteaux, toile et silhouettes plates manipulées.
    for x in (-.88,.88):m.taille_douce((x,.30,0),(.20,.60,.85),DARK,BOIS,coupe=.055)
    m.taille_douce((0,.67,0),(2.28,.17,1.12),WOOD,BOIS,coupe=.065)
    for x in (-1.0,1.0):m.poutre((x,.75,-.42),(x,2.28,-.42),.082,PLUM,BOIS)
    m.taille_douce((0,2.28,-.42),(2.22,.16,.17),DARK,BOIS,coupe=.035)
    m.taille_douce((0,1.54,-.48),(1.72,1.19,.056),LINEN,ÉTOFFE,coupe=.025)
    for i in range(7):
        x=-1.05+i*.35
        m.courbe([(x,2.2,-.37),(x+.08,2.03,-.35),(x+.17,2.2,-.37)],.036,RED,ÉTOFFE,8)
    for i in (-1,1):
        for j in range(4):m.courbe([(i*(.89+j*.035),2.20,-.35),(i*(.75+j*.060),1.56,-.27),(i*(.91+j*.035),.77,-.35)],.036,PLUM,ÉTOFFE,8)
    for i in range(3):figurine(m,-.55+i*.55,1.00,-.445,.75+.05*i,[RED,NAVY,TEAL][i],i)
    # Lanterne arrière latérale, cage hexagonale, lumière diffuse décorative.
    m.fut((.76,.75,-.26),(.76,.83,-.26),.18,.18,GOLD,LAITON,6)
    m.fut((.76,.83,-.26),(.76,1.24,-.26),.135,.135,"dfbc85",LAMPE,6)
    m.fut((.76,1.24,-.26),(.76,1.35,-.26),.18,.06,DARK,FER,6)
    # petite frise de collines imaginaires sur le front
    for i in range(8):
        x=-.94+i*.27;m.face([(x-.11,.63,.574),(x,.73,.583),(x+.11,.63,.574),(x,.58,.574)],GOLD,BOIS)
def banc_invites(m):
    for x in (-.69,.69):m.taille_douce((x,.22,0),(.18,.44,.55),DARK,BOIS,coupe=.045)
    m.taille_douce((0,.53,0),(1.77,.16,.62),NAVY,ÉTOFFE,coupe=.061)
    for i in range(5):m.poutre(((i-2)*.33,.60,.25),((i-2)*.33,1.03,.30),.058,WOOD,BOIS)
    m.courbe([(-.83,1.02,.30),(0,1.11,.34),(.83,1.02,.30)],.050,PLUM,BOIS,9)
def buffet_accessoires(m):
    m.taille_douce((0,.55,0),(1.45,1.10,.66),PLUM,BOIS,coupe=.057)
    for x in (-.34,.34):
        m.taille_douce((x,.45,.357),(.61,.70,.05),WOOD,BOIS,coupe=.038)
        m.courbe([(x-.11,.48,.39),(x,.42,.41),(x+.11,.48,.39)],.020,GOLD,LAITON,8)
    m.taille_douce((0,1.12,0),(1.55,.14,.77),DARK,BOIS,coupe=.047)
    figurine(m,-.37,1.20,.02,.51,TEAL,2)
    figurine(m,.29,1.2,-.09,.57,NAVY,1)
def coffre_scene(m):
    m.taille_douce((0,.28,0),(1.45,.56,.82),NAVY,BOIS,coupe=.08)
    m.taille_douce((0,.61,-.13),(1.42,.16,.61),WOOD,BOIS,coupe=.045)
    for x in (-.45,.45):m.courbe([(x,.10,.42),(x,.55,.42),(x,.67,.16),(x,.60,-.34)],.027,GOLD,LAITON,9)
    m.taille_douce((-.30,.73,-.03),(.44,.16,.39),RED,ÉTOFFE,coupe=.045)
    m.fut((.23,.70,-.16),(.57,.70,-.16),.14,.14,LINEN,ÉTOFFE,18)
def établi_pantins(m):
    for x in (-.72,.72):
        for z in (-.29,.29):m.poutre((x,.025,z),(x*.88,.86,z*.85),.088,DARK,BOIS)
    m.taille_douce((0,.94,0),(1.82,.16,.96),WOOD,BOIS,coupe=.052)
    for i in range(3):figurine(m,-.5+i*.48,1.02,.07,.45,[RED,NAVY,TEAL][i],i)
    for i in range(4):
        x=-.68+i*.40;m.fut((x,1.04,-.30),(x+.20,1.04,-.30),.023,.022,DARK,BOIS,9)
def portant_costumes(m):
    for x in (-.65,.65):
        m.poutre((x,.025,-.30),(x,1.87,-.30),.079,DARK,BOIS)
        m.taille_douce((x,.045,0),(.13,.09,.63),WOOD,BOIS,coupe=.022)
    m.poutre((-.69,1.86,-.30),(.69,1.86,-.30),.092,WOOD,BOIS)
    for i,col in enumerate((PLUM,RED,TEAL)):
        x=(i-1)*.41
        m.courbe([(x-.18,1.63,-.27),(x,1.76,-.28),(x+.18,1.63,-.27)],.018,GOLD,LAITON,7)
        for j in range(4):
            xx=x+(j-1.5)*.084
            pts=[(xx,1.63,-.24),(xx+.085,1.63,-.24),(xx+.105,.60,-.23),(xx-.018,.60,-.23)]
            m.face(pts,col,ÉTOFFE);m.face(pts[::-1],col,ÉTOFFE)
def pupitre_conte(m):
    for x in (-.57,.57):
        m.poutre((x,.025,-.22),(x,.89,.16),.085,WOOD,BOIS)
        m.poutre((x,.025,.32),(x,.89,-.20),.075,DARK,BOIS)
    m.taille_douce((0,.94,0),(1.41,.14,.77),PLUM,BOIS,coupe=.052)
    for x in (-.25,.25):
        m.taille_douce((x,1.025,.02),(.45,.034,.51),LINEN,ÉTOFFE,coupe=.017)
        for i in range(6):m.bloc((x,1.046,-.17+i*.06),(.34,.006,.007),DARK,BOIS)
    m.fut((.57,1.02,-.25),(.57,1.2,-.25),.075,.059,GOLD,LAITON,12)
def table_soupe(m):
    for i in range(3):
        a=tau*i/3;m.poutre((.48*cos(a),.02,.48*sin(a)),(.28*cos(a),.86,.28*sin(a)),.093,DARK,BOIS)
    m.fut((0,.86,0),(0,1.02,0),.81,.81,WOOD,BOIS,24)
    profil(m,-.30,1.02,0,[(0,.13),(.035,.22),(.09,.24)],RED,ÉMAIL,26)
    profil(m,.34,1.02,0,[(0,.13),(.04,.21),(.11,.22)],TEAL,ÉMAIL,22)
    m.fut((0,1.02,-.32),(0,1.35,-.32),.11,.085,LINEN,ÉMAIL,18)
def tabouret_sceau(m):
    for i in range(4):
        a=pi*.25+i*tau/4;m.poutre((.32*cos(a),.02,.32*sin(a)),(.24*cos(a),.51,.24*sin(a)),.066,DARK,BOIS)
    m.fut((0,.51,0),(0,.66,0),.37,.37,PLUM,ÉTOFFE,8)
    m.fut((0,.661,0),(0,.674,0),.15,.12,GOLD,LAITON,6)
def lit_scene(m):
    for x in (-.62,.62):
        for z in (-.92,.92):m.fut((x,.025,z),(x,.51,z),.073,.081,DARK,BOIS,10)
    m.taille_douce((0,.45,0),(1.45,.21,2.10),WOOD,BOIS,coupe=.076)
    m.taille_douce((0,.68,0),(1.33,.25,1.98),LINEN,ÉTOFFE,coupe=.087)
    m.taille_douce((0,.84,.21),(1.34,.12,1.45),PLUM,ÉTOFFE,coupe=.050)
    m.taille_douce((0,.85,-.74),(.89,.18,.35),TEAL,ÉTOFFE,coupe=.071)
    for i in range(5):m.bloc((0,.912,-.27+i*.21),(1.23,.015,.04),GOLD,ÉTOFFE)
    m.taille_douce((0,.90,-1.01),(1.51,.58,.13),DARK,BOIS,coupe=.075)
    m.courbe([(-.69,.86,-.93),(0,1.18,-.93),(.69,.86,-.93)],.041,WOOD,BOIS,9)
def commode_linge(m):
    for x in (-.58,.58):m.taille_douce((x,.60,0),(.14,1.20,.65),DARK,BOIS,coupe=.037)
    for y in (.16,.64,1.19):m.taille_douce((0,y,0),(1.31,.10,.68),WOOD,BOIS,coupe=.029)
    for j in range(2):
        for i in range(3):m.taille_douce((-.36+i*.36,.32+j*.52,.06),(.31,.22,.46),[RED,LINEN,NAVY][(i+j)%3],ÉTOFFE,coupe=.047)
def ameu(d):
    for a in [
      ("Theatre319",theatre,2.9,-4.12,0,0),("Banc319",banc_invites,3.35,-1.95,0,pi),("Buffet319",buffet_accessoires,-5.62,-2.68,0,0),("Coffre319",coffre_scene,-6.95,-3.96,0,pi/2),
      ("Atelier319",établi_pantins,-4.6,-6.83,0,0),("Portant319",portant_costumes,6.52,-7.45,0,pi/2),("Pupitre319",pupitre_conte,3.10,-7.22,0,0),("Tabouret319",tabouret_sceau,4.25,-8.0,0,0),
      ("Lit319",lit_scene,-5.65,-2.70,H,0),("Linge319",commode_linge,-6.5,-8.0,H,0),("Pupitre319",pupitre_conte,.2,-4.9,H,0),
      ("Tabouret319",tabouret_sceau,.2,-3.7,H,0),("Repas319",table_soupe,6.20,-2.65,H,0),("Tabouret319",tabouret_sceau,6.2,-1.35,H,0),("Buffet319",buffet_accessoires,6.9,-5.25,H,pi/2),("Banc319",banc_invites,-5.8,-4.7,H,0)
    ]:poser_auto(d,*a)
    m=d.lot("TapisConte")
    for x,z,y,w,l in ((2.9,-3.20,0,3.8,3.3),(-5.62,-2.68,0,2.7,2.8),(-5.65,-2.7,H,2.75,2.67),(6.20,-2.65,H,2.64,2.62)):
        m.taille_douce((x,y+.018,z),(w,.031,l),NAVY,ÉTOFFE,coupe=.037)
        for i in range(8):
            xx=x+(i-3.5)*w/9;m.face([(xx-.06,y+.036,z-l*.35),(xx,y+.036,z-l*.27),(xx+.06,y+.036,z-l*.35),(xx,y+.036,z-l*.43)],GOLD,ÉTOFFE)
    for y,c,poses in ((0,H-.23,[(2.9,-4.12),(-5.62,-2.68),(-4.6,-6.83),(3.10,-7.22)]),(H,H+U-.23,[(-5.65,-2.7),(.2,-4.9),(6.2,-2.65),(-6.5,-8)])):
        for x,z in poses:suspension(d,x,z,c-.47,c,taille=.43,teinte="fbe3c7",niveau=1.57,rayon=5.1,mouvement=.38)
def construire(cle=CLE):
    d=Interieur(ID,"Maison du théâtre des ombres","Porte du théâtre des ombres",SEUIL,DEHORS,ambiance="boutique",recul=2.1)
    d.plan.update(superpose=True,court="Théâtre des ombres",largeur_entree=1.25,largeur_sortie=1.25,portee=3.2,accueil=1.7,orientation_accueil=-.875,regard=-.064,eclairage={"fond":"afa1ba","ambiant":"e0ced0","energie":.27,"brume":"c9becd","densite":.002,"lueur":.32})
    architecture(d);ameu(d)
    entries=[
     ("Scène","entree",0,-1.7,0,(2.9,1.43,-4.12)),("Théâtre","theatre",1.17,-4.12,0,(2.86093,1.26864,-4.35805)),("Banc","banc",5.04,-1.95,0,(3.35,.8,-1.95)),("Buffet","buffet",-4.23,-2.68,0,(-5.62,1.1,-2.68)),("Accessoires","accessoires",-5.52,-3.96,0,(-6.95,.8,-3.96)),
     ("Atelier","atelier",-3.04,-6.83,0,(-4.6,1.13,-6.83)),("Costumes","costumes",5.10,-7.45,0,(6.52,1.3,-7.45)),("Écriture","ecriture",1.64,-7.22,0,(3.10,1.05,-7.22)),
     ("Chambre","chambre",-4.23,-2.70,H,(-5.65,H+.8,-2.70)),("Linge","linge",-5.10,-8,H,(-6.5,H+.9,-8)),("Pupitre haut","pupitre",1.56,-4.90,H,(.2,H+1,-4.9)),("Repas","repas",4.81,-2.65,H,(6.2,H+1,-2.65)),("Souvenirs","souvenirs",5.6,-5.25,H,(6.9,H+1.1,-5.25)),("Repos","repos",-4.36,-4.70,H,(-5.8,H+.8,-4.7))]
    chemin(d,entries,VOLS);return d

if __name__=="__main__":main()
