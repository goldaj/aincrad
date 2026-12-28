"""Calage des ouvrages extérieurs sur le relief 001. Usage depuis Python 3."""
from __future__ import annotations

import argparse
import json
import math
import random
import zlib

import numpy as np
from pathlib import Path

from terrain import CULEES, MONDE, N, ORIGINE, PAS, Terrain, lire, local


# Ilots de feuilles autour des passages. Les bouquets du jardin,
# les nappes éparses du marais et la crique du pêcheur restent distincts.
FLOTTEURS = {
    # abscisse et écart à l'axe du passage, nombre et couleur des pétales
    "Nenuphars1": [(-29.,4.,28,0),(-24.,6.,17,2),(-27.,-5.,17,1),
                   (-8.,-6.,16,0),(2.,-3.7,22,0),(26.,9.,24,2),(31.,5.,32,1)],
    "Nenuphars2": [(-22.,4.,20,1),(-16.,4.7,29,1),(-8.,-9.,26,1),
                   (13.,-4.,18,2),(19.,-5.,25,1),(24.,7.,19,1)],
    "Nenuphars3": [(-30.,-5.,18,2),(-17.,-3.6,14,2),(-1.,9.,24,1),
                   (28.,4.,31,2),(23.,7.,24,0),(27.,-3.4,11,2)],
    "Anse1": [(0.,5.,12,1),(-1.,10.,14,4),(0.,-7.,11,1)],
    "Anse2": [(0.,-4.9,14,0),(-2.,-11.,18,1),(-.7,7.,18,4)],
    "Joncs": [(5.,-4.9,19,3),(-7.,3.8,15,3),(-2.,7.,23,3)],
    "Brumes": [(-2.,-4.7,10,3),(-.5,9.,12,3)],
    "Peche": [(-.6,3.8,21,4),(5.,7.,15,4),(-2.,-6.,13,4)],
}


def nympheas(d, sol, niveau):
    c,s = math.cos(d["a"]), math.sin(d["a"])
    plantation = []
    for i, (x, z, nombre, couleur) in enumerate(FLOTTEURS[d["nom"]]):
        r = random.Random(19021 + sum(map(ord,d["nom"])) + i*221)
        for j in range(nombre):
            for _ in range(19):
                a = r.random()*2.*math.pi
                ecart = math.sqrt(r.random()*nombre)*.42
                u,v = round(x+1.53*math.cos(a)*ecart,3), round(z+math.sin(a)*ecart,3)
                rad = round(r.uniform(.126,.322) * (1 if couleur < 3 else .807),3)
                if abs(v) < d["largeur"]*.5+rad+.39:
                    continue
                if any((u-p[0])**2+(v-p[1])**2<(rad+p[3]+.007)**2 for p in plantation):
                    continue
                px,pz = d["x"]+c*u-s*v,d["z"]+s*u+c*v
                # Le clapot est entièrement développé aux trois sommets qui
                # portent la feuille. La même onde la soulève dans le jeu.
                tx,tz = (px-ORIGINE[0])/PAS,(pz-ORIGINE[1])/PAS
                a,b = int(tx),int(tz)
                y = niveau[b:b+2,a:a+2]
                if np.ptp(y) > .0001 or (y-sol.grille[b:b+2,a:a+2]).min()<.715:
                    continue
                floraison = couleur if r.random() < (.24 if couleur<3 else .102) or not j else -1
                plantation.append([u,v,round(float(y[0,0]),4),rad,floraison])
                break
    assert len(plantation)>5
    return plantation


