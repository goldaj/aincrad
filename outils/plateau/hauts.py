"""Passer des silhouettes d’Horunka à quatre boisements visitables en hauteur.

Conserver les clochetons, les arcades et le contour exact des modèles du village.
Espacer les pieds sur le relief triangulé réel, y compris au pied des constructions.
"""
from __future__ import annotations

from collections import defaultdict
import json
import math
import random
import zlib

import numpy as np

from terrain import MONDE
from surfaces import surfaces


# Repères locaux du tirage d’Horunka (graine 5098, sujets 1, 5, 9 et 11).
# Origine et axes x, y et z des quatre transforms de panorama.hauteurs.
# Contrôlés à l'ouverture contre les poses réelles du jeu, en mètres.
POSES = {
    1: ([324.708099, 64.7, -895.988464], [-.549591482,-.504445374,.394,.588318586,-.640971005]),
    5: ([775.994873, 62.5, 822.741577], [.488714218,.314196378,.356,-.339997590,.528846502]),
    9: ([-994.975708, 65., 423.086853], [-.758906484,-.320993781,.418,.338120610,-.799398422]),
    11: ([-1053.502563, 66.6, -900.900452], [.159638420,-.490684777,.327,.469372064,.152704582]),
}

# Origines et directions choisies dans les coordonnées locales de chaque jardin.
# Le chemin continue au-delà du premier regard et finit sur le bord opposé.
LIEUX = {
    1: ("Hetres", "Arches des hêtres", ("Hetre","Hetre","Charme","Erable"),
        ("Fougere","Fougere","Digitale","Anemone"),
        [(-3.,12.), (-5.,4.), (-6.,-7.), (-4.,-16.), (1.,-20.), (9.,-21.), (15.,-15.),
         (25.,-9.), (39.,-3.), (54.,-1.)]),
    5: ("Erables", "Flèche des érables", ("Erable","Erable","Erable","Chene"),
        ("Pavot","Pavot","Trefle","Aster"),
        [(-3.,3.), (3.,1.), (9.,-1.), (16.,-4.), (20.,-2.), (23.,6.),
         (21.,18.), (15.,28.), (8.,36.), (3.,45.)]),
    9: ("Cloches", "Campanile des vents", ("Chene","Chene","Charme","Hetre"),
        ("Bruyere","Aster","Anemone","Bruyere"),
        [(-6.,-5.), (2.,-7.), (6.,-11.), (14.,-10.), (21.,-9.), (32.,-16.),
         (42.,-29.), (41.,-46.), (34.,-60.)]),
    11: ("Brumes", "Tour des brumes", ("Charme","Charme","Charme","Hetre"),
         ("Anemone","Trefle","Fougere","Anemone"),
         [(3.,-4.), (1.,2.), (-6.,4.), (-14.,0.), (-21.,-7.), (-26.,-16.),
          (-27.,-26.), (-21.,-33.)]),
}
HAUTEURS = {"Trefle":.22, "Anemone":.36, "Pavot":.54, "Bruyere":.76,
            "Aster":.61, "Fougere":.69, "Digitale":1.29}
GRAINE = 86041
PAS = .25
COTE = 800
BASE = 56.
ECHELLE = 3200.


def arr(*valeurs):
    return [round(float(x), 4) for x in valeurs]


def transfo(i):
    x,z,y,u,v = POSES[i][1]
    return np.array([[x,0.,z], [0.,y,0.], [u,0.,v]])


class Sommet:
    """Hauteur par coordonnées barycentriques et index spatial, repère de l’îlot."""
    def __init__(self, tri):
        self.tri = tri
        self.indice = defaultdict(list)
        self.bord = []
        # Les sommets extérieurs sont les seuls à appartenir à un seul bord.
        segments = defaultdict(int)
        for t in tri:
            a,b,c = (tuple(x) for x in t)
            for u,v in ((a,b),(b,c),(c,a)):
                segments[tuple(sorted((u,v)))]+=1
            x0,y0,z0 = a
            u,v,w = b[0]-x0,b[1]-y0,b[2]-z0
            j,k,l = c[0]-x0,c[1]-y0,c[2]-z0
            det = u*l-j*w
            plane = tuple(map(float,(x0,y0,z0,l/det,-j/det,-w/det,u/det,v,k)))
            x1,z1 = math.floor(max(a[0],b[0],c[0])/6.), math.floor(max(a[2],b[2],c[2])/6.)
            for x in range(math.floor(min(a[0],b[0],c[0])/6.),x1+1):
                for z in range(math.floor(min(a[2],b[2],c[2])/6.),z1+1):
                    self.indice[(x,z)].append(plane)
        bord = {p for e,n in segments.items() if n==1 for p in e}
        assert len(bord)==112, f"Contrôler la couronne · {len(bord)}"
        self.bord = np.array(sorted(bord,key=lambda q:math.atan2(q[2],q[0])))

    def hauteur(self, x, z):
        for x0,y0,z0,a,b,c,d,h,k in self.indice.get((math.floor(x/6.),math.floor(z/6.)), ()):
            dx,dz = x-x0,z-z0
            u,v = a*dx+b*dz,c*dx+d*dz
            if min(u,v,1.-u-v) >= -.000005:
                return y0+u*h+v*k
        return None

    def cloison(self):
        rows = []
        for x,_,z in self.bord:
            x,z = .964*x, .964*z
            rows.append(arr(x,self.hauteur(x,z),z))
        return rows


