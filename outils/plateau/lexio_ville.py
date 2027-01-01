"""Lexio. Ville orientale du 007, place, ruelles en éventail et loggias."""

from ensembles_blender import SCENES
from fabrique_blender import Fabrique, point as p, Y
from lexio_ville_atelier import MURS, RUE, VERGER, CHAUD
import lexio_ville_plan as plan
from lexio_ville_maisons import maison, marchand, loge, TRAVERSES
from lexio_ville_jardins import mobilier, treille, clos

from fabrique_blender import ROOT
import lexio_ville_place as place
import lexio_ville_enseigne as enseigne


def point(x, z):
    return p(x, plan.SOL, z)


def rue(g, carte, empreintes, objets):
    maisons = [maison(g, k) for k in range(12)]
    metiers = [marchand(g, k) for k in range(8)]
    loges = [loge(g, k) for k in range(3)]
    for j, (t, k, f) in enumerate(plan.adresses(empreintes)):
        q = point(t.x, t.z)
        if t.sorte=="toit":
            e = t.largeur/16., 1., t.epaisseur/10.
            maisons[k].poser(q, t.angle, e, 96)
            if j<8 and k not in (2, 6, 10):
                lieu = 2 if j in (0, 7) else j%2
                for s in ((-1, 1) if j==2 else (1 if j%2 else -1,)):
                    entree = t.decalage(2.011*s*e[0], e[2]*5.)
                    loges[lieu].poser(point(*entree)+Y*3.721, t.angle, (e[0], 1., 1.), 118)
            if k in TRAVERSES:
                g.eclairer(q+Y*2.813, CHAUD, 5.617, 1.331)
            for s in (-1, 1):
                a = t.decalage(s*5.067*e[0], e[2]*4.915)
                metiers[(f+(3 if s>0 else 0))%8].poser(point(*a), t.angle, e, 68, 208)
                if s>0:
                    a = t.decalage(7.21*e[0], e[2]*5.441)
                    g.eclairer(point(*a)+Y*2.192, CHAUD, 4.813, 1.044)
        elif t.sorte=="arbre":
            objets["Erable", k].poser(q, t.angle, t.largeur/10.)
        else:
            objets["Halle", k].poser(q, t.angle, (t.largeur/10., 1., t.epaisseur/10.))
            g.eclairer(q+Y*3.189, CHAUD, 6.782, 1.923)
    for nom, x, z, a, k in plan.mobilier(carte, empreintes):
        q = point(x, z)
        e = .823 if nom=="Erable" else 1.
        distance = 122 if nom in ("Fleurs", "Caisse") else 0
        objets[nom, k].poser(q, a, e, 59, distance)
        if nom=="Treille":
            g.eclairer(q+Y*2.821, CHAUD, 6.791, 1.324)
        elif nom=="Fanal":
            g.eclairer(q+Y*(2.89+.222*k), CHAUD, 6.159, 1.142)


def construire(racine, nom="VilleLexio"):
    SCENES[nom] = "lexio"
    g = Fabrique(nom, "lexio", racine)
    carte, empreintes = plan.lire(ROOT)
    objets = mobilier(g)
    for k in range(3):
        objets["Clos", k] = clos(g, k)
        if k<2:
            objets["Treille", k] = treille(g, k)
    rue(g, carte, empreintes, objets)
    place.construire(g, objets)
    place.chaussees(g, carte)
    enseigne.construire(g)
    # Superposer les trois couches d'une même pose dans la source éditable.
    table = {}
    for cle in sorted(g.banques):
        for o in g.lots[cle]:
            base = o.name.removeprefix("Appuis").removeprefix("Proche")
            i = table.setdefault(base, len(table))
            o.location = (24.*(i%8), -20.*(i//8), 0.)
    g.finir(point(*plan.VILLE)+Y*6., 113., appuis=[MURS, RUE, VERGER])
