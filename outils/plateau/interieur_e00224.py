"""E00224 — recette native originale, non canonique."""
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
CLE="e00224";SCENE="E00224";ID=100224;VARIANTE=0
SEUIL=(2550.501383667,1296.027847595);DEHORS=(.587926432,-.808914403)
W=20.060444105;D=11.502344935;H=3.554565088;U=2.887097786
SX=1.205555535;SY=.928327262;SZ=1.123275873;DW=2.724555509;DH=2.545473354
X=W/2-.16;FRONT=-.10;BACK=-D+.16;XL=-X+.12;XR=X-.12;ZL=BACK+.12;ZR=FRONT-.12
LEVELS=(0,H);VOLS=((-6.15,.85,-9.6,1.56),)
OAK="8e6253";DARK="493d42";AMBER="dfa35d";MINT="7cb7a5";ROSE="bf7782";GLASS="a6cdd0";CREAM="e3d1ba";BRASS="bd9c64";BOIS_FENETRE=DARK
def architecture(d):
    enveloppe(d,("d5bdbe","dcd3b9"),DARK)
    # Galerie de présentation en bande frontale, atelier arrière avec double
    # accès latéral, passage dégagé parallèle à la volée.
    sol(d,XL,XR,-5.30,ZR,teintes=("bda5a2","c5b4ab","b0a5a9"),mat=GRÈS,module=(.70,.47))
    sol(d,XL,XR,ZL,-5.30,teintes=("ae9075","bc9f83","c8a78d"),module=(1.35,.20))
    mur(d,0,-5.30,2*XR,H-.25,cloison=True,ep=.19,ton="d9c5ba",bois=DARK,lambris=.86,
        baies=[huis(-6.30,1.90,2.27,modele="AtelierG"),huis(5.15,2.0,2.27,modele="AtelierD")])
    sol_avec_tremie(d,VOLS[0],H,("c4aa8d","b8a18e","bda58c"))
    vol_et_garde(d,VOLS[0],0,H,DARK,18)
    # À l'étage, partition en L: chambre arrière droite et espace de repas
    # en façade ; mezzanine occidentale, passage médian sans refend.
    mur(d,3.55,-4.30,7.44,U-.22,y=H,a=pi/2,cloison=True,ep=.18,ton="d5c9d1",bois=ROSE,lambris=.76,
        baies=[huis(1.40,1.82,2.20,modele="RepasH")])
    mur(d,(3.55+XR)/2,-5.85,XR-3.55,U-.22,y=H,cloison=True,ep=.18,ton="e6d3bb",bois=DARK,lambris=.75,baies=[huis(.50,1.65,2.20,modele="PorteIntime")])
    poutres(d,XL,XR,-8.49,ZR,H-.26,fermer=False,ton=DARK,portee=1.92,aisseliers=False)
    poutres(d,XL,XR,ZL,ZR,H+U-.24,ton=OAK,portee=1.82,aisseliers=False)
def lanterne(m,x,y,z,r,h,c,n=8):
    # Lanternes de vitrail stylisées (pas de source électrique, éclairage jeu séparé).
    m.fut((x,y,z),(x,y+.10*h,z),r*.78,r,BRASS,LAITON,n)
    for i in range(n):
        a=tau*i/n;b=tau*(i+1)/n
        x1,x2=x+r*cos(a),x+r*cos(b);z1,z2=z+r*sin(a),z+r*sin(b)
        m.poutre((x1,y+.10*h,z1),(x1,y+.73*h,z1),.027,DARK,FER)
        yy=y+.12*h;yt=y+.72*h
        m.face([(x1,yy,z1),(x2,yy,z2),(x2,yt,z2),(x1,yt,z1)],[c,GLASS,MINT][i%3],VITRE)
        m.face([(x1,yt,z1),(x2,yt,z2),(x2,yy,z2),(x1,yy,z1)],[c,GLASS,MINT][i%3],VITRE)
        m.poutre((x1*.999+x*.001,y+.42*h,z1*.999+z*.001),(x2,y+.42*h,z2),.016,BRASS,LAITON)
    m.fut((x,y+.73*h,z),(x,y+.88*h,z),r,r*.48,DARK,FER,n)
    m.courbe([(x+r*.17*cos(i*tau/24),y+.92*h+r*.17*sin(i*tau/24),z) for i in range(25)],.022,BRASS,LAITON,8)
