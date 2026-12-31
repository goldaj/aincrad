"""E00283 — recette native originale, non canonique."""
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
CLE="e00283";SCENE="E00283";ID=100283;VARIANTE=4
SEUIL=(2584.434487610,1328.306305542);DEHORS=(-.312003278,.950081025)
W=19.635200833;D=12.791172468;H=4.102855902;U=3.332431929
SX=1.180000050;SY=1.071521521;SZ=1.249137936;DW=2.666800113;DH=2.938112010
X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=-X+.12;XR=X-.12;ZL=BACK+.12;ZR=FRONT-.12
LEVELS=(0,H);VOLS=((6.20,-.90,-10.65,1.56),)
BARK="85654b";MOSS="66865c";MINT="a6bd9b";CREAM="e3d8b7";ROSE="c58569";DARK="504a39";OCHRE="c9ae71";OLIVE="8e9b55";BOIS_FENETRE=MOSS
def architecture(d):
    enveloppe(d,("d3ddc2","e1d6b7"),MOSS)
    # Grande pièce centrale d'observation, ailes de séchage et plantation en L.
    sol(d,-3.65,XR,-8.40,ZR,teintes=("bda888","c4b393","c9c09a"),module=(1.68,.22))
    sol(d,XL,-3.65,-8.40,ZR,teintes=("b2b69a","a3ad92","c0c6a9"),mat=GRÈS,module=(.70,.47))
    sol(d,XL,XR,ZL,-8.40,teintes=("b3a68b","c4b396","b4b198"),module=(1.32,.19))
    mur(d,-3.65,-6.45,3.8,H-.25,a=pi/2,cloison=True,ep=.19,ton="d0ddc4",bois=MOSS,lambris=.86,
        baies=[huis(.20,1.95,2.38,modele="Herbier")])
    mur(d,(XL-3.65)/2,-4.55,-3.65-XL,H-.25,cloison=True,ep=.18,ton="c8d2b3",bois=OLIVE,lambris=.82,
        baies=[huis(.40,1.85,2.37,modele="Pots")])
    # Une seule alcôve de séchage à droite, ouverture large du côté opposé.
    mur(d,4.35,-7.10,3.86,H-.25,a=pi/2,cloison=True,ep=.18,ton="d9ceb7",bois=ROSE,lambris=.84,
        baies=[huis(-.32,1.88,2.42,modele="Sechage")])
    mur(d,(4.35+XR)/2,-5.17,XR-4.35,H-.25,cloison=True,ep=.18,ton="e3d6b5",bois=BARK,lambris=.77,
        baies=[huis(.40,1.87,2.40,modele="Bacs")])
    sol_avec_tremie(d,VOLS[0],H,("c8b994","b7a688","c3b38b"))
    vol_et_garde(d,VOLS[0],0,H,MOSS,21)
    # Étage privé : distribution latérale, grande chambre et salon en enfilade.
    mur(d,-2.8,-3.8,6.70,U-.22,y=H,a=pi/2,cloison=True,ep=.18,ton="dbd7bb",bois=MOSS,lambris=.78,
        baies=[huis(-.25,1.87,2.28,modele="Chambre")])
    mur(d,2.4,-3.5,6.36,U-.22,y=H,a=pi/2,cloison=True,ep=.18,ton="e1cbb0",bois=ROSE,lambris=.81,
        baies=[huis(.32,1.82,2.29,modele="Salon")])
    mur(d,(2.4+XR)/2,-6.70,XR-2.4,U-.22,y=H,cloison=True,ep=.18,ton="d7d9bb",bois=MOSS,lambris=.79,
        baies=[huis(.52,1.8,2.29,modele="Diner")])
    poutres(d,XL,XR,-9.54,ZR,H-.28,fermer=False,ton=BARK,portee=2.05,aisseliers=False)
    poutres(d,XL,XR,ZL,ZR,H+U-.25,ton=BARK,portee=1.94,aisseliers=False)
