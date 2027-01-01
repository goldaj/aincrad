"""Dessertes piétonnes sur un replat, calculées depuis les seuils en mètres.

Le maillage des allées est la réunion des tracés. Les seuils de maisons
restent libres, les priorités sont les chemins existants et la place.
"""
from fabrique_blender import *
from math import hypot
from heapq import heappop,heappush
from mathutils.geometry import delaunay_2d_cdt


def points(a,b,pas=.61):
    n=max(1,ceil(hypot(a[0]-b[0],a[1]-b[1])/pas))
    for i in range(n+1):
        yield (round(a[0]+(b[0]-a[0])*i/n),round(a[1]+(b[1]-a[1])*i/n))


class Desserte:
    def __init__(self,centre,rayon,place):
        self.centre=centre
        self.rayon=rayon
        self.place=place
        self.murs=set()
        self.routes=set()
        self.gabarits=[]
        self.axiales=[]
        self.noeuds=[]
        self.seuils={}
        self.couloirs={}

    def local(self,q):
        return q.x-self.centre.x,q.z-self.centre.z

    def position(self,a):
        return self.centre+X*a[0]+Z*a[1]

    def construit(self,q,u,w,l,marge=1.952,porte=None):
        v=u.cross(Y)
        self.gabarits.append((q,u,v,w,l))
        cx,cz=self.local(q)
        n=ceil(hypot(w*.5+marge,l*.5+marge))
        for x in range(round(cx)-n,round(cx)+n+1):
            for z in range(round(cz)-n,round(cz)+n+1):
                if abs((x-cx)*u.x+(z-cz)*u.z)<w*.5+marge and abs((x-cx)*v.x+(z-cz)*v.z)<l*.5+marge:
                    self.murs.add((x,z))
        if porte is not None:
            pied=q+v*(l*.5)
            arrivee=q+v*(l*.5+marge+1.194)
            self.seuils[porte]=[self.local(pied),self.local(arrivee)]

    def libre(self,q,marge=2.,rues=True):
        x,z=self.local(q)
        if hypot(x,z)<self.place+marge or hypot(x,z)>self.rayon-marge:return False
        for p,u,v,w,d in self.gabarits:
            if abs((q-p).dot(u))<w*.5+marge and abs((q-p).dot(v))<d*.5+marge: return False
        if rues:
            m=ceil(marge+1.517)
            for i in range(round(x)-m,round(x)+m+1):
                for j in range(round(z)-m,round(z)+m+1):
                    if (i,j) in self.routes and hypot(i-x,j-z)<marge+1.684:return False
        return True

    def route(self,largeur,points0):
        self.axiales.append((largeur,points0))
        for a,b in zip(points0,points0[1:]): self.routes.update(points(a,b))

    def relier(self):
        # Un champ de distance unique pour tout le quartier.
        departs=self.routes.copy()
        for i in range(48):
            a=i*tau/48
            departs.add((round(.89*self.place*cos(a)),round(.89*self.place*sin(a))))
        queue=[]
        pred={}
        dist={}
        for q in sorted(departs):
            pred[q]=None
            dist[q]=0.
            heappush(queue,(0.,q))
        voisins=[(i,j,hypot(i,j)) for i in (-1,0,1) for j in (-1,0,1) if i or j]
        while queue:
            poids,q=heappop(queue)
            if poids>dist[q]:continue
            for i,j,c in voisins:
                a=(q[0]+i,q[1]+j)
                if abs(a[0])>self.rayon or abs(a[1])>self.rayon:continue
                if a in self.murs or dist.get(a,1.e6)<=poids+c:continue
                pred[a]=q
                dist[a]=poids+c
                heappush(queue,(poids+c,a))
        if not queue and not pred: raise ValueError("Aucune desserte principale")
        for i,(p,seuil) in self.seuils.items():
            a=tuple(round(x) for x in seuil)
            if a not in pred:
                a=min(((a[0]+j,a[1]+k) for j in range(-5,6) for k in range(-5,6)
                       if (a[0]+j,a[1]+k) in pred),
                       key=lambda b:hypot(b[0]-seuil[0],b[1]-seuil[1]))
            trajet=[p,seuil,a]
            while pred[a] is not None:
                a=pred[a]
                trajet.append(a)
            if hypot(*a)<self.place*1.01:
                trajet.append((a[0]*.91,a[1]*.91))
            # Supprimer les cassures de la grille sans rogner les angles du bâti.
            jalons=[p,seuil]
            k=2
            while k+1<len(trajet):
                n=len(trajet)-1
                while n>k+1 and any(x in self.murs for x in points(trajet[k],trajet[n])):n-=1
                jalons.append(trajet[n])
                k=n
            self.couloirs[i]=jalons
            self.route(2.659,jalons)
        # Petites communications latérales. Un même angle de vue n'embrasse
        # jamais toutes les portes, la maison voisine masque la suivante.
        for i,(p,a) in self.seuils.items():
            for j,(q,b) in self.seuils.items():
                l=hypot(a[0]-b[0],a[1]-b[1])
                if j<=i or l>24.733 or l<2.1:continue
                if any(m in self.murs for m in points(a,b)): continue
                self.route(2.183,[a,b])

    def dalle(self,o,c,ton,points0):
        # UV en coordonnées de rue pour que les pavés restent alignés
        # de part et d'autre d'une intersection.
        points0=points0[::-1]
        a=[self.position(x) for x in points0]
        # Le passage au repère du monde en simple précision confond parfois
        # deux coins des intersections les plus fines. Une arête ne pave rien.
        if len({tuple(q) for q in a})<3:
            return
        uv=[(x*.353,z*.352) for x,z in points0]
        o.face(a,ton,GRÈS,uv,vent=18.)
        c.face(a,ton,PLEIN)

    def tracer(self,o,c,ton,teinte_base,limite_bord=.287):
        sommets=[]
        formes=[]
        cases={}
        def polygone(pts,etat):
            k=len(sommets)
            pts=list(pts)
            aire=sum(x*z1-x1*z for (x,z),(x1,z1) in zip(pts,pts[1:]+pts[:1]))
            if abs(aire)<.001: return
            if aire<0:pts.reverse()
            sommets.extend(V(q) for q in pts)
            formes.append(list(range(k,k+len(pts))))
            x,z=zip(*pts)
            for i in range(int(min(x)//5),int(max(x)//5)+1):
                for j in range(int(min(z)//5),int(max(z)//5)+1):
                    cases.setdefault((i,j),[]).append((etat,tuple(zip(pts,pts[1:]+pts[:1]))))
        for etat in (0,1):
            bord=limite_bord*(1-etat)
            carrefours={}
            for w,trajet in self.axiales:
                r=w*.5+bord
                for a,b in zip(trajet,trajet[1:]):
                    dx,dz=b[0]-a[0],b[1]-a[1]
                    l=hypot(dx,dz)
                    if l<.031:continue
                    ux,uz=dz*r/l,-dx*r/l
                    polygone([(a[0]+ux,a[1]+uz),(b[0]+ux,b[1]+uz),
                              (b[0]-ux,b[1]-uz),(a[0]-ux,a[1]-uz)],etat)
                    for q in (a,b):carrefours[q]=max(carrefours.get(q,0.),r)
            carrefours[(.0,.0)]=self.place+bord
            for (x,z),r in carrefours.items():
                n=max(12,ceil(r*3.481))
                polygone(((x+r*cos(j*tau/n),z+r*sin(j*tau/n)) for j in range(n)),etat)
        # Quand de nombreuses arêtes se recouvrent, les identifiants
        # propagés par la triangulation ne distinguent plus les trous.
        # Classer le centre de chaque triangle contraint dans les tronçons
        # convexes d'origine. Les places et les bifurcations restent soudées.
        bords=[(a,b) for face in formes for a,b in zip(face,face[1:]+face[:1])]
        v,_,tri,*_=delaunay_2d_cdt(sommets,bords,[],0,.002,False)
        aire_totale=.0
        for f in tri:
            if len(f)!=3: raise ValueError("Surface de rue non triangulaire")
            points0=[(v[i].x,v[i].y) for i in f]
            (a,b),(m,n),(e,h)=points0
            x,z=(a+m+e)/3.,(b+n+h)/3.
            for etat,segments in reversed(cases.get((int(x//5),int(z//5)),[])):
                if all((t-q)*(z-s)-(k-s)*(x-q)>=-.00001 for (q,s),(t,k) in segments):
                    self.dalle(o,c,ton if etat else teinte_base,points0)
                    aire_totale+=.5*abs((m-a)*(h-b)-(n-b)*(e-a))
                    break
        return aire_totale
