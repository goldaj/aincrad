"""E00404 — recette native originale, non canonique."""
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
CLE="e00404";SCENE="E00404";ID=100404;VARIANTE=0
SEUIL=(2343.464313354,1368.532543335);DEHORS=(-.513391491,.858154518)
W=17.712355590;D=10.540138017;H=3.774010955;U=3.065336660
SX=1.064444447;SY=.985638797;SZ=1.029310353;DW=2.405644449;DH=2.702621582
X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=-X+.12;XR=X-.12;ZL=BACK+.12;ZR=FRONT-.12
LEVELS=(0,H);VOLS=((-5.95,.80,-8.92,1.56),)
CINNAMON="9a6246";DARK="544339";SAND="dec39d";OCHRE="c7a466";STEEL="6c7f88";INK="415e68";SAGE="a3aa80";RED="b97963";BOIS_FENETRE=INK
def architecture(d):
    enveloppe(d,("deceb4","c7d0cd"),INK)
    # Vestibule-tri en biais, aile gauche de préparation, volume arrière
    # ouvert sous auvent de solives; le mur à droite ne ferme pas la galerie.
    sol(d,XL,XR,-5.75,ZR,teintes=("baa58e","c7ae93","bd9d85"),mat=GRÈS,module=(.61,.39))
    sol(d,XL,XR,ZL,-5.75,teintes=("a58e78","b49a7e","c1a58d"),module=(1.34,.21))
    mur(d,-3.15,-3.65,5.75,H-.24,a=pi/2,cloison=True,ep=.19,ton="d9ceb7",bois=INK,lambris=.86,
        baies=[huis(.48,1.78,2.38,modele="Tri")])
    mur(d,3.8,-6.34,3.38,H-.24,a=pi/2,cloison=True,ep=.18,ton="d4c7b7",bois=STEEL,lambris=.82,
        baies=[huis(.1,1.82,2.41,modele="Remises")])
    sol_avec_tremie(d,VOLS[0],H,("c4b197","b8a58d","c8b59a"))
    vol_et_garde(d,VOLS[0],0,H,INK,20)
    # étage petit logement individuel : alcôve repas en façade et chambre
    # dans une grande pièce à gauche, avec alcôve de repos au bout.
    mur(d,-2.62,-3.13,5.72,U-.22,y=H,a=pi/2,cloison=True,ep=.18,ton="d4d8c6",bois=INK,lambris=.77,
        baies=[huis(.25,1.74,2.32,modele="Chambre")])
    mur(d,2.1,-3.53,6.52,U-.22,y=H,a=pi/2,cloison=True,ep=.18,ton="ddc9b3",bois=SAGE,lambris=.77,
        baies=[huis(-.4,1.73,2.31,modele="Cuisine")])
    mur(d,(2.1+XR)/2,-6.78,XR-2.1,U-.22,y=H,cloison=True,ep=.18,ton="c9d0ce",bois=STEEL,lambris=.76,
        baies=[huis(.30,1.75,2.30,modele="Repos")])
    poutres(d,XL,XR,-7.83,ZR,H-.28,fermer=False,ton=DARK,portee=1.91,aisseliers=False)
    poutres(d,XL,XR,ZL,ZR,H+U-.25,ton=CINNAMON,portee=1.86,aisseliers=False)
def lettre(m,x,y,z,w,l,angle=0,col=SAND):
    with m.repere(x,y,z,angle):
        m.taille_douce((0,.027,0),(w,.054,l),col,ÉTOFFE,coupe=.012)
        m.face([(-w*.44,.058,-l*.45),(w*.44,.058,-l*.45),(0,.061,l*.14)],OCHRE,ÉTOFFE)
        m.fut((0,.064,l*.10),(0,.076,l*.10),min(w,l)*.09,min(w,l)*.085,RED,ÉMAIL,16)
def sacoche(m,x,y,z,c):
    m.taille_douce((x,y+.24,z),(.46,.48,.27),c,ÉTOFFE,coupe=.061)
    m.taille_douce((x,y+.39,z+.14),(.48,.18,.11),DARK,ÉTOFFE,coupe=.038)
    m.courbe([(x-.22,y+.26,z),(x-.31,y+.73,z-.03),(x+.25,y+.73,z-.03),(x+.22,y+.26,z)],.025,CINNAMON,ÉTOFFE,8)
    for i in (-1,1):
        m.taille_douce((x+i*.13,y+.22,z+.163),(.045,.25,.035),OCHRE,BOIS,coupe=.007)
        m.fut((x+i*.13,y+.20,z+.196),(x+i*.13,y+.20,z+.222),.024,.024,OCHRE,LAITON,10)
