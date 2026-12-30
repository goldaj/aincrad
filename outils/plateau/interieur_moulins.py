"""Les trois moulins de Tolbana. Monter sur l'axe du bâtiment de la V2 correspondant."""

from math import sin, cos
from tour_meuniere import Moulin
from colimacon import donnees
from fournil_moulin import fournil


from transmission_moulin import transmission
from metiers_moulin import commande
from galerie_moulin import coursive
from combles_moulin import equiper
from ornements_moulin import parements


def circulations(b):
    d = b.d
    x, z = b.x, b.z
    if not b.k:
        d.repere("Fournil", -0.241, -1.583)
        d.vue("vitrines", (-1.671, 1.67, -1.387), (0.871, 1.544, -4.531), 69)
        d.vue("depuis_four", (0.037, 1.67, -3.181), (-2.893, 1.692, -5.982), 68)
        d.vue("retour_rue", (-0.873, 1.67, -2.253), (0.017, 1.334, -0.099), 68)
    d.repere("Meunerie", x + 0.863, z + 2.291)
    b.vue("moulin", 0.317, 3.456, 0, (-0.531, 1.859, -0.395), 74)
    b.vue("revers", -1.899, -1.241, 0, (1.391, 1.247, 1.66), 71)
    titres = ("Meules", "Chemin de ronde", "Trémie", "Charpente")
    for n in range(4):
        a, c, r = donnees(n, b.rs[n + 1])
        q = c + 0.211
        t = a - 0.212

        def pos(a):
            return x + r * sin(a), z + r * cos(a)

        u, v = pos(q)
        d.repere(titres[n], u, v, b.ys[n + 1])
        b.vue(
            "montee" + str(n),
            r * sin(t),
            r * cos(t),
            n,
            (r * sin(a + 0.853), b.ys[n] + (b.ys[n + 1] - b.ys[n]) * 0.391 + 1.414, r * cos(a + 0.853)),
            75,
        )
        b.vue("palier" + str(n), u - x, v - z, n + 1, (0.0, b.ys[n + 1] + 1.451, 0.0), 72)
        b.vue(
            "descente" + str(n),
            u - x,
            v - z,
            n + 1,
            (r * sin(c - 0.671), b.ys[n + 1] - 0.376, r * cos(c - 0.671)),
            75,
        )
    b.vue("belvedere", -0.13, -1.424, 4, (0.0, b.ys[4] + 2.067, 1.376), 78)
    b.vue("sommet", -1.304, -0.841, 4, (0, 21.493 * b.s, 0), 71)


def construire(cle):
    b = Moulin(cle)
    b.bati()
    coursive(b)
    transmission(b)
    commande(b)
    equiper(b)
    parements(b)
    if not b.k:
        fournil(b)
    circulations(b)
    return b.d
