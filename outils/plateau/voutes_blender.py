"""Galeries continues et carrefours creusés. Les axes et sections sont métriques.

Coordonnées Godot XYZ. L'axe d'une section est la tangente horizontale.
Les joints des coudes, la portée du plancher et le profil de chaque ouverture
sont partagés par le volume visible, le contact et la salle de jonction.
"""
from dataclasses import dataclass
from itertools import pairwise
from fabrique_blender import *


@dataclass
class Coupe:
    i:int
    s:float
    p:V
    u:V
    v:V
    r:float
    h:float
    forme:int
    sens:int=1

    @property
    def angle(self):
        return atan2(self.u.z,self.u.x)

    def vers(self,orientation):
        return Coupe(self.i,self.s,self.p,self.u*orientation,self.v*orientation,
                     self.r,self.h,self.forme,self.sens*orientation)

    def point(self,x,y=0.,z=0.):
        return self.p+self.u*x+Y*y+self.v*z

    def voute(self):
        resultat=[]
        for i,(x,y) in enumerate(profil(self.forme,self.r,self.h)):
            if self.forme==2 and 2<i<14:
                y+=.192*sin(.392*self.s+i*2.519)
            resultat.append(self.point(x*self.sens,y))
        return resultat if self.sens==1 else resultat[::-1]


def plat(v):
    return V((v.x,0.,v.z))


def profil(forme,r,h):
    """Section ouverte. Le radier est joint en deux bandes indépendantes."""
    P=[(-r,0.),(-r,1.141)]
    naissance=min(4.682,h*.734)
    # Trois dessins de voûte, dont le dernier s'élargit en grotte naturelle.
    for j in range(13):
        t=pi*j/12.
        x,z=-cos(t),sin(t)
        if forme==1:
            z=(1.-abs(x)**1.353)**.56
        elif forme==2:
            z*=1.-.094*sin(t*4.82)**2
        P.append((r*x,naissance+(h-naissance)*z))
    P.extend(((r,1.141),(r,0.)))
    return P


def coupes(ligne,section,forme,*,axes=None):
    """La bissectrice porte le joint, aux deux bords comme au sommet."""
    points=[point(*p) for p in ligne]
    axes=axes or {}
    v=[plat(b-a).normalized() for a,b in pairwise(points)]
    resultat=[]
    s=0.
    for i,p in enumerate(points):
        if i:
            s+=plat(p-points[i-1]).length
        a,b=v[max(i-1,0)],v[min(i,len(v)-1)]
        t=(a+b).normalized()
        if t.dot(b)<.667:
            raise ValueError(f"{i} · coude à traiter par une salle")
        u=Y.cross(t)/t.dot(b)
        if i in axes:
            j=axes[i]
            t=plat(points[max(i,j)]-points[min(i,j)]).normalized()
            u=Y.cross(t)
        r,h=section(s)
        resultat.append(Coupe(i,s,p,u,t,r,h,forme))
    return resultat


def entre(a,b,t):
    v=a.v.lerp(b.v,t).normalized()
    return Coupe(a.i,a.s+(b.s-a.s)*t,a.p.lerp(b.p,t),a.u.lerp(b.u,t),v,
                 a.r+(b.r-a.r)*t,a.h+(b.h-a.h)*t,a.forme)


def nappe(o,c,coords,ton,mat=GRÈS):
    """Le moteur et l'image triangulent le même joint dans le même sens."""
    if len(coords)==4:
        a,b,d,e=coords
        triangles=([a,b,d],[d,e,a])
    else:
        triangles=(coords,)
    for tri in triangles:
        o.face(tri,ton,mat)
        if c:
            c.face(tri,ton,PLEIN)


def sol(o,c,pts,ton,mat=GRÈS):
    if (pts[1]-pts[0]).cross(pts[-1]-pts[0]).y<0:
        pts=pts[::-1]
    nappe(o,c,pts,ton,mat)


def parois(o,c,a,b,pierre,sol0,clef,hasard):
    """Deux bandes pour l'appui et seize pour les murs et le plafond."""
    A,B=a.voute(),b.voute()
    for i,(l,r) in enumerate(pairwise(A)):
        k=.506 if i in (0,15) else .947 if i in (1,14) else .825
        teinte=melange(pierre,k*hasard.uniform(.864,1.132))
        if i in (7,8):
            teinte=clef
        mat=ROC if a.forme==2 else BLOC
        nappe(o,c,[l,r,B[i+1],B[i]],teinte,mat)
    for k in (0,-1):
        sol(o,c,[a.p,A[k],B[k],b.p],sol0)


