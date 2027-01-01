"""Lumière de fenêtres pour un intérieur posé dans la rue.

Le GLB local sert à la fois aux deux projections métriques et à la grille
d'ambiances. Elle n'a pas d'UV de dépliage et reste attachée au bâtiment.
"""

import argparse
import json
from math import cos, sin, pi
from pathlib import Path
import struct
import zlib

import numpy as np
from ombres_rues import eclairer, lignes
from surfaces import surfaces, verifier_surfaces

RACINE = Path(__file__).resolve().parents[2]
# Deux extrémités de la course du soleil de rendu/panorama.gd, axe Y vertical.
SOLEILS = ((-0.767, 0.771, 0.516), (-0.85, 0.245, -0.41))
PAS = 1 / 7
GRAIN = 1 / 48
TETE = struct.Struct("<4s3I4f")
PLAN = struct.Struct("<2I5f")


def remplir(volume, triangles):
    """Tracer dans toutes les directions, y compris les murs à l'aplomb.

    Prendre comme base le plus long segment. Le nombre de rangs dépend
    de la hauteur et non de la longueur d'une très longue poutre mince.
    """
    for k in range(0, len(triangles), 1024):
        t = triangles[k : k + 1024]
        ab = np.roll(t, -1, axis=1) - t
        longueurs = (ab**2).sum(axis=2)
        i = longueurs.argmax(axis=1)
        idx = (i[:, None] + np.arange(3)[None, :]) % 3
        a, b, c = np.take_along_axis(t, idx[:, :, None], axis=1).transpose(1, 0, 2)
        base = np.maximum(1e-6, np.sqrt(longueurs.max(axis=1)))
        haut = np.linalg.norm(np.cross(b - a, c - a), axis=1) / base
        n = np.maximum(1, np.ceil(haut * 1.55).astype("i"))
        tri, rang = lignes(np.zeros_like(n), n)
        v = (rang / n[tri]).astype("f")
        m = np.maximum(1, np.ceil(base[tri] * (1 - v) * 1.55).astype("i"))
        # Éviter les grands tableaux temporaires d'un plateau d'un seul tenant.
        for j in range(0, len(m), 2048):
            ligne, u = lignes(np.zeros_like(m[j : j + 2048]), m[j : j + 2048])
            ligne += j
            q = tri[ligne]
            h = v[ligne, None]
            g = (u / m[ligne]).astype("f")[:, None]
            point = (a[q] + g * (b[q] - a[q])) * (1 - h) + c[q] * h
            # Stabiliser la limite des cellules en simple précision
            # (1 m / (1/7 m) peut arrondir juste sous la septième).
            pos = np.floor(point + 1e-5).astype("i")
            ok = ((pos >= 0) & (pos < np.array(volume.shape[::-1], "i"))).all(axis=1)
            x, y, z = pos[ok].T
            volume[z, y, x] = 1


def filtrer(tableau, rayon):
    """Moyenne séparable en trois passes sans bouclage sur la rive opposée."""
    for axe in (2, 0, 1):
        a = np.moveaxis(tableau, axe, 0)
        prefixe = np.pad(a, ((rayon + 1, rayon), (0, 0), (0, 0)))
        np.cumsum(prefixe, axis=0, out=prefixe)
        span = 2 * rayon + 1
        tableau = np.moveaxis((prefixe[span:] - prefixe[:-span]) / span, 0, axe)
    return tableau


def direction(soleil, angle):
    x, y, z = soleil
    return (cos(angle) * x + sin(angle) * z) / y, (cos(angle) * z - sin(angle) * x) / y


def projection(coques, soleil, angle, origine, dim, pixel):
    dx, dz = direction(soleil, angle)
    bas = origine[[0, 2]] - np.maximum(0, np.array([dx, dz])) * dim[1] * PAS
    taille = dim[[0, 2]] * PAS + np.abs([dx, dz]) * dim[1] * PAS
    w, h = np.ceil(taille / pixel).astype(int)
    fond = np.full((h, w), -8.0, "f")
    for p, t in coques:
        x, y, z = p.astype("d").T
        uv = np.array([(x - bas[0] - y * dx) / pixel - 0.5, (z - bas[1] - y * dz) / pixel - 0.5, y]).T
        for i in range(0, len(t), 3072):
            eclairer(fond, uv[t[i : i + 3072]])
    return fond, (w, h, dx, dz, *bas, pixel)


