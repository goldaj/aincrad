"""E00109 — recette native originale, non canonique."""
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
            if abs(y-H)<.01 and b==(.88,-5.76) and a==(5.45,-5.82):
                # Intermédiaire avant le virage; distance vers seconde volée.
                mid=(3.20,-6.05)
                route.extend([[x,z,y] for x,z in chercher(a,mid,y)])
                route.extend([[x,z,y] for x,z in chercher(mid,b,y)])
            else:route.extend([[x,z,y] for x,z in chercher(a,b,y)])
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
CLE="e00109";SCENE="E00109";ID=100109;VARIANTE=7
SEUIL=(3003.184999084,1249.406219177);DEHORS=(-.603208023,-.797583902)
W=21.530310609;D=11.820137925;H=3.767982202;U=3.263276148;T=H+U
SX=1.293888859;SY=1.049284935;SZ=1.154310344;DW=2.924188821;DH=2.877139292
X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=-X+.12;XR=X-.12;ZL=BACK+.12;ZR=FRONT-.12
LEVELS=(0,H,T);VOLS=((-2.75,4.35,-9.16,1.56),(5.10,-1.85,-2.16,1.56))
PINE="c5a67a";OAK="654b3a";DARK="45413a";RUST="a76143";BLUE="3e647f";MOSS="7c8563"
LINEN="e4d4b4";STONE="b0a290";IRON="505454";BRASS="ad9564";BOIS_FENETRE=BLUE

def architecture(d):
    enveloppe(d,("c9c4aa","e0d1b3","bdc9cb"),BLUE)
    # Foyer partagé : vestibule ouvert et préparation à gauche, table commune
    # à droite ; hall dissymétrique, logistique au fond, pas une chambre d'auberge.
    sol(d,XL,-2.85,ZL,ZR,teintes=("a19b83","b4a58c","a69b83"),mat=GRÈS,module=(.61,.48))
    sol(d,-2.85,3.8,ZL,ZR,teintes=("bba887","b0a184","c6b393"),mat=GRÈS,module=(.72,.47))
    sol(d,3.8,XR,ZL,ZR,teintes=("a48769","b69b74","b0a17e"),module=(1.68,.24))
    mur(d,-2.85,-3.39,5.45,H-.26,a=pi/2,cloison=True,ep=.19,ton="d9ceb7",bois=BLUE,lambris=.70,
        baies=[huis(.13,1.80,2.38,modele="Preparation")])
    mur(d,(XL-2.85)/2,-5.85,-2.85-XL,H-.26,cloison=True,ep=.18,ton="c8c0a3",bois=MOSS,
        baies=[huis(.36,1.65,2.32,modele="Stock")])
    mur(d,3.80,-3.26,5.20,H-.26,a=pi/2,cloison=True,ep=.19,ton="dbcaae",bois=RUST,lambris=.80,
        baies=[huis(-.4,1.8,2.40,modele="Repas")])
    # Deux cages séparées, volées opposées, étages décalés.
    sol_avec_tremie(d,VOLS[0],H,("b5a17e","a78f70","bda789"))
    vol_et_garde(d,VOLS[0],0,H,BLUE,20)
    sol_avec_tremie(d,VOLS[1],T,("a2a385","bdab85","a18f70"))
    vol_et_garde(d,VOLS[1],H,T,MOSS,18)
    mur(d,-4.00,-3.72,5.82,U-.23,y=H,a=pi/2,cloison=True,ep=.18,ton="e3c9a8",bois=RUST,lambris=.77,
        baies=[huis(.3,1.6,2.31,modele="Cuisine")])
    mur(d,(-4+XL)/2,-6.12,(-4-XL),U-.23,y=H,cloison=True,ep=.18,ton="d5c1a8",bois=RUST,
        baies=[huis(0,1.65,2.33,modele="Preparation2")])
    mur(d,4.60,-5.90,4.0,U-.25,y=H,a=pi/2,cloison=True,ep=.18,ton="d2cab5",bois=BLUE,
        baies=[huis(.1,1.66,2.32,modele="Salon")])
    mur(d,-4.27,-4.53,7.23,U-.22,y=T,a=pi/2,cloison=True,ep=.19,ton="d0dfd7",bois=BLUE,
        baies=[huis(-2.40,1.55,2.31,modele="Alcove1"),huis(1.70,1.55,2.31,modele="Alcove2")])
    mur(d,(XL-4.27)/2,-5.89,-4.27-XL,U-.22,y=T,cloison=True,ep=.18,ton="c0d0cc",bois=MOSS)
    mur(d,3.58,-5.66,6.00,U-.22,y=T,a=pi/2,cloison=True,ep=.18,ton="d9d3be",bois=BLUE,
        baies=[huis(.25,1.65,2.35,modele="Alcove3")])
    # Ne pas mettre de solives sous les trémies.
    for y,vol in ((H,VOLS[0]),(T,VOLS[1])):
        p,q,z,w=vol; rear=z-w/2-.25;front=z+w/2+.25
        if rear-ZL>1:poutres(d,XL,XR,ZL,rear,y-.24,fermer=False,ton=OAK,portee=1.9,aisseliers=False)
        if ZR-front>1:poutres(d,XL,XR,front,ZR,y-.24,fermer=False,ton=OAK,portee=1.9,aisseliers=False)
    poutres(d,XL,XR,ZL,ZR,T+U-.24,ton=OAK,portee=2.1,aisseliers=False)