def assises(tri,t,mat):
    """Les pans de BLOC sont distincts des pierres et de l’ardoise du toit."""
    tours,piliers = [],[]
    coupes = np.flatnonzero(np.r_[True,t[1:]!=t[:-1],True])
    for a,b in zip(coupes,coupes[1:]):
        if t[a]!=4: continue
        q = tri[a:b].reshape(-1,3)
        v = q[q[:,1]==q[:,1].min()]
        p = .5*(v.min(axis=0)+v.max(axis=0))
        centre = p@mat
        if b-a==44:
            # Fût à douze pans. Le premier anneau a 1,17 fois le rayon du plan.
            rayon = np.linalg.norm(v[0]-p)/1.17
            haut = q[:,1].max()*mat[1,1]
            tours.append(arr(*centre, rayon, haut))
        else:
            assert b-a==12
            haut = q[:,1].max()*mat[1,1]
            coins = np.unique(v,axis=0)@mat
            coins=sorted(coins,key=lambda pt:math.atan2(pt[2]-centre[2],pt[0]-centre[0]))
            piliers.append([*arr(*centre,haut),[arr(*coin[[0,2]]) for coin in coins]])
    return tours,piliers


def lecture(i, maillage):
    _,pts,idx,nature = maillage
    mat = transfo(i)
    t = nature[idx[:,0]]
    tri = pts[idx].astype(np.float64)
    g = tri[t==29]
    n = np.cross(g[:,1]-g[:,0],g[:,2]-g[:,0])
    g = g[n[:,1]>.5*np.linalg.norm(n,axis=1)]
    assert len(g)==4592
    terrain = Sommet(g@mat)
    terrain.envers = tri[t==28]@mat
    tours,piliers = assises(tri,t,mat)
    return terrain, tours, piliers


def serie():
    lots = {int(n[-1]):(n,p,i,t) for n,p,i,t in surfaces(MONDE.parent/"art/horizons.glb","Modele_Balcon")}
    for i in POSES:
        yield i, lecture(i,lots[i%3])



def distance(p,q,x,z):
    a,b=q[0]-p[0],q[1]-p[1]
    u,v=x-p[0],z-p[1]
    t=max(0.,min(1.,(a*u+b*v)/(a*a+b*b)))
    return math.hypot(u-t*a,v-t*b)


def trajet(points):
    for p,q in zip(points,points[1:]):
        n = math.ceil(math.dist(p,q)/2.75)
        for j in range(n):
            yield p[0]+(q[0]-p[0])*j/n, p[1]+(q[1]-p[1])*j/n
    yield points[-1]


def porte(i, terrain, tour):
    a,b,c,r,h = tour
    debut = LIEUX[i][-1][0]
    mat = transfo(i)
    def direction(j):
        t = math.pi*(j+.5)/6.
        n = np.array([math.cos(t),0.,math.sin(t)])@mat
        return n/math.sqrt(n@n)
    normales = [direction(j) for j in range(12)]
    n = max(normales,key=lambda u: u[0]*(debut[0]-a)+u[2]*(debut[1]-c))
    largeur = 1./np.linalg.norm(n@np.linalg.inv(mat))
    d = 1.31*r*largeur
    x,z = a+n[0]*d,c+n[2]*d
    return arr(x, terrain.hauteur(x,z), z, math.atan2(n[2],n[0]), largeur)


