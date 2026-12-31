"""Tesselles métriques: plans convexes, joints distincts, relief et chanfreins.

Primitives génériques pour Lot natif; aucun motif historique ou canonique
repris. L'auteur détermine dessin, palette, mortier, contexte et finition.
"""
import math as _mos_math
import random as _mos_random


def aire_tesselle(p):
    return .5*sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(p,p[1:]+p[:1]))


def _mos_cross(a,b):return a[0]*b[1]-a[1]*b[0]


def _mos_sub(a,b):return (a[0]-b[0],a[1]-b[1])


def _mos_convexe(p):
    return len(p)>=3 and aire_tesselle(p)>1e-10 and all(_mos_cross(_mos_sub(b,a),_mos_sub(c,b))>1e-12 for a,b,c in zip(p,p[1:]+p[:1],p[2:]+p[:2]))


def retrait_polygone(p,d):
    """Retrait parallèle métrique des arêtes convexes (orientation x,z positive)."""
    if not _mos_convexe(p) or not _mos_math.isfinite(d) or d<0:raise ValueError("Polygone convexe et retrait positif requis")
    if d==0:return list(p)
    lines=[]
    for a,b in zip(p,p[1:]+p[:1]):
        u,v=_mos_sub(b,a);L=_mos_math.hypot(u,v)
        n=(-v/L,u/L);lines.append((n[0],n[1],n[0]*a[0]+n[1]*a[1]+d))
    r=[]
    for a,b in zip(lines[-1:]+lines[:-1],lines):
        i,j,k=a;u,v,w=b;D=i*v-j*u
        if abs(D)<1e-10:raise ValueError("Arêtes quasi parallèles")
        r.append(((k*v-j*w)/D,(i*w-k*u)/D))
    if not _mos_convexe(r) or any(i*x+j*z<k-1e-10 for x,z in r for i,j,k in lines):raise ValueError("Retrait trop grand pour cette tesselle")
    return r


def poser_tesselle(m,p,y,e,biseau,ton,mat,*,uv_scale=(2.7,2.7)):
    """Bloc fermé à relief réel; le dessus et le chanfrein ne sont pas peints."""
    if not 0<biseau<e or not _mos_math.isfinite(y) or any(x<=0 for x in uv_scale):raise ValueError("Profondeur/biseau hors domaine")
    top=retrait_polygone(p,biseau)
    lo=[(x,y,z) for x,z in p];mi=[(x,y+e-biseau,z) for x,z in p];hi=[(x,y+e,z) for x,z in top]
    for a,b in ((lo,mi),(mi,hi)):
        for i in range(len(p)):
            j=(i+1)%len(p);m.face([a[i],b[i],b[j],a[j]],ton,mat)
    m.face(lo,ton,mat);t=list(reversed(hi));m.face(t,ton,mat,uv=[(x/uv_scale[0],z/uv_scale[1]) for x,yy,z in t])
    return {'top_area':aire_tesselle(top),'foot_area':aire_tesselle(p),'height':y+e}


def trame_briques(w,l,nx,nz,joint,*,decalage=True,graine=0,irr=.0):
    """Rectangles tronqués aux bords, rangées décalées, joints sans recouvrement.

    Retourne les polygones + indices sémantiques. `irr` retranche un faible
    angle, jamais n'ajoute de matière hors cellule. Les variantes visuelles
    nécessitent une palette/dessin auteur, pas un simple aléa de couleur.
    """
    if min(w,l,joint)<=0 or not 1<=nx<=80 or not 1<=nz<=80 or not 0<=irr<=.22:raise ValueError("Trame hors domaine")
    dx=w/nx;dz=l/nz
    if joint>=min(dx,dz)*.20:raise ValueError("Joint trop large")
    rng=_mos_random.Random(graine);rows=[]
    for j in range(nz):
        z0=-l/2+j*dz+joint/2;z1=z0+dz-joint;shift=dx*.5 if decalage and j%2 else 0.
        for i in range(-1,nx+1):
            a=max(-w/2,-w/2+i*dx+shift)+joint/2;b=min(w/2,-w/2+(i+1)*dx+shift)-joint/2
            if b<=a:continue
            p=[(a,z0),(b,z0),(b,z1),(a,z1)]
            if irr>0:
                x=min(b-a,z1-z0)*irr*rng.uniform(.25,1.);p=[(a+x,z0),(b,z0),(b,z1),(a,z1),(a,z0+x)]
            rows.append({'p':p,'col':i,'row':j,'edge':a<-w/2+joint or b>w/2-joint})
    return rows


def trame_rayonnante(rayons,secteurs,joint,*,decalage=True):
    """Anneaux de trapèzes tessellés autour d'une rosace, vrais interstices.

    Le rayon intérieur est corrigé du creux de la corde polygonale afin
    d'éviter le chevauchement avec l'anneau précédent malgré secteurs distincts.
    Le motif de couleurs et l'ornement central appartiennent au concepteur.
    """
    if len(rayons)!=len(secteurs)+1 or len(secteurs)<1 or len(secteurs)>25 or joint<=0 or rayons[0]<=0 or any(b<=a for a,b in zip(rayons,rayons[1:])):raise ValueError("Rayons croissants requis")
    rows=[]
    for j,(r0,r1,n) in enumerate(zip(rayons,rayons[1:],secteurs)):
        if not 6<=n<=256:raise ValueError("Secteurs hors domaine")
        pas=_mos_math.tau/n;ra=(r0+joint/2)/_mos_math.cos(pas/2);rb=r1-joint/2
        if ra>=rb:raise ValueError("Anneau trop mince")
        da=joint/(2*ra)
        if da>=pas*.20:raise ValueError("Joint angulaire trop grand")
        for i in range(n):
            a=(i+.5*(j%2 if decalage else 0))*pas+da;b=a+pas-2*da
            p=[(ra*_mos_math.cos(a),ra*_mos_math.sin(a)),(rb*_mos_math.cos(a),rb*_mos_math.sin(a)),(rb*_mos_math.cos(b),rb*_mos_math.sin(b)),(ra*_mos_math.cos(b),ra*_mos_math.sin(b))]
            assert _mos_convexe(p);rows.append({'p':p,'ring':j,'sector':i,'sectors':n})
    return rows