# 13 modèles réellement différents, préparés pour l'usage de colocation.
def bottes(m,x,y,z,col):
    for k in (-1,1):
        cx=x+k*.105
        m.taille_douce((cx,y+.08,z+.055),(.17,.16,.31),DARK,BOIS,coupe=.048)
        m.taille_douce((cx,y+.24,z-.05),(.165,.29,.17),col,ÉTOFFE,coupe=.035)
        m.fut((cx,y+.38,z-.05),(cx,y+.42,z-.05),.09,.09,OAK,BOIS,10)
        for a in range(3):m.courbe([(cx-.05,y+.16+a*.041,z+.08),(cx,y+.18+a*.041,z+.104),(cx+.05,y+.16+a*.041,z+.08)],.012,LINEN,ÉTOFFE,6)

def rack_bottes(m):
    for x in (-1.0,1.0):
        m.taille_douce((x,.74,-.20),(.11,1.48,.15),OAK,BOIS,coupe=.02)
        m.bloc((x,.08,.08),(.20,.16,.63),DARK,BOIS)
    for y in (.16,.64,1.12):m.taille_douce((0,y,0),(2.10,.10,.65),PINE,BOIS,coupe=.024)
    for j in range(3):
        for i in range(4):bottes(m,-.75+i*.50,.21+j*.48,0,(RUST,BLUE,MOSS,OAK)[(i+j)%4])
    m.taille_douce((0,1.55,0),(2.22,.13,.69),OAK,BOIS,coupe=.037)

def manteaux(m):
    # Portique autoportant, manteaux stylisés en mailles de tissu volumétriques.
    for x in (-.91,.91):
        m.poutre((x,.05,0),(x,2.18,0),.13,OAK,BOIS)
        m.poutre((x,.08,-.29),(x,.08,.29),.12,DARK,BOIS)
    m.taille_douce((0,2.19,0),(2.08,.14,.23),OAK,BOIS,coupe=.033)
    for j,x in enumerate((-.68,-.02,.64)):
        m.courbe([(x,2.1,.01),(x-.055,2.01,.04),(x,1.95,.05)],.021,BRASS,LAITON,7)
        col=(RUST,BLUE,MOSS)[j]
        for k in range(8):
            u=(k-3.5)*.069
            m.taille_douce((x+u,1.35+.017*cos(k),.035+.034*cos(k*.9)),(.069,1.12-.07*abs(k-3.5),.17),col,ÉTOFFE,coupe=.025)
        for s in (-1,1):m.poutre((x+s*.22,1.83,.012),(x+s*.30,1.35,.055),.10,col,ÉTOFFE,.13)