def feuille(m,x,y,z,a,l,c):
    pts=[(x,y,z),(x+l*.42*cos(a+.5),y+.07,z+l*.42*sin(a+.5)),(x+l*cos(a),y+.17,z+l*sin(a)),(x+l*.47*cos(a-.48),y+.06,z+l*.47*sin(a-.48))]
    m.face(pts,c,BOIS);m.face(pts[::-1],c,BOIS)
def pot(m,x,y,z,r,h,col):
    profil(m,x,y,z,[(0,r*.58),(.10*h,r*.72),(.85*h,r),(.97*h,r*1.04),(h,r*.94)],col,ÉMAIL,26)
    m.fut((x,y+h-.035,z),(x,y+h-.023,z),r*.89,r*.89,DARK,BOIS,24)
    for i in range(7):
        a=i*tau/7
        m.courbe([(x,y+h-.02,z),(x+.09*cos(a),y+h+.18,z+.09*sin(a)),(x+.16*cos(a),y+h+.38,z+.16*sin(a))],.012,MOSS,BOIS,7)
        feuille(m,x+.10*cos(a),y+h+.22,z+.10*sin(a),a,.32+.06*(i%2),[MOSS,MINT,OLIVE][i%3])
def table_specimens(m):
    # Table à octogone asymétrique, plateau de feuilles pressées, loupe et carnet.
    for x in (-.68,.68):
        for z in (-.42,.42):m.poutre((x,.025,z),(x*.84,.84,z*.84),.094,BARK,BOIS)
    m.taille_douce((0,.91,0),(1.89,.16,1.15),BARK,BOIS,coupe=.13)
    for x,z,col in ((-.52,-.30,MINT),(.08,-.24,MOSS),(.55,.21,OLIVE)):
        m.taille_douce((x,1.00,z),(.39,.035,.43),CREAM,ÉTOFFE,coupe=.018)
        feuille(m,x-.09,1.023,z-.06,.75,.22,col)
    m.courbe([(.14+.145*cos(i*tau/32),1.10,-.01+.145*sin(i*tau/32)) for i in range(33)],.020,OCHRE,LAITON,10)
    m.fut((.26,1.10,.08),(.44,1.10,.25),.027,.023,DARK,BOIS,10)
    m.taille_douce((-.30,1.045,.29),(.34,.075,.29),ROSE,ÉTOFFE,coupe=.019)
    for i in range(5):m.bloc((-.30,1.088,.19+i*.045),(.26,.009,.009),DARK,BOIS)
def meuble_herbier(m):
    # Douze tiroirs plats et étagère d'albums, poignées en arc.
    for x in (-.72,.72):m.taille_douce((x,.89,0),(.14,1.78,.65),DARK,BOIS,coupe=.034)
    for j in range(6):
        y=.16+j*.20
        for x in (-.34,.34):
            m.taille_douce((x,y,.04),(.61,.165,.58),[BARK,MOSS][j%2],BOIS,coupe=.025)
            m.courbe([(x-.09,y,.354),(x,y-.046,.379),(x+.09,y,.354)],.017,OCHRE,LAITON,7)
    m.taille_douce((0,1.36,0),(1.56,.12,.68),BARK,BOIS,coupe=.035)
    for k in range(5):m.taille_douce((-.52+k*.25,1.55,-.03),(.19,.28,.40),[CREAM,ROSE,MOSS][k%3],ÉTOFFE,coupe=.026)
    m.taille_douce((0,1.79,0),(1.57,.14,.71),BARK,BOIS,coupe=.045)
def sechoir_tiges(m):
    for x in (-.66,.66):
        m.poutre((x,.025,-.30),(x,1.92,-.30),.072,BARK,BOIS)
        m.poutre((x,.025,.30),(x,.42,.30),.086,DARK,BOIS)
    for y in (1.92,1.49):m.poutre((-.66,y,-.30),(.66,y,-.30),.068,DARK,BOIS)
    for i in range(6):
        x=-.52+i*.21
        for j in range(3):
            xx=x+(j-1)*.025;m.courbe([(x,1.87,-.30),(xx,1.51,-.24),(xx,1.22-.08*(j%2),-.20)],.014,OLIVE,BOIS,7)
            feuille(m,xx,1.32,-.20,pi*j/2,.19,MOSS)
        m.courbe([(x-.04,1.82,-.30),(x,1.78,-.26),(x+.04,1.82,-.30)],.013,CREAM,ÉTOFFE,6)
