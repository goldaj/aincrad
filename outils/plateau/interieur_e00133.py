"""E00133 — recette native originale, non canonique."""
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
CLE="e00133";SCENE="E00133";ID=100133;VARIANTE=6
SEUIL=(2605.636787109,1259.686405029);DEHORS=(.314323835,-.949315820)
W=20.596622340;D=10.478344692;H=4.566282614;U=3.522981625
SX=1.237777785;SY=1.132791519;SZ=1.023275849;DW=2.797377794;DH=3.106114346
X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=-X+.12;XR=X-.12;ZL=BACK+.12;ZR=FRONT-.12
LEVELS=(0,H);VOLS=((6.95,-.70,-8.60,1.58),)
TEAL="426b72";INK="35484a";OAK="846349";GOLD="bc995d";PARCH="dfd5b8";INDIGO="737da2";BOIS_FENETRE=TEAL

def architecture(d):
    enveloppe(d,("c4d2cc","b9bbca"),TEAL)
    # T: grand salon transversal precede deux chambres de travail et volée arrière.
    sol(d,XL,XR,-5.7,ZR,teintes=("c6b5a0","aca794","b3ada4"),mat=GRÈS,module=(.85,.56))
    sol(d,XL,-2,-7.65,-5.7,teintes=("8c9b9e","8d989a","7d9293"),module=(1.42,.20))
    sol(d,-2,XR,-7.65,-5.7,teintes=("bda888","ae9f83","c3ae91"),module=(1.35,.24))
    sol(d,XL,XR,ZL,-7.65,teintes=("a1947c","a99b85","b4a58c"),module=(1.1,.2))
    mur(d,(-2+XL)/2,-5.7,-2-XL,H-.26,cloison=True,ep=.19,ton="bed2cc",bois=TEAL,lambris=1.06,baies=[huis(.4,1.82,2.52,modele="Archives")])
    mur(d,(2+XR)/2,-5.7,XR-2,H-.26,cloison=True,ep=.19,ton="bdc7da",bois=INDIGO,lambris=1.06,baies=[huis(-.4,1.92,2.52,modele="Briefing")])
    sol_avec_tremie(d,VOLS[0],H,("9c9991","9da7a1","b3b0a1"))
    vol_et_garde(d,VOLS[0],0,H,TEAL,23)
    mur(d,-2.95,-3.15,5.75,U-.23,y=H,a=pi/2,cloison=True,ep=.18,ton="cbd4cb",bois=TEAL,lambris=.86,baies=[huis(.35,1.82,2.43,modele="Travail")])
    mur(d,2.12,-3.15,5.75,U-.23,y=H,a=pi/2,cloison=True,ep=.18,ton="bdc2d6",bois=INDIGO,lambris=.88,baies=[huis(-.42,1.71,2.43,modele="Repos")])
    poutres(d,XL,XR,-7.54,ZR,H-.28,fermer=False,ton=INK,portee=2.1,aisseliers=False)
    poutres(d,XL,XR,ZL,ZR,H+U-.25,ton=INK,portee=1.82,aisseliers=False)
def hex_table(m):
    # hexagonal pedestal, inset disks and tactical counters, not a copied map.
    m.fut((0,.03,0),(0,.14,0),.64,.76,INK,BOIS,6)
    m.fut((0,.14,0),(0,.89,0),.31,.40,OAK,BOIS,6)
    m.fut((0,.89,0),(0,1.05,0),1.27,1.27,TEAL,BOIS,6)
    m.fut((0,1.05,0),(0,1.075,0),1.10,1.10,PARCH,GRÈS,6)
    for i in range(6):
        a=tau*i/6
        m.fut((.68*cos(a),1.075,.68*sin(a)),(.68*cos(a),1.23,.68*sin(a)),.067,.035,GOLD,LAITON,10)
    for i in range(3):m.taille_douce((-.30+i*.30,1.095,-.17),(.16,.04,.22),INDIGO,BOIS,coupe=.013)
def banc_demi_lune(m):
    # faceted semicircular seating with slanted back.
    for i in range(5):
        a=-1.05+i*.52;x=.93*sin(a);z=.93*cos(a)
        with m.repere(x,0,z,a):
            m.taille_douce((0,.18,0),(.17,.36,.43),INK,BOIS,coupe=.025)
            m.taille_douce((0,.46,0),(.54,.18,.66),TEAL,ÉTOFFE,coupe=.065)
            m.taille_douce((0,.83,.31),(.49,.60,.14),INDIGO,ÉTOFFE,coupe=.05)
def pupitre(m):
    for x in (-.62,.62):
        m.poutre((x,.025,-.27),(x*.8,1.21,.20),.10,INK,BOIS)
        m.poutre((x,.09,.38),(x*.8,.92,-.27),.08,OAK,BOIS)
    m.taille_douce((0,.95,0),(1.54,.13,.77),OAK,BOIS,coupe=.035)
    m.bloc((0,1.02,-.20),(1.39,.12,.17),TEAL,BOIS)
    for x in (-.33,.33):
        m.taille_douce((x,1.035,.10),(.45,.034,.42),PARCH,ÉTOFFE,coupe=.013)
        for k in range(5):m.bloc((x,1.056,-.015+.044*k),(.32,.006,.008),INK,BOIS)
