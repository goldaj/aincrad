"""E00476 — recette native originale, non canonique."""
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
CLE="e00476";SCENE="E00476";ID=100476;VARIANTE=4
SEUIL=(3234.058716335,1379.744000854);DEHORS=(.036992539,-.999315542)
W=19.690666312;D=11.820137509;H=4.197757828;U=3.409513409
SX=1.183333312;SY=1.096306562;SZ=1.154310304;DW=2.674333285;DH=3.006072594
X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=-X+.12;XR=X-.12;ZL=BACK+.12;ZR=FRONT-.12
LEVELS=(0,H);VOLS=((6.70,-.65,-9.82,1.56),)
PEACH="d49d83";SAGE="a4b59b";CREAM="e7d8b8";OAK="987a56";WALNUT="645447";TEAL="648d8b";BLUE="94a4b3";BRASS="c2a878";BOIS_FENETRE=SAGE
def architecture(d):
    enveloppe(d,("ead8c3","d4e0ce"),SAGE)
    # Grand espace repos ouvert, alcôve d'eau à gauche séparée par chicane
    # et cuisine arrière diagonale. Le hall large appartient au séjour, non corridor.
    sol(d,XL,XR,-5.65,ZR,teintes=("cdb899","c1ae95","dbcaaa"),module=(1.68,.22))
    sol(d,XL,-3.3,-8.70,-5.65,teintes=("bec0ae","b1b8ab","d1cdb6"),mat=GRÈS,module=(.61,.43))
    sol(d,-3.3,XR,-8.70,-5.65,teintes=("c4b498","baa88d","cbbda3"),module=(1.4,.22))
    sol(d,XL,XR,ZL,-8.70,teintes=("c2b9a2","b9a88e","c9c0a9"),module=(1.38,.21))
    mur(d,(-3.3+XL)/2,-5.65,-3.3-XL,H-.25,cloison=True,ep=.19,ton="d9e0ca",bois=SAGE,lambris=.86,
        baies=[huis(.35,1.92,2.4,modele="Eau")])
    mur(d,-3.3,-7.0,2.70,H-.25,a=pi/2,cloison=True,ep=.18,ton="d9e0ca",bois=TEAL,lambris=.80,
        baies=[huis(.05,1.77,2.40,modele="Linge")])
    mur(d,(2.25+XR)/2,-5.75,XR-2.25,H-.25,cloison=True,ep=.18,ton="e3ceb5",bois=PEACH,lambris=.80,
        baies=[huis(.3,1.9,2.40,modele="Cuisine")])
    sol_avec_tremie(d,VOLS[0],H,("c9b994","ccbda6","bdab8f"))
    vol_et_garde(d,VOLS[0],0,H,SAGE,21)
    # Le haut calme est en retrait: chambre à gauche, salon et lecture à droite
    # ouvrent sur un palier oblong. Pas de commerce ni espace médical.
    mur(d,-2.95,-3.4,5.95,U-.24,y=H,a=pi/2,cloison=True,ep=.18,ton="e7d4be",bois=PEACH,lambris=.76,
        baies=[huis(.25,1.86,2.32,modele="Chambre")])
    mur(d,(XL-2.95)/2,-6.43,-2.95-XL,U-.23,y=H,cloison=True,ep=.18,ton="d5e0d1",bois=SAGE,lambris=.78,
        baies=[huis(.36,1.79,2.30,modele="LingeH")])
    mur(d,2.44,-3.70,6.35,U-.22,y=H,a=pi/2,cloison=True,ep=.18,ton="d7e0d6",bois=TEAL,lambris=.80,
        baies=[huis(-.32,1.83,2.35,modele="Lecture")])
    poutres(d,XL,XR,-8.71,ZR,H-.28,fermer=False,ton=WALNUT,portee=2.0,aisseliers=False)
    poutres(d,XL,XR,ZL,ZR,H+U-.25,ton=OAK,portee=1.91,aisseliers=False)
def chaise_longue(m):
    # Méridienne allongée avec deux coussins et dossier incliné tressé.
    for x in (-.81,.81):
        m.taille_douce((x,.20,0),(.16,.40,.65),WALNUT,BOIS,coupe=.047)
    m.taille_douce((0,.49,0),(2.09,.19,.86),SAGE,ÉTOFFE,coupe=.084)
    m.taille_douce((-.72,.74,-.08),(.57,.46,.74),CREAM,ÉTOFFE,coupe=.094)
    m.taille_douce((.27,.64,.06),(1.17,.14,.81),PEACH,ÉTOFFE,coupe=.048)
    for i in range(5):m.bloc((-.14+i*.20,.716,.06),(.038,.011,.73),CREAM,ÉTOFFE)
    m.courbe([(-1.04,.45,.37),(-1.02,1.08,.32),(-.58,.85,.32),(.98,.58,.35)],.054,OAK,BOIS,10)
    m.courbe([(-1.04,.45,-.37),(-1.02,1.08,-.32),(-.58,.85,-.32),(.98,.58,-.35)],.054,OAK,BOIS,10)