def potager_bac(m):
    for x in (-.70,.70):
        for z in (-.29,.29):m.taille_douce((x,.20,z),(.14,.40,.14),DARK,BOIS,coupe=.022)
    m.taille_douce((0,.51,0),(1.72,.57,.83),BARK,BOIS,coupe=.066)
    m.bloc((0,.81,0),(1.59,.08,.72),DARK,BOIS)
    for i in range(5):
        x=-.62+i*.31
        for j in range(2):
            z=-.21+j*.42;m.poutre((x,.84,z),(x,1.15,z),.018,MOSS,BOIS)
            for a in (0,2.1,4.2):feuille(m,x,1.02,z,a+.31*i,.23,[MOSS,OLIVE,MINT][(i+j)%3])
def arrosoirs(m):
    m.fut((0,.02,0),(0,.14,0),.44,.44,BARK,BOIS,10)
    m.fut((0,.14,0),(0,.56,0),.35,.35,DARK,BOIS,10)
    m.fut((0,.56,0),(0,.66,0),.46,.44,BARK,BOIS,10)
    for x,c in ((-.19,MOSS),(.19,ROSE)):
        profil(m,x,.66,0,[(0,.13),(.10,.18),(.27,.20),(.35,.15)],c,ÉMAIL,20)
        m.courbe([(x,.91,-.16),(x,.98,-.28),(x,1.10,-.31)],.037,c,ÉMAIL,9)
        m.courbe([(x-.15,.83,0),(x-.25,1.12,0),(x+.13,1.13,0),(x+.18,.89,0)],.024,DARK,FER,8)
def presse_herbier(m):
    for x in (-.47,.47):
        for z in (-.28,.28):m.poutre((x,.025,z),(x,.67,z),.073,DARK,BOIS)
    m.taille_douce((0,.69,0),(1.23,.13,.81),BARK,BOIS,coupe=.047)
    m.taille_douce((0,.81,0),(.90,.10,.65),CREAM,ÉTOFFE,coupe=.029)
    m.taille_douce((0,.92,0),(.93,.12,.68),BARK,BOIS,coupe=.034)
    for x in (-.39,.39):
        m.fut((x,.72,0),(x,1.17,0),.028,.028,DARK,FER,10)
        m.poutre((x-.10,1.17,0),(x+.10,1.17,0),.044,BARK,BOIS)
def tabouret_herbe(m):
    for i in range(5):
        a=i*tau/5;m.poutre((.30*cos(a),.02,.30*sin(a)),(.22*cos(a),.48,.22*sin(a)),.068,DARK,BOIS)
    m.fut((0,.48,0),(0,.63,0),.35,.35,OLIVE,ÉTOFFE,22)
    for i in range(5):
        a=i*tau/5;m.courbe([(0,.638,0),(.16*cos(a),.64,.16*sin(a)),(.33*cos(a),.638,.33*sin(a))],.013,CREAM,ÉTOFFE,7)
def vaisselier_plantes(m):
    for x in (-.64,.64):m.poutre((x,.025,-.24),(x,1.92,-.24),.09,BARK,BOIS)
    for y in (.22,.73,1.24,1.91):m.taille_douce((0,y,0),(1.40,.11,.68),BARK,BOIS,coupe=.035)
    pot(m,-.32,.79,0,.20,.23,ROSE);pot(m,.31,.79,0,.18,.26,MOSS)
    for x in (-.31,.31):profil(m,x,.28,0,[(0,.12),(.08,.22),(.19,.23),(.23,.18)],CREAM,ÉMAIL,20)
    pot(m,0,1.30,0,.23,.26,OCHRE)
