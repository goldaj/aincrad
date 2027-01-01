"""Planter une terrasse sur un versant du relief de jeu, sans modifier ce relief.

Le front suit une courbe de niveau. L'arrière et les extrémités rentrent
dans la pente. La première étape se vérifie sans Blender ni fichier de scène.
"""
from dataclasses import dataclass
from math import ceil, hypot, isfinite


@dataclass(frozen=True)
class Coupe:
    x: float
    z: float
    pied: float
    profondeur: float


def profil(t, origine, axe, longueur, cote, largeur, *, pas=1.96, fruit=.153, portee=60.):
    """En mètres. La droite de l'axe, vue en plan (x est, z sud), monte."""
    taille=hypot(*axe)
    if not (taille>0 and pas>0 and longueur>=pas*2 and largeur>.41 and 0<=fruit<.5):
        raise ValueError("Dimensions du mur ou axe invalide")
    dx,dz=(a/taille for a in axe)
    nx,nz=-dz,dx
    n=ceil(longueur/pas)
    sections=[]
    for i in range(n+1):
        s=longueur*i/n
        x,z=origine[0]+s*dx,origine[1]+s*dz
        rencontre=t.rive(x,z,nx,nz,portee,cote)
        if (not rencontre or rencontre[2]>=portee or rencontre[2]<=largeur+.53
                or t.hauteur(x,z)>=cote):
            raise ValueError(f"Talus sans assise à {s:.2f} m · niveau {cote}")
        # Dernier rang en sifflet. La rive masquée dépasse la pente
        # pour absorber les variations entre les coupes d'une même dalle.
        l=largeur*min(1.,.026+min(i,n-i)*.54)
        x,z=rencontre[0]-nx*l,rencontre[1]-nz*l
        # Le pied s'avance vers l'aval. Relever son sol plutôt que celui
        # à la verticale de la tablette, surtout dans les parties raides.
        h=cote
        for _ in range(6):
            avance=(cote-h)*fruit
            h=t.hauteur(x-avance*nx,z-avance*nz)-.37
        if not isfinite(h) or h>cote:
            raise ValueError(f"Le terrain recouvre le mur à {s:.2f} m")
        sections.append(Coupe(x,z,h,l+1.037))
    return sections


def monter(o,c,r,coupes,axe,cote,moellons,dalle,terre,*,fruit=.153):
    """Conserver les lits sur toute la portée, décaler les joints par rang."""
    from fabrique_blender import point, Y, GRÈS, BLOC, MOUSSE, PLEIN, equerre, melange
    u=point(axe[0],0.,axe[1]).normalized()
    v=u.cross(Y)
    points=[point(t.x,cote,t.z) for t in coupes]
    def sol(i):
        h=cote-coupes[i].pied
        return points[i]-(Y+v*fruit)*h
    def fond(i):
        return points[i]+v*coupes[i].profondeur
    for j in range(len(points)-1):
        k=j+1
        a,b=points[j:k+1]
        q,t=sol(j),sol(k)
        assise=[a,fond(j),fond(k),b]
        face=[q,a,b,t]
        c.face(assise,terre,PLEIN)
        c.face(face,dalle,PLEIN)
        o.face(assise,terre,MOUSSE)
        o.face(face,"584a48",BLOC)
        direction=(b-a).normalized()
        axes=equerre(direction)
        longueur=(b-a).length
        h=max(cote-q.y,cote-t.y)
        # Le parement a du fruit. Seul le contact continu porte le marcheur.
        for i in range(ceil(h/.346)):
            y=-.181-i*.346
            r0=.0
            while r0<longueur-.01:
                reste=longueur-r0
                w=r.uniform(.562,1.314)
                if i%2==0 and r0==0:w*=.6
                if reste<w+.358:w=reste
                m=a.lerp(b,(r0+w*.5)/longueur)
                if m.y+y+.16>q.lerp(t,(r0+w*.5)/longueur).y:
                    profondeur=r.uniform(.336,.556)
                    e=m+Y*y+v*(y*fruit+profondeur*.5-.169)
                    o.bloc(e,(w+.026,.327,profondeur),r.choice(moellons),GRÈS,axes)
                r0+=w
        nb=ceil(longueur/1.197)
        for i in range(nb):
            m=a.lerp(b,(i+.5)/nb)
            o.bloc(m+Y*.018+v*.061,(longueur/nb+.023,.151,.588),
                   melange(dalle,r.uniform(.81,1.052)),GRÈS,axes)
    for i in (0,-1):
        rive=[sol(i),fond(i)-Y*(cote-coupes[i].pied),fond(i),points[i]]
        if i==-1:rive.reverse()
        o.face(rive,dalle,BLOC)
        c.face(rive,dalle,PLEIN)
    return points