def plateau_the(m):
    for i in range(3):
        a=tau*i/3;m.poutre((.30*cos(a),.02,.30*sin(a)),(.22*cos(a),.56,.22*sin(a)),.067,WALNUT,BOIS)
    m.fut((0,.56,0),(0,.70,0),.57,.57,OAK,BOIS,24)
    profil(m,-.25,.70,0,[(0,.09),(.035,.18),(.10,.19),(.13,.16)],PEACH,ÉMAIL,26)
    m.fut((-.25,.79,0),(-.25,.795,0),.13,.13,TEAL,VITRE,24)
    profil(m,.24,.70,-.06,[(0,.12),(.08,.22),(.27,.20),(.35,.15)],CREAM,ÉMAIL,24)
    m.courbe([(.11,.88,-.06),(.03,1.15,-.06),(.43,1.15,-.06),(.45,.88,-.06)],.025,TEAL,ÉMAIL,8)
    m.courbe([(.39,.91,-.06),(.53,.98,-.06),(.57,1.06,-.06)],.044,CREAM,ÉMAIL,9)
def paravent(m):
    # Paravent autoportant trois pans, tissu ajouré géométrique.
    for j in range(3):
        x=(j-1)*.52; a=(j-1)*.16
        with m.repere(x,0,0,a):
            for i in (-1,1):
                m.poutre((i*.25,.025,-.03),(i*.25,1.92,-.03),.047,OAK,BOIS)
                m.taille_douce((i*.25,.055,0),(.10,.11,.43),WALNUT,BOIS,coupe=.02)
            for y in (.22,1.90):m.poutre((-.25,y,-.03),(.25,y,-.03),.045,OAK,BOIS)
            m.taille_douce((0,1.05,-.03),(.42,1.60,.025),SAGE,ÉTOFFE,coupe=.018)
            for i in range(5):
                y=.47+i*.25;m.face([(-.08,y,-.011),(0,y+.10,-.010),(.08,y,-.011),(0,y-.10,-.010)],CREAM,ÉTOFFE)
def lavoir(m):
    m.fut((0,.025,0),(0,.14,0),.49,.43,WALNUT,BOIS,10)
    m.fut((0,.14,0),(0,.76,0),.20,.26,OAK,BOIS,10)
    profil(m,0,.76,0,[(0,.25),(.10,.41),(.24,.48),(.26,.44)],CREAM,ÉMAIL,28)
    m.fut((0,.96,0),(0,.969,0),.39,.39,BLUE,VITRE,26)
    m.courbe([(-.27,.78,-.18),(-.28,1.15,-.18),(-.16,1.22,-.11),(0,1.22,-.07),(0,1.10,-.07)],.034,BRASS,LAITON,10)
def coffre_doux(m):
    m.taille_douce((0,.27,0),(1.19,.54,.79),OAK,BOIS,coupe=.068)
    m.taille_douce((0,.58,0),(1.24,.15,.83),SAGE,BOIS,coupe=.050)
    for x in (-.38,.38):m.courbe([(x,.14,.41),(x,.48,.42),(x,.68,.10),(x,.53,-.42)],.025,BRASS,LAITON,8)
    for i in range(3):
        x=(i-1)*.31;m.taille_douce((x,.71,.02),(.28,.11,.49),[CREAM,TEAL,PEACH][i],ÉTOFFE,coupe=.035)
def porte_equipement(m):
    # équipement de retour sans arme : chaussures, sac et cape pliée.
    for x in (-.63,.63):
        m.poutre((x,.025,-.27),(x,1.87,-.27),.086,WALNUT,BOIS)
        m.taille_douce((x,.06,.03),(.16,.12,.65),OAK,BOIS,coupe=.029)
    m.poutre((-.65,1.87,-.27),(.65,1.87,-.27),.079,OAK,BOIS)
    m.taille_douce((0,.25,.02),(1.36,.13,.69),OAK,BOIS,coupe=.035)
    for x in (-.34,-.03):
        m.taille_douce((x,.38,.15),(.18,.15,.30),WALNUT,BOIS,coupe=.042)
        m.taille_douce((x,.52,.06),(.17,.30,.18),TEAL,ÉTOFFE,coupe=.037)
    m.taille_douce((.34,1.25,0),(.45,.55,.31),PEACH,ÉTOFFE,coupe=.064)
    m.courbe([(.12,1.35,.03),(.05,1.72,.03),(.62,1.72,.03),(.56,1.35,.03)],.026,OAK,ÉTOFFE,8)
    m.taille_douce((-.31,1.02,-.10),(.62,.95,.07),BLUE,ÉTOFFE,coupe=.039)
