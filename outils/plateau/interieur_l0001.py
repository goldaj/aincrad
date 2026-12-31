"""L0001 — recette native originale, non canonique."""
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
CLE="l0001";SCENE="L0001";ID=300001;VARIANTE=3
SEUIL=(3233.097790390,3187.579282328);DEHORS=(-.806547582,-.591169178)
W=13.035855771;D=8.388649578;H=3.895138050;U=3.185182041
SX=1.397497403;SY=.962000012;SZ=1.330686799;DW=2.579780205;DH=2.767674036
X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=-X+.12;XR=X-.12;ZL=BACK+.12;ZR=FRONT-.12
LEVELS=(0,H,H+U);VOLS=((-3.9,3.8,-6.62,1.58),(3.8,-3.9,-2.62,1.58))
RUST="85383a";BOIS_FENETRE=RUST;BROWN="634236";HONEY="b99057";HEMP="bfaa77";LIN="e2d4b0";MOSS="777e56";SLATE="747b80";OCHRE="d7aa69";INK="474e53"
def logette(d):
    for lev,y in enumerate(LEVELS):
      h=H if lev==0 else U; color=("d5bd98","d2bc9f","e8d9bc")[lev]
      for side,sgn in ((0,0),(2,0),(1,1),(3,-1)):
        scale=SX if side%2==0 else SZ; cols=(-3.007,0,3.007) if side%2==0 else (-1.566,1.566)
        baies=[]
        wy=2.013*SY if lev==0 else (2.31+lev*3.287)*SY-y
        for k,pos in enumerate(cols):
          if side==0 and lev==0 and k==1:continue
          baies.append(BaieLocale(-pos*scale,1.235*scale,wy,1.59*SY,"depoli",f"Logette{lev}{side%2}",RUST))
        if side==0 and lev==0:baies.append(huis(0,DW,DH,ferme=True,modele="PorteLocale",couleur=RUST))
        if side==0:mur(d,0,FRONT,2*X,h-.04,y=y,a=pi,baies=baies,ton=color,ep=.19,bois=RUST,lambris=.78)
        elif side==2:mur(d,0,BACK,2*X,h-.04,y=y,baies=baies,ton=color,ep=.19,bois=RUST,lambris=.78)
        else:mur(d,sgn*X,(FRONT+BACK)/2,FRONT-BACK,h-.04,y=y,a=sgn*pi/2,baies=baies,ton=color,ep=.19,bois=RUST,lambris=.78)
def architecture(d):
    logette(d)
    sol(d,XL,XR,ZL,ZR,teintes=("c2ad8d","baa98a","d1bd9c"),mat=GRÈS,module=(.56,.43))
    # Atelier étiré, long banc de mesure et deux aires libres autour des bobines.
    mur(d,3.15,-3.0,4.7,H-.28,a=pi/2,cloison=True,ep=.18,ton="d5c3a2",bois=RUST,lambris=.84,baies=[huis(.13,1.82,2.38,modele="Marchand")])
    sol_avec_tremie(d,VOLS[0],H,("b9a784","cbb898","bca786"));vol_et_garde(d,VOLS[0],0,H,RUST,21)
    # Seconde volée à l'avant en sens inverse, plancher intermédiaire ouvert sur deux trémies.
    p,q,z,w=VOLS[1];lo,hi=sorted((p,q));z0,z1=z-w/2-.09,z+w/2+.09
    # Le plancher de l'étage 1 est plein sous la seconde volée; le plafond/étage 2 porte sa trémie.
    sol_avec_tremie(d,VOLS[1],H+U,("c8b99a","d0bd9e","bdaf91"));vol_et_garde(d,VOLS[1],H,H+U,RUST,18)
    # La salle privée haute est divisée en deux alcôves à l'arrière.
    mur(d,1.95,-5.80,3.45,U-.24,y=H+U,a=pi/2,cloison=True,ep=.18,ton="e1d5bc",bois=BROWN,lambris=.74,baies=[huis(.05,1.67,2.22,modele="Nuit")])
    poutres(d,XL,XR,-5.73,ZR,H-.28,fermer=False,ton=BROWN,portee=1.67,aisseliers=False)
    poutres(d,XL,XR,ZL,-3.65,H+U-.25,fermer=False,ton=BROWN,portee=1.64,aisseliers=False)
    poutres(d,XL,XR,ZL,ZR,H+2*U-.25,ton=BROWN,portee=1.78,aisseliers=False)
def corde(m,x,y,z,r,turns,col=HEMP):
    # Anneaux tressés, géométrie continue, pas décoration plate.
    for n in range(turns):
      h=y+n*.048
      m.courbe([(x+r*cos(tau*i/48),h+.012*sin(tau*i/48*3),z+r*sin(tau*i/48)) for i in range(49)],.026,col,ÉTOFFE,8)
    m.courbe([(x+r,y+(turns-1)*.048,z),(x+r+.12,y+(turns-1)*.048,z+.15),(x+r+.20,y+(turns-1)*.048,z+.28)],.027,col,ÉTOFFE,8)
