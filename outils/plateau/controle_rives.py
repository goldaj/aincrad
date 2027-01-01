"""Contrôler le cadrage d'une volée et les occultations depuis une pose enregistrée.

Utilisation directe pour l'escalier des douves du 001. Pour un autre lieu,
fournir un relevé avec --releve. Le modèle et les coordonnées sont ceux
de l'intérieur, en mètres. Les lectures manuelles restent en pixels du plan.
Le registre X se lit dans jeu/monde/X.json avec les modèles de jeu/art/X/.
"""

from argparse import ArgumentParser
import json
from math import hypot, isfinite
from pathlib import Path

from cadrage import Cadre, impacts
from surfaces import surfaces

RACINE = Path(__file__).resolve().parents[2]

# Épisode 12 de 2012, 07 min 40 s, image fournie AJ12-0460000.
# Les deux traits se prolongent jusqu'au bord haut de l'image.
DOUVES = {
    "registre": "interieurs_001",
    "lieu": "douves",
    "vue": "escalier",
    "volee": 2,
    "largeur": 554,
    "format": [16, 9],
    "lignes": [[0, 264, 383], [285, 1, 548]],
    "marge": 5,
    "surface": "Escaliers_0",
    # Limites du modèle en mètres. Les joints de grès (20) du doubleau
    # doivent rester dans l'ellipse des claveaux. Tolérance de pose de 2 cm.
    "sommets": [["Voûtes_0", 20, -2.08, -2.04]],
    "temoins": [[327, 12], [324, 103], [238, 121], [318, 218], [471, 237], [280, 264], [54, 268]],
}


def rives(cadre, volee, taille, ligne):
    """Prolonger chaque droite, puis la couper à l'ordonnée mesurée."""
    x, y, z, a, b, c, largeur = volee
    d = hypot(a - x, c - z)
    if d < 1.0e-5 or largeur <= 0:
        raise ValueError("Volée sans longueur ou sans largeur")
    u, v = (c - z) * largeur / (2 * d), (x - a) * largeur / (2 * d)
    resultats = []
    for signe in (-1, 1):
        p, q, _ = cadre.projeter((x + signe * u, y, z + signe * v))
        s, t, _ = cadre.projeter((a + signe * u, b, c + signe * v))
        if abs(t - q) < 1.0e-6:
            raise ValueError("Rive parallèle à la ligne de mesure")
        resultats.append(taille[0] * (p + (s - p) * (ligne / taille[1] - q) / (t - q)))
    return sorted(resultats)


def verifier_sommets(objet, cotes):
    """Tester la cote maximale d'une couche sans confondre voûte, pierre et plaquage."""
    for nom, matiere, bas, haut in cotes:
        for cle, pts, _, couches in surfaces(objet, nom):
            if cle == nom:
                h = pts[couches == matiere, 1]
                if not len(h) or not bas <= h.max() <= haut:
                    raise ValueError(f"{nom} · couche {matiere}, sommet absent ou hors de [{bas}, {haut}] m")
                print(f"{nom} · sommet de la couche {matiere} à {h.max():.3f} m")
                break
        else:
            raise ValueError(f"{nom} · maillage absent")


def verifier(jeu, releve):
    nom = releve["lieu"]
    registre = releve["registre"]
    if any(not ident or Path(ident).name != ident or ident in (".", "..") for ident in (nom, registre)):
        raise ValueError("Identifiant de lieu ou de registre incorrect")
    data = json.loads((jeu / "monde" / (registre + ".json")).read_text("utf8"))
    d = data["lieux"][nom]
    numero = releve["volee"]
    if not 1 <= numero <= len(d["volees"]):
        raise ValueError("Numéro de volée hors registre")
    volee = d["volees"][numero - 1]
    pose = d["vues"][releve["vue"]]
    if len(pose) > 8 and pose[8] != 0:
        raise ValueError("Une translation verticale de caméra exige un relevé dans ce repère")
    a, b = releve["format"]
    w = releve["largeur"]
    if not all(isfinite(x) and x > 0 for x in (a, b, w)) or not (0 <= releve["marge"] < w):
        raise ValueError("Format ou marge de lecture incorrects")
    h = w * b / a
    cadre = Cadre(pose[:6], pose[6], a / b, roulis=pose[9] if len(pose) > 9 else 0.0)
    ecarts = []
    lignes = releve["lignes"]
    if len({l[0] for l in lignes}) < 2 or not releve["temoins"]:
        raise ValueError("Relever deux hauteurs et au moins un témoin visible")
    for ligne, gauche, droite in lignes:
        if not (0 <= ligne <= h and gauche < droite):
            raise ValueError("Traits de rive inversés ou hauteur hors cadre")
        g, droite_vue = rives(cadre, volee, (w, h), ligne)
        ecarts.extend((abs(g - gauche), abs(droite_vue - droite)))
        print(f"y = {ligne:g} px · rives en {g:.2f} et {droite_vue:.2f} px")
    if not all(map(isfinite, ecarts)) or max(ecarts) > releve["marge"]:
        raise ValueError(f"Rives déplacées de {max(ecarts):.2f} px au maximum")
    rayons = [(x / w, y / h) for x, y in releve["temoins"]]
    if not all(0 <= u <= 1 and 0 <= v <= 1 for u, v in rayons):
        raise ValueError("Témoin hors cadre")
    objet = jeu / "art" / registre / (nom + ".glb")
    verifier_sommets(objet, releve.get("sommets", []))
    touches = impacts(cadre, objet, (0, 0, 0), rayons, limite=8)
    for pixel, serie in zip(releve["temoins"], touches, strict=True):
        # Le plan des appuis physiques est invisible en jeu.
        touche = next((k[1] for k in serie if not k[1].startswith("Appuis_")), None)
        if touche != releve["surface"]:
            raise ValueError(f"{nom} · {pixel} atteint {touche} au lieu de {releve['surface']}")
    print(f"{nom} · écart maximal {max(ecarts):.2f} px, {len(touches)} impacts sur {releve['surface']}")


if __name__ == "__main__":
    args = ArgumentParser(description=__doc__)
    args.add_argument("--releve", type=Path)
    opt = args.parse_args()
    verifier(RACINE / "jeu", json.loads(opt.releve.read_text("utf8")) if opt.releve else DOUVES)