def fil(o,a,b,x0,x1,y,largeur,ton,mat=LAITON):
    """Un listel qui suit la pente, les coudes et les variations de largeur."""
    l=largeur*.5
    sol(o,None,[a.point(x0-l,y),a.point(x0+l,y),b.point(x1+l,y),b.point(x1-l,y)],ton,mat)


def bande(o,a,b,x0,x1,y,w,h,ton,mat=GRÈS):
    """Corniche en saillie construite sur les mêmes bissectrices que l'intrados."""
    def cercle(t,x):
        return [t.point(x+sx*w*.5,y+sy*h*.5) for sx,sy in ((-1,-1),(1,-1),(1,1),(-1,1))]
    A,B=cercle(a,x0),cercle(b,x1)
    for j in range(4):
        k=(j+1)%4
        nappe(o,None,[A[j],A[k],B[k],B[j]],ton,mat)


def bords(o,c,a,b,ton):
    """Épaisseur de la voûte à l'aplomb d'une porte ouverte."""
    A,B=a.voute(),b.voute()
    for i in range(len(A)-1):
        nappe(o,c,[A[i],A[i+1],B[i+1],B[i]],ton,BLOC)


def portee(coupes,debut,fin,maximum=182.):
    """Découper un axe en lots libérables, sans dupliquer de tronçon."""
    i=debut
    while i<fin:
        j=i+1
        while j<fin and coupes[j+1].s-coupes[i].s<=maximum:
            j+=1
        yield i,j
        i=j

def salle(o,c,p,entrees,rayon,hauteur,roche,plancher,graine,*,jours=0.):
    """Bifurcation commune à plusieurs galeries ou chambre en impasse.

    Chaque entrée est une coupe dont la normale regarde la galerie depuis
    la salle. Les cordes d'ouverture remplacent les pans d'une enceinte
    polygonale. Les pans restants et leur calotte partagent le même sommet.
    """
    r=Random(graine)
    def angle(t):
        return atan2(t.z-p.z,t.x-p.x)
    def rive(t):
        return point(t.x,p.y,t.z)
    def boucle(porte):
        if abs(porte.p.y-p.y)>.0005:
            raise ValueError("La bifurcation exige un palier commun")
        t=porte.voute()
        return list(zip(map(rive,t[2:-2][::-1]),t[2:-2][::-1]))
    portes=sorted((boucle(t) for t in entrees),key=lambda q:angle(q[0][0]))
    lignes=[]
    for A,B in pairwise(portes+[portes[0]]):
        lignes.extend(A)
        a,b=A[-1],B[0]
        u,v=angle(a[0]),angle(b[0])
        arc=(v-u)%tau
        if arc<.064:
            raise ValueError("Deux ouvertures trop proches")
        n=max(3,ceil(rayon*arc/3.615))
        dernier=a
        for i in range(1,n+1):
            t=u+arc*i/n
            if i==n:
                suivant=b
            else:
                x=p+radial(t)*rayon*r.uniform(.913,.996)
                suivant=x,x+Y*hauteur*r.uniform(.369,.521)
                lignes.append(suivant)
            x,l=dernier
            y,h=suivant
            ton=melange(roche,r.uniform(.812,1.173))
            nappe(o,c,[x,y,h,l],ton,ROC)
            dernier=suivant
    # Une seule spirale de contours, ordonnée autour du centre.
    somme=sum((angle(b[0])-angle(a[0]))%tau for a,b in pairwise(lignes+[lignes[0]]))
    if abs(somme-tau)>.001:
        raise ValueError("Ouvertures en recouvrement")
    anneaux=[]
    for q,t in lignes:
        d=plat(q-p).normalized()
        a=p+(q-p)*.764+Y*(hauteur*r.uniform(.676,.742))
        b=p+(q-p)*.42+Y*(hauteur*r.uniform(.893,.959))
        bout=p+Y*hauteur
        anneaux.append((q,t,a,b,bout+d*jours))
    for k,(A,B) in enumerate(pairwise(anneaux+[anneaux[0]])):
        sol(o,c,[p,A[0],B[0]],plancher)
        for i in (1,2,3):
            pts=[A[i],B[i],B[i+1]]
            if i<3 or jours:
                pts.append(A[i+1])
            nappe(o,c,pts,melange(roche,r.uniform(.658,1.043)),ROC)
    return [t[-1] for t in anneaux] if jours else []