def traverser(carte, repere, origine, dim):
    """Diffuser le faisceau dans les cellules d'air. Les surfaces gardent la carte fine."""
    w, h, dx, dz, u0, v0, pixel = repere
    x, y, z = [(np.arange(n, dtype="f") + 0.5) * PAS + t for t, n in zip(origine, dim)]
    ix = np.floor((x[None, :] - u0 - dx * y[:, None]) / pixel).astype("i")
    iz = np.floor((z[:, None] - v0 - dz * y[None, :]) / pixel).astype("i")
    if min(ix.min(), iz.min()) < 0 or ix.max() >= w or iz.max() >= h:
        raise ValueError("Échantillon hors de la projection de la pièce")
    libre = (y[None, :, None] > carte[iz[:, :, None], ix[None, :, :]] + 0.028).astype("f")
    return filtrer(libre, 1)


def exprimer(origine, valeurs, cartes):
    dz, dy, dx, _ = valeurs.shape
    entete = TETE.pack(b"JOU1", dx, dy, dz, *origine, PAS)
    contenu = np.rint(valeurs.clip(0, 1) * 255).astype("u1").tobytes()
    for ombre, plan in cartes:
        entete += PLAN.pack(*plan)
        contenu += ombre.astype("<f2").tobytes()
    return entete + zlib.compress(contenu, 5)


def eclairer_piece(source, volume, angle):
    origine = np.array([-volume[0] - 0.38, 0.0, -volume[2] - 0.38], dtype="f")
    dim = np.ceil(np.array([-2 * origine[0], volume[1] + 0.19, -2 * origine[2]]) / PAS).astype("i")
    pleins = np.zeros(tuple(dim[::-1]), "f")
    jours = np.zeros_like(pleins)
    coques = []
    for nom, p, t, _ in surfaces(source):
        if nom.startswith("Contacts_"):
            continue
        verre = nom.startswith("Verre_")
        if not verre:
            coques.append((p, t))
        remplir(jours if verre else pleins, ((p - origine) / PAS)[t])
    if not coques or not jours.any() or not pleins.any():
        raise ValueError(f"{source.stem} · pièce sans fenêtres ou sans enveloppe")
    # Une lame de mur seule n'est pas un angle rentrant. Mesurer aussi
    # la masse alentour, sans assombrir le centre des pans libres.
    fin = filtrer(pleins, 1)
    large = filtrer(filtrer(pleins, 3), 2)
    contact = 1.53 * np.maximum(0.0, fin - 0.184) + 1.66 * np.maximum(0.0, large - 0.135)
    jour = filtrer(jours, 4)
    ciel = 6.37 * filtrer(jour, 4) + 7.61 * filtrer(filtrer(jour, 9), 9)
    valeurs = [1 - contact, ciel]
    cartes = []
    for soleil, pixel in zip(SOLEILS, (GRAIN, GRAIN * 1.58)):
        ombre, repere = projection(coques, soleil, angle, origine, dim, pixel)
        lumiere = traverser(ombre, repere, origine, dim)
        valeurs.append(lumiere)
        cartes.append((ombre, repere))
    return exprimer(origine, np.stack(valeurs, axis=-1), cartes)


def fabriquer(jeu, ident, plan, murs, verifier=False):
    nom = ident.replace("-", "_")
    source = jeu / "art/logis" / (nom + ".glb")
    sortie = jeu / "monde" / ("jour-" + nom + ".bin")
    verifier_surfaces(source)
    angle = plan["plan"][4] + (pi if plan["facade"] < 0 else 0)
    data = eclairer_piece(source, (murs[0], plan["egout"], murs[1]), angle)
    if verifier:
        avant = sortie.read_bytes()
        k = TETE.size + len(SOLEILS) * PLAN.size
        if data[:k] != avant[:k] or zlib.decompress(data[k:]) != zlib.decompress(avant[k:]):
            raise ValueError(f"Relire le calcul de {sortie.name}")
    else:
        sortie.parent.mkdir(parents=True, exist_ok=True)
        sortie.write_bytes(data)
    print(ident, len(data), "octets de lumière", flush=True)