def comptoir_courrier(m):
    # Table tri des dépêches ouverte, lettres cachetées et deux paniers.
    for x in (-.77,.77):
        for z in (-.29,.29):m.poutre((x,.025,z),(x*.89,.84,z*.86),.092,DARK,BOIS)
    m.taille_douce((0,.91,0),(2.05,.17,.89),CINNAMON,BOIS,coupe=.055)
    for x,z,a,c in ((-.67,.09,.13,SAND),(-.25,-.16,-.25,STEEL),(.12,.22,.07,SAND),(.51,-.14,.3,OCHRE)):
        lettre(m,x,1.0,z,.31,.23,a,c)
    for x in (-.62,.65):
        m.taille_douce((x,1.09,-.30),(.43,.17,.29),INK,BOIS,coupe=.037)
        lettre(m,x,1.18,-.30,.31,.20,0,SAND)
    m.fut((.84,.99,-.21),(.84,1.26,-.21),.056,.042,DARK,BOIS,14)
    m.courbe([(.84,1.19,-.21),(.89,1.45,-.22),(.94,1.59,-.27)],.014,OCHRE,ÉTOFFE,7)
def casier_hublots(m):
    # casier de dépêches: cases ouvertes avec enveloppes, étagères en biseau.
    for x in (-.70,.70):m.taille_douce((x,.89,-.04),(.13,1.78,.65),DARK,BOIS,coupe=.035)
    for y in (.16,.52,.88,1.24,1.60):m.taille_douce((0,y,-.04),(1.54,.085,.68),CINNAMON,BOIS,coupe=.026)
    for j in range(4):
        for x in (-.25,.25):m.taille_douce((x,.32+j*.36,-.04),(.075,.28,.62),INK,BOIS,coupe=.015)
        for i in range(3):lettre(m,-.48+i*.48,.22+j*.36,-.02,.36,.35,.08*(i%2),[SAND,STEEL,OCHRE][(j+i)%3])
    m.taille_douce((0,1.78,-.04),(1.57,.14,.72),INK,BOIS,coupe=.048)
def portant_sacoches(m):
    for x in (-.61,.61):
        m.poutre((x,.025,-.27),(x,1.96,-.27),.087,DARK,BOIS)
        m.taille_douce((x,.06,.02),(.17,.12,.65),CINNAMON,BOIS,coupe=.028)
    m.poutre((-.66,1.84,-.27),(.66,1.84,-.27),.086,CINNAMON,BOIS)
    for i,c in enumerate((INK,RED,SAGE)):
        x=(i-1)*.41;sacoche(m,x,.92,-.10,c)
    m.taille_douce((0,.28,.02),(1.38,.13,.65),CINNAMON,BOIS,coupe=.036)
    sacoche(m,-.32,.36,.02,STEEL)
def banc_depot(m):
    for x in (-.66,.66):
        m.taille_douce((x,.21,0),(.16,.42,.55),DARK,BOIS,coupe=.038)
    m.taille_douce((0,.53,0),(1.67,.17,.67),CINNAMON,BOIS,coupe=.052)
    m.taille_douce((-.37,.68,0),(.61,.15,.49),SAGE,ÉTOFFE,coupe=.045)
    sacoche(m,.36,.62,-.09,RED)
def casier_bottes(m):
    for x in (-.52,.52):m.taille_douce((x,.59,0),(.15,1.18,.66),INK,BOIS,coupe=.027)
    for y in (.19,.58,1.15):m.taille_douce((0,y,0),(1.20,.10,.69),CINNAMON,BOIS,coupe=.03)
    for j in range(2):
        for i in range(2):
            x=-.35+i*.70; y=.25+j*.40
            for z in (-.04,.17):
                m.taille_douce((x,y+.07,z),(.27,.13,.16),DARK,BOIS,coupe=.042)
                m.taille_douce((x-.06,y+.20,z),(.15,.26,.16),[RED,INK][j],ÉTOFFE,coupe=.029)
