"""Le troisième plateau jouable, depuis le relevé métrique de 003-v1.

Une maille et une diagonale communes au décor, au marcheur et au vol.
Le lecteur de jeu charge les secteurs autour des pieds et des yeux séparément.
Python 3.11 avec NumPy et Pillow. Aucune connexion au lancement du jeu.
"""

import argparse
import base64
import csv
import gzip
import json
import math
from pathlib import Path
import struct
import zlib

import numpy as np

from pavage_002 import emballer

ROOT = Path(__file__).resolve().parents[2]
CARTE = ROOT / "docs/cartes/003-v1"
DOSSIER = CARTE / "donnees"
MONDE = ROOT / "jeu/monde"
R = 4920
PAS = 10
N = 2 * R // PAS + 1
COTE = 24
SECTEUR = COTE * PAS
EAU = 1.68
TABLIER = 3.0
PORTE = (1320, 4154)
TOUR = (-1080, -4140)
# L'axe du chemin coupe le fût à environ 5° à l'ouest du sud.
PARVIS = (-1090, -4029)
LIEUX = [
    "seuil", "futaie", "fourche", "pont-sud", "porte-s", "ardoise", "zumfut",
    "tronc-n", "tronc-se", "escalier", "tronc-so", "porte-n", "pont-ouest",
    "bois-brume", "brume", "camp-sud", "bains", "rotonde", "pierre",
    "grotte", "sous-bois", "camp-rive", "pont-lac", "rives", "lac", "chute",
    "ouest", "base", "bifurcation", "gorge", "sources", "colliers", "dessell",
    "coteau", "tour", "nord", "jetee", "port", "toiles", "cave", "belvedere",
]
# Point de vue praticable distinct du centre des grandes emprises. Les deux
# restent sur le plan. Les caps visent le motif ou l'étape suivante.
POSES = {
    "seuil": (1320, 4151.6, 1316, 4129, -.078),
    "futaie": (944.3, 3606.4, 940, 3582, .17),
    "fourche": (724, 2979, 720, 2960, -.076),
    "pont-sud": (780, 2245, 780, 2207, .07),
    "lac": (-2737, 1110, -3220, 1110, -.076),
    "nord": (1230, -2180, 1230, -2650, -.051),
    "chute": (-3051, 573, -3080, 540, .211),
    "porte-s": (780, 1979, 780, 1950, .14),
    "ardoise": (783, 1913, 773, 1914, .01),
    "zumfut": (780, 1878, 780, 1820, .35),
    "tronc-n": (780, 1825, 780, 1796, .39),
    "tronc-se": (793, 1848, 821, 1866, .19),
    "tronc-so": (765, 1850, 739, 1866, .18),
    "escalier": (805, 1856, 821, 1866, .07),
    "porte-n": (785, 1733, 780, 1720, .08),
    "pont-ouest": (368, 1839, 340, 1841, -.014),
    "bois-brume": (1540, 2800, 1575, 2803, .103),
    "brume": (2048, 2919, 2060, 2920, .14),
    "camp-sud": (2081, 2920, 2114, 2920, .07),
    "bains": (2100, 2915, 2107, 2908, .03),
    "rotonde": (3180, 1918, 3200, 1900, .318),
    "ouest": (-4020, 1728, -4020, 1750, .45),
    "pierre": (2241, 3696, 2250, 3700, .09),
    "grotte": (-1318, 2940, -1338, 2940, .06),
    "camp-rive": (-890, 1768, -890, 1710, .047),
    "pont-lac": (-1908, 1665, -1936, 1630, .048),
    "rives": (-2571, 1167, -2580, 1160, .04),
    "bifurcation": (-2250, 790, -2370, 490, .01),
    "base": (-365, 622, -380, 580, .119),
    "gorge": (-2180, 100, -2090, 0, .142),
    "sources": (-2053, -166, -2065, -165, -.036),
    "dessell": (-1420, -2994, -1420, -3020, .14),
    "tour": (*PARVIS, *TOUR, .216),
    "toiles": (2560, -2560, 2600, -2560, .032),
    "cave": (2990, -1480, 3005, -1474, .09),
    "jetee": (1018.6, -2180, 1080, -2500, -.07),
    "port": (645, -2077, 645, -2110, .333),
    "belvedere": (3984, -623, 4040, -610, -.078),
    "colliers": (-3140, -2250, -3155, -2250, .19),
    "sous-bois": (-1970, 3690, -1954, 3701, -.15),
    "coteau": (-1150, -3590, *TOUR, .052),
}
# Aménagements à l'échelle de la promenade : aires régulières et marges
# de transition. On garde le relief V1 hors de ces petits raccords.
PLACES = [
    (1320, 4154, 23, 16, 14), (780, 1840, 143, 27, 12),
    (2096, 2920, 38, 17, 16), (-890, 1710, 52, 23, 17.4),
    (2560, -2560, 53, 17, 12.2), (-380, 580, 51, 22, 14.7),
    (-1420, -3020, 187, 39, 17.7), (-2580, 1160, 123, 27, 19.5),
    (-1080, -4140, 132, 25, 14), (3200, 1900, 41, 22, 23.7),
    (-4020, 1750, 35, 21, 9.3), (-1320, 2940, 40, 18, 18),
    (2990, -1480, 45, 28, 14.1), (2250, 3700, 34, 20, 16.7),
    (3990, -620, 37, 19, 17.2), (-1970, 3690, 34, 17, 16.4),
    (-3140, -2250, 45, 18, 11.0), (-2040, -170, 52, 20, 29.6),
    (645, -2110, 30, 21, 10.9),
]