def torsade(m):
    # Chevalet de torsion, deux montants, guides et quatre cordes.
    for x in (-1.22,1.22):
      m.taille_douce((x,.065,0),(.57,.13,.84),BROWN,BOIS,coupe=.035)
      m.poutre((x,.12,0),(x,1.23,0),.13,BROWN,BOIS)
      m.taille_douce((x,1.24,0),(.19,.18,.72),HONEY,BOIS,coupe=.032)
      for z in (-.22,.22):m.fut((x,1.24,z),(x+.10,1.24,z),.052,.052,OCHRE,LAITON,10)
    for j in range(3):
      q=(j-1)*.22
      m.courbe([(-1.22+2.44*i/50,1.24+.022*sin(i*.82+j),q+.022*cos(i*.82+j)) for i in range(51)],.024,HEMP,ÉTOFFE,9)
    m.courbe([(1.28,1.24,.23),(1.43,1.24,.23),(1.47,1.48,.23),(1.64,1.49,.23)],.048,INK,FER,10)
    m.taille_douce((1.66,1.50,.23),(.22,.10,.10),HONEY,BOIS,coupe=.025)
def presentoir(m):
    for x in (-.58,.58):m.taille_douce((x,.94,-.13),(.15,1.88,.45),BROWN,BOIS,coupe=.025)
    m.taille_douce((0,.93,-.19),(1.29,1.75,.15),MOSS,BOIS,coupe=.032)
    for j in range(3):
      y=.44+.53*j
      m.poutre((-.47,y,.10),(.47,y,.10),.063,HONEY,BOIS)
      for i in (-1,1):
        x=i*.29
        m.courbe([(x+.14*cos(tau*k/24),y+.14*sin(tau*k/24),.20+.015*sin(k)) for k in range(25)],.025,[HEMP,LIN,RUST][j],ÉTOFFE,8)
        m.courbe([(x-.04,y-.13,.21),(x+.06,y-.22,.21),(x+.16,y-.15,.23)],.024,[HEMP,LIN,RUST][j],ÉTOFFE,8)
def bobines(m):
    for x,z,r in ((-.36,-.16,.27),(.40,-.11,.31),(.08,.30,.21)):
      m.fut((x,.03,z),(x,.11,z),r+.065,r+.065,HONEY,BOIS,24)
      m.fut((x,.11,z),(x,.65,z),r*.63,r*.63,BROWN,BOIS,20)
      corde(m,x,.13,z,r,10)
      m.fut((x,.65,z),(x,.73,z),r+.065,r+.065,HONEY,BOIS,24)
      m.fut((x,.73,z),(x,.81,z),.048,.048,INK,FER,12)
def etabli(m):
    for x in (-.80,.80):
      for z in (-.26,.26):m.poutre((x,.03,z),(x,.82,z),.12,BROWN,BOIS)
    m.taille_douce((0,.91,0),(2.08,.16,.75),HONEY,BOIS,coupe=.047)
    corde(m,-.53,1.00,-.05,.23,4);corde(m,.35,1.00,-.02,.19,3,RUST)
    m.poutre((.69,1.02,-.25),(.95,1.13,-.25),.063,INK,FER)
    m.fut((.92,1.14,-.25),(.92,1.31,-.25),.045,.04,HONEY,BOIS,12)
def panier_rangement(m):
    profil(m,0,0,0,[(.025,.29),(.1,.37),(.45,.40),(.52,.38)],HONEY,BOIS,20)
    for i in range(15):
      a=tau*i/15;m.courbe([(.29*cos(a),.045,.29*sin(a)),(.39*cos(a+.09),.48,.39*sin(a+.09))],.020,BROWN,BOIS,6)
    corde(m,0,.49,0,.29,4,LIN)
def banc(m):
    for x in (-.52,.52):m.taille_douce((x,.22,0),(.15,.44,.55),BROWN,BOIS,coupe=.035)
    m.taille_douce((0,.51,0),(1.34,.16,.58),HONEY,BOIS,coupe=.045)
    m.taille_douce((0,.65,0),(1.16,.11,.52),RUST,ÉTOFFE,coupe=.041)
def coffre(m):
    m.taille_douce((0,.35,0),(1.17,.70,.70),BROWN,BOIS,coupe=.055)
    m.taille_douce((0,.75,0),(1.28,.19,.77),HONEY,BOIS,coupe=.052)
    for x in (-.43,.43):m.bloc((x,.33,.37),(.065,.48,.034),INK,FER)
    m.bloc((0,.51,.37),(.125,.14,.045),OCHRE,LAITON)