def baluchons(m):
    # Casiers superposés de couchage, trois roulés cousus, panier et corde.
    for x in (-.78,.78):m.taille_douce((x,.86,-.21),(.13,1.72,.18),OAK,BOIS,coupe=.026)
    for y in (.22,.84,1.45):m.taille_douce((0,y,0),(1.72,.12,.76),PINE,BOIS,coupe=.035)
    for row,y in enumerate((.33,.96,1.56)):
        for i,x in enumerate((-.50,.0,.50)):
            r=.14+.015*((i+row)%3)
            m.fut((x-.19,y+r,0),(x+.19,y+r,0),r,r,(BLUE,RUST,LINEN)[(i+row)%3],ÉTOFFE,18)
            for s in (-1,1):m.fut((x+s*.13-.024,y+r,0),(x+s*.13+.024,y+r,0),r+.009,r+.009,OAK,BOIS,14)

def banc_prepa(m):
    for x in (-.82,.82):
        m.taille_douce((x,.27,0),(.27,.54,.60),OAK,BOIS,coupe=.04)
        m.bloc((x,.48,0),(.43,.11,.73),PINE,BOIS)
    m.taille_douce((0,.63,0),(2.25,.17,.71),LINEN,ÉTOFFE,coupe=.081)
    for i in range(3):m.taille_douce(((i-1)*.68,.75,0),(.61,.07,.61),BLUE,ÉTOFFE,coupe=.05)
    m.poutre((-1,.20,0),(1,.20,0),.11,OAK,BOIS)

def bassin(m):
    for x in (-.51,.51):
        for z in (-.28,.28):m.poutre((x,.04,z),(x*.95,.76,z),.106,OAK,BOIS,.12)
    m.taille_douce((0,.80,0),(1.46,.17,.89),PINE,BOIS,coupe=.045)
    profil(m,-.28,.891,0,[(0,.15),(.022,.23),(.12,.29),(.19,.31),(.20,.28)],MOSS,ÉMAIL,26)
    m.fut((-.28,1.014,0),(-.28,1.019,0),.245,.245,BLUE,VITRE,28)
    profil(m,.45,.90,-.12,[(0,.08),(.04,.12),(.23,.12),(.29,.075),(.33,.084)],RUST,ÉMAIL,20)
    m.taille_douce((.41,.92,.21),(.38,.04,.32),LINEN,ÉTOFFE,coupe=.035)

def table_rond(m):
    # Table ronde à huit pans, piètement tripode sculpté et bol collectif.
    for k in range(3):
        a=k*tau/3;m.poutre((.87*cos(a),.04,.87*sin(a)),(.22*cos(a),.75,.22*sin(a)),.19,OAK,BOIS)
    m.fut((0,.33,0),(0,.75,0),.28,.25,PINE,BOIS,14)
    m.fut((0,.75,0),(0,.92,0),1.02,1.02,OAK,BOIS,16)
    m.fut((0,.925,0),(0,.942,0),.94,.94,MOSS,ÉTOFFE,24)
    profil(m,0,.945,0,[(0,.14),(.045,.22),(.19,.33),(.21,.30)],RUST,ÉMAIL,24)
    for k in range(5):
        a=k*tau/5;profile_x=.66*cos(a);profile_z=.66*sin(a)
        profil(m,profile_x,.946,profile_z,[(0,.07),(.018,.126),(.056,.136),(.060,.112)],LINEN,ÉMAIL,16)

def tabouret(m):
    for k in range(3):
        a=k*tau/3;m.poutre((.22*cos(a),.04,.22*sin(a)),(.15*cos(a),.46,.15*sin(a)),.080,OAK,BOIS)
    m.fut((0,.46,0),(0,.54,0),.28,.28,PINE,BOIS,12)
    m.fut((0,.544,0),(0,.57,0),.25,.25,RUST,ÉTOFFE,14)

def tonnelets(m):
    for j,x in enumerate((-.57,.0,.57)):
        r=.24+.015*j;h=.76-.09*j
        for a in range(12):
            ang=a*tau/12
            m.courbe([(x+r*.86*cos(ang),0,r*.86*sin(ang)),(x+r*cos(ang),h*.5,r*sin(ang)),(x+r*.86*cos(ang),h,r*.86*sin(ang))],.061,PINE if a%2 else OAK,BOIS,5)
        for y,s in ((.09,.90),(h*.5,1.03),(h-.075,.92)):
            m.courbe([(x+r*s*cos(k*tau/26),y,r*s*sin(k*tau/26)) for k in range(27)],.026,IRON,FER,6)
        m.fut((x,h-.02,0),(x,h+.02,0),r*.80,r*.80,OAK,BOIS,16)