def kiosque(m):
    # podium octogonal avec trois objets différents en gradins, silhouette de vitrine.
    m.fut((0,.03,0),(0,.14,0),1.10,1.07,DARK,BOIS,8)
    m.fut((0,.14,0),(0,.68,0),.78,.78,OAK,BOIS,8)
    m.fut((0,.68,0),(0,.79,0),1.05,1.05,BRASS,LAITON,8)
    lanterne(m,-.55,.79,.05,.22,.52,AMBER,6);lanterne(m,.08,.79,-.20,.26,.80,MINT,8);lanterne(m,.58,.79,.23,.20,.63,ROSE,5)
def vitrine(m):
    for x in (-.87,.87):
        m.poutre((x,.025,-.29),(x,1.96,-.29),.105,DARK,BOIS)
        m.poutre((x,.025,.29),(x,1.96,.29),.105,DARK,BOIS)
    for y in (.16,.65,1.25,1.96):m.taille_douce((0,y,0),(1.89,.10,.65),OAK,BOIS,coupe=.035)
    for j,y in enumerate((.21,.70,1.30)):
        for i in range(3):lanterne(m,-.58+i*.58,y,0,.17,.39+.06*(i%2),[AMBER,ROSE,MINT][(i+j)%3],5+i)
def table_verre(m):
    for x in (-.78,.78):
        m.taille_douce((x,.44,0),(.20,.88,.79),DARK,BOIS,coupe=.052)
    m.taille_douce((0,.96,0),(2.08,.16,.99),OAK,BOIS,coupe=.05)
    # gabarits géométriques de verre coloré en panneaux autonomes.
    for i,c in enumerate((MINT,ROSE,GLASS,AMBER)):
        x=-.74+i*.42
        m.taille_douce((x,1.065,-.10),(.32,.048,.42),c,VITRE,coupe=.04)
        m.bloc((x,1.097,.05),(.28,.019,.016),BRASS,LAITON)
    m.fut((.8,1.04,-.31),(.8,1.35,-.31),.075,.05,AMBER,ÉMAIL,16)
def panier_cadres(m):
    # ratelier vertical de cadres vides, différentes proportions.
    for x in (-.62,.62):
        m.poutre((x,.025,-.34),(x,1.40,-.34),.085,DARK,BOIS)
    m.taille_douce((0,.15,0),(1.37,.15,.78),OAK,BOIS,coupe=.046)
    for i in range(6):
        x=-.50+.20*i;hh=.49+i*.07
        pts=[(x,.23,-.27),(x,.23,.25),(x,.23+hh,.21),(x,.23+hh,-.23),(x,.23,-.27)]
        m.courbe(pts,.027,BRASS,LAITON,8)
    m.poutre((-.64,1.40,-.34),(.64,1.40,-.34),.10,DARK,BOIS)
def commode_verrier(m):
    m.taille_douce((0,.49,0),(1.44,.98,.69),DARK,BOIS,coupe=.055)
    for i in range(4):
        y=.16+i*.23
        m.taille_douce((0,y,.371),(1.28,.19,.05),[OAK,ROSE][i%2],BOIS,coupe=.026)
        m.courbe([(-.11,y,.40),(0,y-.06,.43),(.11,y,.40)],.019,BRASS,LAITON,8)
    m.taille_douce((0,1.03,0),(1.51,.13,.76),OAK,BOIS,coupe=.048)
def tabouret_lune(m):
    for i in range(3):
        a=i*tau/3;m.poutre((.32*cos(a),.02,.32*sin(a)),(.22*cos(a),.53,.22*sin(a)),.067,DARK,BOIS)
    m.fut((0,.53,0),(0,.68,0),.37,.37,ROSE,ÉTOFFE,20)
    m.courbe([(.35*cos(i*pi/20),.72,.35*sin(i*pi/20)) for i in range(21)],.025,BRASS,LAITON,8)
