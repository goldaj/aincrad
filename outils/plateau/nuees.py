"""Volume sous le premier plateau. Densité et ombres à deux incidences du soleil."""
from argparse import ArgumentParser
from itertools import product
from pathlib import Path
import numpy as np

from terrain import MONDE, save_bin

COTE = 192
COUPES = 64
PAS = 19.5


def cellules(nombre, semence):
    """Distance au germe le plus proche dans un pavage de cubes de côté un."""
    assert COTE % nombre == 0 and nombre % 3 == 0
    rng = np.random.default_rng(semence)
    # Le faible retrait laisse chaque sommet approché par le voisinage 3×3×3.
    coeurs = rng.uniform(.14, .86, (nombre//3, nombre, nombre, 3)).astype("f4")
    k = COTE//nombre
    base = (np.arange(k, dtype="f4")+.5)/k
    x = base[None, None, None, None, None, :]
    y = base[None, None, None, :, None, None]
    z = base[None, :, None, None, None, None]
    d = np.ones((nombre//3,k,nombre,k,nombre,k), dtype="f4")
    for dz, dy, dx in product((-1, 0, 1), repeat=3):
        q = np.roll(coeurs, (-dz,-dy,-dx), (0,1,2))
        u, v, w = (t[:,None,:,None,:,None] for t in np.moveaxis(q, 3, 0))
        carre = ((x-dx)-u)**2+((y-dy)-v)**2+((z-dz)-w)**2
        np.minimum(d, carre, out=d)
    return 1.-np.sqrt(d.reshape(COUPES,COTE,COTE))


def eclairement(nappe, normale, direction):
    """Transmission à travers les nuées entre un voxel et la lumière."""
    x, y, z = np.asarray(direction)/np.linalg.norm(direction)
    total = np.zeros_like(nappe)
    for a, b in ((0, 1), (1, 2), (2, 4), (4, 6), (6, 9), (9, 13), (13, 18), (18, 24)):
        t = .5*(a+b)
        dx, dz, dh = round(-x*t), round(-z*t), round(y*t)
        p = np.roll(nappe, (dh, dz, dx), (0,1,2))
        if dh:
            p[:dh] = 0.
        total += (b-a)*p
    cosinus = np.clip(.548+.596*(x*normale[0]+y*normale[1]+z*normale[2]), 0., 1.)
    return (.236+.764*cosinus)*np.exp(-.011*PAS*total)


def produire():
    # Champ 3 744 × 3 744 × 1 248 m. X et Z bouclent. Les première et
    # dernière coupes restent vides sur l'axe vertical orienté vers le bas.
    h = (np.arange(COUPES, dtype="f4")[:,None,None]+.5)/COUPES
    x = (np.arange(COTE, dtype="f4")[None,:]+.5)*(2*np.pi/COTE)
    z = x.T
    socle = .115*np.cos(x+2*z)+.127*np.sin(2*x-.6*np.cos(4*z))
    b = 1.174*(cellules(6,87219)-.497)+.612*(cellules(12,42775)-.527)
    b += .317*(cellules(24,1581)-.5)+.154*(cellules(48,91289)-.5)
    b += socle
    b += (h-.578)*1.1
    b = np.minimum(b, np.minimum((h-.078)*3.35, (.912-h)*6.07))
    relief = np.clip((b+.155)/.481, 0., 1.)
    nappe = np.clip((b+.066)*4.7, 0., 1.)
    nappe *= nappe*(3.-2.*nappe)
    # Les axes horizontaux sont périodiques, mais pas la hauteur.
    dx = np.roll(b, 1, 2)-np.roll(b, -1, 2)
    dh = 2*np.gradient(b, axis=0)
    dz = np.roll(b, 1, 1)-np.roll(b, -1, 1)
    n = np.sqrt(.0003+dx*dx+dh*dh+dz*dz)
    normale = dx/n, dh/n, dz/n
    soleil = eclairement(nappe, normale, (-.767,.771,.516))
    soir = eclairement(nappe, normale, (-.85,.245,-.41))
    # Le dernier canal estime la lumière diffuse venant du ciel.
    voute = np.exp(-.006*PAS*nappe.cumsum(axis=0))
    bloc = np.stack((relief, soleil, soir, voute), axis=-1)
    # Le grain fin se dessine dans le matériau. Ne rien conserver dans les vides.
    bloc[relief == 0.] = 0
    return np.rint(255*bloc).astype("u1")


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--sortie", type=Path, default=MONDE/"nuees.bin")
    args = cli.parse_args()
    bloc = produire()
    save_bin(args.sortie, bloc)
    print(COUPES, "coupes volumétriques sur", bloc.nbytes//1048576, "Mio")