def table_repas(m):
    for x in (-.68,.68):
        m.taille_douce((x,.43,0),(.21,.86,.61),DARK,BOIS,coupe=.056)
    m.taille_douce((0,.91,0),(1.82,.16,.86),BARK,BOIS,coupe=.095)
    for x in (-.48,.48):profil(m,x,1,0,[(0,.10),(.036,.23),(.08,.245)],MOSS,ÉMAIL,26)
    pot(m,0,1.0,-.18,.14,.16,ROSE)
def lit_paille(m):
    for x in (-.61,.61):
        for z in (-.89,.89):m.fut((x,.025,z),(x,.48,z),.075,.07,DARK,BOIS,10)
    m.taille_douce((0,.42,0),(1.43,.2,2.1),BARK,BOIS,coupe=.06)
    m.taille_douce((0,.65,0),(1.33,.25,1.96),CREAM,ÉTOFFE,coupe=.083)
    m.taille_douce((0,.82,.22),(1.36,.14,1.40),OLIVE,ÉTOFFE,coupe=.05)
    for i in range(6):m.bloc((0,.893,-.33+i*.20),(1.25,.014,.036),CREAM,ÉTOFFE)
    m.taille_douce((0,.84,-.74),(.92,.17,.35),MINT,ÉTOFFE,coupe=.071)
    for i in range(9):
        x=(i-4)*.14;m.courbe([(x,.45,-1.03),(x+.05,.78,-1.03),(x,.99+.10*cos(x*3),-1.03)],.03,BARK,BOIS,7)
    m.courbe([(-.68,.46,-1.03),(-.60,1.05,-1.03),(0,1.12,-1.03),(.60,1.05,-1.03),(.68,.46,-1.03)],.05,DARK,BOIS,9)
def meridienne_feuilles(m):
    for x in (-.81,.81):
        m.taille_douce((x,.18,0),(.18,.36,.62),DARK,BOIS,coupe=.042)
    m.taille_douce((0,.47,0),(1.95,.19,.72),MINT,ÉTOFFE,coupe=.080)
    m.taille_douce((-.75,.78,.02),(.31,.44,.67),OLIVE,ÉTOFFE,coupe=.064)
    for i in range(5):
        x=-.56+i*.29
        m.face([(x-.07,.574,-.12),(x,.575,-.01),(x+.07,.574,-.12),(x,.575,-.23)],MOSS,ÉTOFFE)
def console_dessin(m):
    for x in (-.62,.62):
        m.poutre((x,.025,-.24),(x,.92,.19),.08,BARK,BOIS)
        m.poutre((x,.025,.33),(x,.92,-.21),.08,DARK,BOIS)
    m.taille_douce((0,.96,0),(1.56,.14,.82),BARK,BOIS,coupe=.057)
    m.taille_douce((-.18,1.052,-.05),(.74,.04,.55),CREAM,ÉTOFFE,coupe=.025)
    for a in (.22,1.8,3.6):feuille(m,-.16,1.081,-.08,a,.23,MOSS)
    for i in range(4):m.fut((.52,1.063,-.26+i*.13),(.75,1.063,-.26+i*.13),.017,.012,[DARK,ROSE,MOSS][i%3],BOIS,7)
