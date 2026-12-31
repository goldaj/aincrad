"""Primitives paramétriques de détail artisanal, sans dépendance moteur/Blender.

Coordonnées locales x,y,z (y vertical). Le lot appelant choisit matière et
palette. Dimensions métriques, surfaces et contours vrais, pas de texture
externe ni de promesse de qualité. Les séries finies restent spécifiques.
"""
import math as _fin_math
import random as _fin_random


def _positif(*v):
    if any(not _fin_math.isfinite(x) or x <= 0 for x in v):raise ValueError("Dimensions positives et finies requises")


def contour_galbe(w, l, *, poire=.0, taille=.0, n=64, exposant=2.):
    """Contour fermé CCW en x,z; poire asymétrique et taille resserrée.

    w/l sont les dimensions maximales nominales après normalisation. On
    normalise par axes pour que le modèle respecte son propre gabarit.
    """
    _positif(w,l)
    if n<24 or n>256 or n%4 or not -.45<=poire<=.45 or not 0<=taille<=.40 or not 2.<=exposant<=6.:
        raise ValueError("Contour hors domaine")
    raw=[]
    for i in range(n):
        a=i*_fin_math.tau/n;sv=_fin_math.sin(a);cv=_fin_math.cos(a)
        z=_fin_math.copysign(abs(sv)**(2/exposant),sv);x=_fin_math.copysign(abs(cv)**(2/exposant),cv)
        facteur=1+poire*z-taille*_fin_math.exp(-((z-.16)/.27)**2)
        raw.append((x*facteur,z))
    wx=max(abs(x) for x,z in raw);lz=max(abs(z) for x,z in raw)
    return [(x*w/(2*wx),z*l/(2*lz)) for x,z in raw]


def coquille_galbee(m, contour, niveaux, couleur, matiere, *, bandes=None, uv_scale=None, lisser=False):
    """Enveloppe entre anneaux (y, échelle x, échelle z), pas de capuchon.

    Retourne les anneaux exacts pour la table, le dos et les filets; pas de
    centre dégénéré. `bandes` assigne les teintes alternées par segment.
    """
    n=len(contour)
    if n<24 or len(niveaux)<2 or any(b[0]<=a[0] for a,b in zip(niveaux,niveaux[1:])):raise ValueError("Anneaux croissants requis")
    for y,sx,sz in niveaux:_positif(sx,sz)
    rings=[[(x*sx,y,z*sz) for x,z in contour] for y,sx,sz in niveaux]
    normals=None
    if lisser:
        normals=[]
        for j,r in enumerate(rings):
            ligne=[]
            for i in range(n):
                u=[a-b for a,b in zip(rings[min(j+1,len(rings)-1)][i],rings[max(0,j-1)][i])]
                v=[a-b for a,b in zip(r[(i+1)%n],r[(i-1)%n])]
                q=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]);d=_fin_math.hypot(*q);_positif(d)
                ligne.append(tuple(x/d for x in q))
            normals.append(ligne)
    arc=[0.]
    for a,b in zip(contour,contour[1:]+contour[:1]):arc.append(arc[-1]+_fin_math.dist(a,b))
    if uv_scale:_positif(*uv_scale)
    for j,(bas,haut) in enumerate(zip(rings,rings[1:])):
        for i in range(n):
            c=bandes(i,j) if bandes else couleur;k=(i+1)%n
            kw={}
            if normals:kw['normales']=[normals[j][i],normals[j+1][i],normals[j+1][k],normals[j][k]]
            if uv_scale:
                u0,u1=arc[i]/uv_scale[0],arc[i+1]/uv_scale[0];v0,v1=bas[i][1]/uv_scale[1],haut[i][1]/uv_scale[1]
                kw['uv']=[(u0,v0),(u0,v1),(u1,v1),(u1,v0)]
            m.face([bas[i],haut[i],haut[k],bas[k]],c,matiere,**kw)
    return rings