def panier_bois(m):
    profil(m,0,0,0,[(.025,.28),(.11,.38),(.45,.41),(.56,.39),(.58,.36)],OCHRE,BOIS,18)
    for i in range(9):
        a=tau*i/9;m.courbe([(.29*cos(a),.04,.29*sin(a)),(.40*cos(a),.47,.40*sin(a))],.018,CINNAMON,BOIS,6)
    m.courbe([(.37*cos(i*pi/24),.56+.43*sin(i*pi/24),0) for i in range(25)],.042,DARK,BOIS,10)
    for i in range(3):lettre(m,(-1+i)*.16,.54,.03,.20,.18,.19*i,SAND)
def table_repos(m):
    m.fut((0,.025,0),(0,.15,0),.40,.33,DARK,BOIS,10)
    m.fut((0,.15,0),(0,.81,0),.18,.24,CINNAMON,BOIS,10)
    m.fut((0,.81,0),(0,.94,0),.64,.64,OCHRE,BOIS,20)
    profil(m,-.21,.94,0,[(0,.11),(.035,.19),(.09,.22)],SAGE,ÉMAIL,22)
    m.fut((.22,.94,-.12),(.22,1.21,-.12),.095,.075,STEEL,ÉMAIL,18)
def tabouret_plié(m):
    for x in (-.28,.28):
        m.poutre((x,.025,-.26),(x,.52,.23),.065,DARK,BOIS)
        m.poutre((x,.025,.26),(x,.52,-.23),.065,CINNAMON,BOIS)
    m.taille_douce((0,.56,0),(.66,.13,.62),INK,ÉTOFFE,coupe=.058)
    m.courbe([(-.29,.56,-.27),(0,.59,-.27),(.29,.56,-.27)],.02,OCHRE,LAITON,8)
def lit_courrier(m):
    for x in (-.48,.48):
        for z in (-.92,.92):m.taille_douce((x,.22,z),(.14,.44,.14),DARK,BOIS,coupe=.032)
    m.taille_douce((0,.45,0),(1.16,.21,2.08),CINNAMON,BOIS,coupe=.067)
    m.taille_douce((0,.68,0),(1.07,.23,1.93),SAND,ÉTOFFE,coupe=.08)
    m.taille_douce((0,.83,.20),(1.10,.14,1.45),INK,ÉTOFFE,coupe=.049)
    for i in range(6):m.bloc((0,.902,-.28+i*.21),(1.04,.014,.025),SAGE,ÉTOFFE)
    m.taille_douce((0,.85,-.71),(.75,.16,.34),SAND,ÉTOFFE,coupe=.066)
    m.courbe([(-.55,.47,-1.05),(-.55,1.05,-1.05),(0,1.13,-1.05),(.55,1.05,-1.05),(.55,.47,-1.05)],.046,CINNAMON,BOIS,8)
def bahut_voyage(m):
    m.taille_douce((0,.46,0),(1.45,.92,.72),INK,BOIS,coupe=.066)
    m.taille_douce((0,.98,0),(1.54,.14,.79),CINNAMON,BOIS,coupe=.05)
    for x in (-.36,.36):
        m.taille_douce((x,.44,.391),(.62,.67,.056),STEEL,BOIS,coupe=.033)
        m.fut((x*.65,.46,.43),(x*.65,.46,.48),.032,.032,OCHRE,LAITON,12)
    sacoche(m,0,1.05,-.02,SAGE)
def ecritoire(m):
    for x in (-.62,.62):
        m.poutre((x,.025,-.26),(x,.88,.18),.079,DARK,BOIS)
        m.poutre((x,.025,.28),(x,.88,-.25),.074,CINNAMON,BOIS)
    m.taille_douce((0,.92,0),(1.48,.17,.83),CINNAMON,BOIS,coupe=.047)
    lettre(m,-.20,1.005,.09,.50,.40,.1,SAND);lettre(m,.37,1.005,-.09,.31,.22,-.12,RED)
    m.fut((.50,1.005,.23),(.50,1.22,.23),.087,.059,INK,ÉMAIL,16)
    m.courbe([(.50,1.18,.23),(.56,1.47,.21),(.71,1.60,.14)],.015,OCHRE,ÉTOFFE,7)