def fumoir_cuisine(m):
    # Buffet garde-manger à tiroirs, plateaux de pain et vaisselles,
    # non un équipement fonctionnel de fumage.
    for x in (-.91,.91):m.taille_douce((x,.54,0),(.14,1.08,.63),DARK,BOIS,coupe=.018)
    m.taille_douce((0,.54,0),(1.87,1.08,.61),PINE,BOIS,coupe=.033)
    for i in range(4):
        x=-.68+i*.45;m.taille_douce((x,.63,.335),(.40,.73,.067),OAK,BOIS,coupe=.032)
        m.fut((x,.67,.376),(x,.67,.41),.035,.035,BRASS,LAITON,12)
    m.taille_douce((0,1.12,0),(2.05,.14,.80),OAK,BOIS,coupe=.05)
    for i in range(4):
        x=-.72+i*.40;m.taille_douce((x,1.24,0),(.28,.11,.43),RUST if i%2 else OCHRE if 'OCHRE' in globals() else PINE,ÉMAIL,coupe=.037)

def couchette(m):
    # Lit bas à lattes cintrées, pieds trapézoïdaux, quilt à diagonales.
    for x in (-.59,.59):
        for z in (-.94,.94):m.taille_douce((x,.20,z),(.15,.40,.20),OAK,BOIS,coupe=.03)
    m.taille_douce((0,.39,0),(1.40,.17,2.08),PINE,BOIS,coupe=.04)
    m.taille_douce((0,.58,0),(1.38,.22,1.96),LINEN,ÉTOFFE,coupe=.072)
    m.taille_douce((0,.74,.28),(1.40,.12,1.35),RUST,ÉTOFFE,coupe=.045)
    for i in range(6):
        for j in range(4):
            x=(j-1.5)*.29;z=-.25+i*.18
            m.face([(x-.12,.805,z),(x,.808,z+.072),(x+.12,.805,z),(x,.808,z-.072)],MOSS if (i+j)%2 else LINEN,ÉTOFFE)
    m.taille_douce((0,.76,-.70),(.91,.18,.42),LINEN,ÉTOFFE,coupe=.080)
    m.taille_douce((0,.79,-.99),(1.48,.48,.11),BLUE,BOIS,coupe=.04)
    for i in range(7):
        x=(i-3)*.17;m.bloc((x,.80,-.933),(.061,.34,.026),OAK,BOIS)

def coffre_perso(m):
    # Coffret de voyage à côtés inclinés et lanières, différent des bancs/coffres guilde.
    m.taille_douce((0,.27,0),(1.11,.54,.63),MOSS,BOIS,coupe=.055)
    m.taille_douce((0,.59,0),(1.18,.15,.68),OAK,BOIS,coupe=.048)
    for x in (-.31,.31):
        m.courbe([(x,.14,-.34),(x,.57,-.36),(x,.68,0),(x,.57,.36),(x,.14,.34)],.036,IRON,FER,6)
        m.bloc((x,.39,.38),(.08,.095,.037),BRASS,LAITON)
    m.courbe([(-.18,.32,.34),(-.10,.26,.45),(.10,.26,.45),(.18,.32,.34)],.027,OAK,BOIS,8)

def bureau_itineraire(m):
    # Pupitre incliné, atlas roulé et tablette d'annotations.
    for x in (-.55,.55):
        m.poutre((x,.025,-.31),(x,.79,-.21),.12,OAK,BOIS)
        m.poutre((x,.025,.31),(x,.91,.20),.12,OAK,BOIS)
    m.poutre((-.56,.34,0),(.56,.34,0),.10,DARK,BOIS)
    pts=[(-.70,.81,-.40),(.70,.81,-.40),(.70,1.01,.40),(-.70,1.01,.40)]
    m.face(pts,PINE,BOIS);m.face(pts[::-1],OAK,BOIS)
    for s in (-1,1):m.poutre((s*.69,.81,-.4),(s*.69,1.01,.4),.065,OAK,BOIS)
    for z,y in ((-.36,.824),(.35,.999)):m.poutre((-.70,y,z),(.70,y,z),.064,OAK,BOIS)
    def yy(z):return .91+.25*z+.012
    for i in range(4):
        z=-.28+i*.16
        m.face([(-.53,yy(z),z),(.48,yy(z),z),(.45,yy(z+.13),z+.13),(-.49,yy(z+.13),z+.13)],LINEN,ÉTOFFE)
        for j in range(5):
            x=-.43+j*.16;m.poutre((x,yy(z+.03)+.004,z+.03),(x+.12,yy(z+.06)+.004,z+.06),.008,BLUE,BOIS)
    m.fut((.47,1.06,.27),(.63,1.06,.27),.06,.06,LINEN,ÉTOFFE,14)

