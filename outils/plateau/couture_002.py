"""Contrôler les raccords de terrain après export Blender, avec le sud si son GLB existe.

Les GLB du projet portent directement les positions locales X, Y, Z.
Comparer les arêtes réellement indexées, même si plusieurs sommets GLB
partagent une position (normales de facettes ou discontinuités de texture).
"""

import argparse
from collections import defaultdict
import json
from itertools import zip_longest
from math import atan2, isfinite, pi
import mmap
from pathlib import Path
from struct import Struct, unpack_from, error as ErreurBinaire


X, Z = -425.0, 900.0
NORD, SUD = -1010.0, 1500.0
OUEST, EST = -1800.0, 1220.0
BAS = 2675.0


def exiger(ok, message):
    if not ok:
        raise ValueError(message)


def triangles(glb, prefixe, *, sans_fond=False, blocs=False):
    """Lire les seuls accesseurs du relief dans le GLB mappé en lecture seule."""
    magic, version, taille, n, nature = unpack_from("<4sIII4s", glb)
    exiger((magic, version, taille, nature) == (b"glTF", 2, len(glb), b"JSON"), "En-tête GLB")
    doc = json.loads(glb[20 : 20 + n])
    taille_bin, nature = unpack_from("<I4s", glb, 20 + n)
    debut = 28 + n
    exiger(nature == b"BIN\0" and debut + taille_bin == taille, "Bloc binaire absent ou tronqué")

    def lecteur(i, genre):
        a = doc["accessors"][i]
        vue = doc["bufferViews"][a["bufferView"]]
        exiger(a["type"] == genre and vue["buffer"] == 0 and "sparse" not in a, f"Accesseur {i} inattendu")
        types = {"SCALAR": {5121: "B", 5123: "H", 5125: "I"}, "VEC3": {5126: "3f"}, "VEC2": {5126: "2f"}}
        fmt = Struct("<" + types[genre][a["componentType"]])
        pas = vue.get("byteStride", fmt.size)
        premier = debut + vue.get("byteOffset", 0)
        base = premier + a.get("byteOffset", 0)
        fin = base + (a["count"] - 1) * pas + fmt.size
        exiger(
            pas >= fmt.size and debut <= premier <= base < fin <= premier + vue["byteLength"] <= taille,
            f"Plage {i}",
        )

        def lire(j):
            if not 0 <= j < a["count"]:
                raise ValueError(f"Indice {j} invalide dans l’accesseur {i}")
            return fmt.unpack_from(glb, base + j * pas)

        if blocs:
            import numpy as np
            t = {5121:"u1", 5123:"<u2", 5125:"<u4", 5126:"<f4"}[a["componentType"]]
            return np.ndarray((a["count"],fmt.size//np.dtype(t).itemsize),dtype=t,
                              buffer=glb,offset=base,strides=(pas,np.dtype(t).itemsize))
        return lire

    racines = doc["scenes"][doc.get("scene", 0)]["nodes"]
    for i, noeud in enumerate(doc["nodes"]):
        if "mesh" not in noeud:
            continue
        mesh = doc["meshes"][noeud["mesh"]]
        nom = noeud.get("name", mesh.get("name", ""))
        if sans_fond and nom.endswith("_Fond"):
            continue
        if nom != prefixe and not nom.startswith(prefixe + "_"):
            continue
        exiger(
            i in racines and not {"translation", "rotation", "scale", "matrix"}.intersection(noeud),
            "Relief hors de la scène ou avec transformation de nœud",
        )
        for p in mesh["primitives"]:
            exiger(p.get("mode", 4) == 4, "Le relief doit être triangulé")
            pos = lecteur(p["attributes"]["POSITION"], "VEC3")
            uv = lecteur(p["attributes"]["TEXCOORD_0"], "VEC2")
            indice = lecteur(p["indices"], "SCALAR")
            count = doc["accessors"][p["indices"]]["count"]
            exiger(count % 3 == 0, "Triangle incomplet")
            if blocs:
                yield pos[indice.reshape(-1,3)].astype("float64")
                continue
            for j in range(0, count, 3):
                ids = indice(j)[0], indice(j + 1)[0], indice(j + 2)[0]
                yield (pos(ids[0]), pos(ids[1]), pos(ids[2])), ids, uv


class Rive:
    """Un côté d’une ligne X ou Z constante, éventuellement alimenté par plusieurs banques."""

    def __init__(self, axe, cote, sens, debut, fin):
        # Intersection des cordes du joint avec la droite de couture.
        # Les extrémités usinées se comparent à la précision du GLB.
        from tranche_002 import CENTRE, JOINT, PAS, COTES
        from math import cos, sin
        def sommet(i):
            return (CENTRE[0]+JOINT*cos(i*PAS),CENTRE[1]+JOINT*sin(i*PAS))
        coupe=[]
        k=axe//2
        a=sommet(COTES-1)
        for i in range(COTES):
            b=sommet(i)
            if min(a[k],b[k])<=cote<max(a[k],b[k]):
                f=(cote-a[k])/(b[k]-a[k])
                t=a[1-k]+f*(b[1-k]-a[1-k])
                simple=Struct("<f")
                coupe.append(simple.unpack(simple.pack(t))[0])
            a=b
        exiger(len(coupe)==2, f"Coupe du disque impossible à {cote}")
        self.extremites=set(coupe)
        debut=max(debut,min(coupe))
        fin=min(fin,max(coupe))
        exiger(debut<fin,f"Pas de couture dans le disque à {cote}")
        self.axe, self.cote, self.sens = axe, cote, sens
        self.debut, self.fin = debut, fin
        self.nom = f"{'XYZ'[axe]} = {cote} m"
        self.sommets, self.segments, self.angles = {}, [], defaultdict(list)

    def ajouter(self, points, ids, uv):
        a, b, c = points
        axe, autre, sens, cote = self.axe, 2 - self.axe, self.sens, self.cote
        # La pièce d’en face peut ne commencer qu’à mi-hauteur de la lisière.
        if max(a[autre], b[autre], c[autre]) <= self.debut or min(a[autre], b[autre], c[autre]) >= self.fin:
            return
        distance = min(sens * (a[axe] - cote), sens * (b[axe] - cote), sens * (c[axe] - cote))
        if distance > 0:
            return
        exiger(distance == 0, f"Débordement sur l’autre secteur · {self.nom} · {points}")
        exiger(
            (b[2] - a[2]) * (c[0] - a[0]) > (b[0] - a[0]) * (c[2] - a[2]),
            f"Face inversée ou plate · {points}",
        )
        coupe = []
        for i, p in enumerate(points):
            if p[axe] != cote:
                continue
            t = p[autre]
            valeur = (*p, *uv(ids[i]))
            exiger(
                all(map(isfinite, valeur)) and self.debut <= t <= self.fin, f"Sommet de bord invalide · {p}"
            )
            exiger(self.sommets.setdefault(t, valeur) == valeur, f"Hauteur ou UV0 divergent à {p}")
            coupe.append(t)
            self.angles[t].append(
                sorted(
                    atan2(points[k][autre] - t, sens * (points[k][axe] - cote)) for k in (i - 1, (i + 1) % 3)
                )
            )
        if len(coupe) == 2:
            self.segments.append(sorted(coupe))

    def controler(self):
        precedent = self.debut
        for a, b in sorted(self.segments):
            exiger(a == precedent, f"{self.nom} · trou ou recouvrement entre {precedent} et {a}")
            precedent = b
        exiger(
            precedent == self.fin and len(self.sommets) == len(self.segments) + 1,
            f"{self.nom} · bord incomplet, dernier sommet à {precedent}",
        )
        # Détecter aussi les trous ne touchant la coupe que par un coin de triangle.
        for t, parts in self.angles.items():
            # Au contact de la tranche, la dernière arête oblique
            # change les angles extrêmes, pas la continuité de l'éventail.
            precedent = min(parts)[0] if t in self.extremites else (0 if t == self.debut else -pi / 2)
            for a, b in sorted(parts):
                exiger(a == precedent, f"{self.nom} · trou ou recouvrement autour du sommet {t}")
                precedent = b
            exiger(
                precedent == (max(parts)[1] if t in self.extremites else (0 if t == self.fin else pi / 2)),
                f"{self.nom} · éventail incomplet au sommet {t}",
            )


def relever(fichier, prefixe, *rives):
    """Parcourir chaque fichier une seule fois, même au raccord de trois secteurs."""
    with fichier.open("rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as glb:
        try:
            for face in triangles(glb, prefixe):
                for rive in rives:
                    rive.ajouter(*face)
        except (ValueError, KeyError, IndexError, ErreurBinaire) as exc:
            raise ValueError(f"{fichier.name} · {exc}") from exc


def comparer(a, b):
    a.controler()
    b.controler()
    for t in sorted(a.sommets.keys() | b.sommets.keys()):
        if a.sommets.get(t) != b.sommets.get(t):
            raise ValueError(f"{a.nom} · écart à {t} · {a.sommets.get(t)} / {b.sommets.get(t)}")
    n = len(a.sommets)
    print(f"{a.nom} · {n} sommets XYZ et UV0 identiques · {n - 1} segments continus sur {a.fin - a.debut} m")


def comparer_reliefs(dossier, temoin):
    """Comparer toutes les positions et coordonnées de texture, au-delà des raccords.

    Les indices GLB peuvent changer si deux faces partagent désormais un sommet.
    L'ordre des triangles et de leurs trois coins reste le contrat de cet essai.
    """
    def faces(glb):
        for points, indices, uv in triangles(glb, "Relief"):
            yield points, tuple(uv(i) for i in indices)

    for nom in ("vallee.glb", "ouest.glb", "sud.glb", "levant.glb"):
        with (
            (dossier / nom).open("rb") as a,
            (temoin / nom).open("rb") as b,
            mmap.mmap(a.fileno(), 0, access=mmap.ACCESS_READ) as courant,
            mmap.mmap(b.fileno(), 0, access=mmap.ACCESS_READ) as origine,
        ):
            n = 0
            for n, (avant, apres) in enumerate(zip_longest(faces(origine), faces(courant)), 1):
                if avant != apres:
                    raise ValueError(f"{nom} · position ou UV0 à contrôler au triangle {n}")
            exiger(n > 0, f"{nom} · aucun triangle de relief")
            print(f"{nom} · {n} triangles XYZ et UV0 identiques · {len(origine)} → {len(courant)} octets")


def verifier(dossier, sud=False):
    sud = sud or (dossier / "sud.glb").exists()
    est, ouest = (Rive(0, X, sens, NORD, Z if sud else SUD) for sens in (1, -1))
    # Les deux quarts de tour du nord doivent former un seul éventail au raccord en T.
    nord = [Rive(2, Z, -1, OUEST, EST)] if sud else []
    cote = Rive(0, EST, -1, NORD, BAS)
    relever(dossier / "vallee.glb", "Relief_Prairie", est, *nord, cote)
    relever(dossier / "ouest.glb", "Relief_Ouest", ouest, *nord)
    comparer(est, ouest)
    if sud:
        # Au couchant la même couture continue du nord au sud. Deux
        # jonctions en T se terminent dans les triangles des dunes.
        for fichier, objet, visavis, terrain, debut, fin in (
            ("ouest","Ouest","dunes","Dunes",NORD,Z),
            ("sud","Sud","dunes","Dunes",Z,BAS),
            ("bassin","Bassin","sables","Sables",BAS,4575.),
            ("defile","Defile","talweg","Talweg",4575.,7350.),
            ("chaussee","Chaussee","talweg","Talweg",7350.,8910.),
        ):
            a,b=(Rive(0,OUEST,sens,debut,fin) for sens in (1,-1))
            relever(dossier/(fichier+".glb"),"Relief_"+objet,a)
            relever(dossier/(visavis+".glb"),"Relief_"+terrain,b)
            comparer(a,b)
        for haut, bas, z in (("Dunes","Sables",BAS),("Sables","Talweg",4575.)):
            a,b=(Rive(2,z,sens,-3960.,OUEST) for sens in (-1,1))
            relever(dossier/(haut.lower()+".glb"),"Relief_"+haut,a)
            relever(dossier/(bas.lower()+".glb"),"Relief_"+bas,b)
            comparer(a,b)
        bas = Rive(2, Z, 1, OUEST, EST)
        ancienne, nouvelle = (Rive(2, BAS, sens, OUEST, EST) for sens in (-1, 1))
        relever(dossier / "sud.glb", "Relief_Sud", bas, cote, ancienne)
        cuvette, foret = (Rive(2, 4575., sens, OUEST, EST) for sens in (-1, 1))
        relever(dossier / "bassin.glb", "Relief_Bassin", nouvelle, cuvette)
        lisiere, bois = (Rive(2, 7350., sens, OUEST, EST) for sens in (-1, 1))
        ville, orient = (Rive(0, EST, sens, 7350., 8910.) for sens in (-1, 1))
        lac, rives = (Rive(0, EST, sens, 6800., 7350.) for sens in (-1, 1))
        gorge, brume = (Rive(0, EST, sens, 4575., 6800.) for sens in (-1, 1))
        haute, basse = (Rive(2, 6800., sens, EST, 3850.) for sens in (-1, 1))
        amont, aval = (Rive(2, 6800., sens, 3850., 4650.) for sens in (-1, 1))
        ile, delta = (Rive(0, 3850., sens, 6800., 8910.) for sens in (-1, 1))
        relever(dossier / "defile.glb", "Relief_Defile", foret, lisiere, lac, gorge)
        bord_est,dessous=(Rive(2,4575.,sens,EST,4650.) for sens in (-1,1))
        balcon,entree=(Rive(0,4650.,sens,4575.,6800.) for sens in (-1,1))
        marche,retour=(Rive(0,4650.,sens,6800.,8910.) for sens in (-1,1))
        entre,sortie=(Rive(0,2775.,sens,BAS,4575.) for sens in (-1,1))
        haut,table=(Rive(2,BAS,sens,EST,2775.) for sens in (-1,1))
        vergers,fermes=(Rive(2,BAS,sens,2775.,5960.) for sens in (-1,1))
        falun,rouge=(Rive(0,2775.,sens,NORD,BAS) for sens in (-1,1))
        champs,sources=(Rive(0,EST,sens,BAS,4575.) for sens in (-1,1))
        fond,promontoire=(Rive(2,4575.,sens,4650.,5960.) for sens in (-1,1))
        relever(dossier / "bassin.glb","Relief_Bassin",champs)
        relever(dossier / "levant.glb","Relief_Levant",haut,falun)
        relever(dossier / "falun.glb","Relief_Rouge",rouge,vergers)
        relever(dossier / "centre.glb","Relief_Centre",table,sources,entre,bord_est)
        relever(dossier / "flanc.glb","Relief_Flanc",fermes,sortie,bord_est,fond)
        relever(dossier / "flanc.glb","Relief_Saillie",entree,promontoire,retour)
        relever(dossier / "brume.glb", "Relief_Brume", brume, haute, amont, dessous, balcon)
        for paire in ((bord_est,dessous),(balcon,entree),(entre,sortie),(haut,table),(vergers,fermes),(falun,rouge),(champs,sources),(fond,promontoire)):
            comparer(*paire)
        relever(dossier / "brume.glb", "Relief_Delta", aval, delta, marche)
        comparer(marche,retour)
        relever(dossier / "chaussee.glb", "Relief_Chaussee", bois, ville)
        relever(dossier / "chaussee.glb", "Relief_Orient", orient, rives, basse, ile)
        comparer(gorge, brume)
        comparer(haute, basse)
        comparer(amont, aval)
        comparer(ile, delta)
        comparer(lac, rives)
        comparer(lisiere, bois)
        comparer(ville, orient)
        comparer(cuvette, foret)
        comparer(ancienne, nouvelle)
        comparer(nord[0], bas)
        levant = Rive(0, EST, 1, NORD, BAS)
        relever(dossier / "levant.glb", "Relief_Levant", levant)
        comparer(cote, levant)


def verifier_disque(dossier):
    """Relire les faces exportées, y compris les chutes de maille du pourtour."""
    import numpy as np
    from math import sin
    from disque_002 import APOTHEME, CENTRE, COTES, JOINT, PAS

    aire, nombre, bords = 0., 0, {}
    maximum = 0.
    for fichier in sorted(dossier.glob("*.glb")):
        with fichier.open("rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as glb:
            for t in triangles(glb, "Relief", blocs=True):
                a, b, c = t[:, 0], t[:, 1], t[:, 2]
                u, v = b-a, c-a
                double = u[:, 2]*v[:, 0]-u[:, 0]*v[:, 2]
                exiger(np.isfinite(t).all() and (double > 0).all(), f"Face nulle ou inversée · {fichier.name}")
                nombre += len(t)
                aire += float(double.sum()) * .5
                dx, dz = t[:,:,0]-CENTRE[0], t[:,:,2]-CENTRE[1]
                proche = dx*dx + dz*dz >= (APOTHEME-.001)**2
                if not proche.any():
                    continue
                x, z = dx[proche], dz[proche]
                centre = (np.floor(np.arctan2(z,x)/PAS)+.5)*PAS
                d = x*np.cos(centre)+z*np.sin(centre)-APOTHEME
                exiger(d.max()<.0007, f"Terrain au-delà du joint · {fichier.name}")
                proche[proche] = abs(d)<.0007
                for i, j in zip(*np.nonzero(proche & np.roll(proche, -1, axis=1))):
                    p, q = tuple(t[i,j]), tuple(t[i,(j+1)%3])
                    if (q,p) in bords:
                        del bords[q,p]
                    else:
                        exiger((p,q) not in bords, "Arête dupliquée")
                        bords[p,q] = True
            for t in triangles(glb, "Tranche", blocs=True):
                maximum = max(maximum, float(np.hypot(t[:,:,0]-CENTRE[0],t[:,:,2]-CENTRE[1]).max()))
    cible = .5*COTES*JOINT**2*sin(PAS)
    exiger(abs(aire-cible)<1., f"Surface du maillage · {aire} au lieu de {cible}")
    exiger(JOINT < maximum <= 4960., f"Portée de la tranche · {maximum}")
    exiger(len(bords)>COTES, "Contour incomplet")
    suivant = dict(bords.keys())
    exiger(len(suivant)==len(bords), "Embranchement au bord")
    debut = q = next(iter(suivant))
    for _ in range(len(bords)):
        exiger(q in suivant, "Coupure du pourtour")
        q = suivant.pop(q)
    exiger(q==debut, "Boucle ouverte")
    print(f"Disque · {nombre} faces, {aire:.3f} m², {len(bords)} arêtes en une boucle, rayon extérieur {maximum:.4f} m")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--racine", type=Path, default=Path(__file__).resolve().parents[2])
    cli.add_argument("--sud", action="store_true", help="Exiger la présence du troisième GLB.")
    cli.add_argument("--temoin", type=Path, help="Dossier témoin des GLB à comparer sur toute la surface.")
    cli.add_argument("--disque", action="store_true", help="Vérifier la surface et le pourtour du 002 complet.")
    args = cli.parse_args()
    try:
        dossier = args.racine / "jeu/art/urbus"
        if args.disque:
            verifier_disque(dossier)
        if args.sud or not args.disque:
            verifier(dossier, args.sud)
        if args.temoin:
            comparer_reliefs(dossier, args.temoin)
    except (ValueError, OSError) as exc:
        cli.error(str(exc))