def lire(nom):
    return json.loads(nom.read_text(encoding="utf-8"))


def registre(nom):
    with (DOSSIER / nom).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def lisse(x):
    v = np.clip(x, 0., 1.)
    return v*v*(3.-2.*v)


def cadre(x, z, rayon):
    i, j = (np.array((x, z))+R) / PAS
    r = rayon / PAS
    return np.s_[max(0, int(j-r)):int(j+r)+2, max(0, int(i-r)):int(i+r)+2]


def ponts(carte):
    for i, pont in enumerate(carte["ponts"]):
        a, b = np.array(pont["trace"])[[0, -1]]
        longueur = np.linalg.norm(b-a)
        axe = (b-a) / longueur
        # Les tabliers se prolongent sur la berge, sous le premier joint.
        yield a-axe*1.6, b+axe*(.4 if i == 3 else 1.6), pont["largeur"]


def vasque_haute(x,z):
    """Distance signée pour le lit supérieur de la chute et ses deux berges."""
    lac=(np.hypot((x+3055)/86.,(z-323)/117.)-1.)*86.
    chenal=np.maximum(abs(x+3080.)-12.6,390.-z)
    return np.minimum(lac,chenal)


def sol(carte):
    raw = gzip.decompress((DOSSIER / "hauteurs.r16.gz").read_bytes())
    h = np.frombuffer(raw, "<u2").reshape(N, N)
    z, x = np.mgrid[-R:R+1:PAS, -R:R+1:PAS]
    # Les zéros du raster désignent l'extérieur. La frange de la dernière
    # cellule se prolonge sur une corniche de pierre, hors de la clôture.
    h = np.where(h == 0, 6., h*.01-64.)
    rayon = np.hypot(x, z)
    h += (7.-h) * lisse((rayon-(R-65))/50.)
    for u, v, r, bord, y in PLACES:
        c = cadre(u, v, r+bord)
        dist = np.hypot(x[c]-u, z[c]-v)
        h[c] += (y-h[c])*lisse((r+bord-dist)/bord)
    # La chute sépare la vasque de tête et le lac inférieur.
    c = cadre(-3050, 372, 263)
    h[c] += 18*lisse((542-z[c])/16.)*lisse((243-np.hypot(x[c]+3050, z[c]-367))/56.)
    # Le miroir supérieur s'arrête sur le seuil. Resserrer les deux rives
    # au bec de la chute pour éviter une nappe suspendue dans la falaise.
    d = vasque_haute(x[c],z[c])
    poids = lisse((22.-d)/10.)*(z[c] <= 530.)
    h[c] += (19.+3.3*lisse((d+4.)/13.)-h[c])*poids
    for i, (a, b, largeur) in enumerate(ponts(carte)):
        c = cadre(*(a+b)*.5, 85)
        d = np.linalg.norm(b-a)
        u, v = (b-a)/d
        dx, dz = x[c]-a[0], z[c]-a[1]
        t, w = dx*u+dz*v, abs(dz*u-dx*v)
        # Deux rangs de sommets à la cote du bois donnent un appui sur
        # chaque rive. Le lit reste creux au milieu de la travée.
        l = np.maximum(0., np.minimum(t, d-t if i != 3 else t))
        poids = lisse((largeur/2+17-w)/9) * lisse((27+t)/17)
        if i != 3:
            poids *= lisse((d+27-t)/17)
        h[c] += (TABLIER-2.*lisse((l-9.7)/8.)-h[c])*poids
    return np.round(h, 2).astype("<f4")