def banquette(m):
    for x in (-.82,.82):
        m.taille_douce((x,.22,0),(.22,.44,.60),DARK,BOIS,coupe=.051)
    m.taille_douce((0,.52,0),(1.97,.18,.72),CREAM,ÉTOFFE,coupe=.075)
    m.taille_douce((0,.85,.31),(1.91,.54,.15),MINT,ÉTOFFE,coupe=.053)
    for i in range(5):m.taille_douce(((i-2)*.34,.83,.225),(.19,.28,.05),ROSE,ÉTOFFE,coupe=.037)
def table_diner(m):
    for j in range(4):
        a=tau*j/4;m.poutre((.47*cos(a),.025,.47*sin(a)),(.27*cos(a),.90,.27*sin(a)),.082,DARK,BOIS)
    m.fut((0,.90,0),(0,1.03,0),.81,.81,OAK,BOIS,28)
    for x in (-.34,.34):profil(m,x,1.03,0,[(0,.13),(.035,.22),(.08,.22)],MINT,ÉMAIL,24)
    lanterne(m,0,1.03,-.33,.115,.30,AMBER,6)
def armoire_chambre(m):
    for x in (-.63,.63):m.taille_douce((x,.98,0),(.16,1.96,.62),DARK,BOIS,coupe=.036)
    m.taille_douce((0,.93,0),(1.22,1.71,.59),OAK,BOIS,coupe=.043)
    m.fut((0,1.90,0),(0,2.04,0),.69,.55,DARK,BOIS,8)
    for x in (-.30,.30):
        m.taille_douce((x,.96,.32),(.51,1.60,.05),ROSE,BOIS,coupe=.039)
        m.fut((x*.55,1.0,.37),(x*.55,1.0,.42),.037,.037,BRASS,LAITON,12)
def lit_lanterne(m):
    for x in (-.61,.61):
        for z in (-.88,.88):m.fut((x,.025,z),(x,.56,z),.081,.067,DARK,BOIS,10)
    m.taille_douce((0,.47,0),(1.39,.19,2.02),OAK,BOIS,coupe=.065)
    m.taille_douce((0,.69,0),(1.27,.25,1.92),CREAM,ÉTOFFE,coupe=.081)
    m.taille_douce((0,.86,.24),(1.30,.14,1.43),ROSE,ÉTOFFE,coupe=.043)
    m.taille_douce((0,.87,-.71),(.92,.17,.36),MINT,ÉTOFFE,coupe=.065)
    for i in range(7):
        a=i*pi/6;x=.55*cos(a);yy=.66+.55*sin(a)
        m.poutre((x,.56,-1.02),(x,yy,-1.02),.050,DARK,BOIS)
    m.courbe([(.58*cos(i*pi/30),.67+.55*sin(i*pi/30),-1.02) for i in range(31)],.046,BRASS,LAITON,8)
def selette(m):
    m.fut((0,.025,0),(0,.13,0),.43,.39,DARK,BOIS,8)
    m.fut((0,.13,0),(0,.74,0),.14,.20,BRASS,LAITON,8)
    m.fut((0,.74,0),(0,.85,0),.45,.42,OAK,BOIS,8)
    lanterne(m,0,.85,0,.22,.65,ROSE,7)
