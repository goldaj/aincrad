"""Plan du 007 et distribution autour des venelles. Aucun import de Blender."""
from collections import Counter
import csv
from dataclasses import dataclass
import json
from math import cos, sin, tau, pi, hypot, radians, atan2
from random import Random

from stachion_relais_plan import Recul, jalons

VILLE = 3860., 180.
SOL = 18.
RAYON = 292.
TABLE = 3740., 316.
ROUTES = (0, 1, 4, 7)
PILIERS = (21, 111, 205, 294)
OMBRAGES = (21, 66, 111, 160, 205, 251, 294, 336)


@dataclass(frozen=True)
class Parcelle:
    sorte: str
    x: float
    z: float
    largeur: float
    epaisseur: float
    angle: float

    def decalage(self, u, v):
        c, s = cos(self.angle), sin(self.angle)
        return self.x+u*c-v*s, self.z+u*s+v*c


def lire(racine):
    chemin = racine/"docs/cartes/007-v1/donnees"
    carte = json.loads((chemin/"traces.json").read_text(encoding="utf-8-sig"))
    empreintes = []
    with (chemin/"implantations.csv").open(newline="", encoding="utf-8-sig") as f:
        for ligne in csv.DictReader(f, strict=True):
            x, z, largeur, ep, angle = (float(ligne[k]) for k in (
                "x_est_m", "y_sud_m", "largeur_m", "profondeur_m", "angle_horaire_deg"))
            if hypot(x-VILLE[0], z-VILLE[1])<RAYON:
                empreintes.append(Parcelle(ligne["type"], x, z, largeur, ep, radians(angle)))
    if Counter(t.sorte for t in empreintes)!=dict(toit=283, arbre=28, kiosque=11, auberge=1, portail=1):
        raise ValueError("Revoir les empreintes des venelles de Lexio")
    if empreintes[0].decalage(0., 0.)!=TABLE or empreintes[1].decalage(0., 0.)!=VILLE:
        raise ValueError("Revoir les cotes du portail et de l'auberge")
    return carte, empreintes


def rayons(carte):
    """Les quatre axes et les seize rues sur le replat."""
    for famille, ids in (("voies", ROUTES), ("rues", range(16))):
        for i in ids:
            voie = carte[famille][i]
            axe = [q for q in voie["trace"] if hypot(q[0]-VILLE[0], q[1]-VILLE[1])<=321.]
            if len(axe)<2 or any(hypot(a[0]-b[0], a[1]-b[1])>32. for a, b in zip(axe, axe[1:])):
                raise ValueError(f"{famille} {i} à vérifier sur le palier")
            yield famille, i, axe, voie["largeur"]


def adresses(empreintes):
    """Affecter les maisons sur le pourtour sans répéter la silhouette voisine."""
    ordre = []
    occupations = []
    kiosques = 0
    for i, t in enumerate(empreintes):
        if t.sorte=="toit":
            proches = sorted((hypot(t.x-a.x, t.z-a.z), k) for a, k in occupations)
            eviter = {k for d, k in proches[:4] if d<46.}
            rang = len(occupations)
            k = next((i*5+i//3+j*7)%12 for j in range(12) if (i*5+i//3+j*7)%12 not in eviter)
            if rang<8:
                k = (9, 2, 5, 0, 7, 8, 11, 3)[rang]
            occupations.append((t, k))
            ordre.append((t, k, (rang*7+i//4+k)%8))
        elif t.sorte=="kiosque":
            ordre.append((t, kiosques%3, None))
            kiosques += 1
        elif t.sorte=="arbre":
            ordre.append((t, i%3, None))
    return ordre


def venelle(carte, grille):
    """Des palissades plantées enveloppent les inflexions sans refermer les rues."""
    chemin = carte["voies"][7]["trace"]
    dernier = -100.
    for s, x, z, u, v in jalons(chemin, 56.11, lambda t: 4.212):
        if s-dernier<33.7 or s>198.:
            continue
        pieds = [(x-v*w, z+u*w) for w in (-3.848, 3.848)]
        if all(grille.libre(a, b, 1.106) for a, b in pieds):
            for a, b in pieds:
                grille.reserver(a, b, 1.373)
            yield "Treille", x, z, atan2(v, u)-pi/2, int(s//31)%2
            dernier = s
    for i, (s, x, z, u, v) in enumerate(jalons(chemin, 52.3, lambda t: 6.222)):
        for sens in (-1, 1):
            for distance in (3.611, 5.341):
                a, b = x-v*distance*sens, z+u*distance*sens
                departs = [(a+u*t, b+v*t) for t in (-2.651, -.991, .991, 2.651)]
                if all(grille.libre(x0, z0, 1.268) for x0, z0 in departs):
                    grille.reserver(*departs[0], 1.126, departs[-1])
                    yield "Clos", a, b, atan2(v, u)+(pi if sens>0 else 0.), (i+sens)%3
                    break


def mobilier(carte, empreintes):
    """Les deux faces des maisons ont une issue réservée, même pour les façades fermées."""
    grille = Recul(17.)
    for _, _, axe, largeur in rayons(carte):
        grille.voie(axe, largeur+.346)
    grille.reserver(*VILLE, 48.6)
    grille.reserver(*TABLE, 16.434)
    for t in empreintes[2:]:
        if t.sorte=="arbre":
            grille.reserver(t.x, t.z, 3.682)
        else:
            axe = (t.largeur-t.epaisseur)*.5
            grille.reserver(*t.decalage(-axe, 0.), t.epaisseur*.707+1.191, t.decalage(axe, 0.))
            ouverture = t.epaisseur*.5+4.051
            grille.reserver(*t.decalage(0., -ouverture), 1.644, t.decalage(0., ouverture))
    yield from venelle(carte, grille)
    r = Random(77436)
    familles = (("Fanal", .791), ("Vasque", 1.416), ("Banc", 1.749), ("Haie", 1.651),
                 ("Erable", 4.491), ("Caisse", 1.432), ("Fleurs", .716))
    for nom, i, axe, largeur in rayons(carte):
        for j, (s, x, z, u, v) in enumerate(jalons(axe, 2., lambda t: r.uniform(7.7, 12.35))):
            for sens in (-1, 1):
                k = (j*5+i+sens)%len(familles)
                if (j+sens+i)%5==0:
                    k = 0
                typ, rayon = familles[k]
                retrait = (.5*largeur+rayon+r.uniform(.362, 2.691))*sens
                a, b = x-retrait*v, z+retrait*u
                if hypot(a-VILLE[0], b-VILLE[1])>RAYON+1.2:
                    continue
                if grille.libre(a, b, rayon+.671, retenir=True):
                    yield typ, a, b, atan2(v, u)+(pi if sens>0 else 0.), (j+i)%3
    # Bouquets derrière l'anneau extérieur, au bord des jardins.
    for j in range(400):
        a = tau*j/400.
        d = r.uniform(273., 303.)
        x, z = VILLE[0]+d*cos(a), VILLE[1]+d*sin(a)
        k = 4 if j%5==1 else 3 if j%3==0 else 6
        typ, rayon = familles[k]
        if grille.libre(x, z, rayon+.881, retenir=True):
            yield typ, x, z, a+pi/2, j%3
