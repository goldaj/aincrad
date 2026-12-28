"""Empreintes du semis FL01 pour le relais au-delà des ombres dynamiques.

Construire sur le semis déjà contrôlé. Le programme ne modifie ni les poses,
ni le masque des herbes, ni le relief. Une seule texture RG8 pour les deux
familles, dont les distances de visibilité diffèrent en jeu.
"""

import argparse
from hashlib import sha256
from pathlib import Path
import zlib

import numpy as np

from flore import ARBRES, HAUTEURS, MONDE, RAYONS, SOL0
from flore_controle import exige, ouvrir


COTE = 3840
PAS = 10240. / COTE
NOM = "ombres_futaie.bin"
# Les deux échelles de stockage sont aussi dans ombres_futaie.gdshaderinc.
PLAFOND = 40.
MIN_CARRE = -6.
PLAGE = 32.


def coordonnees(lignes):
    """Coordonnées mesurées depuis le centre du premier texel."""
    return ((lignes[:, 3].astype(float) + 2240.) / PAS - .5,
            (lignes[:, 11].astype(float) + 5280.) / PAS - .5)


def voisinage(lignes, rayons):
    """Indices de texels proches, puis écart en mètres sur les deux axes."""
    x, z = coordonnees(lignes)
    i = np.rint(x).astype(np.int32)
    j = np.rint(z).astype(np.int32)
    n = int(np.ceil(rayons.max() / PAS + .5))
    exige(min(i.min(), j.min()) >= n and max(i.max(), j.max()) < COTE-n,
          "Un disque sort de la texture des futaies")
    dx, dz = (i - x) * PAS, (j - z) * PAS
    # Une même case peut recevoir plusieurs empreintes. Regrouper les rayons
    # par pas entier au lieu de parcourir le carré maximal pour chaque pied.
    for a in range(-n, n+1):
        for b in range(-n, n+1):
            borne = np.hypot(max(0, abs(a)-.5), max(0, abs(b)-.5)) * PAS
            if borne > rayons.max():
                continue
            k = np.flatnonzero(rayons >= borne)
            yield k, j[k]+b, i[k]+a, dx[k]+PAS*a, dz[k]+PAS*b


def canopee(carte, lignes, genres):
    """Dôme elliptique de chaque essence, mesuré au-dessus de son pied."""
    x = np.hypot(lignes[:, 0], lignes[:, 8])
    z = np.hypot(lignes[:, 2], lignes[:, 10])
    c, s = lignes[:, 0]/x, lignes[:, 8]/x
    envergure = np.array([a.envergure for a in ARBRES])[genres]
    # Intégrer le bout des petites branches dans l'empreinte du texel.
    rx, rz = np.hypot(x*envergure, PAS*.43), np.hypot(z*envergure, PAS*.43)
    h = lignes[:, 15]
    exige(h.max() < PLAFOND, "Cime hors de la plage de hauteurs")
    for k, i, j, dx, dz in voisinage(lignes, 1.14*np.maximum(rx, rz)):
        u = (dx*c[k]+dz*s[k])/rx[k]
        v = (dz*c[k]-dx*s[k])/rz[k]
        # Le bord du houppier s'amincit. Seule l'enveloppe haute reste en R.
        cercle = u*u + v*v
        profil = np.clip(1.-cercle*(.20+.448*cercle), 0., 1.)
        valeur = np.rint(profil*h[k]*(255./PLAFOND)).astype("u1")
        np.maximum.at(carte, (i, j), valeur)


def pierres(carte, lignes, genres):
    """Distance quadratique au bord des roches, avant filtrage bilinéaire."""
    echelle = np.hypot(lignes[:, 0], lignes[:, 8])
    rayon = echelle*np.asarray(RAYONS)[genres]
    hauteur = lignes[:, 5]*np.asarray(HAUTEURS)[genres]
    # Une roche haute déborde un peu plus au pied de la face éclairée.
    carre = rayon*rayon+.12*hauteur*hauteur
    exige(carre.max() < -MIN_CARRE, "Bloc hors de la plage de rayons")
    for k, i, j, dx, dz in voisinage(lignes, np.sqrt(carre+PLAGE+MIN_CARRE)):
        d = dx*dx + dz*dz - carre[k]
        valeur = np.rint(np.minimum(255., (d-MIN_CARRE)*(255./PLAGE))).astype("u1")
        np.minimum.at(carte, (i, j), valeur)
    return carre


def verifier(carte, lignes, arbres, rochers, carre):
    """Échantillonner le centre de tous les sujets avec le filtre du jeu."""
    exige(carte.shape == (COTE, COTE, 2) and carte.dtype == np.uint8, "Carte RG8 attendue")
    for choix, canal in ((arbres, 0), (rochers, 1)):
        x, z = coordonnees(lignes[choix])
        i, j = np.floor(x).astype(np.int32), np.floor(z).astype(np.int32)
        a, b = x-i, z-j
        t = carte[:, :, canal]
        v = ((1.-b)*((1.-a)*t[j, i]+a*t[j, i+1]) + b*((1.-a)*t[j+1, i]+a*t[j+1, i+1])) / 255.
        if canal == 0:
            rapport = v*PLAFOND/lignes[choix, 15]
            coeur = lignes[choix, 15] >= 5.
            exige(np.quantile(rapport[coeur], .01) > .40, "Couronnes décentrées")
            print(f"{choix.sum()} cimes, couverture médiane au tronc {np.median(rapport):.3f}.")
        else:
            d = MIN_CARRE + PLAGE*v - PAS*PAS*(a*(1.-a)+b*(1.-b))
            # Le bord d'une autre pierre peut seulement réduire la distance.
            ecart = np.max(d+carre)
            exige(ecart <= .5*PLAGE/255. + 1.e-5, "Pied de roche décalé")
            print(f"{choix.sum()} pierres, surestimation maximale au centre {ecart:.4f} m².")


def calculer(jeu):
    lignes, genres = ouvrir(jeu)
    arbres = genres < SOL0
    rochers = (genres >= SOL0) & (genres < SOL0+len(RAYONS))
    carte = np.empty((COTE, COTE, 2), dtype="u1")
    carte[:, :, 0] = 0
    carte[:, :, 1] = 255
    canopee(carte[:, :, 0], lignes[arbres], genres[arbres])
    carre = pierres(carte[:, :, 1], lignes[rochers], genres[rochers]-SOL0)
    verifier(carte, lignes, arbres, rochers, carre)
    return carte.tobytes()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jeu", type=Path, default=MONDE.parent, help="Racine du jeu à relire")
    parser.add_argument("--sortie", type=Path, help="Dossier de sortie, par défaut monde dans le jeu")
    parser.add_argument("--verifier", action="store_true", help="Comparer au fichier existant sans l'écrire")
    args = parser.parse_args()
    cible = (args.sortie or args.jeu / "monde") / NOM
    brut = calculer(args.jeu)
    if args.verifier:
        donnees = cible.read_bytes()
        exige(zlib.decompress(donnees) == brut, "Carte de couvert périmée")
    else:
        cible.parent.mkdir(parents=True, exist_ok=True)
        donnees = zlib.compress(brut, level=8)
        cible.write_bytes(donnees)
    print(f"{NOM} · {len(brut)} octets RG8, {len(donnees)} compressés · {sha256(donnees).hexdigest()}")


if __name__ == "__main__":
    main()