# Points choisis dans le repère du menuisier pour relire les éclairages rasants.
# Œil x,z puis motif x,y,z et champ vertical. Y est mesuré depuis le pivot du GLB.
OUVRAGES = {
    "restaurant": (-0.31, 0.53, 0.931, 1.918, -2.459, 50),
    "logement": (0.32, 0.514, 0.62, 1.598, -2.189, 55),
    "auberge-h": (-0.793, 0.033, 0.669, 1.871, -3.085, 54),
    "maison-est": (0.112, 0.246, 1.092, 1.302, -1.942, 49),
    "maison-sud": (-0.263, 0.04, 1.042, 1.384, -2.105, 50),
    "objets-h": (0.48, -0.529, -0.142, 1.22, -1.84, 48),
    "armes-h": (-0.626, 0.311, -0.366, 3.205, -4.084, 48),
    "maison-verger": (0.271, 0.69, 0.411, 2.946, -3.932, 43),
    "maison-ouest": (-0.81, 0.367, 1.294, 3.031, -3.94, 39),
    "etable": (0.37, 1.79, -2.017, 2.504, -1.028, 53),
}


def regards(ident, plan, fiche, ouvrages=OUVRAGES):
    """Transposer le regard dans le monde, y compris pour une façade retournée."""
    x, z, _, _, angle = plan["plan"]
    angle += pi if plan["facade"] < 0 else 0
    a, b = fiche["murs"]
    resultat = {}

    def monde(u, h, v):
        return x + u * cos(angle) - v * sin(angle), plan["sol"] + h, z + u * sin(angle) + v * cos(angle)

    def vue(nom, u, v, tx, ty, tz, champ, sol=0.45):
        pose = (*monde(u, sol + 1.67, v), *monde(tx, ty, tz), champ, 0)
        resultat[ident + "_" + nom] = [round(k, 5) for k in pose]

    vue("seuil", 0, b - 1.11, 0, 1.75, -b, 75)
    vue("ouest", 0.56, 0, -a, 1.45, 0.23, 69)
    vue("est", -0.56, 0, a, 1.56, 0.23, 69)
    if fiche["escalier"]:
        h = fiche["etage"]
        vue("comble", 2.732, -0.27, -a, h + 1.24, 0.07, 72, h)
        vue("retour", -2, 0.35, a, h + 1.13, 0.07, 68, h)
    if ident in ouvrages:
        vue("ouvrage", *ouvrages[ident])
    return resultat


def epreuve():
    # Deux plans dans l'axe du rayon. Le meneau doit porter sur le premier
    # sans imprimer sa silhouette sur le sol voisin, même vers le bord.
    a = np.array(
        [(0, 0, 0), (0, 0, 3), (3, 0, 0), (3, 0, 3), (1, 1, 0), (1, 1, 3), (1.3, 1, 0), (1.3, 1, 3)], "f"
    )
    t = np.array([[0, 1, 2], [2, 1, 3], [4, 5, 6], [6, 5, 7]])
    origine = np.zeros(3, "f")
    dim = np.full(3, 21, "i")
    v = np.zeros(tuple(dim), "f")
    remplir(v, (a / PAS)[t])
    assert np.all(v[2:19, 0, 2:19] == 1) and v[11, 7, 7] and not v[11, 7, 13]
    ombre, plan = projection([(a, t)], (0.5, 1, 0), 0, origine, dim, 1 / 32)
    assert ombre[50, 66] == 1 and ombre[50, 82] == 0
    f = traverser(ombre, plan, origine, dim)
    assert f[8, 3, 5] < 0.67 and f[8, 3, 11] > 0.99
    assert np.allclose(direction((0, 1, -1), pi / 2), (-1, 0))
    assert np.allclose(direction((0.5, 1, 0.25), pi), (-0.5, -0.25))


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    mode = args.add_mutually_exclusive_group()
    mode.add_argument("--verifier", action="store_true")
    mode.add_argument("--epreuve", action="store_true")
    mode.add_argument("--regards", type=Path, help="Nouveau fichier JSON de prises de vue pour viser.gd")
    args.add_argument("maisons", nargs="*")
    opt = args.parse_args()
    epreuve()
    if not opt.epreuve:
        jeu = RACINE / "jeu"
        plans = {p["id"]: p for p in json.loads((jeu / "monde/quartier.json").read_text("utf8"))["batis"]}
        fiches = json.loads((jeu / "monde/logis.json").read_text("utf8"))
        poses = {}
        for cle in opt.maisons or fiches:
            if cle not in fiches or cle not in plans:
                args.error(f"Maison inconnue {cle}")
            if opt.regards:
                poses.update(regards(cle, plans[cle], fiches[cle]))
            else:
                fabriquer(jeu, cle, plans[cle], fiches[cle]["murs"], opt.verifier)
        if opt.regards:
            with opt.regards.open("x", encoding="utf8") as f:
                json.dump(poses, f, ensure_ascii=False, indent=1)
            print(len(poses), "regards de contrôle")