def fabriquer(mondef: Path = MONDE):
    sol = Terrain(mondef)
    dessins = []

    def tablier(nom, genre, x, z, angle, longueur, largeur, fleche, *, niveau=None, variante=0):
        """Une cote aux deux extrémités, puis une parabole par tronçons de 2 m."""
        c, s = math.cos(angle), math.sin(angle)
        centre = local(x, z)
        def appui(signe):
            if niveau is not None:
                return niveau
            p = (centre[0] + signe * longueur/2*c, centre[1] + signe * longueur/2*s)
            return sol.altitude(*p) - .014
        amont, aval = appui(-1), appui(1)
        n = math.ceil(longueur/4) * 2
        profil = [round(amont + (aval-amont)*i/n + fleche*4*i*(n-i)/n**2, 4) for i in range(n+1)]
        if genre == "jetee":
            # La première lame affleure la terre. Franchir le bourrelet de
            # la berge sans remonter le quai des barques ni les amarres.
            rehausse = {"Peche": (.027, .089, .066, .036),
                        "Barques": (.027, .081, .101, .065, .028)}
            for i, ecart in enumerate(rehausse[nom]):
                profil[i] = round(profil[i] + ecart, 4)
        assert all(abs(q-p) < .33 * longueur/n for p,q in zip(profil, profil[1:]))
        dessins.append(dict(nom=nom, genre=genre, x=round(centre[0],4), z=round(centre[1],4),
                            a=round(angle,7), longueur=round(longueur,4), largeur=largeur,
                            profil=profil, variante=variante))
    # Les axes sont calés sur les chaussées de la V2, y compris les petites
    # différences entre le trait illustré et l'axe échantillonné dans l'atlas.
    tablier("Chataigniers", "treillis", *CULEES["Chataigniers"])
    tablier("Joncs", "pilotis", -291.44, -112.86, -2.046, 36, 4.9, .51)
    tablier("Brumes", "pilotis", -411.25, -333, -1.717, 38, 4.8, .39, variante=1)
    tablier("Tolbana", "suspendu", *CULEES["Tolbana"])
    tablier("Rezeru", "arche", -4114, 2755, math.pi-.59, 22, 4.2, .62)
    # La large descente s'use entre les maisons, avec deux paliers sur
    # terrain nu. Les pierres de bord ne pèsent jamais sur la voie centrale.
    arche = dessins[-1]
    # Coupe commune de l'intrados et du passage dans la faille sèche.
    # Les hauteurs se lisent relativement au profil bombé du tablier.
    arche["voute"] = dict(axe=5.94, retrait=.38, bas=-4.4, clef=-.71,
                           blocs=19, rive=.103)
    c, s = math.cos(arche["a"]), math.sin(arche["a"])
    arche["marches"] = []
    for origine, nombre, pas in ((-42.37, 6, 1.28), (-31.95, 8, 1.32), (-19.33, 5, 1.21)):
        for i in range(nombre):
            pied = origine+i*pas
            x,z = arche["x"]+pied*c, arche["z"]+pied*s
            haut = max(sol.altitude(x-s*m,z+c*m) for m in (-1.84,0,1.84))+.016
            arche["marches"].append([round(pied,4),pas,3.54,round(haut,4)])
    # Le dernier affluent réel se trouve avant le fossé illustré des Chenaux.
    # Le viaduc, extrapolé, recouvre la courbe sans barrer le fil de l'eau.
    tablier("TroisArches", "ville", *CULEES["TroisArches"], variante=12)
    tablier("Chenaux", "treillis", *CULEES["Chenaux"], variante=1)
    tablier("Hauts", "treillis", *CULEES["Hauts"], variante=2)
    for i, (x,z,a,l) in enumerate(lire("traces.json")["ponts"]):
        tablier(f"Boulevard{i+1:02d}", "ville", x,z,a,l,22, 1.6 + (i*3%5)*.117, variante=i)
    # Les trois passages du jardin s'arrêtent sur la terre des îles. Le
    # dernier rejoint la rive est au prolongement du trait dessiné.
    for i, (p, q) in enumerate((
        ((-105,4062),(-13,4058.56)), ((21,4058.7),(99,4061.46)), ((135,4048.15),(211,3998.07))
    )):
        tablier(f"Nenuphars{i+1}", "jardin", (p[0]+q[0])/2, (p[1]+q[1])/2,
                math.atan2(q[1]-p[1],q[0]-p[0]), math.dist(p,q), 3.8, .36+i*.13, variante=i)
    for i, nom in enumerate(("Anse1", "Anse2")):
        tablier(nom, "jardin", *CULEES[nom], variante=i+3)
    # Quais accessibles. Les trois doigts d'amarrage partent du ponton
    # principal, la petite jetée de l'ouest a son propre ponton de pêche.
    tablier("Peche", "jetee", -3348, 2921.5, math.pi/2, 29, 3.1, 0, niveau=-4.692)
    tablier("Barques", "jetee", 1809, 600, 0, 44, 5.4, 0, niveau=9.81, variante=1)
    for i,(x,sg,l) in enumerate(((1801,-1,14),(1814,1,16),(1828,-1,20))):
        tablier(f"Amarre{i+1}", "amarre", x,600+sg*(2.68+l/2), sg*math.pi/2,
                l, 2.4,0,niveau=9.81,variante=i)
    # Certains pilotis doivent céder le passage à l'amorce d'un ponton.
    for d in dessins:
        if d["genre"] not in ("jetee","amarre"):
            continue
        l, w = d["longueur"], d["largeur"]
        n = math.ceil((l-.76)/(5.8 if d["genre"]=="jetee" else 4.))
        d["pilotis"] = []
        for i in range(n+1):
            x = -.5*l+.38+i*(l-.76)/n
            for k in (-1,1):
                if d["nom"]=="Barques" and any(s==k and abs(x-u)<1.55 for u,s in [(-8,-1),(5,1),(19,-1)]):
                    continue
                d["pilotis"].append([round(x,4),round(k*(w/2-.256),4)])
    eau = zlib.decompress((mondef/"plateau_eau.bin").read_bytes())
    niveau = np.frombuffer(eau, "<f4").reshape(N+1,N+1)
    for d in dessins:
        if d["nom"] in FLOTTEURS:
            d["flotteurs"] = nympheas(d, sol, niveau)
    return dict(format="aincrad.ouvrages/1",tabliers=dessins)


def sauvegarder(dest, contenu):
    dest.write_text(json.dumps(contenu,ensure_ascii=False,allow_nan=False,indent=2)+"\n", encoding="utf-8")


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--sol", type=Path, default=MONDE)
    args.add_argument("--sortie", type=Path, default=MONDE/"ouvrages.json")
    choix = args.parse_args()
    modele = fabriquer(choix.sol)
    sauvegarder(choix.sortie, modele)
    print(len(modele["tabliers"]), "ouvrages calés sur le relief")