def fauteuil_niche(m):
    for x in (-.43,.43):
        for z in (-.34,.34):m.poutre((x,.03,z),(x,.46,z*.92),.10,OAK,BOIS)
    m.taille_douce((0,.47,0),(.99,.16,.84),PINE,BOIS,coupe=.04)
    m.taille_douce((0,.59,.05),(.86,.14,.67),BLUE,ÉTOFFE,coupe=.057)
    m.taille_douce((0,.94,-.34),(.88,.52,.22),RUST,ÉTOFFE,coupe=.08)
    for x in (-.49,.49):m.courbe([(x,.47,.35),(x,.82,.22),(x,.89,-.30)],.072,OAK,BOIS,8)


def signal_depart(m):
    # Petit banc d'arrivée muni de bottes, sac à rabat et manteau roulé;
    # le rack principal de l'autre pièce garde son propre usage.
    for x in (-.48,.48):
        m.taille_douce((x,.20,0),(.15,.40,.48),DARK,BOIS,coupe=.035)
    m.taille_douce((0,.48,0),(1.22,.16,.64),OAK,BOIS,coupe=.047)
    bottes(m,-.30,.56,.05,RUST)
    m.taille_douce((.34,.83,.03),(.50,.54,.33),MOSS,ÉTOFFE,coupe=.063)
    m.taille_douce((.34,1.02,.18),(.48,.16,.11),BLUE,ÉTOFFE,coupe=.034)
    for x in (.20,.48):
        m.courbe([(x,.66,.23),(x,1.03,.22),(x,1.08,.04)],.025,LINEN,ÉTOFFE,8)
    m.fut((-.03,.63,-.17),(.40,.63,-.17),.10,.10,LINEN,ÉTOFFE,18)
    m.fut((.06,.63,-.17),(.095,.63,-.17),.103,.103,BLUE,ÉTOFFE,18)

