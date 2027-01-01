"""Plantations liées aux axes et aux triangles d’appui des secteurs exportés."""
from pathlib import Path
import zlib

import numpy as np
from scipy.spatial import Delaunay, cKDTree

from pepinieres import Pepiniere
from relief_atlas import ecart, indexer
from secteurs_plan import Boites, decouper, lire

OUTILS = Path(__file__).parent


# Au loin, le tronc et le volume de la couronne restent solidaires.
PORTEES = {"Pin": (0, 0, 251, 117, 69), "Charme": (0, 0, 265, 122, 76),
           "Aubepine": (157, 83, 61), "Schiste": (345,),
           "Herbes": (52,), "Fougere": (70,), "Asters": (68,)}


def appuis(f, fiche, bas, q):
    adresse, taille, brut, n, indices = fiche[:5]
    f.seek(adresse)
    b = zlib.decompress(f.read(taille))
    if len(b) != brut:
        raise ValueError(f"Secteur tronqué à {adresse}")
    xyz = np.frombuffer(b, "<f4", n*3).reshape(-1, 3)
    faces = np.frombuffer(b, "<i4", indices, 20*n).reshape(-1, 3)
    t = Delaunay(xyz[:, ::2].astype(float)-bas)
    presents = None
    if not np.array_equal(faces, t.simplices):
        # Aux entrées, la seule différence admise est un sous-ensemble des
        # mêmes triangles. Ne pas semer dans la découpe des bouches.
        indices_reels = t.find_simplex(xyz[faces][:, :, ::2].astype(float).mean(axis=1)-bas)
        if np.any(indices_reels < 0) or not np.array_equal(faces, t.simplices[indices_reels]):
            raise ValueError("Autre diagonale, contrôler la version de Qhull")
        presents = np.zeros(len(t.simplices), dtype=bool)
        presents[indices_reels] = True
    k = t.find_simplex(q-bas)
    if np.min(k) < 0:
        raise ValueError("Plantation hors tuile")
    a = t.transform[k]
    uv = np.einsum("ijk,ik->ij", a[:, :2], q-bas-a[:, 2])
    coins = xyz[t.simplices[k], 1]
    h = coins[:, 2]+np.sum(uv*(coins[:, :2]-coins[:, 2:]), axis=1)
    if presents is not None:
        h[~presents[k]] = np.nan
    return h


def banque(atelier):
    d = lire(OUTILS/("stachion_"+atelier+".json"))
    for cle, sujet in d["sujets"].items():
        if "portees" not in sujet:
            sujet["portees"] = PORTEES[cle.rstrip("0123456789")]
    return d


def approches(d):
    # Inclure les gués et sentiers spéciaux que le terrassement écarte.
    voies = [{"trace":v, "largeur":l} for v,l in zip(d["voies"],d["largeurs"],strict=True)]
    voies += [{"trace":v, "largeur":5.} for v in d["annexes"]]
    return indexer(voies, .82)


def distance_bati(d):
    # Un petit appentis voisin ne doit pas masquer une grande halle dont
    # le centre est plus loin, mais le bord plus proche.
    tables = {}
    for _,x,z,a,b,*_ in d["batiments"]:
        r = 4*int(np.ceil((np.hypot(a,b)/2.+1.9)/4.))
        tables.setdefault(r, []).append((x,z))
    return [(cKDTree(centres), r) for r,centres in tables.items()]