def table_ajouree(m, anneau, centre, rayon, couleur, matiere, *, segments_intermediaires=2, bande=None, uv_scale=None):
    """Ferme une table annulaire autour d'un véritable orifice circulaire.

    Centre x,z. L'orifice n'est pas dessiné sur un capuchon opaque; les
    segments rayonnants assurent une ouverture topologique explicite.
    Aucun rendu n'est déduit de cette propriété.
    """
    _positif(rayon)
    if not 1<=segments_intermediaires<=8 or len(anneau)<24:raise ValueError("Segmentation hors domaine")
    n=len(anneau);y=anneau[0][1];cx,cz=centre;inner=[]
    for x,yy,z in anneau:
        if abs(yy-y)>1e-8:raise ValueError("Table plane requise")
        dx,dz=x-cx,z-cz;d=_fin_math.hypot(dx,dz)
        if d<rayon*1.25:raise ValueError("Orifice trop proche de l'enveloppe")
        inner.append((cx+rayon*dx/d,y,cz+rayon*dz/d))
    if uv_scale:_positif(*uv_scale)
    rows=[[(a[0]+(b[0]-a[0])*j/segments_intermediaires,y,a[2]+(b[2]-a[2])*j/segments_intermediaires) for a,b in zip(inner,anneau)] for j in range(segments_intermediaires+1)]
    for j,(a,b) in enumerate(zip(rows,rows[1:])):
        for i in range(n):
            k=(i+1)%n;pts=[a[i],a[k],b[k],b[i]]
            kw={"uv":[(x/uv_scale[0],z/uv_scale[1]) for x,y,z in pts]} if uv_scale else {}
            m.face(pts,bande(i,j) if bande else couleur,matiere,**kw)
    return inner


def fermer_dos(m, anneau, couleur, matiere, *, uv_scale=None):
    if len(anneau)<24:raise ValueError("Contour insuffisant")
    c=tuple(sum(v[i] for v in anneau)/len(anneau) for i in range(3))
    if uv_scale:_positif(*uv_scale)
    for a,b in zip(anneau,anneau[1:]+anneau[:1]):
        pts=[c,a,b];kw={"uv":[(x/uv_scale[0],z/uv_scale[1]) for x,y,z in pts]} if uv_scale else {}
        m.face(pts,couleur,matiere,**kw)


def filet_surface(m, anneau, rayon, couleur, matiere, *, hauteur=.0015, segments=8):
    _positif(rayon)
    if not 6<=segments<=20:raise ValueError("Segments hors domaine")
    pts=[(x,y+hauteur,z) for x,y,z in anneau]
    m.courbe(pts+pts[:1],rayon,couleur,matiere,segments)


def chevilles_joint(m, positions, rayon, profondeur, couleur, matiere, *, segments=12):
    """Fixations visibles normalisées, têtes affleurantes au plan y."""
    _positif(rayon,profondeur)
    if not 8<=segments<=32:raise ValueError("Segments hors domaine")
    for x,y,z in positions:m.fut((x,y-profondeur,z),(x,y+.001,z),rayon,rayon*.99,couleur,matiere,segments)


def patine_zone(m, centre, w,l, couleur,matiere, *, graine=0,n=24, hauteur=.0015, angle=0):
    """Fines ellipses allongées et dispersées dans un seul secteur d'usure.

    Pas un changement de texture à l'aveugle : l'appelant doit donner une
    zone plane et des valeurs de matière/teinte proches. Micro-relief <3mm,
    pas d'intersection avec les objets posés vérifiée par cette primitive.
    """
    _positif(w,l,hauteur)
    if not 0<n<=128 or hauteur>.003:raise ValueError("Patine hors domaine")
    rng=_fin_random.Random(graine);cx,cy,cz=centre;c,s=_fin_math.cos(angle),_fin_math.sin(angle)
    for _ in range(n):
        x=rng.uniform(-w*.38,w*.38);z=rng.uniform(-l*.38,l*.38)
        dx=rng.uniform(.012,.065)*w;dz=rng.uniform(.004,.012)*l
        pts=[]
        for i in range(8):
            a=i*_fin_math.tau/8;u=x+dx*_fin_math.cos(a);v=z+dz*_fin_math.sin(a)
            pts.append((cx+c*u-s*v,cy+hauteur,cz+s*u+c*v))
        m.face(list(reversed(pts)),couleur,matiere)


def couture(m, a,b, couleur,matiere, *, intervalle=.035, longueur=.018, rayon=.0025, relief=.002):
    """Points discontinus et alignés sur une surface textile plane; y constant."""
    _positif(intervalle,longueur,rayon,relief)
    if longueur>=intervalle or abs(a[1]-b[1])>1e-8:raise ValueError("Couture plane espacée requise")
    d=_fin_math.hypot(b[0]-a[0],b[2]-a[2]);_positif(d)
    n=int(d/intervalle)
    if n>300:raise ValueError("Trop de points de couture")
    ux=(b[0]-a[0])/d;uz=(b[2]-a[2])/d
    for i in range(n):
        t=(i+.5)*intervalle;pa=(a[0]+ux*(t-longueur/2),a[1]+relief,a[2]+uz*(t-longueur/2));pb=(a[0]+ux*(t+longueur/2),a[1]+relief,a[2]+uz*(t+longueur/2))
        m.courbe([pa,pb],rayon,couleur,matiere,6)