def ameu(d):
    for a in [
      ("Kiosque224",kiosque,-3.50,-2.62,0,0),("Vitrine224",vitrine,-7.95,-2.60,0,pi/2),
      ("Selette224",selette,3.0,-2.85,0,0),("Banquette224",banquette,7.65,-2.7,0,pi/2),
      ("TableVerre224",table_verre,-4.55,-6.85,0,0),("Cadres224",panier_cadres,-7.9,-6.82,0,0),
      ("Commode224",commode_verrier,7.42,-7.3,0,pi/2),("Tabouret224",tabouret_lune,-3.05,-6.92,0,0),
      ("Vitrine224",vitrine,3.8,-7.1,0,0),("TableDiner224",table_diner,6.51,-2.63,H,0),
      ("Tabouret224",tabouret_lune,6.51,-1.37,H,0),("Lit224",lit_lanterne,6.95,-8.45,H,0),
      ("Armoire224",armoire_chambre,8.35,-8.2,H,pi/2),("Banquette224",banquette,-5.2,-2.6,H,0),
      ("Selette224",selette,-3.4,-3.8,H,0),("Commode224",commode_verrier,-6.4,-6.7,H,0),
    ]:poser_auto(d,*a)
    m=d.lot("TapisVerre")
    for x,z,y,w,l in ((-3.50,-2.62,0,3.35,3.25),(6.51,-2.63,H,2.95,2.58),(6.95,-8.45,H,2.7,2.6),(-5.2,-2.6,H,3,2.7)):
        m.taille_douce((x,y+.018,z),(w,.031,l),ROSE,ÉTOFFE,coupe=.032)
        for i in range(8):
            a=i*tau/8;xx=x+.30*w*cos(a);zz=z+.30*l*sin(a)
            m.face([(xx-.06,y+.035,zz),(xx,y+.035,zz+.08),(xx+.06,y+.035,zz),(xx,y+.035,zz-.08)],MINT,ÉTOFFE)
    for y,c,poses in ((0,H-.23,[(-3.5,-2.62),(3,-2.85),(7.65,-2.7),(-4.55,-6.85),(3.8,-7.1)]),(H,H+U-.23,[(6.51,-2.63),(6.95,-8.45),(-5.2,-2.6),(-6.4,-6.7)])):
        for x,z in poses:suspension(d,x,z,c-.39,c,taille=.43,teinte="ffca90",niveau=1.55,rayon=5.1,mouvement=.38)
def construire(cle=CLE):
    d=Interieur(ID,"Maison des verres de lune","Porte des verres de lune",SEUIL,DEHORS,ambiance="boutique",recul=2.1)
    d.plan.update(superpose=True,court="Verres de lune",largeur_entree=1.25,largeur_sortie=1.25,portee=3.2,accueil=1.7,orientation_accueil=1.313,regard=-.150,eclairage={"fond":"ac9aa9","ambiant":"e0c3bd","energie":.27,"brume":"c9b8b8","densite":.002,"lueur":.32})
    architecture(d);ameu(d)
    entries=[
     ("Galerie","entree",0,-1.7,0,(-3.5,1.12,-2.62)),("Exposition","kiosque",-1.92,-2.62,0,(-3.5,1.18,-2.62)),("Collection","vitrine",-6.48,-2.6,0,(-7.95,1.1,-2.6)),("Lanterne","lanterne",1.58,-2.85,0,(3,1.05,-2.85)),("Attente","banc",6.18,-2.7,0,(7.65,.8,-2.7)),
     ("Atelier","atelier",-2.10,-6.85,0,(-4.55,1.05,-6.85)),("Cadres","cadres",-7.9,-7.85,0,(-7.9,.61394,-7.01182)),("Tiroirs","tiroirs",6.12,-7.3,0,(7.42,1,-7.3)),("Vitrine arrière","stock",3.8,-6.12,0,(3.8,1,-7.1)),
     ("Repas","repas",5.2,-2.63,H,(6.51,H+1,-2.63)),("Chambre","chambre",5.54,-8.45,H,(6.95,H+.8,-8.45)),("Armoire","armoire",8.35,-6.84,H,(8.35,H+1.1,-8.2)),
     ("Salon","salon",-5.2,-4.03,H,(-5.2,H+.8,-2.6)),("Lumière","lumiere",-2.06,-3.8,H,(-3.4,H+1.1,-3.8)),("Rangement","rangement",-6.4,-5.44,H,(-6.4,H+.9,-6.7))]
    chemin(d,entries,VOLS);return d

if __name__=="__main__":main()