def culots(i,terrain,garde):
    """Prendre appui sur la coupe inférieure réelle, aiguilles comprises."""
    # Intersections de la verticale avec la peau du rocher, en partant du bas.
    tri=terrain.envers
    a,b,c = tri[:,0],tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]
    det = b[:,0]*c[:,2]-c[:,0]*b[:,2]
    valable = np.abs(det)>1.e-7
    a,b,c,det = (s[valable] for s in (a,b,c,det))

    def bas(x,z):
        dx,dz = x-a[:,0],z-a[:,2]
        u = (dx*c[:,2]-dz*c[:,0])/det
        v = (dz*b[:,0]-dx*b[:,2])/det
        visible = (u>=-1.e-6)&(v>=-1.e-6)&(u+v<=1.000001)
        y = (a[:,1]+u*b[:,1]+v*c[:,1])[visible].min()
        return arr(x,y,z)

    q=tri.reshape(-1,3)
    pointe=q[q[:,1].argmin()]
    supports=[]
    for j in range(0,len(garde),4):
        x,_,z = garde[j]
        r=.774+.077*math.cos(j*.251+i)
        s=.389+.092*math.cos(i-j*.404)
        supports.append([bas(r*x,r*z),bas(s*x,s*z)])
    return dict(pointe=arr(*pointe),surplombs=supports)