def rouleaux(m):
    for x in (-.72,.72):m.taille_douce((x,.83,0),(.14,1.66,.58),TEAL,BOIS,coupe=.024)
    for y in (.22,.61,1.02,1.49):m.taille_douce((0,y,0),(1.55,.09,.60),OAK,BOIS,coupe=.025)
    for k in range(3):
        for i in range(5):
            x=-.54+.27*i;y=.30+k*.4
            m.fut((x,y,-.235),(x,y,.27),.082,.082,PARCH,ÉTOFFE,16)
            m.fut((x,y,.27),(x,y,.28),.033,.033,INK,BOIS,12)
def boulier(m):
    for x in (-.49,.49):m.poutre((x,.02,.28),(x,1.60,.05),.09,INK,BOIS)
    for y in (.44,1.59):m.poutre((-.51,y,.05),(.51,y,.05),.11,OAK,BOIS)
    for row in range(7):
        y=.57+row*.14;m.fut((-.43,y,.05),(.43,y,.05),.018,.018,GOLD,LAITON,10)
        for k in range(5):
            x=-.34+k*.11+.08*(row%3);m.fut((x-.037,y,.05),(x+.037,y,.05),.054,.054,[TEAL,INDIGO,PARCH][row%3],ÉMAIL,16)
def armoire_planes(m):
    m.taille_douce((0,.70,0),(1.40,1.40,.75),TEAL,BOIS,coupe=.05)
    for k in range(7):
        y=.16+k*.18;m.taille_douce((0,y,.395),(1.22,.13,.05),OAK,BOIS,coupe=.022)
        m.fut((0,y,.427),(0,y,.469),.033,.033,GOLD,LAITON,12)
def chaise_tacticien(m):
    for x in (-.28,.28):
        for z in (-.27,.27):m.poutre((x,.015,z),(x*.8,.49,z*.86),.066,OAK,BOIS)
    m.taille_douce((0,.51,0),(.55,.14,.56),INDIGO,ÉTOFFE,coupe=.07)
    m.courbe([(-.27,.53,-.25),(-.28,.93,-.29),(0,1.19,-.30),(.28,.93,-.29),(.27,.53,-.25)],.042,TEAL,BOIS,10)
    m.taille_douce((0,.88,-.27),(.40,.39,.085),INK,ÉTOFFE,coupe=.075)
def lit_tacticien(m):
    m.taille_douce((0,.13,0),(1.22,.26,2.05),INK,BOIS,coupe=.08)
    m.taille_douce((0,.40,0),(1.12,.29,1.93),PARCH,ÉTOFFE,coupe=.084)
    m.taille_douce((0,.59,.22),(1.16,.11,1.40),INDIGO,ÉTOFFE,coupe=.042)
    m.taille_douce((0,.58,-.72),(.79,.18,.36),TEAL,ÉTOFFE,coupe=.065)
    m.courbe([(-.60,.23,-.99),(-.60,.80,-1.02),(0,.99,-1.02),(.60,.80,-1.02),(.60,.23,-.99)],.06,OAK,BOIS,10)
def coffre_cartes(m):
    m.taille_douce((0,.25,0),(1.09,.50,.63),OAK,BOIS,coupe=.055)
    m.fut((0,.50,0),(0,.58,0),.32,.37,TEAL,BOIS,8)
    for x in (-.33,.33):m.courbe([(x,.10,.32),(x,.42,.33),(x,.56,.05),(x,.48,-.32)],.024,GOLD,LAITON,8)
def console_lecture(m):
    for x in (-.68,.68):
        m.taille_douce((x,.40,0),(.18,.80,.57),TEAL,BOIS,coupe=.033)
    m.taille_douce((0,.85,0),(1.65,.18,.74),OAK,BOIS,coupe=.055)
    for i in range(4):m.taille_douce((-.45+i*.21,.96,-.16),(.14,.08,.37),[INDIGO,PARCH,TEAL][i%3],ÉTOFFE,coupe=.012)
    m.fut((.63,.93,-.1),(.63,1.44,-.1),.065,.047,GOLD,LAITON,12)
    m.fut((.63,1.44,-.1),(.63,1.60,-.1),.22,.15,PARCH,ÉTOFFE,12)
def bac_eau(m):
    m.fut((0,.025,0),(0,.17,0),.36,.42,INK,BOIS,8)
    m.fut((0,.17,0),(0,.81,0),.17,.23,TEAL,BOIS,8)
    profil(m,0,.81,0,[(0,.27),(.07,.38),(.21,.43),(.23,.39)],PARCH,ÉMAIL,24)
    m.fut((0,.975,0),(0,.980,0),.34,.34,"719a9f",VITRE,24)