def ameu(d):
    # Les appuis sont dérivés à la volée des sommets réellement sculptés.
    for spec in [
      ("SignalDepart109",signal_depart,1.55,-3.75,0,0),
      ("BottesCite109",rack_bottes,-6.9,-1.27,0,0),("PortiqueCite109",manteaux,-8.65,-4.07,0,pi/2),
      ("BancPrepa109",banc_prepa,-5.75,-3.42,0,0),("Lavage109",bassin,-5.85,-8.70,0,0),
      ("Rouleaux109",baluchons,-9.05,-9.03,0,0),("Tonnelets109",tonnelets,-8.9,-7.0,0,0),
      ("TableRonde109",table_rond,6.83,-3.30,0,0),("Tabouret109",tabouret,6.83,-1.78,0,0),("Tabouret109",tabouret,6.83,-4.83,0,0),
      ("CoffrePerso109",coffre_perso,8.75,-8.60,0,pi/2),
      ("Buffet109",fumoir_cuisine,-8.1,-2.38,H,pi/2),("Lavage109",bassin,-6.00,-2.47,H,0),
      ("Pupitre109",bureau_itineraire,-7.85,-8.47,H,0),
      ("TableRonde109",table_rond,-.65,-5.76,H,0),("Tabouret109",tabouret,-.65,-4.25,H,0),
      ("FauteuilNiche109",fauteuil_niche,7.03,-5.82,H,pi/2),("FauteuilNiche109",fauteuil_niche,8.65,-7.30,H,0),
      ("Couchette109",couchette,-7.13,-2.64,T,0),("CoffrePerso109",coffre_perso,-8.89,-2.71,T,pi/2),
      ("Couchette109",couchette,-7.13,-8.22,T,pi),("CoffrePerso109",coffre_perso,-8.89,-8.23,T,pi/2),
      ("Couchette109",couchette,6.68,-5.66,T,0),("CoffrePerso109",coffre_perso,8.49,-5.66,T,pi/2),
      ("Pupitre109",bureau_itineraire,1.14,-6.90,T,pi/2),
      ("BancPrepa109",banc_prepa,8.1,-9.46,T,0),
    ]:poser_auto(d,*spec)
    # Tapis utiles et contrastés, nattes distinctes en haut.
    m=d.lot("Tapis109")
    for x,z,y,w,l,col in ((6.83,-3.30,0,3.35,3.72,"aa896d"),(-.65,-5.76,H,3.10,3.40,"849b99"),(6.68,-5.66,T,2.3,2.8,"bc9780")):
        m.taille_douce((x,y+.018,z),(w,.030,l),col,ÉTOFFE,coupe=.016)
        for i in range(7):
            xx=x-w*.40+i*w*.8/6;m.face([(xx-.06,y+.037,z-l*.38),(xx,y+.038,z-l*.31),(xx+.06,y+.037,z-l*.38),(xx,y+.038,z-l*.45)],BLUE,ÉTOFFE)
    for y,ceil,poses in ((0,H-.23,[(-6.3,-3.1),(6.75,-3.1),(-7.3,-8.3),(7.7,-8.2),(0,-5.2)]),
                         (H,T-.23,[(-7.1,-2.5),(-7.3,-8.4),(-.65,-5.7),(7.7,-7.0)]),
                         (T,T+U-.22,[(-7.1,-2.7),(-7.1,-8.3),(6.8,-5.6),(1.0,-6.8)])):
        for x,z in poses:suspension(d,x,z,ceil-.48,ceil,taille=.38,teinte="f5dfb3" if y<T else "e5dfcb",niveau=1.55,rayon=5.1,mouvement=.42)

def construire(cle=CLE):
    d=Interieur(ID,"Foyer des chemins de traverse","Porte du foyer",SEUIL,DEHORS,ambiance="boutique",recul=2.0)
    d.plan.update(superpose=True,court="Foyer partagé",largeur_entree=1.20,largeur_sortie=1.20,portee=3.2,accueil=1.7,orientation_accueil=-0.803293,regard=-0.22066,
                  eclairage={"fond":"aeb5a5","ambiant":"e2c9a6","energie":.26,"brume":"b9bca9","densite":.002,"lueur":.32})
    architecture(d);ameu(d)
    entries=[
      ("Vestibule","entree",0,-1.70,0,(1.895933,1.079041,-3.529263)),("Équipement","bottes",-5.30,-1.35,0,(-6.90,.88,-1.27)),
      ("Préparation","prepa",-4.15,-3.42,0,(-5.75,.82,-3.42)),("Lavage","lavage",-5.85,-7.40,0,(-5.85,1.0,-8.70)),
      ("Roulés","roules",-7.7,-9.03,0,(-9.05,.82,-9.03)),("Repas","repas",5.2,-3.30,0,(6.83,1.0,-3.30)),
      ("Cuisine partagée","cuisine",-6.5,-3.53,H,(-8.1,H+1,-2.38)),("Pupitre de route","route",-7.85,-7.0,H,(-7.85,H+1,-8.47)),
      ("Salon commun","salon",5.45,-5.82,H,(7.03,H+.8,-5.82)),("Table d'étage","table",.88,-5.76,H,(-.65,H+1,-5.76)),
      ("Alcôve I","alcove1",-5.68,-2.64,T,(-7.13,T+.85,-2.64)),("Alcôve II","alcove2",-5.58,-8.22,T,(-7.13,T+.85,-8.22)),
      ("Alcôve III","alcove3",5.15,-5.66,T,(6.68,T+.85,-5.66)),("Étude","etude",-0.30,-6.90,T,(1.14,T+1.02,-6.90)),
      ("Coffres","coffres",8.49,-7.05,T,(8.49,T+.55,-5.66))]
    chemin(d,entries,VOLS);return d




if __name__=="__main__":main()