def altitude(h, x, z):
    """Diagonale NE–SO du relief exporté. Aussi utilisée pour les pieds des arbres."""
    a, b = (np.asarray(x)+R)/PAS, (np.asarray(z)+R)/PAS
    i, j = np.floor(a).astype(int), np.floor(b).astype(int)
    u, v = a-i, b-j
    return np.where(u+v <= 1,
        h[j,i]*(1-u-v)+h[j,i+1]*u+h[j+1,i]*v,
        h[j+1,i+1]*(u+v-1)+h[j,i+1]*(1-v)+h[j+1,i]*(1-u))


def chemins(carte):
    # Même champ à 2 px/m que sur le 002. Un octet de distance normalisée,
    # les largeurs restant celles de chaque tracé, y compris au confluent.
    bord = 4160
    xs = np.arange(-bord, bord, .5)+.25
    brut = np.full((len(xs), len(xs)), 255, dtype="u1")
    for voie in carte["voies"]+carte["rues"]:
        for (u, v), (a, b) in zip(voie["trace"], voie["trace"][1:]):
            i = slice(*xs.searchsorted([min(u, a)-14, max(u, a)+14]))
            j = slice(*xs.searchsorted([min(v, b)-14, max(v, b)+14]))
            dx, dz = a-u, b-v
            if dx == dz == 0:
                continue
            x, z = xs[i]-u, xs[j, None]-v
            t = np.clip((dx*x+dz*z)/(dx*dx+dz*dz), 0., 1.)
            distance = np.hypot(x-dx*t, z-dz*t)*128./voie["largeur"]
            np.minimum(brut[j,i], np.minimum(255, distance+.5).astype("u1"), out=brut[j,i])
    return emballer(-bord, -bord, brut)


def pied_des_herbes(h):
    """Hauteurs en cm et réserve des places, échantillonnées par les brins courts."""
    z, x = np.mgrid[-R:R+1:PAS, -R:R+1:PAS]
    couvert = np.full(h.shape, 255, dtype=np.uint8)
    for u, v, r, _, _ in PLACES:
        if (u,v)==(-2040,-170): continue  # L'herbe monte aux sources.
        # Ces trois grands parvis sont bordés de jardins champêtres.
        r = {(1320,4154):5, (780,1840):75, (-2580,1160):103, (-1420,-3020):159}.get((u,v), r*.82)
        c = cadre(u, v, r+11)
        couvert[c] = np.minimum(couvert[c], lisse((np.hypot(x[c]-u,z[c]-v)-r)/10.)*255)
    couvert[(vasque_haute(x,z) < 4.) & (z <= 546.)] = 0
    cm = np.rint(h*100.).clip(0,65535).astype("<u2")
    raster = np.stack((cm & 255, cm >> 8, couvert), axis=-1).astype("u1")
    return zlib.compress(raster.tobytes(), 6)


def matrices(x, y, z, angle, largeur, hauteur):
    """Trois lignes de Transform3D, directement utilisables par MultiMesh."""
    a, b = largeur*np.cos(angle), largeur*np.sin(angle)
    zeros = np.zeros_like(x)
    return np.stack((a, zeros, b, x, zeros, hauteur, zeros, y, -b, zeros, a, z), axis=1).astype("<f4")