def ameu(d):
    for a in [
      ("Specimens283",table_specimens,-1.9,-3.60,0,0),("Tabouret283",tabouret_herbe,-1.9,-2.37,0,0),
      ("Pots283",potager_bac,-7.30,-2.72,0,0),("Arrosoirs283",arrosoirs,-5.35,-2.75,0,0),
      ("Herbier283",meuble_herbier,-7.6,-7.25,0,pi/2),("Presse283",presse_herbier,-6.08,-7.65,0,0),
      ("Sechoir283",sechoir_tiges,6.90,-7.35,0,pi/2),("Vaisselier283",vaisselier_plantes,7.88,-9.55,0,pi/2),
      ("Console283",console_dessin,2.15,-7.40,0,0),("Tabouret283",tabouret_herbe,2.15,-6.39,0,0),
      ("Lit283",lit_paille,-5.88,-2.91,H,0),("Herbier283",meuble_herbier,-7.81,-5.83,H,pi/2),
      ("Meridienne283",meridienne_feuilles,6.02,-2.9,H,0),("Console283",console_dessin,7.64,-4.89,H,pi/2),
      ("Repas283",table_repas,6.35,-8.77,H,0),("Tabouret283",tabouret_herbe,6.35,-7.60,H,0),("Vaisselier283",vaisselier_plantes,8.0,-9.83,H,pi/2),
    ]:poser_auto(d,*a)
    m=d.lot("TapisHerbier")
    for x,z,y,w,l in ((-1.9,-3.6,0,3.2,3.2),(-5.88,-2.91,H,2.85,2.75),(6.02,-2.9,H,3.2,2.7),(6.35,-8.77,H,3.1,2.8)):
        m.taille_douce((x,y+.018,z),(w,.031,l),MINT,ÉTOFFE,coupe=.04)
        for i in range(7):
            xx=x+(i-3)*w/8;zz=z-.36*l
            m.face([(xx-.06,y+.036,zz),(xx,y+.036,zz+.09),(xx+.06,y+.036,zz),(xx,y+.036,zz-.09)],ROSE,ÉTOFFE)
    for y,c,poses in ((0,H-.23,[(-1.9,-3.6),(-7.3,-2.72),(-6.8,-7.4),(6.9,-7.35),(2.15,-7.4)]),(H,H+U-.23,[(-5.88,-2.91),(6.02,-2.9),(6.35,-8.77)])):
        for x,z in poses:suspension(d,x,z,c-.46,c,taille=.43,teinte="f1e4b7",niveau=1.6,rayon=5.1,mouvement=.42)
def construire(cle=CLE):
    d=Interieur(ID,"Maison des feuilles voyageuses","Porte des feuilles voyageuses",SEUIL,DEHORS,ambiance="boutique",recul=2.1)
    d.plan.update(superpose=True,court="Feuilles voyageuses",largeur_entree=1.25,largeur_sortie=1.25,portee=3.2,accueil=1.7,orientation_accueil=.785,regard=-.21,eclairage={"fond":"a4b8a0","ambiant":"e2dec0","energie":.27,"brume":"bec8ae","densite":.002,"lueur":.32})
    architecture(d);ameu(d)
    entries=[
     ("Observation","entree",0,-1.7,0,(-1.9,1.05,-3.6)),("Spécimens","specimens",-.31,-3.6,0,(-1.9,1.04,-3.6)),("Bacs","bacs",-7.30,-1.36,0,(-7.30,1,-2.72)),("Arrosage","arrosage",-5.35,-1.39,0,(-5.35,.9,-2.75)),
     ("Herbier","herbier",-6.15,-6.44,0,(-7.6,1.0,-7.25)),("Pressage","presse",-4.65,-7.65,0,(-6.08,.91,-7.65)),("Séchage","sechage",5.48,-7.35,0,(6.76638,1.46146,-8.05925)),("Pots vivants","pots",7.88,-8.25,0,(7.88,1.18,-9.55)),("Dessin","dessin",.65,-7.4,0,(2.15,1,-7.4)),
     ("Chambre","chambre",-4.40,-2.91,H,(-5.88,H+.8,-2.91)),("Albums","albums",-6.41,-5.83,H,(-7.79699,5.10908,-5.61891)),("Salon privé","salon",6.02,-4.20,H,(6.02,H+.75,-2.9)),("Dessin haut","dessinH",6.23,-4.89,H,(7.64,H+1,-4.89)),("Repas","repas",4.85,-8.77,H,(6.35,H+1,-8.77)),("Pots haut","potsH",8.0,-8.55,H,(8.0,H+1.25,-9.83))]
    chemin(d,entries,VOLS);return d

if __name__=="__main__":main()