def peupler(i,terrain,tours,piliers,semis):
    nom,titre,essences,couleurs,points=LIEUX[i]
    mat = transfo(i)
    taille,haut,longueur = np.linalg.norm(mat,axis=1)
    reprise = min(1.62,taille/haut)
    rng = random.Random(GRAINE+i)
    tours_pf = [(a,b,1.39*r*max(taille,longueur)) for a,_,b,r,_ in tours]
    arches = []
    for p,q in zip(piliers,piliers[1:]):
        if abs(p[1]-q[1])<.001 and math.hypot(q[0]-p[0],q[2]-p[2])<5.4:
            arches.append(((p[0],p[2]),(q[0],q[2])))
    garde = terrain.cloison()
    contour = [(a,c) for a,b,c in garde]
    seuils = list(zip(contour,contour[1:]+contour[:1]))
    portail = porte(i,terrain,tours[0])
    acces = (portail[0],portail[2])
    ligne = list(zip(points,points[1:]))
    # Rejoindre la porte par l'avant. Un point du sentier peut être tout
    # proche à vol d'oiseau mais de l'autre côté du fût du campanile.
    axe = math.cos(portail[3]),math.sin(portail[3])
    seuil = tuple(a+2.35*u for a,u in zip(acces,axe))
    front = [p for p in trajet(points)
             if sum(u*(q-a) for q,a,u in zip(p,acces,axe))>.84*math.dist(acces,p)]
    bretelle = [min(front,key=lambda p:math.dist(seuil,p)),seuil,acces]
    ligne.extend(zip(bretelle,bretelle[1:]))
    def delibre(x,z,marge):
        if any(math.hypot(x-a,z-b)<r+marge for a,b,r in tours_pf): return False
        if any(distance(p,q,x,z)<marge+1.07 for p,q in arches): return False
        return all(distance(p,q,x,z)>marge for p,q in ligne)

    def couronne(x,z,marge):
        # Contour étoilé autour de son centre. Interdire aussi les petites
        # poches entre deux piliers du garde-corps et le surplomb de roche.
        if math.hypot(x,z)<.71*min(taille,longueur)*100: return True
        dedans = False
        for p,q in seuils:
            if distance(p,q,x,z)<marge: return False
            if (p[1]>z)!=(q[1]>z) and (q[0]-p[0])*(z-p[1])/(q[1]-p[1])+p[0]>x:
                dedans = not dedans
        return dedans

    racines = []
    bois = []
    deplaces = []
    # Conserver même les jeunes sujets du dessin initial, en dégageant les
    # nouvelles percées. Les pieds d'une même espèce forment des bouquets.
    for a,_,b,r,rotation,e in semis:
        rho = r*math.sqrt(taille*longueur)
        appui = max(.097,rho*.078)
        for numero in range(96):
            s = (math.sqrt(numero)*1.44)/min(taille,longueur)
            u,v = a+s*math.cos(numero*2.4+rotation), b+s*math.sin(numero*2.4+rotation)
            x,_,z = map(float,[u,0.,v]@mat)
            if not delibre(x,z,max(1.76,.64*rho+1.)): continue
            if distance(points[0],acces,x,z)<1.76+.251*rho: continue
            if any(math.hypot(x-xp,z-zp)<max(rp+appui+.41,(rr+rho)*.48)
                   for xp,zp,rp,rr in racines): continue
            if not couronne(x,z,.92): continue
            y = terrain.hauteur(x,z)
            if y is None: continue
            break
        else:
            raise ValueError(f"{nom} · aucun dégagement pour l'arbre {a},{b}")
        deplaces.append(round(math.hypot(x-(a*mat[0,0]+b*mat[2,0]),z-(a*mat[0,2]+b*mat[2,2])),3))
        score = .41*math.cos(x*.139+z*.055)+.33*math.sin(.123*z-i)+.26*rng.uniform(-1,1)
        genre = essences[3 if score>.48 else (2 if score<-.38 else 0)]
        h = haut*reprise*r*e
        racines.append((x,z,appui,rho))
        bois.append([*arr(u,(y-.028*h)/haut,v,r,rotation,e),genre,*arr(appui,h*1.58)])
    # Les bois ont chacun une teinte dominante et des îlots de fleurs.
    fleurs = []
    pris=defaultdict(list)
    for k in range(115 if i in (1,9) else 74):
        if k%4==0:
            x,z = rng.choice(points)
            x+=rng.gauss(0,1.38)
            z+=rng.gauss(0,1.38)
        elif k%4==1:
            p = rng.choice(piliers)
            x,z = p[0],p[2]
        else:
            a = rng.uniform(-math.pi,math.pi)
            r = 99.*math.sqrt(rng.random())
            x,_,z = map(float,[r*math.cos(a),0.,r*math.sin(a)]@mat)
        espece = rng.choice(couleurs)
        for j in range(rng.randint(9,24)):
            u,v = x+rng.gauss(0,1.634), z+rng.gauss(0,.995)
            if not delibre(u,v,.958) or not couronne(u,v,.42): continue
            y = terrain.hauteur(u,v)
            if y is None: continue
            ix,iz = math.floor(u),math.floor(v)
            if any(math.hypot(u-a,v-b)<.363
                   for m in (-1,0,1) for n in (-1,0,1)
                   for a,b in pris.get((ix+m,iz+n),())): continue
            if any(math.hypot(u-a,v-b)<r+.27 for a,b,r,_ in racines): continue
            pris[ix,iz].append((u,v))
            e = rng.uniform(.72,1.34)
            l = e*rng.uniform(.897,1.28)
            fleurs.append([espece,*arr(u,v,e,l,rng.uniform(-math.pi,math.pi),HAUTEURS[espece]*l,y-.011)])
    centre = POSES[i][0]
    chemin = []
    for x,z in trajet(points):
        y = terrain.hauteur(x,z)
        assert y is not None and couronne(x,z,1.55)
        assert all(math.hypot(x-a,z-b)>r+.97 for a,b,r in tours_pf)
        assert all(distance(p,q,x,z)>1.65 for p,q in arches)
        chemin.append(arr(x+centre[0],z+centre[2],y+centre[1]))
    print(nom,len(bois),"arbres dont",sum(d>.01 for d in deplaces),"ajustés, écart maximal",max(deplaces),
          len(fleurs),"massifs", len(chemin),"jalons",chemin[0],tours[0][:3])
    return nom, dict(indice=i, titre=titre, centre=centre, axes=POSES[i][1],
                     rayon=math.ceil(3+np.linalg.norm(terrain.bord,axis=1).max()),
                     chemin=chemin,garde=garde,cloches=tours,piliers=piliers,
                     porte=portail,bretelle=[arr(*p) for p in bretelle],
                     arbres=bois,fleurs=fleurs,**culots(i,terrain,garde))