def lit(m):
    for x in (-.49,.49):
      for z in (-.96,.96):m.taille_douce((x,.29,z),(.14,.58,.14),BROWN,BOIS,coupe=.03)
    m.taille_douce((0,.41,0),(1.22,.23,2.12),HONEY,BOIS,coupe=.047)
    m.taille_douce((0,.68,0),(1.12,.25,1.99),LIN,ÉTOFFE,coupe=.072)
    m.taille_douce((0,.86,.22),(1.14,.14,1.43),RUST,ÉTOFFE,coupe=.055)
    m.taille_douce((0,.9,-.77),(.76,.18,.35),LIN,ÉTOFFE,coupe=.068)
    m.taille_douce((0,1.04,-.99),(1.21,.51,.13),BROWN,BOIS,coupe=.04)
    for i in range(5):m.bloc((0,.936,.12+i*.24),(1.06,.013,.023),OCHRE,ÉTOFFE)
def repas(m):
    m.fut((0,.025,0),(0,.14,0),.44,.37,BROWN,BOIS,12);m.fut((0,.14,0),(0,.78,0),.19,.25,HONEY,BOIS,12);m.fut((0,.78,0),(0,.91,0),.68,.68,HONEY,BOIS,22)
    profil(m,-.19,.92,-.04,[(0,.11),(.035,.18),(.07,.22)],MOSS,ÉMAIL,22)
    m.fut((.22,.93,.12),(.22,1.22,.12),.10,.078,SLATE,ÉMAIL,16)
def ameu(d):
    for a in [("TorsadeL1",torsade,-2.5,-3.35,0,0),("PresentoirL1",presentoir,4.68,-2.1,0,0),("BobinesL1",bobines,-4.75,-1.7,0,0),("EtabliL1",etabli,4.6,-4.55,0,0),("PanierL1",panier_rangement,1.08,-1.25,0,0),
              ("BobinesL1",bobines,-5.20,-7.2,H,0),("EtabliL1",etabli,-5.25,-2.9,H,pi/2),("CoffreL1",coffre,5.02,-.88,H,0),
              ("LitL1",lit,-3.85,-5.40,H+U,0),("CoffreL1",coffre,-1.12,-6.55,H+U,0),("RepasL1",repas,4.5,-5.92,H+U,0),("BancL1",banc,4.50,-7.12,H+U,0),("PanierL1",panier_rangement,.80,-4.6,H+U,0)]:poser_auto(d,*a)
    for y,c,poses in ((0,H-.23,[(-2.5,-3.35),(4.68,-2.1),(4.6,-4.55)]),(H,H+U-.23,[(-5.20,-7.2),(-5.25,-2.9),(5.02,-.88)]),(H+U,H+2*U-.23,[(-3.85,-5.4),(4.5,-5.92),(.8,-4.6)])):
      for x,z in poses:suspension(d,x,z,c-.39,c,taille=.43,teinte="f8d7a4",niveau=1.50,rayon=4.8,mouvement=.38)
def construire(cle=CLE):
    d=Interieur(ID,"La logette aux nœuds de chanvre","Porte du cordier",SEUIL,DEHORS,ambiance="ferme",recul=2.1)
    d.plan.update(superpose=True,court="Chanvre",largeur_entree=1.23,largeur_sortie=1.23,portee=3.2,accueil=1.7,orientation_accueil=.9874233198,regard=-.1523777223,eclairage={"fond":"aab1a0","ambiant":"e7cfa7","energie":.28,"brume":"d7d0ac","densite":.002,"lueur":.33})
    architecture(d);ameu(d)
    entries=[("Cordes tressées","entree",0,-1.7,0,(-2.5,1.21,-3.35)),("Torsion","torsion",-2.5,-2.11,0,(-1.99766,1.25391,-3.25657)),("Bobines","bobines",-3.40,-1.7,0,(-4.75,.64,-1.7)),("Nœuds","noeuds",4.68,-.90,0,(4.68,1.18,-2.1)),("Outils","outils",4.6,-3.30,0,(4.6,1.08,-4.55)),("Panier","panier",.25,-2.48,0,(1.08,.64,-1.25)),
             ("Réserve","reserve",-5.20,-5.91,H,(-5.20,H+.64,-7.2)),("Montage","montage",-5.25,-4.50,H,(-5.25,H+1.05,-2.9)),("Coffre stock","coffreS",5.02,-2.10,H,(5.02,H+.81,-.88)),
             ("Chambre","chambre",-2.62,-5.4,H+U,(-3.85,H+.85+U,-5.4)),("Coffre privé","coffre",-1.12,-5.35,H+U,(-1.12,H+U+.72,-6.55)),("Repas","repas",4.5,-4.55,H+U,(4.5,H+U+1.0,-5.92)),("Banc","banc",5.76,-7.12,H+U,(4.5,H+U+.67,-7.12)),("Panier maison","panierH",-.4,-4.6,H+U,(.80,H+U+.64,-4.6))]
    chemin(d,entries,VOLS);return d

if __name__=="__main__":main()
