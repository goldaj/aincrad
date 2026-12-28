"""Allées de la Cité, seuils des bourgs et empreintes sur le plan de promenade.

Un canal de 1,50 m, indépendant du relief physique et des courbes de l'atlas.
La sous-couche des façades et le pavé de leurs accès se lisent séparément.
"""
from argparse import ArgumentParser
import math
from pathlib import Path
import zlib

import numpy as np
from PIL import Image, ImageDraw

from bati_plan import HABITAT, RANGS_CULEES, SOLS, abords, maisons, citadins, enceinte
from chemins import THEATRE
from dalhari import abords_rezeru, venelles_rezeru
import parcs
import eperon
from terrain import HORUNKA, MONDE, NX, NZ, PAS, N, save_bin

LARGEUR, HAUTEUR, METRE = 3840, 2816, 1.5
X0, Z0 = -2880, 1200
FINESSE = 3


# La Cité tient dans les 2 560 premières lignes. Quatre carrés de 384 m
# s'ajoutent à la suite, sans mettre le reste du disque à ce pas.
ENCARTS = [(-4072, 2726), (266, -3083), (825, -450),
           (eperon.CENTRE[0]+HORUNKA[0], eperon.CENTRE[1]+HORUNKA[1])]


def pixel(x, z):
    if x < X0 or z < Z0:
        slot = 0 if x < X0 else 1 if z < -2200 else 2 if x>0 else 3
        u, v = ENCARTS[slot]
        assert max(abs(x-u), abs(z-v)) < 185.
        dx, dz = x-u+192.+384.*slot, z-v+192.+3840.
    else:
        dx, dz = x-X0, z-Z0
    return round(dx*FINESSE/METRE-.5), round(dz*FINESSE/METRE-.5)


def rectangle(x, z, w, h, a):
    c, s = math.cos(a), math.sin(a)
    return [pixel(x+u*c-v*s, z+u*s+v*c)
            for u, v in [(-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2, h/2)]]


def galerie_est():
    """Seuil de la galerie tangentielle ouverte dans la pile ouest de Porte2."""
    porte = next(p for p in enceinte() if p.nom == "Porte2")
    c, s = math.cos(porte.angle), math.sin(porte.angle)
    # La voûte entre les jambages va de −37,84 à −17,36 m, autour de
    # v = −7,94 m. Évasement vers le boulevard, retour contre la tour.
    contour = [(-46.5, -12.8), (-44.5, -15.2), (-41., -17.45),
               (-24.5, -17.45), (-15.5, -17.45), (-10.5, -14.),
               (-10.5, 1.5), (-39., 1.5), (-44.5, -2.), (-46.5, -5.7)]
    return [(porte.x+u*c-v*s, porte.z+u*s+v*c) for u, v in contour]


