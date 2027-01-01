"""Plan de pose des rues du 006. Unités du jeu en mètres, X est, Z sud.

Le numéro d'implantation est l'indice de la ligne du dessin, à partir de zéro
hors en-tête. Les maisons de la place et les arbres relèvent d'autres scènes.
"""
import csv
from math import cos, pi
from random import Random

X0, Z0, RAYON = 2200., -2420., 338.
PAS = RAYON / 7
LARGEUR = 13.6
# Nom, niveaux, teinte du corps, pierre d'angle, laque, variante de corniche.
# Le chiffre des étages ne comprend pas les petits abris de terrasse.
PIERRE = (
    (2, "aba9a4", "d3cbbb", "427374", 0), (3, "9e9c9b", "e2d4be", "427996", 1),
    (4, "92969f", "cdc6c2", "7c4852", 2), (3, "bbb9b0", "d8cdaf", "365e62", 3),
    (3, "8c9295", "c4c0ad", "43697e", 4), (2, "a9a197", "e3d3bd", "a35b36", 5),
    (4, "b3aca8", "d5cebf", "3e567b", 6), (2, "929393", "d3c9b5", "7d5055", 7),
    (4, "999fac", "d3d5cc", "2e756c", 1), (3, "a49d97", "e0cba6", "ad683b", 6),
)
BOIS = (
    (2, "9b6949", "dec094", "43796b", 4), (2, "935e48", "b68056", "425e73", 7),
    (3, "a67751", "cdac7d", "953e42", 6), (2, "855847", "d0a470", "a75336", 0),
    (3, "936747", "c5a672", "38665d", 3), (4, "95614b", "c5aa86", "4d5169", 5),
)
# Deux emprises spécifiques. Leur géométrie se remplace indépendamment.
AUBERGES = {
    "auberge": ("ChambresEst", -pi/2, (2, "aea39a", "dfcdab", "34626d", 2)),
    "hotel": ("BlancheNord", 0., (4, "e6e1d6", "f7eaca", "655875", 5)),
}


def lisse(a, b, x):
    t = max(0., min(1., (x-a)/(b-a)))
    return t*t*(3.-2.*t)


def sol(z):
    return 15.+9.*lisse(-2490., -2576., z)-6.*lisse(-2330., -2265., z)


def parcelles(racine):
    chemin = racine/"docs/cartes/006-v1/donnees/implantations.csv"
    with chemin.open(encoding="utf-8-sig", newline="") as f:
        for i, ligne in enumerate(csv.DictReader(f, strict=True)):
            x, z = float(ligne["x_est_m"]), float(ligne["y_sud_m"])
            if not 56. < max(abs(x-X0), abs(z-Z0)) <= RAYON:
                continue
            typ = ligne["type"]
            if typ not in ("toit", "kiosque", *AUBERGES):
                continue
            l, e = float(ligne["largeur_m"]), float(ligne["profondeur_m"])
            if float(ligne["angle_horaire_deg"]) % 180:
                l, e = e, l
            yield i, typ, x, z, l, e


def implantation(parcelle):
    i, typ, x, z, l, e = parcelle
    r = Random(60643+191*i)
    if typ == "kiosque":
        y = sol(z-e*.4108)
        return f"Halle{i%3}", (x, y, z), 0., l/10., e/10., None, None
    if typ in AUBERGES:
        cle, angle, profil = AUBERGES[typ]
        if angle:
            l, e = e, l
        return cle, (x, sol(z+cos(angle)*e/2), z), angle, 1., 1., profil, 8+(typ=="hotel")
    bois = z > -2310. or (z > -2355. and r.random() < .47)
    genre = BOIS if bois else PIERRE
    k = r.randrange(len(genre))
    cle = ("Cedre" if bois else "Gres") + str(k)
    # La rue des échoppes oriente les vitrines par paires. Lorsque le
    # terrain s'abaisse sous l'îlot, le seuil est posé sur le côté amont.
    dx = (x-X0) - round((x-X0)/PAS)*PAS
    dz = (z-Z0) - round((z-Z0)/PAS)*PAS
    est = x > 2256. and abs(z-Z0) < 70.
    grande = abs(z-Z0) < 22.
    if sol(z-e/2)-sol(z+e/2) > .27:
        angle = pi
    elif (est and not grande and abs(dx) < 20.) or (not grande and r.random() < .5):
        angle = pi/2 if dx > 0 else -pi/2
        l, e = e, l
    else:
        angle = pi if dz > 0 else 0.
    # L'entrée de plain-pied est en retrait de 44 cm sur le gabarit.
    y = sol(z+cos(angle)*e*(.5-.44/LARGEUR))
    commerce = est or ((abs(x-X0)<22. or grande) and r.random()<.78) or r.random()<.16
    porte = r.randrange(4,8) if commerce else r.randrange(4)
    return cle, (x, y, z), angle, l/LARGEUR, e/LARGEUR, genre[k], porte


def portes(cote):
    """Coordonnée le long du mur, jour entre les piles, famille.

    Les deux axes majeurs traversent l'enceinte. Le tracé courbe du chemin
    0 traverse aussi la muraille à l'ouest, avec le dernier accès de biais.
    """
    for j in range(-6, 7):
        if cote == "nord" and j == -2:
            yield 2110., 30., "Levant"
        elif cote == "ouest" and j == 4:
            yield -2235.45, 28., "Levant"
        else:
            c = X0 if cote in ("nord", "sud") else Z0
            yield round(c + PAS*j, 2), (16. if j == 0 else 7.6), ("Avenue" if j == 0 else "Rue")
