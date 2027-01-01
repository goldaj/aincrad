"""Relais du désert oriental, source et chemin des arches de gypse du 006."""
from math import hypot, pi, radians
from random import Random

from ensembles_blender import SCENES
from fabrique_blender import Fabrique, point as p, Y, radial
from relief_jeu import Relief
from stachion_relais_atelier import BASE, GRÈVE, plantes, echoppe, halte
from stachion_relais_maisons import maison
from stachion_relais_jardins import decor, massifs
from stachion_relais_piste import pistes_du_sud
from stachion_relais_oasis import C, place, bassin, rues


def village(g, plan, arbres, abris, mobilier):
    parcelles = [(typ, p(x, C.y, z), largeur, e, a) for typ, x, z, largeur, e, a in plan["batiments"]
                 if hypot(x-C.x, z-C.z)<80.]
    if len(parcelles)!=17 or parcelles[0][0]!="puits" or (parcelles[0][1]-C).length>.01:
        raise ValueError("Revoir les empreintes des deux anneaux du relais")
    loggias = [maison(g, k) for k in range(6)]
    series = iter((0, 3, 5, 1, 4, 2, 1, 5, 3, 4, 2, 5))
    for j, (typ, q, largeur, e, a) in enumerate(parcelles):
        if typ=="toit":
            loggias[next(series)].poser(q, a, (largeur/13., 1., e/9.), 88)
            g.eclairer(q+Y*2.99, "ffd393", 6.14, 1.916)
        elif typ=="arbre":
            arbres["Dattier"+str((j//2)%2)].poser(q, a, largeur/9.161)
        elif typ!="puits":
            raise ValueError(typ)
    rues(g, plan)
    place(g)
    bassin(g, arbres)
    for k, deg in enumerate((16., 172., 251.)):
        a = radians(deg)
        q = C+radial(a)*9.416
        echoppe(g, k).poser(q, a+pi/2)
        g.eclairer(q-radial(a)*.954+Y*2.274, "ffbd7b", 5.611, 1.637)
    for k, deg, r in ((0, 48, 25.11), (1, 260, 31.877), (2, 165, 33.211)):
        a = radians(deg)
        q = C+radial(a)*r
        abris[k].poser(q, a+pi/2)
        g.eclairer(q-radial(a)*1.6+Y*2.341, "ffce86", 5.31, 1.6)
    r = Random(60675)
    for j, (x, z) in enumerate(((3219.8, 1696.), (3220.5, 1693.8), (3216.2, 1691.7),
                               (3204., 1710.9), (3215.1, 1714.9), (3199.9, 1712.),
                               (3243.2, 1744.1), (3252.7, 1741.6), (3252.1, 1743.2),
                               (3281.8, 1724.1), (3256., 1697.), (3233.2, 1694.7),
                               (3268.8, 1786.2), (3232.3, 1780.4), (3185.4, 1737.3),
                               (3186.6, 1739.1), (3297.2, 1727.2), (3178.4, 1692.))):
        q = p(x, C.y, z)
        arbres["Dattier"+str(j%2)].poser(q, r.uniform(0., 2*pi), r.uniform(.911, 1.476))
        for i in range(3):
            b = q+radial(2.121*i+r.random())*r.uniform(.818, 1.442)
            arbres["Cycas"+str((j+i)%2)].poser(b, r.random()*pi, r.uniform(.411, .76))
    massifs(g, arbres, plan, parcelles, mobilier)


def construire(racine, nom="RelaisStachion", *, sol=None):
    SCENES[nom] = "stachion"
    g = Fabrique(nom, "stachion", racine)
    relief = sol or Relief(racine, "stachion")
    arbres = plantes(g)
    abris = [halte(g, i) for i in range(3)]
    mobilier = decor(g)
    village(g, relief.plan, arbres, abris, mobilier)
    pistes_du_sud(g, relief, arbres, abris, mobilier)
    adresses = {}
    for cle in sorted(g.banques):
        for o in g.lots[cle]:
            base = o.name.removeprefix("Appuis").removeprefix("Proche")
            j = adresses.setdefault(base, len(adresses))
            o.location = (23.*(j%8), -22.*(j//8), 0.)
    g.finir(C+Y*4., 104., appuis=[BASE, GRÈVE])