def compiler(source=MONDE):
    sol = np.frombuffer(zlib.decompress((source/"plateau_sol_rgba.bin").read_bytes()), "u1").reshape(N, N, 4)
    image = Image.new("L", (LARGEUR*FINESSE, HAUTEUR*FINESSE))
    plume = ImageDraw.Draw(image)
    facades, volumes = [], []
    acces = 0

    def dalle(x, z, rayon, ton=127):
        plume.ellipse([pixel(x-rayon, z-rayon), pixel(x+rayon, z+rayon)], fill=ton)

    def lien(pts, largeur, ton=127):
        plume.line([pixel(*p) for p in pts], fill=ton, width=round(largeur*FINESSE/METRE), joint="curve")

    # Le quatrième encart donne une sente de terre sans talus de route.
    # Les bords de l'herbe et les pas lisent la même empreinte.
    sentier=[(x+HORUNKA[0],z+HORUNKA[1]) for x,z in eperon.sente()]
    lien(sentier, 3.5, 91)
    for i,rayon in [(0,2.4),(29,1.88),(62,1.91),(-1,2.73)]:
        dalle(*sentier[i],rayon,91)
    plume.polygon([pixel(*p) for p in galerie_est()], fill=127)
    # Le rectangle clair derrière la rue du sud rejoint les six arbres
    # existants. La fosse autour de chacun reste hors de l'emprise du pavé.
    import placette
    x, z, l, p = placette.PARVIS
    plume.polygon(rectangle(x+l*.5, z+p*.5, l, p, 0.), fill=127)
    for x, z in placette.ARBRES:
        dalle(x, z, placette.FOSSE, 0)

    for pts, largeur in parcs.allees():
        lien(pts, largeur)
    for i, t in enumerate(parcs.plan()):
        x, z, d, a = t
        if i == parcs.ANSE:
            for j in range(4):
                dalle(*parcs.polar(x, z, a+j*math.pi/2, parcs.rond(i,d)), 8.25)
        if i%3 == 0:
            dalle(x, z, d*.2+2.35)
        elif i != parcs.SERRE:
            u, v, w, h, cap = parcs.parterre(i, *t)
            facades.append(rectangle(u, v, w+3.26, h+3.26, cap))
            volumes.append(rectangle(u, v, w-1.6, h-1.6, cap))
    # Les axes des passerelles du jardin rejoignent l'abri et les îles.
    facades.append(rectangle(-140., 4061., 36.3, 20.52, 0.))
    lien([(-138,4063), (4,4058), (119,4062), (136,4048.15), (215,3995)], 4.12)
    # Orchestra, accès sud des gradins, traversées entre les deux places
    # de Tolbana. Les cinq cours reprennent les rangs réels des dalles.
    dalle(152, -3129, 21.76)
    dalle(204, -3073, 11.6)
    dalle(149, -3102, 6.32)
    lien(THEATRE, 4.77)
    lien([(154,-3104), (149,-3102), (143,-3108), (140,-3115), (140,-3122)], 3.92)
    lien([(152,-3129), (178,-3120), (200,-3120)], 4.58)
    # Les branches plus étroites et délavées passent sous la rue et les
    # dalles des maisons de Rēzeru. Les virages suivent les murets réels.
    _, seuils = abords_rezeru()
    for i, trace in enumerate(venelles_rezeru(seuils)):
        lien([(x+HORUNKA[0], z+HORUNKA[1]) for x,z in trace], 2.48 if i in (0, 3, 5) else 2.12, 84)
    # La rue dénudée de Rēzeru commence sous le linteau, avant les maisons.
    lien([(-4020.87,2692.2), (-4027.57,2696.68), (-4072,2726), (-4099,2745)], 4.8)
    dalle(-4072,2726,15.51)

    def rue(x, z):
        tuile = sol[int((z-NZ)/PAS), int((x-NX)/PAS)]
        return tuile[1] > 116 and tuile[3] < 98

    for p in maisons():
        base = p.nom.rstrip("0123456789")
        if base in ("Med", "Tol", "Reze"):
            w, h, _ = HABITAT[base]
            w, h = w*p.echelle[0], h*p.echelle[2]
            # Le seuil donne sur le côté +Z local. Le contour suit
            # chaque rotation et laisse les potagers en terre.
            a = p.angle
            facades.append(rectangle(p.x, p.z, w+1.6, h+1.87, a))
            volumes.append(rectangle(p.x, p.z, w-.9, h-.9, a))
            facades.append(rectangle(p.x-math.sin(a)*h*.5, p.z+math.cos(a)*h*.5,
                                      w*.77, 6.28, a))
            continue
        if not p.nom.startswith(("Cite", "Rue", "Echoppe")):
            continue
        x, z = p.x, p.z
        a = p.angle
        w, d = (18*p.echelle[0], 11.6*p.echelle[2]) if p.nom.startswith(("Cite","Rue")) else (26, 19)
        volumes.append(rectangle(x, z, w-.65, d-.65, a))
        # Deux dalles de trottoir, avec un seuil saillant aux grandes portes.
        facades.append(rectangle(x, z, w+3.1, d+4.4, a))
        c, s = math.cos(a), math.sin(a)
        for signe in [1, -1]:
            # L'orientation des maisons peut alterner d'un côté à l'autre du
            # boulevard. Relier uniquement le côté qui donne sur une rue.
            dx, dz = -s*signe, c*signe
            t = d*.5
            for b in range(1, 21, 2):
                u, v = x + (t+b)*dx, z + (t+b)*dz
                if rue(u, v):
                    ep = t + b + 1.75
                    if b <= 7:
                        # Dallage continu devant les façades proches de la rue.
                        facades.append(rectangle(x + .5*ep*dx, z + .5*ep*dz, w+3.15, ep, a))
                    else:
                        # Une allée préserve les bandes plantées en retrait.
                        seuil = t + 3.8
                        facades.append(rectangle(x + .5*seuil*dx, z + .5*seuil*dz, w+1.6, seuil, a))
                        facades.append(rectangle(x + .5*ep*dx, z + .5*ep*dz, 3.6 + w*.105, ep, a))
                    acces += 1
                    break
    for p in citadins():
        if p.nom.rstrip("0123456789") in {"Clos", "Blanc", "Baril", "Banc", "Chariot"}:
            continue
        if p.nom.startswith(("Arcade", "Voute")):
            facades.append(rectangle(p.x, p.z, 14., 32., p.angle))
            volumes.append(rectangle(p.x, p.z, 11., 23., p.angle))
            continue
        for x, z, w, d, a, _, _ in p.obstacles:
            marge = 11. if p.nom in {"Basilique", "Eglise", "Palais", "Horloge", "Oratoire"} else 6.8
            facades.append(rectangle(x, z, w+marge, (d or w)+marge, a))
            volumes.append(rectangle(x, z, w, d or w, a))
    for poly in facades:
        encart_medai = poly[0][1] >= 3840*FINESSE/METRE and poly[0][0] >= 768*FINESSE/METRE
        plume.polygon(poly, fill=87 if encart_medai else 127)
    # Les seuils de Medai restent en terre. La calade emploie la même
    # valeur que les autres dalles, au-dessus du seuil de lecture du pas.
    for p in abords():
        if p.nom not in SOLS:
            continue
        rangs = RANGS_CULEES.get(p.nom, SOLS[p.nom])
        g = [pixel(p.x+u, p.z+v) for v, u, _ in rangs]
        d = [pixel(p.x+u, p.z+v) for v, _, u in reversed(rangs)]
        plume.polygon(g+d, fill=127)
    for poly in volumes:
        plume.polygon(poly, fill=255)
    masque = np.asarray(image.resize((LARGEUR, HAUTEUR), Image.Resampling.BOX))
    assert masque.shape == (HAUTEUR, LARGEUR)
    assert not any(np.any(a) for a in (masque[0],masque[-1],masque[:,0],masque[:,-1]))
    print(len(volumes), "empreintes,", acces, "jonctions à une rue", flush=True)
    return masque


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--sol", type=Path, default=MONDE)
    cli.add_argument("--sortie", type=Path, default=MONDE/"parvis.bin")
    args = cli.parse_args()
    save_bin(args.sortie, compiler(args.sol))