def textile_drape(m, centre, w,l, couleur,matiere, *, largeur_support, longueur_support, amplitude=.012, chute=.10, nx=24,nz=24,ep=.012, graine=0):
    """Nappe/couverture à grille vraie et épaisseur. Chute seulement hors support.

    Pas une simulation physique: l'auteur fournit l'emprise du support et
    vérifie contacts et tenue. UV métriques continues; retourne bords pour
    couture ou passepoil. Variations de plis déterministes.
    """
    _positif(w,l,largeur_support,longueur_support,amplitude,chute,ep)
    if largeur_support>w or longueur_support>l or not 8<=nx<=64 or not 8<=nz<=64 or ep>.05 or amplitude>.06 or chute>.40:
        raise ValueError("Drapé hors domaine")
    rng=_fin_random.Random(graine);phase=rng.uniform(0.,_fin_math.tau);cx,cy,cz=centre
    def pt(i,j,bas=0):
        x=w*(i/nx-.5);z=l*(j/nz-.5)
        px=max(0.,abs(x)-largeur_support/2);pz=max(0.,abs(z)-longueur_support/2)
        tx=px/max((w-largeur_support)/2,.00001);tz=pz/max((l-longueur_support)/2,.00001)
        fold=amplitude*(_fin_math.sin(x*16+z*2+phase)+.35*_fin_math.sin(z*12+x*5+phase))
        height=cy+fold-chute*max(tx,tz)**1.35-bas
        return (cx+x,height,cz+z)
    for i in range(nx):
        for j in range(nz):
            idx=[(i,j),(i,j+1),(i+1,j+1),(i+1,j)];pts=[pt(a,b) for a,b in idx];uv=[((a/nx-.5)*w/1.3,(b/nz-.5)*l/1.3) for a,b in idx]
            m.face(pts,couleur,matiere,uv=uv);m.face([pt(a,b,ep) for a,b in reversed(idx)],couleur,matiere,uv=list(reversed(uv)))
    bords=[[(i,0) for i in range(nx+1)],[(nx,j) for j in range(nz+1)],[(i,nz) for i in range(nx,-1,-1)],[(0,j) for j in range(nz,-1,-1)]]
    for bord in bords:
        for (i,j),(a,b) in zip(bord,bord[1:]):m.face([pt(i,j),pt(a,b),pt(a,b,ep),pt(i,j,ep)],couleur,matiere)
    return [[pt(i,j) for i,j in bord] for bord in bords]


def revolution_ouverte(m, profil, centre, couleur,matiere, *, n=48, bande=None):
    """Profil de tour complet extérieur/rim/intérieur; creux réel et fond fermé.

    `profil`: (hauteur, rayon), commence et finit au rayon zéro, au moins
    deux anneaux positifs entre; profil sans auto-intersection à la charge de
    l'auteur. Les centres produisent triangles, jamais quads dégénérés.
    Normales aux sommets des anneaux par pente radiale, caps orientés.
    """
    if n<24 or n>128 or n%4 or len(profil)<5 or profil[0][1]!=0 or profil[-1][1]!=0 or any(r<=0 for y,r in profil[1:-1]):raise ValueError("Profil ouvert hors domaine")
    if any(not _fin_math.isfinite(y) or not _fin_math.isfinite(r) for y,r in profil) or any(a==b for a,b in zip(profil,profil[1:])):raise ValueError("Profil invalide")
    cx,cy,cz=centre;rings=[[(cx+r*_fin_math.cos(i*_fin_math.tau/n),cy+y,cz+r*_fin_math.sin(i*_fin_math.tau/n)) for i in range(n)] for y,r in profil]
    normals=[]
    for j,(y,r) in enumerate(profil):
        if r==0:normals.append([(0.,-1. if j==0 else 1.,0.)]*n);continue
        ya,ra=profil[j-1];yb,rb=profil[j+1];dy,dr=yb-ya,rb-ra;d=_fin_math.hypot(dy,dr);_positif(d)
        normals.append([(dy*_fin_math.cos(i*_fin_math.tau/n)/d,-dr/d,dy*_fin_math.sin(i*_fin_math.tau/n)/d) for i in range(n)])
    for j,(a,b) in enumerate(zip(rings,rings[1:])):
        c=bande(j) if bande else couleur
        for i in range(n):
            k=(i+1)%n
            if profil[j][1]==0:pts=[a[i],b[i],b[k]];ns=[normals[j][i],normals[j+1][i],normals[j+1][k]]
            elif profil[j+1][1]==0:pts=[a[i],b[i],a[k]];ns=[normals[j][i],normals[j+1][i],normals[j][k]]
            else:pts=[a[i],b[i],b[k],a[k]];ns=[normals[j][i],normals[j+1][i],normals[j+1][k],normals[j][k]]
            m.face(pts,c,matiere,normales=ns)
