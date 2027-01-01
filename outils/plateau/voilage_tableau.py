"""Voilages en tableau réservés aux fenêtres voisines d'une cloison.

Les crochets prennent appui sur les montants. La tringle et les deux
boutons ne dépassent jamais la largeur de la baie. L'ourlet et les glands
restent au-dessus du seuil en chêne.
"""
from math import cos, sin, tau

from charpente_logis import Baie, croisee, point, rang, retombe, NOYER, OR, BRONZE
from maillage import BOIS, LAITON, VITRE, ÉTOFFE


class BaieCourte(Baie):
    fixes = frozenset()

    def poser(self, d, origine, a, ep):
        if self.type != "jour":
            return super().poser(d, origine, a, ep)
        d.serie("Croisee" + self.modele, point(origine, a, self.u, self.y, 0), a,
                losanges if self.modele in self.fixes else en_tableau,
                self.w, self.h, self.couleur, ep)


def losanges(m, w, h, ton, ep):
    """Près des degrés et cloisons, des petits bois dans le plan du verre."""
    croisee(m, w, h, "vue", ton, ep)
    m.bloc((0, 0, -.049), (w, h, .019), "f4d18c", VITRE)
    for sens in (-1, 1):
        for etage in (-1, 1):
            x = sens*w*.25
            haut = etage*h*.253
            r = min(.195, w*.171, h*.137)
            z = -.029
            sommets = [(x, haut+r, z), (x+.78*r, haut, z),
                       (x, haut-r, z), (x-.78*r, haut, z)]
            for a,b in zip(sommets, sommets[1:]+sommets[:1], strict=True):
                rang(m, a, b, .009, BRONZE, LAITON, 6)
            m.bloc((x,haut,z), (.059,.062,.015), ton, BOIS)
            m.disque(x, haut, -.015, .018, OR, LAITON, 8, .012)


def en_tableau(m, w, h, ton, ep):
    if w < .75 or h < 1.06:
        raise ValueError(f"Vérifier la baie étroite de {w} × {h} m")
    # Même menuiserie et même verre. Le modèle « vue » laisse le lin libre.
    croisee(m, w, h, "vue", ton, ep)
    m.bloc((0, 0, -.049), (w, h, .019), "f4d18c", VITRE)
    r, t = w*.5, h*.5
    barre, altitude = r-.049, t-.071
    largeur = min(.38, w*.271)
    rang(m, (-barre, altitude, .267), (barre, altitude, .267), .019, NOYER, BOIS, 12)
    for s in (-1, 1):
        col = s*(barre-.023)
        m.bloc((col, altitude, .139), (.044, .079, .252), BRONZE, LAITON)
        m.boule((s*barre, altitude, .267), (.038, .034, .034), OR, LAITON, 12, 6)
        centre = s*(barre-.067-largeur*.5)
        bas, haut = -t+.126, altitude-.067
        retombe(m, centre, bas, largeur, haut-bas, ton, s, passe=.267)
        # Reprendre le sommet exact de chaque pli pour accrocher les rubans.
        for i in range(5):
            k = i*.205+.09
            x = centre+s*(k-.5)*largeur
            a = tau*((k-.5)*4.223+.124+.027*sin(8.15))
            z = .052*sin(a)+.011*sin(2*a)+.121*.54**2+.267
            y = haut-.021*cos(5.3*k)+.064
            rang(m, (x, y, z), (x, altitude+.014, .267), .012, ton, ÉTOFFE, 8)