def ameu(d):
    for a in [
      ("Comptoir404",comptoir_courrier,2.75,-3.2,0,0),("Casier404",casier_hublots,-5.65,-2.85,0,0),("Portant404",portant_sacoches,-6.75,-5.25,0,pi/2),
      ("Banc404",banc_depot,5.8,-2.2,0,pi/2),("Bottes404",casier_bottes,6.62,-5.65,0,pi/2),("Panier404",panier_bois,4.92,-7.6,0,0),
      ("Ecritoire404",ecritoire,-2.00,-6.62,0,0),("Tabouret404",tabouret_plié,-.70,-7.45,0,0),
      ("Lit404",lit_courrier,-5.25,-2.65,H,0),("Bahut404",bahut_voyage,-6.24,-6.2,H,0),("Repos404",table_repos,5.16,-2.8,H,0),
      ("Tabouret404",tabouret_plié,5.16,-1.6,H,0),("Ecritoire404",ecritoire,4.82,-8.15,H,0),("Banc404",banc_depot,6.64,-8.17,H,pi/2),
      ("Panier404",panier_bois,-.4,-3.30,H,0)
    ]:poser_auto(d,*a)
    m=d.lot("TapisCourrier")
    for x,z,y,w,l in ((2.75,-3.2,0,3.16,2.7),(-5.65,-2.85,0,2.4,2.8),(-5.25,-2.65,H,2.4,2.6),(5.16,-2.8,H,2.5,2.55)):
        m.taille_douce((x,y+.018,z),(w,.031,l),SAGE,ÉTOFFE,coupe=.034)
        for i in range(5):m.bloc((x+(i-2)*w/6,y+.036,z),(w*.04,.008,l*.85),INK,ÉTOFFE)
    for y,c,poses in ((0,H-.23,[(2.75,-3.2),(-5.65,-2.85),(-2,-6.62),(6.1,-6.5)]),(H,H+U-.23,[(-5.25,-2.65),(5.16,-2.8),(4.82,-8.15)])):
        for x,z in poses:suspension(d,x,z,c-.39,c,taille=.43,teinte="fbe2c0",niveau=1.55,rayon=5.1,mouvement=.38)
def construire(cle=CLE):
    d=Interieur(ID,"Maison du messager au cachet bleu","Porte du messager au cachet bleu",SEUIL,DEHORS,ambiance="boutique",recul=2.1)
    d.plan.update(superpose=True,court="Cachet bleu",largeur_entree=1.25,largeur_sortie=1.25,portee=3.2,accueil=1.7,orientation_accueil=-1.071,regard=-.19,eclairage={"fond":"a4abac","ambiant":"e0d2b9","energie":.27,"brume":"b9c3bf","densite":.002,"lueur":.32})
    architecture(d);ameu(d)
    entries=[
     ("Dépêches","entree",0,-1.7,0,(2.75,1.06,-3.2)),("Tri","tri",1.15,-3.2,0,(2.75,1.07,-3.2)),("Casier","casier",-4.28,-2.85,0,(-5.65,1.05,-2.85)),("Sacoches","sacoches",-5.25,-5.25,0,(-6.75,1.22,-5.25)),("Attente","attente",4.45,-2.2,0,(5.8,.78,-2.2)),
     ("Chaussures","bottes",5.2,-5.65,0,(6.62,.78,-5.65)),("Panier","panier",4.92,-6.36,0,(4.92,.8,-7.6)),("Écriture","ecriture",-2.0,-5.42,0,(-2.0,1.05,-6.62)),
     ("Chambre","chambre",-3.87,-2.65,H,(-5.25,H+.83,-2.65)),("Bahut","bahut",-4.85,-6.2,H,(-6.24,H+1,-6.2)),("Repas","repas",3.80,-2.8,H,(5.16,H+1,-2.8)),("Bureau","bureau",3.55,-8.15,H,(4.82,H+1,-8.15)),("Détente","detente",5.60,-9.45,H,(6.64,H+.85,-8.17)),("Panier haut","panierH",.92,-3.30,H,(-.4,H+.78,-3.30))]
    chemin(d,entries,VOLS);return d

if __name__=="__main__":main()
