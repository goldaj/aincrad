"""Independent geometric rods for wicker work, no texture-only simulation.
Coordinates X,Y-up,Z in metres. Crossings alternate via explicit envelope.
Not a structural/physics solver; inspect joins, spacing and material in game.
"""
import math as _tr_math

def _tr_sub(a,b):return tuple(x-y for x,y in zip(a,b))
def _tr_add(a,b):return tuple(x+y for x,y in zip(a,b))
def _tr_mul(a,x):return tuple(v*x for v in a)
def _tr_norm(a):
    n=_tr_math.sqrt(sum(x*x for x in a))
    if n<1e-10:raise ValueError('zero direction')
    return _tr_mul(a,1/n)
def _tr_cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])

def tige_tressee(m,points,r,ton,mat,*,reference=(0,1,0),n=8,fermee=False):
    """Tube lissé, section métrique constante ; fermeture sans anneau doublé.

    La référence doit être transverse aux tangentes; en cas de tangence
    parallèle, le domaine est refusé (pas de normale arbitraire).
    """
    if not 6<=n<=32 or not _tr_math.isfinite(r) or r<=0 or len(points)<(3 if fermee else 2):raise ValueError('tige hors domaine')
    if any(not all(_tr_math.isfinite(c) for c in p) or len(p)!=3 for p in points):raise ValueError('coordonnees')
    count=len(points);rings=[];norms=[];lengths=[0.]
    for i,p in enumerate(points):
      prev=points[(i-1)%count] if fermee else points[max(0,i-1)];nxt=points[(i+1)%count] if fermee else points[min(i+1,count-1)]
      axis=_tr_norm(_tr_sub(nxt,prev));a=_tr_norm(_tr_cross(reference,axis));b=_tr_cross(axis,a)
      normals=[_tr_add(_tr_mul(a,_tr_math.cos(_tr_math.tau*j/n)),_tr_mul(b,_tr_math.sin(_tr_math.tau*j/n))) for j in range(n)]
      rings.append([_tr_add(p,_tr_mul(v,r)) for v in normals]);norms.append(normals)
      if i:lengths.append(lengths[-1]+_tr_math.dist(p,points[i-1]))
    end=count if fermee else count-1
    total=lengths[-1]+(_tr_math.dist(points[-1],points[0]) if fermee else 0)
    for i in range(end):
      k=(i+1)%count;s0=lengths[i];s1=lengths[k] if k else total
      for j in range(n):
        q=(j+1)%n;m.face([rings[i][j],rings[i][q],rings[k][q],rings[k][j]],ton,mat,
          uv=[(j/n,s0),((j+1)/n,s0),((j+1)/n,s1),(j/n,s1)],normales=[norms[i][j],norms[i][q],norms[k][q],norms[k][j]])
    if not fermee:
      m.face(list(reversed(rings[0])),ton,mat);m.face(rings[-1],ton,mat)
    return {'rings':count,'faces':end*n+(0 if fermee else 2),'length':total}

def profils_vannerie(profil,y):
    """Profil d'ellipse (hauteur, rayon x, rayon z), linéaire par tronçon."""
    if len(profil)<2 or any(len(p)!=3 or not all(_tr_math.isfinite(c) for c in p) or min(p[1:])<=0 for p in profil) or any(b[0]<=a[0] for a,b in zip(profil,profil[1:])):raise ValueError('profil elliptique hors domaine')
    if not profil[0][0]-1e-10<=y<=profil[-1][0]+1e-10:raise ValueError('hauteur hors profil')
    for a,b in zip(profil,profil[1:]):
      if y<=b[0]+1e-10:
        t=(y-a[0])/(b[0]-a[0]);return (a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t)
    return profil[-1][1:]

def trame_vannerie(profil,nb_montants,nb_rangs,r_montant,r_brins,*,amplitude=None,segments=4):
    """Génère les axes des montants et brins. Le sinus est échantillonné aux
    crossings exacts, alternance de parité entre rangs. Le déplacement
    au centre est radial sur la normale elliptique locale.
    """
    if not 8<=nb_montants<=64 or nb_montants%2 or not 3<=nb_rangs<=40 or not 4<=segments<=12:raise ValueError('rang/montant hors domaine')
    y0,y1=profil[0][0],profil[-1][0];profils_vannerie(profil,y0)
    amp=r_montant+r_brins if amplitude is None else amplitude
    pitch=(y1-y0)/(nb_rangs+1)
    if not (0<r_montant<=.05 and 0<r_brins<=.05 and r_montant+r_brins-1e-10<=amp<=2.0*(r_montant+r_brins) and pitch>=2.02*r_brins):raise ValueError('gabarit tressage incompatible')
    if min(min(p[1:]) for p in profil)<3*amp:raise ValueError('rayon trop court')
    stakes=[];rows=[];step=_tr_math.tau/nb_montants
    for k in range(nb_montants):
      a=step*k;stakes.append([(rx*_tr_math.cos(a),y,rz*_tr_math.sin(a)) for y,rx,rz in profil])
    for j in range(nb_rangs):
      y=y0+(j+1)*pitch;rx,rz=profils_vannerie(profil,y);pts=[]
      for k in range(nb_montants*segments):
        a=(k/(segments*nb_montants))*_tr_math.tau;c,s=_tr_math.cos(a),_tr_math.sin(a);v=_tr_norm((c/rx,0,s/rz));delta=amp*_tr_math.cos(_tr_math.pi*k/segments+j*_tr_math.pi)
        pts.append((rx*c+delta*v[0],y,rz*s+delta*v[2]))
      rows.append(pts)
    return {'montants':stakes,'rangs':rows,'pitch':pitch,'amplitude':amp,'segments':segments}

def poser_vannerie(m,profil,nb_montants,nb_rangs,r_montant,r_brins,palette,mat,*,segments=4):
    q=trame_vannerie(profil,nb_montants,nb_rangs,r_montant,r_brins,segments=segments);tot=0
    for i,s in enumerate(q['montants']):
      a=_tr_math.tau*i/nb_montants;tot+=tige_tressee(m,s,r_montant,palette[i%len(palette)],mat,reference=(_tr_math.cos(a),0,_tr_math.sin(a)),n=8)['faces']
    for j,s in enumerate(q['rangs']):tot+=tige_tressee(m,s,r_brins,palette[(j+1)%len(palette)],mat,n=8,fermee=True)['faces']
    for y,rx,rz in (profil[0],profil[-1]):
      s=[(rx*_tr_math.cos(_tr_math.tau*i/64),y,rz*_tr_math.sin(_tr_math.tau*i/64)) for i in range(64)];tot+=tige_tressee(m,s,1.7*max(r_montant,r_brins),palette[0],mat,n=10,fermee=True)['faces']
    return tot