def console_soupe(m):
    for x in (-.71,.71):m.taille_douce((x,.43,0),(.19,.86,.74),WALNUT,BOIS,coupe=.056)
    m.taille_douce((0,.93,0),(1.96,.17,.89),OAK,BOIS,coupe=.055)
    for x in (-.44,.44):profil(m,x,1.02,0,[(0,.14),(.045,.25),(.12,.27),(.135,.25)],SAGE,ÉMAIL,24)
    m.fut((0,1.02,-.29),(0,1.35,-.29),.14,.11,PEACH,ÉMAIL,18)
    m.taille_douce((0,1.055,.23),(.27,.04,.32),CREAM,ÉTOFFE,coupe=.017)
def tabouret_rond(m):
    for i in range(4):
        a=tau*i/4;m.poutre((.28*cos(a),.025,.28*sin(a)),(.21*cos(a),.50,.21*sin(a)),.062,WALNUT,BOIS)
    m.fut((0,.50,0),(0,.66,0),.36,.36,PEACH,ÉTOFFE,24)
    m.fut((0,.662,0),(0,.674,0),.14,.14,SAGE,ÉTOFFE,16)
def lit_paisible(m):
    for x in (-.60,.60):
        for z in (-.88,.88):m.fut((x,.025,z),(x,.50,z),.075,.068,WALNUT,BOIS,12)
    m.taille_douce((0,.45,0),(1.43,.21,2.07),OAK,BOIS,coupe=.075)
    m.taille_douce((0,.68,0),(1.31,.25,1.94),CREAM,ÉTOFFE,coupe=.083)
    m.taille_douce((0,.84,.21),(1.34,.14,1.42),SAGE,ÉTOFFE,coupe=.050)
    for i in range(7):
        x=(i-3)*.17;m.face([(x-.055,.912,.12),(x,.913,.22),(x+.055,.912,.12),(x,.913,.02)],CREAM,ÉTOFFE)
    m.taille_douce((0,.85,-.72),(.91,.18,.36),PEACH,ÉTOFFE,coupe=.070)
    m.taille_douce((0,.89,-1.02),(1.48,.61,.12),OAK,BOIS,coupe=.065)
    for i in range(7):
        x=(i-3)*.16;m.courbe([(x,.66,-.94),(x+.055,.92,-.93),(x,1.13,-.94)],.019,BRASS,LAITON,6)
def armoire_lins(m):
    for x in (-.65,.65):m.taille_douce((x,.86,0),(.14,1.72,.68),WALNUT,BOIS,coupe=.032)
    for j in range(4):
        y=.18+.49*j;m.taille_douce((0,y,0),(1.44,.10,.72),OAK,BOIS,coupe=.027)
        for i in range(3):
            x=-.44+i*.44;m.taille_douce((x,y+.17,.04),(.37,.23,.47),[CREAM,PEACH,SAGE][(j+i)%3],ÉTOFFE,coupe=.053)
    m.taille_douce((0,1.78,0),(1.51,.13,.77),SAGE,BOIS,coupe=.045)
def fauteuil_lecture(m):
    for x in (-.37,.37):
        for z in (-.33,.33):m.poutre((x,.025,z),(x*.91,.48,z*.94),.077,WALNUT,BOIS)
    m.taille_douce((0,.54,0),(.83,.19,.76),CREAM,ÉTOFFE,coupe=.093)
    m.taille_douce((0,.91,-.33),(.86,.64,.17),PEACH,ÉTOFFE,coupe=.083)
    for x in (-.43,.43):m.courbe([(x,.48,.32),(x,.75,.19),(x,.83,-.27),(x,.61,-.32)],.047,OAK,BOIS,9)
    m.taille_douce((0,.98,-.21),(.39,.42,.055),SAGE,ÉTOFFE,coupe=.075)
def lutrin_repos(m):
    m.fut((0,.025,0),(0,.14,0),.37,.32,WALNUT,BOIS,8)
    m.fut((0,.14,0),(0,.88,0),.13,.19,OAK,BOIS,8)
    m.taille_douce((0,.94,0),(.83,.14,.61),SAGE,BOIS,coupe=.047)
    for x in (-.19,.19):
        m.taille_douce((x,1.025,-.02),(.36,.055,.47),CREAM,ÉTOFFE,coupe=.024)
        for i in range(5):m.bloc((x,1.057,-.17+i*.061),(.27,.008,.009),WALNUT,BOIS)
    m.fut((0,1.013,-.27),(0,1.35,-.27),.045,.04,BRASS,LAITON,12)
    m.fut((0,1.35,-.27),(0,1.49,-.27),.17,.12,CREAM,ÉTOFFE,12)