def quadrillage(i, terrain, site):
    """Appui des herbes au quart de mètre. Les capsules gardent les vraies faces.

    Les deux premiers canaux codent ensemble l'altitude en 16 bits. Le troisième
    indique l'humus sous les troncs et le quatrième l'usure de la prairie.
    """
    centre = POSES[i][0]
    hauteur = np.zeros((COTE, COTE))
    axe = (np.arange(COTE)+.5-COTE/2)*PAS

    def zone(x0,z0,x1,z1):
        a,b = np.searchsorted(axe,[x0,x1])
        c,d = np.searchsorted(axe,[z0,z1])
        return (slice(c,d),slice(a,b)),axe[None,a:b],axe[c:d,None]

    for triangle in terrain.tri:
        x0,_,z0 = triangle.min(axis=0)
        x1,_,z1 = triangle.max(axis=0)
        assert max(abs(x0),abs(z0),abs(x1),abs(z1)) < COTE*PAS/2-2.
        bloc,x,z = zone(x0,z0,x1+1e-8,z1+1e-8)
        a,b,c = triangle
        dx,dz = x-a[0],z-a[2]
        ux,uy,uz=b-a
        vx,vy,vz=c-a
        det=ux*vz-vx*uz
        u = (dx*vz-dz*vx)/det
        v = (dz*ux-dx*uz)/det
        masque = (u>=-1.e-7)&(v>=-1.e-7)&(u+v<=1.0000001)
        hauteur[bloc][masque] = (centre[1]+a[1]+uy*u+vy*v)[masque]

    def fondu(a,b,t):
        k = np.clip((t-a)/(b-a),0.,1.)
        return k*k*(3.-2.*k)

    def pied(x,z,r,poids):
        bloc,u,v = zone(x-r,z-r,x+r,z+r)
        q = np.hypot(u-x,v-z)
        humus[bloc]=np.maximum(humus[bloc],poids*fondu(r,.15*r,q))

    humus = np.zeros_like(hauteur)
    mat = transfo(i)
    for arbre in site["arbres"]:
        a,_,c = np.array(arbre[:3])@mat
        pied(a,c,1.14+.59*arbre[3],.53)
        pied(a,c,.66+2.6*arbre[7],1.)
    for a,_,c,*_ in site["piliers"]:
        pied(a,c,1.28,.86)
    for a,_,c,r,_ in site["cloches"]:
        pied(a,c,r*np.linalg.norm(mat[0])*1.5+2.,.84)

    x,y,z,t,_ = site["porte"]
    sentier = np.zeros_like(hauteur)
    points = LIEUX[i][-1]
    bouts = [(p,q,.988) for p,q in zip(points,points[1:])]
    bouts.extend((p,q,1.182) for p,q in zip(site["bretelle"],site["bretelle"][1:]))
    for (a,b),(c,d),r in bouts:
        bloc,u,v=zone(min(a,c)-r,min(b,d)-r,max(a,c)+r,max(b,d)+r)
        j,k = c-a,d-b
        f = np.clip(((u-a)*j+(v-b)*k)/(j*j+k*k),0.,1.)
        dist = np.hypot(u-a-j*f,v-b-k*f)
        sentier[bloc] = np.maximum(sentier[bloc],fondu(r,.05,dist))
    # Un petit seuil de pavés s'évase devant le battant.
    u,v = axe[None,:]-x,axe[:,None]-z
    epaule = -u*math.sin(t)+v*math.cos(t)
    avance = u*math.cos(t)+v*math.sin(t)
    pave = fondu(1.088,.884,np.hypot(epaule/1.49,(avance-.374)/1.561))

    valide = hauteur>0.
    # Écarter les brins du dernier demi-mètre. Le vent peut déporter le
    # sommet d'une motte au-delà de son pied, jamais l'étirer dans le vide.
    bord = valide.copy()
    for delta in (-3,3):
        for dim in (0,1):
            bord &= np.roll(valide,delta,axis=dim)
    assert BASE<hauteur[valide].min()<hauteur.max()<BASE+65535/ECHELLE
    cote = np.rint(np.maximum(0.,hauteur-BASE)*ECHELLE).astype(np.uint16)
    carte = np.zeros((COTE,COTE,4),dtype=np.uint8)
    carte[:,:,0]=cote>>8
    carte[:,:,1]=cote&255
    carte[:,:,2]=np.rint(humus*255)*valide
    carte[:,:,3]=np.rint(np.maximum(.198+.369*sentier,.198+.802*pave)*255)*bord
    return carte


def construire():
    semis = json.loads((MONDE/"balcons.json").read_text(encoding="utf-8"))
    sites = {}
    champs = np.zeros((2*COTE,2*COTE,4),dtype=np.uint8)
    for i, (surface,tours,piliers) in serie():
        cle,d = peupler(i,surface,tours,piliers,semis[i%3])
        sites[cle]=d
        x = COTE if d['centre'][0]<0 else 0
        z = COTE if d['centre'][2]>0 else 0
        champs[z:z+COTE,x:x+COTE] = quadrillage(i,surface,d)
    (MONDE/"hauts.bin").write_bytes(zlib.compress(champs.tobytes(),9))
    data = {"format":"aincrad.hauts/1","sites":sites}
    (MONDE/"hauts.json").write_text(json.dumps(data,ensure_ascii=False,separators=(",",":"))+"\n", encoding="utf-8")


if __name__=="__main__":
    construire()