def meuble_folio(m):
    for x in (-.61,.61):m.poutre((x,.025,-.21),(x,1.87,-.21),.09,TEAL,BOIS)
    for k in range(5):
        y=.20+.32*k;m.taille_douce((0,y,0),(1.34,.08,.64),OAK,BOIS,coupe=.024)
        for i in range(6):m.taille_douce((-.48+i*.19,y+.14,-.07),(.13,.22,.35),[PARCH,INDIGO,TEAL,INK][(i+k)%4],ÉTOFFE,coupe=.014)

def ameu(d):
    for a in [
      ("Hex133",hex_table,-5.9,-2.98,0,0),("Banquette133",banc_demi_lune,-7.76,-2.98,0,pi/2),
      ("Pupitre133",pupitre,5.24,-3.55,0,pi),("Chaise133",chaise_tacticien,5.24,-2.43,0,pi),
      ("Boulier133",boulier,7.94,-4.62,0,0),("Rouleaux133",rouleaux,-7.75,-6.82,0,0),
      ("Armoire133",armoire_planes,-4.45,-6.82,0,0),("Folio133",meuble_folio,3.35,-6.75,0,0),
      ("Console133",console_lecture,-6.2,-2.5,H,0),("Chaise133",chaise_tacticien,-6.2,-1.36,H,pi),
      ("Folio133",meuble_folio,-8.45,-4.8,H,pi/2),("Lit133",lit_tacticien,6.25,-2.65,H,0),
      ("Coffre133",coffre_cartes,8.35,-2.15,H,0),("Bac133",bac_eau,6.25,-5.35,H,0),
      ("Pupitre133",pupitre,-.44,-3.3,H,0),("Chaise133",chaise_tacticien,-.44,-2.22,H,pi),
    ]:poser_auto(d,*a)
    m=d.lot("TapisTactique")
    for x,z,y,w,l in ((-5.9,-2.98,0,4.30,3.8),(5.24,-3.55,0,3.1,2.7),(-6.2,-2.5,H,3.45,3.3),(6.25,-2.65,H,2.7,3.0)):
        m.taille_douce((x,y+.018,z),(w,.031,l),INDIGO,ÉTOFFE,coupe=.03)
        for i in range(6):
            xx=x+(i-2.5)*w/7
            m.face([(xx-.06,y+.035,z-l*.35),(xx,y+.035,z-l*.28),(xx+.06,y+.035,z-l*.35),(xx,y+.035,z-l*.42)],GOLD,ÉTOFFE)
    for y,c,poses in ((0,H-.23,[(-5.9,-3),(5.24,-3.55),(-6.3,-6.8),(5.5,-6.8),(0,-4.0)]),(H,H+U-.25,[(-6.2,-2.5),(6.25,-2.65),(-.44,-3.3)])):
        for x,z in poses:suspension(d,x,z,c-.59,c,taille=.49,teinte="dbe8ff",niveau=1.52,rayon=5.1,mouvement=.38)
def construire(cle=CLE):
    d=Interieur(ID,"Salon des éclaireurs","Porte des éclaireurs",SEUIL,DEHORS,ambiance="boutique",recul=2.1)
    d.plan.update(superpose=True,court="Éclaireurs",largeur_entree=1.25,largeur_sortie=1.25,portee=3.2,accueil=1.7,eclairage={"fond":"a5b3b6","ambiant":"c2d4d8","energie":.27,"brume":"b8c6c6","densite":.002,"lueur":.32})
    architecture(d);ameu(d)
    entries=[
     ("Salon transversal","entree",0,-1.7,0,(-5.9,1,-2.98)),("Table de tactique","table",-3.81,-2.98,0,(-5.9,1,-2.98)),("Banquette","banc",-7.7,-1.2,0,(-7.2389,.6123,-3.1316)),
     ("Pupitre de comptes","pupitre",3.68,-3.55,0,(5.24,1,-3.55)),("Boulier","boulier",7.94,-3.32,0,(7.94,1,-4.62)),("Archives roulées","rouleaux",-7.75,-7.62,0,(-7.75,1,-6.82)),
     ("Plans","plans",-4.45,-7.70,0,(-4.45,1,-6.82)),("Folios","folios",4.85,-6.75,0,(3.35,1,-6.75)),
     ("Lecture","lecture",-4.65,-2.5,H,(-6.2,H+1,-2.5)),("Bibliothèque","bibliotheque",-7.1,-4.8,H,(-8.45,H+1,-4.8)),("Cabinet","cabinet",1.01,-3.3,H,(-.44,H+1,-3.3)),("Couchage","lit",4.84,-2.65,H,(6.25,H+.75,-2.65)),("Coffre","coffre",8.35,-3.33,H,(8.35,H+.55,-2.15)),("Lavoir","lavoir",4.9,-5.35,H,(6.25,H+.95,-5.35))]
    chemin(d,entries,VOLS);return d

if __name__=="__main__":main()