def ameu(d):
    for a in [
      ("Meridienne476",chaise_longue,-2.83,-3.12,0,0),("The476",plateau_the,-.93,-3.2,0,0),("Equip476",porte_equipement,6.42,-2.78,0,pi/2),("Fauteuil476",fauteuil_lecture,4.30,-3.38,0,0),
      ("Lavoir476",lavoir,-7.45,-7.3,0,0),("Paravent476",paravent,-5.9,-7.35,0,pi/2),("Coffre476",coffre_doux,-4.88,-9.16,0,0),("Soupe476",console_soupe,6.4,-7.35,0,0),("Tabouret476",tabouret_rond,4.98,-7.35,0,0),
      ("Lit476",lit_paisible,-6.33,-2.92,H,0),("Lins476",armoire_lins,-6.7,-8.02,H,0),("Fauteuil476",fauteuil_lecture,6.05,-3.0,H,0),("Lutrin476",lutrin_repos,7.77,-3.47,H,0),("The476",plateau_the,.10,-4.63,H,0),
      ("Meridienne476",chaise_longue,5.5,-7.69,H,0),("Coffre476",coffre_doux,7.7,-7.79,H,pi/2)
    ]:poser_auto(d,*a)
    m=d.lot("TapisRepos")
    for x,z,y,w,l in ((-2.83,-3.12,0,3.54,2.91),(4.30,-3.38,0,2.75,2.53),(-6.33,-2.92,H,2.85,2.77),(5.5,-7.69,H,3.24,2.61),(6.05,-3,H,2.73,2.57)):
        m.taille_douce((x,y+.018,z),(w,.031,l),CREAM,ÉTOFFE,coupe=.045)
        for i in range(8):
            xx=x+(i-3.5)*w/9;m.face([(xx-.06,y+.036,z-l*.35),(xx,y+.036,z-l*.27),(xx+.06,y+.036,z-l*.35),(xx,y+.036,z-l*.43)],SAGE,ÉTOFFE)
    for y,c,poses in ((0,H-.23,[(-2.83,-3.12),(4.3,-3.38),(-7.45,-7.3),(6.4,-7.35)]),(H,H+U-.23,[(-6.33,-2.92),(6.05,-3),(5.5,-7.69),(-6.7,-8.02)])):
        for x,z in poses:suspension(d,x,z,c-.43,c,taille=.43,teinte="fbe7c9",niveau=1.52,rayon=5.1,mouvement=.38)
def construire(cle=CLE):
    d=Interieur(ID,"Maison du retour tranquille","Porte du retour tranquille",SEUIL,DEHORS,ambiance="boutique",recul=2.1)
    d.plan.update(superpose=True,court="Retour tranquille",largeur_entree=1.25,largeur_sortie=1.25,portee=3.2,accueil=1.7,orientation_accueil=1.106,regard=-.26,eclairage={"fond":"bfccbc","ambiant":"e9dbc6","energie":.26,"brume":"c6d0c0","densite":.002,"lueur":.32})
    architecture(d);ameu(d)
    entries=[
     ("Repos","entree",0,-1.7,0,(-2.83,.77,-3.12)),("Méridienne","meridienne",-2.83,-4.51,0,(-2.83,.8,-3.12)),("Thé","the",.37,-3.2,0,(-.93,.84,-3.2)),("Équipement rangé","equip",5.25,-2.5,0,(6.42,1.2,-2.78)),("Fauteuil de repos","fauteuil",4.30,-4.75,0,(4.30,.9,-3.38)),
     ("Lavabo","lavoir",-7.45,-8.65,0,(-7.45,.95,-7.3)),("Paravent","paravent",-7.05,-6.25,0,(-5.9,1.05,-7.35)),("Linge","linge",-6.20,-9.16,0,(-4.88,.7,-9.16)),("Soupe","soupe",6.4,-6.15,0,(6.4,1,-7.35)),
     ("Chambre","chambre",-4.88,-2.92,H,(-6.33,H+.8,-2.92)),("Lins","lins",-5.33,-8.02,H,(-6.7,H+1,-8.02)),("Lecture","lecture",4.72,-3,H,(5.93584,4.92779,-3.0)),("Livre","livre",7.77,-4.65,H,(7.77,H+1.1,-3.47)),("Thé haut","theH",1.4,-4.63,H,(.1,H+.86,-4.63)),("Repos haut","reposH",5.5,-6.40,H,(5.5,H+.82,-7.69)),("Coffre haut","coffreH",7.30,-8.95,H,(7.7,H+.65,-7.79))]
    chemin(d,entries,VOLS);return d

if __name__=="__main__":main()