def accompagnement(d, rng):
    frange = []
    for voie,largeur,mode in zip(d["voies"],d["largeurs"],d["modes"],strict=True):
        if mode in ("barque","souterrain","variable"):
            continue
        ligne = decouper(voie, 1.49)
        axes = np.gradient(ligne,axis=0)[:,::-1]*[1.,-1.]
        axes /= np.maximum(.01,np.linalg.norm(axes,axis=1)[:,None])
        for sens in (-1.,1.):
            for marge,dispersion in ((1.2,.73),(4.1,1.53)):
                decal = rng.normal(largeur*.5+marge, dispersion, (len(ligne),1))
                q = ligne + sens*decal*axes
                x,z = q.T
                part = .39+.22*np.cos(x*.033-z*.012)+.23*np.sin(x*.071+z*.13)
                q = q[rng.random(len(q))<part]
                frange.extend((q, rng.normal(np.repeat(q,2,axis=0),.61)))
    return np.vstack(frange) if frange else np.empty((0,2))


def semer(dossier, nom, graine, profil, *, largeur=19):
    d = lire(dossier/(nom+".json"))
    b,n = d["taille"],d["cote"]
    demi = n*b*.5
    voies, abords = approches(d), distance_bati(d)
    lots = Boites()
    rng = np.random.default_rng(graine)
    sylve = Pepiniere(banque("sylve"),lots,rng)
    rive = Pepiniere(banque("marais"),lots,rng)
    bord = accompagnement(d,rng)
    cases = (bord+demi)//b
    numeros = cases[:,0]+n*cases[:,1]
    grille = np.indices((largeur,largeur)).reshape(2,-1).T
    with (dossier/(nom+".bin")).open("rb") as f:
        for index,fiche in d["secteurs"].items():
            j,i = divmod(int(index),n)
            bas = np.array([i*b-demi,j*b-demi])
            arbres = bas+(grille+rng.uniform(.09,.91,grille.shape))*b/largeur
            marge = bord[numeros==int(index)]
            q = np.vstack((arbres,bas+rng.random((545,2))*b,marge))
            distances = ecart(voies,q)
            for arbre,r in abords:
                distances = np.minimum(distances,arbre.query(q,distance_upper_bound=r+22.)[0]-r)
            pied = np.arange(len(q))
            libre = distances>np.where(pied<len(arbres),3.12,.18)
            libre &= np.linalg.norm(q,axis=1)<d["rayon"]-8.
            libre &= (pied<len(arbres)) | (pied>=len(arbres)+545) | (distances<63.)
            if not libre.any():
                continue
            q,pied,distances = q[libre],pied[libre],distances[libre]
            h = appuis(f,fiche,bas,q)
            foret, pins, broussailles, humide, sec = profil(q,h)
            possibles = np.isfinite(h) & (h>.108)
            alpha = rng.random(len(pied))
            grand = pied<len(arbres)
            choix = (alpha < np.where(grand,foret,broussailles)) & possibles
            for k in np.flatnonzero(choix):
                x,z = q[k]
                def planter(genre, taille, ancre=.06, banque=sylve):
                    banque.placer(genre,x,h[k],z,echelle=taille,
                                  degagement=distances[k],ancrage=ancre)
                u = rng.random()
                if grand[k]:
                    if humide[k] and .8<h[k]<2.7:
                        planter("Saule",rng.uniform(.61,1.13),.18,rive)
                    elif h[k]>1.8:
                        if sec[k] and u<.66:
                            planter("Schiste",rng.uniform(.48,2.1),.31)
                        else:
                            planter("Pin" if u<pins[k] else "Charme",rng.uniform(.62,1.28),.19)
                elif humide[k] and .15<h[k]<1.13:
                    planter("Roseau" if u<.65 else "Iris",rng.uniform(.84,1.39),.072,rive)
                elif h[k]>1.03:
                    if distances[k]>4. and u<.19:
                        planter("Schiste" if sec[k] else "Aubepine",rng.uniform(.57,1.4),.15)
                    else:
                        plante = ("Herbes" if u<.52 else "Fougere" if u<.81 else "Asters")
                        planter(plante,rng.uniform(.55,1.32),.041)
    lots.ecrire(dossier/("lisiere_"+nom+".bin"))
    print(nom,dict(sylve.compte+rive.compte),len(lots.cellules),"cellules",lots.n,"poses")