def planter(h, carte):
    semis = np.frombuffer(gzip.decompress(base64.b64decode(
        (DOSSIER / "semis.js").read_text("utf8").split('"')[1])), "u1").reshape(N, N)
    # La famille 2 correspond aux pins. 10 et 11 sont des rochers et
    # des buissons. L'écartement de la V1 prime sur la densité de dessin.
    j, i = np.nonzero(semis)
    r = np.random.default_rng(3123047)
    s = semis[j, i]
    x = i*PAS-R+r.uniform(-3.1, 3.1, len(i))
    z = j*PAS-R+r.uniform(-3.1, 3.1, len(i))
    y = altitude(h, x, z)
    famille = s//16
    cote = (s % 16)/11.
    genre = np.where(famille == 2, 1, np.where(famille >= 10, 3, 0))
    genre[(genre == 0) & (r.random(len(i)) < .29)] = 2
    genre[famille == 11] = 4
    bas = genre >= 3
    largeur = np.where(bas, .46+1.12*cote, .67+.62*cote)
    hauteur = np.where(bas, .31+1.04*cote, .79+.58*cote)
    haut_bois = ((z > 2730) & (z < 4470) & (x > 145) & (x < 1800) & ~bas)
    hauteur[haut_bois] = np.maximum(hauteur[haut_bois], 1.08)
    largeur[haut_bois] = np.maximum(largeur[haut_bois], 1.)
    # Garder les cimes sous la dalle. Réserver les pentes sommitales au minéral.
    hauteur = np.minimum(hauteur, (91-y)/31)
    ok = (hauteur > .43) & (y > 2.26) & (x*x+z*z < (R-19)**2)
    for u, v, rayon, bord, _ in PLACES:
        ok &= (x-u)**2+(z-v)**2 > (rayon+2)**2
    for px, pz, *_ in POSES.values():
        ok &= (x-px)**2+(z-pz)**2 > 6.5**2
    for a,b,w in ponts(carte):
        ok &= (x-a[0])**2+(z-a[1])**2 > 11.**2
        ok &= (x-b[0])**2+(z-b[1])**2 > 11.**2
    # Dégagement de la visée sur Dessell et la Tour sombre.
    ok &= ~((z < -3000) & (z > -4140) & (abs(x+1420+(z+3020)*.304) < 14))
    ok &= ~((vasque_haute(x,z) < 7.) & (z <= 546.))
    ok &= ~((z > 474) & (z < 575) & (abs(x+3080) < 58))
    ids = ((j//COTE)*41+i//COTE)*5+genre
    ordre = np.flatnonzero(ok)
    ordre = ordre[np.argsort(ids[ordre], kind="stable")]
    poses = matrices(x, y, z, r.uniform(-math.pi, math.pi, len(x)), largeur, hauteur)[ordre]
    index, bornes = np.unique(ids[ordre], return_index=True)
    lots = {}
    for cle, lot in zip(index, np.split(poses, bornes[1:])):
        lots.setdefault(int(cle//5), {})[int(cle % 5)] = lot
    return lots


def ecrire_secteurs(h, carte, f):
    """Les enregistrements se lisent séparément, sans déployer le disque au démarrage."""
    lots = planter(h, carte)
    dz, dx = np.gradient(h, PAS)
    normales = np.stack((-dx, np.ones_like(h), -dz), axis=-1)
    normales /= np.linalg.norm(normales, axis=-1, keepdims=True)
    z, x = np.mgrid[-R:R+1:PAS, -R:R+1:PAS]
    points = np.stack((x, h, z), axis=-1).astype("<f4")
    assert (N-1) % COTE == 0
    f.write(struct.pack("<4sIII", b"ZF03", COTE, PAS, R))
    secteurs = {}
    compte = [0]*5
    for j in range((N-1)//COTE):
        for i in range((N-1)//COTE):
            if math.hypot((i-20)*SECTEUR, (j-20)*SECTEUR) > R+SECTEUR*.71:
                continue
            c = np.s_[j*COTE:(j+1)*COTE+1, i*COTE:(i+1)*COTE+1]
            donnees = [points[c].tobytes(), normales[c].astype("<f4").tobytes()]
            cle = j*41+i
            n = [0]*5
            for typ, liste in lots.get(cle, {}).items():
                n[typ] = len(liste)
                compte[typ] += len(liste)
                donnees.append(liste.tobytes())
            plein = b"".join(donnees)
            compresse = zlib.compress(plein, 5)
            secteurs[str(cle)] = [f.tell(), len(compresse), len(plein), int(h[c].min() <= EAU), *n]
            f.write(compresse)
    return secteurs, compte


def repere(r):
    return float(r["x_est_m"]), float(r["y_sud_m"])


def plan(carte, h, secteurs, compte):
    lieux = {r["id"]: r for r in registre("reperes.csv")}
    assert set(lieux) == set(LIEUX) == set(POSES)
    assert list(PORTE) == lire(CARTE/"atelier.json")["raccords"]["entree"]["aplomb_m"]
    assert list(PORTE) == lire(CARTE.parent/"002-v1/atelier.json")["raccords"]["sortie"]["aplomb_m"]
    assert list(TOUR) == lire(CARTE/"atelier.json")["raccords"]["sortie"]["aplomb_m"]
    d = dict(format="aincrad.zumfut/1", nom="003   ·   La forêt des trois troncs",
             centre=[0,0,0], rayon=R, taille=SECTEUR, secteurs=secteurs, semis=compte,
             axe=[], annexes=[], stations=[], pieces=[], poses=[], lumieres=[], largeurs=[],
             contour=[[round(R*math.cos(i*math.tau/180), 2), round(R*math.sin(i*math.tau/180), 2)] for i in range(180)])
    for cle in LIEUX:
        r = lieux[cle]
        a, b = repere(r)
        x, z, u, v, angle = POSES[cle]
        y = TABLIER if cle in ("pont-lac", "pont-ouest", "pont-sud", "jetee") else altitude(h, x, z)
        d["stations"].append([r["nom"], a, b, r["interpretation"], cle, r["appui_principal"]])
        d["poses"].append([x,round(float(y), 4),z,u,v,angle])
    for i, voie in enumerate(carte["voies"]+carte["rues"]):
        ligne = voie["trace"]
        if i == 0:
            # La portion à l'intérieur du fût est traitée par le vestibule.
            d["axe"] = [[1320, 4151.6], *ligne[1:-13], list(PARVIS)]
            d["longueur"] = round(sum(math.dist(p,q) for p,q in zip(d["axe"], d["axe"][1:])), 2)
        else:
            d["annexes"].append(ligne)
        d["largeurs"].append(voie["largeur"])
        x, z = (d["axe"] if i == 0 else ligne)[0]
        d.setdefault("departs", []).append(round(float(altitude(h, x, z)), 3))
    d["pontons"] = [p["trace"] for p in carte["ponts"]]
    d["batiments"] = [[r["type"], *repere(r), float(r["largeur_m"]), float(r["profondeur_m"]),
                       math.radians(float(r["angle_horaire_deg"]))] for r in registre("implantations.csv")]
    assert len(d["batiments"]) == carte["implantations"]
    return d


def fond(h, f):
    """Fond en relief du plan. Les traits et les bâtiments sont dessinés en jeu."""
    from PIL import Image

    dz, dx = np.gradient(h, PAS)
    lumiere = np.clip((1.+1.8*dx+2.6*dz)/np.sqrt(1.+dx*dx+dz*dz), .38, 1.55)
    fond = np.interp(h, [1, 1.68, 2, 6, 12, 21, 33, 65, 87], [0, 0, 1, 2, 3, 4, 5, 6, 7])
    couleurs = np.array([[36,105,124],[129,173,136],[85,130,91],[55,95,71],
                         [47,80,62],[78,97,67],[139,125,94],[188,174,143]])
    a = np.stack([np.interp(fond, np.arange(8), col) for col in couleurs.T], -1)
    z,x = np.ogrid[-R:R+1:PAS, -R:R+1:PAS]
    a *= np.clip(lumiere[...,None], .53, 1.47)
    a[x*x+z*z >= R*R] = [10,34,45]
    Image.fromarray(np.uint8(a.clip(0,255))).save(f, format="PNG", optimize=True)


def fabriquer(dest, verifier):
    import io
    carte = lire(DOSSIER/"traces.json")
    assert carte["rayon"] == R and carte["emprise"] == 2*R
    h = sol(carte)
    with io.BytesIO() as b:
        secteurs, compte = ecrire_secteurs(h, carte, b)
        data = b.getvalue()
    d = plan(carte, h, secteurs, compte)
    with io.BytesIO() as f:
        fond(h, f)
        image = f.getvalue()
    fichiers = {
        "monde/zumfut.json": json.dumps(d, ensure_ascii=False, separators=(",",":")).encode()+b"\n",
        "monde/zumfut.bin": data, "monde/chemins_zumfut.bin": chemins(carte),
        "art/zumfut/carte.png": image, "monde/herbes_zumfut.bin": pied_des_herbes(h),
    }
    for nom, contenu in fichiers.items():
        p = dest / nom
        if verifier:
            if p.read_bytes() != contenu:
                raise ValueError(f"{nom} diffère de la carte et du relevé de construction")
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(contenu)
        print(nom, len(contenu), "octets")
    print(len(secteurs), "secteurs", compte, len(d["stations"]), "stations", d["longueur"], "m en surface")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verifier", action="store_true")
    parser.add_argument("--sortie", type=Path, default=ROOT/"jeu")
    args = parser.parse_args()
    fabriquer(args.sortie, args.verifier)
