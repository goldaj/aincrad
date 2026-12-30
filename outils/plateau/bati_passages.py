"""Les deux maisons à passage de la margelle sur le rayon nord-est.

Repère du faîte. Les deux piles en L se répondent par un demi-tour. Le pied
de chaque arc va du nez d'une pile au flanc de l'autre. Aucun poteau
supplémentaire ne coupe les rues qui se croisent sous les deux étages.
"""

from functools import partial
from math import atan2, cos, sin, hypot, pi, sqrt

from maillage import BOIS, BLOC, CHAUX, GRÈS, VITRE, FER, LAITON, melange
from bati_formes import CALCAIRE, IVOIRE, ASSISE, OMBRE, CHENE, NOYER, CHATAIGNE, BRONZE, FER_NOIR
from bati_relief import anneau, cabochon, relief

CRAIE, SABLE, FONTE = "fff4dd", "e0c49c", "394a52"
TILLEUL, PRUNE = "56847c", "975246"
MERISIER = "8c4c35"


def applique(m, centre, taille, ton, mat, bouts=True):
    """Les petites pièces plaquées gardent leur chant, sans fond dans le mur."""
    x, y, z = centre
    u, v, w = (t / 2 for t in taille)
    coins = [(x - u, y - v), (x + u, y - v), (x + u, y + v), (x - u, y + v)]
    if u < v:
        coins = coins[1:] + coins[:1]
    m.fibres(centre)
    m.face([(*q, z + w) for q in coins], ton, mat)
    # Les deux bouts des barreaux se perdent dans l'appui et le linteau.
    for i in range(0, 4, 1 if bouts else 2):
        a, b = coins[i], coins[(i + 1) % 4]
        m.face([(*a, z - w), (*b, z - w), (*b, z + w), (*a, z + w)], ton, mat)


def arcade(m, h, large):
    """Arc oblique surbaissé, claveaux vus des deux côtés et clef médiane."""
    a, b = (-h + 8.53, -6.31), (h - 2.03, 0.102)
    dx, dz = b[0] - a[0], b[1] - a[1]
    portee = hypot(dx, dz)
    n = m.echelle(29 if large else 23, 13, 6)
    with m.repere((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2, atan2(dz, dx)):

        def coupe(i):
            t = 2 * i / n - 1
            u = t * 0.369 + sin(pi * t / 2) * 0.631
            v = sqrt(max(1.0 - u * u, 0.0))
            x = 0.5 * portee * u
            return (x, 2.788 + v * 1.832), (x + u * 0.484, 2.788 + v * 2.351)

        for i in range(n):
            (x, y), (u, v) = coupe(i)
            (r, s), (j, k) = coupe(i + 1)
            # Une seule peau pour la maçonnerie jusqu'au niveau des solives.
            prof = 0.344 if m.lisible else 0.38
            ton = melange(SABLE if large else CALCAIRE, 0.914 + 0.073 * sin(11.714 * i))
            cle = i == n // 2
            top = 5.492 if m.lisible else 5.792
            m.face([(x, y, prof), (x, y, -prof), (r, s, -prof), (r, s, prof)], ton, GRÈS)
            for cote in (-1, 1):
                z = prof * cote
                if m.lisible:
                    m.face(
                        [(x, y, z), (r, s, z), (j, k, z), (u, v, z)][::cote], ASSISE if m.pres else ton, GRÈS
                    )
                    m.face([(u, v, z), (j, k, z), (j, top, z), (u, top, z)][::cote], SABLE, BLOC)
                else:
                    m.face([(x, y, z), (r, s, z), (r, top, z), (x, top, z)][::cote], CALCAIRE, BLOC)
                if not m.pres:
                    continue
                # Les joints laissent lire la naissance, même à contre-jour.
                e = 0.042 if cle else 0.012
                dy = e * (s - y) / (r - x)
                bord = [(x + e, y + dy + 0.016), (r - e, s - dy + 0.016), (j - e, k), (u + e, v)]
                with m.repere(a=pi if cote < 0 else 0):
                    relief(
                        m,
                        (0, 0, 0.398),
                        [(p * cote, q) for p, q in bord[::cote]],
                        0.17,
                        CRAIE if cle else ton,
                        GRÈS,
                        0.058,
                    )
                    if cle:
                        cabochon(m, (0, 4.876, 0.481), 0.109, BRONZE, n=8)
        if m.lisible:
            m.bloc((0, 5.315, 0), (portee + 0.628, 0.325, 0.826), NOYER, BOIS)


def lien(m, debut, sommet, longueur, epaisseur, bois):
    """Console d'encorbellement. La face de référence regarde la rue, dans XY."""
    n = m.echelle(9, 4, 3)

    def profil(t):
        # Départ presque vertical sur le corbeau. La face supérieure pénètre
        # dans la sablière, sans que la console s'y termine en pointe.
        angle = pi * t * 0.5
        a, b = longueur * (1 - cos(angle)), (sommet - debut) * sin(angle)
        return (a, debut + b), (a + 0.304 * (1 - t), debut + b - 0.306 * t)

    demi = epaisseur / 2
    distance = 0.0
    for i in range(n):
        (x, y), (t, u) = profil(i / n)
        (r, s), (j, k) = profil((i + 1) / n)
        suivant = distance + hypot(r - x, s - y) / 2.8
        uv = [(distance, 0.26), (suivant, 0.26), (suivant, 0), (distance, 0)]
        for cote in (-1, 1):
            z = cote * demi
            m.face([(t, u, z), (j, k, z), (r, s, z), (x, y, z)][::cote], bois, BOIS, uv[::cote])
        m.face([(t, u, demi), (t, u, -demi), (j, k, -demi), (j, k, demi)], CHENE, BOIS, uv)
        m.face([(x, y, -demi), (x, y, demi), (r, s, demi), (r, s, -demi)], NOYER, BOIS, uv)
        distance = suivant
    if m.pres:
        for i in (0.25, 0.53, 0.799):
            (x, y), (u, v) = profil(i)
            m.disque((x + u) / 2, (y + v) / 2, 0, 0.056, NOYER, BOIS, 8, epaisseur + 0.029)


def retour(m, h, bois):
    """Reprise de l'angle libre au bout de la branche étroite de la pile."""
    # Chaque bras s'élève à partir du même massif de grès que l'arc diagonal.
    m.bloc((h - 2.0, 2.887, -0.085), (1.959, 0.487, 1.093), CALCAIRE, GRÈS)
    m.bloc((h - 8.74, 2.887, 6.095), (0.936, 0.487, 3.664), CALCAIRE, GRÈS)
    for dx in (1.461, 2.547) if m.lisible else (1.461,):
        with m.repere(h - dx, 0, -0.416, -pi / 2):
            lien(m, 3.012, 5.317, 7.784, 0.393, bois)
            if not m.lisible:
                continue
            # Le sommier se prolonge sur le mur. Le pied de chaque potelet
            # s'engage dans la courbe au droit de son abscisse.
            m.bloc((2.972, 5.167, 0), (10.67, 0.417, 0.464), NOYER, BOIS)
            m.poutre((0.08, 3.084, 0), (3.277, 5.158, 0), 0.271, CHENE, BOIS, 0.255)
            if m.pres:
                for t in (0.718, 1.966):
                    y = 3.012 + (5.317 - 3.012) * sqrt(1.0 - (1.0 - t / 7.784) ** 2) - 0.098
                    m.bloc((t, (5.048 + y) * 0.5, 0), (0.165, 5.048 - y, 0.282), CHENE, BOIS)
    with m.repere(h - 8.794, 0, 7.688, pi):
        lien(m, 3.044, 5.268, 5.75 if h > 14 else 4.65, 0.453, bois)
    if not m.lisible:
        return
    # Le tirant diagonal rejoint le sommier, puis les deux rives se
    # rencontrent à l'aplomb du poteau de l'étage en encorbellement.
    m.poutre((h - 7.151, 5.143, -2.628), (h - 1.026, 5.143, -8.067), 0.418, CHENE, BOIS, 0.453)
    m.bloc((0, 5.166, 7.792), (2 * h - 1.213, 0.531, 0.587), bois, BOIS)
    m.bloc((h - 0.986, 5.558, 0), (0.564, 0.49, 16.929), CHENE, BOIS)
    if m.pres:
        m.bloc((h - 1.292, 5.195, -7.737), (0.742, 0.607, 0.686), NOYER, BOIS)
        for z in (-7.296, -4.531, -0.681):
            m.bloc((h - 1.461, 5.167, z), (0.503, 0.48, 0.193), FONTE, FER)
            with m.repere(h - 1.216, 5.167, z, -pi / 2):
                cabochon(m, (0, 0, 0.004), 0.057, BRONZE, n=6)
        for z in (-7.98, -6.373, -4.94, -3.506, -2.072, -0.638):
            m.poutre((h - 1.558, 5.487, z), (h - 0.506, 5.649, z), 0.219, bois, BOIS, 0.233)


def cintre(m, r, haut, ep, ton, fer=False):
    """Linteau en arc surbaissé. Les joints rayonnent depuis le même centre."""
    # Chaque claveau reste dans les 22 cm ménagés devant le mur.
    n = 7 if fer else 9
    for i in range(n):

        def pierre(t):
            a = pi * (1 - t / n)
            return (r * cos(a), haut * sin(a)), ((r + ep) * cos(a), (haut + ep) * sin(a))

        a, b = pierre(i + 0.021)
        c, d = pierre(i + 0.979)
        cle = i == n // 2
        teinte = melange(ton, 1.086 if cle else 0.96 + 0.085 * sin(i * 10.8))
        relief(m, (0, 0, 0.066), (a, c, d, b), 0.189 if cle else 0.16, teinte, GRÈS)
    if not fer:
        cabochon(m, (0, haut + ep * 0.49, 0.159), 0.045, BRONZE)


def grille(m, x, y, largeur, hauteur, haut, menuiserie, n, croisee=False):
    """Fenêtre haute de la rue basse, barreaux devant le verre en retrait."""
    with m.repere(x, y, 0):
        r, h = largeur / 2, hauteur / 2
        applique(m, (0, 0, 0.012), (largeur + 0.16, hauteur + 0.107, 0.076), OMBRE, BOIS)
        m.panneau((0, 0, 0.056), (largeur, 0, 0), (0, hauteur, 0), "60889f", VITRE)
        for t in (-1, 1):
            applique(m, (t * (r + 0.091), 0, 0.051), (0.179, hauteur + 0.122, 0.172), CALCAIRE, GRÈS, False)
        applique(m, (0, -h - 0.058, 0.066), (largeur + 0.445, 0.161, 0.248), CRAIE, GRÈS)
        applique(m, (0, h + 0.048, 0.054), (largeur + 0.473, 0.122, 0.201), SABLE, GRÈS)
        if croisee:
            # Côté arbre, la croisée de pierre donne deux jours grillagés.
            applique(m, (0, 0, 0.073), (0.135, hauteur + 0.086, 0.255), SABLE, GRÈS)
            applique(m, (0, 0.614 * h, 0.072), (largeur + 0.177, 0.133, 0.246), CRAIE, GRÈS)
        distance = h * (0.446 if croisee else 0.56)
        if not m.pres:
            # Dans la perspective de la rue, on lit la trame des grilles et
            # la couleur des tympans bien après avoir perdu le détail du fer.
            contour = [(r * cos(t * pi / 6), haut * sin(t * pi / 6)) for t in range(7)]
            relief(m, (0, h + 0.091, 0.028), contour, 0.065, menuiserie, BOIS)
            for t in (-1, 1):
                m.panneau((0, t * distance, 0.115), (largeur + 0.22, 0, 0), (0, 0.09, 0), FONTE, FER)
            for i in (-1, 0, 1):
                if i or not croisee:
                    m.panneau((i * r * 0.5, 0, 0.106), (0.087, 0, 0), (0, hauteur + 0.08, 0), FONTE, FER)
            return
        with m.repere(0, h + 0.098, 0):
            cintre(m, r + 0.032, haut, 0.134, CRAIE, True)
            contour = [((r + 0.054) * cos(t * pi / 10), (haut + 0.027) * sin(t * pi / 10)) for t in range(11)]
            relief(m, (0, 0, 0.023), contour, 0.054, menuiserie, BOIS)
            for i in (-1, 0, 1):
                m.poutre(
                    (i * 0.078, 0.063 if i else 0.089, 0.062),
                    (r * 0.636 * i, haut * (1 if not i else 0.776), 0.062),
                    0.045,
                    SABLE,
                    BOIS,
                )
            cabochon(m, (0, 0.049, 0.052), 0.103, BRONZE, n=6)
        for t in (-1, 1):
            m.bloc((t * (r - 0.042), 0, 0.084), (0.074, hauteur, 0.071), menuiserie, BOIS)
            m.bloc((0, t * (h - 0.045), 0.077), (largeur, 0.081, 0.067), menuiserie, BOIS)
        # Deux traverses de fer plat reposent sur les tableaux de pierre.
        for t in (-1, 1):
            v = t * distance
            m.bloc((0, v, 0.155), (largeur + 0.193, 0.051, 0.059), FER_NOIR, FER)
            for k in (-1, 1):
                cabochon(m, (k * (r + 0.07), v, 0.181), 0.036, BRONZE, n=5)
        for i in range(n):
            if croisee and i == n // 2:
                continue
            u = (i + 1) / (n + 1) * largeur - r
            applique(m, (u, 0, 0.127), (0.041, hauteur + 0.101, 0.043), FONTE, FER, False)
            if i % 2 == 0:
                for t in (-1, 1):
                    m.bloc((u, t * distance, 0.148), (0.081, 0.086, 0.092), FONTE, FER)
        m.bloc((0, -h - 0.184, 0.039), (largeur + 0.287, 0.096, 0.164), SABLE, GRÈS)


def huis(m, x, teinte, large):
    """Montants, battants cloutés et fer de tirage dans l'emprise de façade."""
    r = 0.864 if large else 0.762
    y = 2.761 if large else 2.619
    with m.repere(x):
        m.bloc((0, y / 2 - 0.047, 0.015), (2 * r + 0.058, y + 0.124, 0.101), OMBRE, BOIS)
        for s in (-1, 1):
            m.bloc(((r + 0.11) * s, y / 2 - 0.069, 0.052), (0.204, y + 0.182, 0.188), CALCAIRE, GRÈS)
        m.bloc((0, y + 0.088, 0.051), (2 * r + 0.616, 0.201, 0.244), CRAIE, GRÈS)
        if not m.pres:
            return
        with m.repere(0, y + 0.177, 0):
            cintre(m, r + 0.049, 0.572, 0.148, CALCAIRE)
            contour = [((r + 0.051) * cos(t * pi / 12), 0.584 * sin(t * pi / 12)) for t in range(13)]
            relief(m, (0, 0, 0.029), contour, 0.062, NOYER, BOIS)
            for i in range(1, 8):
                t = i * pi / 8
                m.poutre(
                    (0.211 * cos(t), 0.138 * sin(t), 0.071),
                    ((r + 0.056) * cos(t), 0.589 * sin(t), 0.071),
                    0.043,
                    teinte,
                    BOIS,
                )
            cabochon(m, (0, 0.054, 0.062), 0.218, BRONZE, n=9, saillie=0.36)
        for i in range(10):
            tx = melange(teinte, 0.964 + 0.109 * sin(2.886 * i))
            m.bloc((r * (i - 4.5) / 5, y / 2 - 0.061, 0.084), (0.195 * r, y + 0.091, 0.073), tx, BOIS)
        for s in (-1, 1):
            for v in (0.413, y - 0.539):
                m.bloc((s * r * 0.551, v, 0.137), (0.927 * r, 0.089, 0.044), FONTE, FER)
                for k in (0.147, 0.497, 0.939):
                    cabochon(m, (s * k * r, v, 0.157), 0.021, BRONZE, n=5)
            for v in (0.619, y - 0.211):
                m.bloc((s * (r + 0.112), v, 0.072), (0.296, 0.123, 0.205), CRAIE, GRÈS)
            m.bloc((s * r * 0.519, y - 0.089, 0.124), (r * 0.931, 0.144, 0.051), NOYER, BOIS)
        # La boucle est attachée par le piton. Le battant arrive directement
        # au niveau de la chaussée, sans marche ni dalle ajoutée.
        relief(
            m,
            (0.164, 1.091, 0.127),
            [(0, -0.233), (0.121, -0.037), (0, 0.234), (-0.121, 0.051)],
            0.066,
            FONTE,
            FER,
        )
        cabochon(m, (0.164, 1.126, 0.154), 0.061, BRONZE, n=8)
        anneau(m, (0.164, 1.042, 0.191), 0.122, 0.027, 0.027, BRONZE, LAITON, 14, True)


def socle(m, large, y, hauteur, largeur, profondeur, ton):
    """La première assise s'interrompt au droit des deux piédroits."""
    m.bloc((0, y, -0.153), (largeur, hauteur, profondeur - 0.306), ton, GRÈS)
    rayon = (0.946 if large else 0.824) + 0.029 * y
    bord = largeur / 2 + 0.009
    for debut, fin in ((-bord, -1.46 - rayon), (-1.46 + rayon, bord)):
        m.bloc(
            ((debut + fin) / 2, y, profondeur / 2 - 0.164), (fin - debut, hauteur - 0.008, 0.328), ton, GRÈS
        )


def pile(m, large, s, menuiserie):
    """Deux corps engagés l'un dans l'autre. Le nu réserve 23 cm aux cadres."""
    m.bloc((0, 2.246, 0), (7.329, 6.692, 3.327), CALCAIRE if not large else SABLE, BLOC, dessous=False)
    m.bloc((2.969, 2.261, -3.816), (1.397, 6.722, 4.511), CALCAIRE, BLOC, dessous=False)
    if not m.lisible:
        return
    # Le socle rentre dans les quatre boîtes du plan, jusque dans le retour.
    socle(m, large, 0.043, 0.783, 7.674, 3.645, ASSISE)
    m.bloc((2.956, 0.019, -3.918), (1.732, 0.851, 4.617), ASSISE, GRÈS)
    m.bloc((0, 4.662, 0), (7.715, 0.261, 3.728), SABLE, GRÈS)
    m.bloc((2.948, 4.648, -3.879), (1.831, 0.236, 4.788), SABLE, GRÈS)
    if m.pres:
        for i in range(8):
            # Les harpes tournent avec l'angle, sans bande de joints peints.
            dx, dz = (0.722, 0.499) if i % 2 else (0.476, 0.785)
            teinte = melange(CRAIE, 0.9 + 0.064 * cos(i * 4.616 + s))
            for u, v, tx, tz in [
                (-3.821, 1.822, -1, 1),
                (3.83, 1.824, 1, 1),
                (-3.822, -1.827, -1, -1),
                (3.837, -6.212, 1, -1),
                (2.108, -6.222, -1, -1),
            ]:
                m.bloc((u - tx * dx / 2, 0.688 + i * 0.508, v - tz * dz / 2), (dx, 0.485, dz), teinte, GRÈS)
        socle(m, large, 0.469, 0.117, 7.636, 3.624, SABLE)
        m.bloc((2.946, 0.481, -3.922), (1.634, 0.117, 4.561), SABLE, GRÈS)
        m.bloc((0, 5.121, 0), (7.804, 0.517, 3.8), CRAIE, GRÈS)
        m.bloc((2.941, 5.136, -3.853), (1.827, 0.495, 4.842), CRAIE, GRÈS)
    with m.repere(0, 0, 1.6635):
        huis(m, -1.46, menuiserie if s > 0 else CHENE, large)
        if m.pres:
            from enseignes import applique as poser_enseigne

            poser_enseigne(m, large)
        grille(m, 1.527, 2.093, 1.686, 2.071, 0.449, menuiserie, 7)
        m.lanterne(-0.048, 3.121, 0, 1.037)
    # Retour sur le puits à l'est, sur la place de l'arbre à l'ouest.
    with m.repere(3.664, 0, -2.20, -pi / 2):
        for i in (-1, 1):
            grille(
                m,
                1.632 * i,
                2.265,
                1.697 if large else 1.736,
                2.288,
                0.387 if large else 0.592,
                menuiserie,
                7,
                croisee=large,
            )
        if m.pres:
            m.bloc((0, 2.718, 0.034), (0.302, 4.631, 0.144), SABLE, GRÈS)
            m.bloc((0, 0.706, 0.06), (0.451, 0.407, 0.201), CRAIE, GRÈS)
            m.lanterne(0, 3.55, 0.091, 1.267)
    # Baies plus étroites sur le passage en biais, au-dessus du soubassement.
    with m.repere(-0.548, 0, -1.6635, pi):
        grille(m, -0.431, 2.044, 1.418, 1.81, 0.392, NOYER, 5)
    with m.repere(2.271, 0, -3.885, pi / 2):
        grille(m, 0.307, 2.178, 0.874, 1.649, 0.321, NOYER, 4)
        m.lanterne(1.643, 3.332, 0, 1.073)


def volet(m, x, demi, cote, teinte, entrebaillement):
    """Le battant replié laisse son gond au montant et sa tranche à la lumière."""
    w = demi * 0.887
    with m.repere(x, 0, 0.151, a=cote * entrebaillement):
        m.bloc((cote * w / 2, 0, 0), (w, 1.486, 0.072), teinte, BOIS)
        for t in (-1, 1):
            m.bloc(
                (cote * w * 0.483, t * 0.469, 0.049), (w * 0.957, 0.096, 0.048), melange(teinte, 0.73), BOIS
            )
            m.bloc((cote * 0.086, t * 0.471, 0.068), (0.239, 0.052, 0.035), FER_NOIR, FER)


def haute(m, x, y, w, h, volet_droit, teinte, grillee):
    """Les grandes fenêtres se lisent encore en face de la margelle."""
    with m.repere(x, y, 0):
        largeur = w + 0.229
        couleur = NOYER
        if not m.pres and volet_droit:
            largeur, couleur = 1.866 * w + 0.194, teinte
        if not m.lisible:
            # Au dernier relais, la teinte du bois réunit croisée et volets.
            applique(m, (0, 0, 0.027), (largeur, h + 0.217, 0.094), couleur, BOIS, False)
            return
        applique(m, (0, 0, 0.026), (largeur, h + 0.231, 0.098), couleur, BOIS)
        m.panneau((0, 0, 0.084), (w, 0, 0), (0, h, 0), "81acbd", VITRE)
        # La traverse basse serre le vitrage jusque dans le modèle de rue.
        applique(m, (0, -h / 2 - 0.058, 0.079), (w + 0.341, 0.163, 0.289), CALCAIRE, GRÈS)
        if not m.pres:
            applique(m, (0, 0, 0.067), (0.083, h + 0.059, 0.064), NOYER, BOIS, False)
            applique(m, (0, h * 0.134, 0.066), (w + 0.041, 0.079, 0.064), NOYER, BOIS, False)
            return
        applique(m, (0, h / 2 + 0.069, 0.072), (w + 0.327, 0.127, 0.153), CHENE, BOIS)
        applique(m, (0, h * 0.134, 0.104), (w + 0.062, 0.069, 0.088), NOYER, BOIS)
        if grillee:
            for i in range(-2, 3):
                applique(m, (w * i / 6, 0, 0.117), (0.048, h + 0.133, 0.047), FONTE, FER, False)
            m.bloc((0, -h * 0.232, 0.123), (w + 0.056, 0.053, 0.045), FONTE, FER)
        else:
            applique(m, (0, 0, 0.098), (0.07, h + 0.071, 0.082), NOYER, BOIS, False)
        if volet_droit:
            for s in (-1, 1):
                volet(m, s * (w / 2 + 0.128), w / 2, s, teinte, 0.302 if s == volet_droit else 0.086)
                applique(m, (s * (w / 2 + 0.079), 0, 0.076), (0.116, h + 0.104, 0.184), CHENE, BOIS)


def travees(demi, retour, s, large):
    """Adresses communes à la façade et à l'intérieur, en regardant depuis la rue."""
    n = 4 if retour else 7 if large else 6
    pas = (demi - 0.124) * 2 / n
    for j in range(n):
        variante = (j + int(retour) * 2 + (3 if s < 0 else 0)) % 6
        centre = (j + 0.5 - n / 2) * pas
        angle = j == n - 1 if retour else (j == 0 or (large and j == 1))
        yield j, centre, pas, angle, variante, j == (1 if retour else n // 2)


def etages(m, demi, retour, s, large, bois, teinte):
    """Le pan de bois raidit l'angle en surplomb. Les retours donnent sur la place."""
    n = 4 if retour else 7 if large else 6
    pas = (demi - 0.124) * 2 / n
    structure = m.bloc if m.pres else partial(applique, m)
    if not m.lisible:
        structure = partial(applique, m, bouts=False)
    for y, h, prof in ((6.266, 0.224, 0.197), (9.061, 0.236, 0.226), (11.687, 0.206, 0.304)):
        structure((0, y, 0.052), (demi * 2 + (-0.238 if retour else 0.092), h, prof), bois, BOIS)
    for j in range(n + 1):
        structure(((j - n / 2) * pas, 8.998, 0.066), (0.196, 5.854, 0.154), bois, BOIS)
    for j, centre, pas, angle, variante, paire in travees(demi, retour, s, large):
        with m.repere(centre):
            # Les écharpes s'inclinent vers le montant assis sur la pile.
            if angle:
                k = -1 if retour or j == 1 else 1
                m.poutre(
                    (-k * (pas / 2 - 0.086), 6.328, 0.071),
                    (k * (pas / 2 - 0.086), 8.987, 0.071),
                    0.212,
                    bois,
                    BOIS,
                    0.131,
                )
                haute(m, -k * pas * 0.264, 8.216, 0.847, 0.866, 0, teinte, True)
                if m.pres:
                    with m.repere(k * pas * 0.269, 6.981):
                        relief(
                            m,
                            (0, 0, 0.038),
                            [(0, -0.41), (0.471, 0), (0, 0.41), (-0.471, 0)],
                            0.111,
                            teinte,
                            BOIS,
                        )
                        cabochon(m, (0, 0, 0.092), 0.11, BRONZE, n=8)
            elif paire:
                for i in (-1, 1):
                    haute(m, i * 0.649, 7.672, 0.916, 1.647, 0, teinte, not large)
                if m.pres:
                    m.bloc((0, 8.727, 0.095), (2.87, 0.128, 0.229), CALCAIRE, GRÈS)
            else:
                haute(m, 0, 7.673, 1.511, 1.549, 0 if variante in (2, 4, 0) else s, teinte, variante % 2 == 1)
            if variante in (1, 4) and not angle:
                # Quelques paires de jours étroits coupent les files régulières.
                for i in (-1, 1):
                    haute(m, i * 0.617, 10.43, 0.842, 1.336, 0, teinte, False)
            else:
                haute(
                    m,
                    0,
                    10.427,
                    1.309 if large else 1.348,
                    1.511,
                    0 if variante in (2, 3) else -s,
                    teinte,
                    False,
                )
            if not m.pres:
                continue
            if variante in (2, 3) or angle:
                for k in (-1, 1):
                    m.poutre(
                        (k * (pas / 2 - 0.123), 10.676, 0.048),
                        (k * 0.951, 11.629, 0.048),
                        0.148,
                        bois,
                        BOIS,
                        0.12,
                    )
            if retour:
                for k in (-1, 1):
                    m.poutre((k * pas * 0.374, 11.468, 0.021), (k * pas * 0.374, 11.889, 0.608), 0.126, bois)
    if retour and m.lisible:
        m.bloc((0, 11.901, 0.56), (17.903, 0.197, 0.239), NOYER, BOIS)
    if m.pres:
        for k in (-1, 1):
            x = k * (demi - 0.141)
            for y in (6.478, 8.854, 9.279):
                m.bloc((x, y, 0.147), (0.247, 0.14, 0.101), FONTE, FER)
                cabochon(m, (x, y, 0.194), 0.046, BRONZE, n=6)


def planches(m, h):
    """Les extrémités des planches portent sur les solives et disparaissent dans leur épaisseur."""
    largeur = 0.473
    r = h - 0.893
    joints = [-r, *(i * h * 0.21 for i in range(-4, 5)), r]
    for i in range(35):
        z = (i - 17) * largeur
        y = 5.578 + 0.009 * cos(8.13 * i)
        a, b = z - 0.229, z + 0.229
        for j, (u, v) in enumerate(zip(joints, joints[1:])):
            # L'orientation des fibres est constante. La coupe change à
            # chaque travée pour interrompre les alignements de nœuds.
            m.fibres((u + 0.617 * i, y + j * 0.679, z))
            ton = melange(CHATAIGNE, 0.798 + 0.067 * cos(17.31 * j + 31.073 * i))
            # Un peu moins d'un motif dans la longueur. La densité en
            # travers du fil varie avec la coupe du bois.
            du = (v - u) / (6.787 + 0.714 * sin(i * 3.771 + 4.31 * j))
            dv = (b - a) / (1.879 + 0.425 * cos(i * 13.367 + j))
            uv = [(0, 0), (du, 0), (du, -dv), (0, -dv)]
            m.face([(u, y, a), (v, y, a), (v, y, b), (u, y, b)], ton, BOIS, uv)
        # Chants continus. Les joints sont masqués par le bois des solives.
        for cote, bord in [(-1, a), (1, b)]:
            m.face([(-r, y, bord), (r, y, bord), (r, 5.676, bord), (-r, 5.676, bord)][::cote], NOYER, BOIS)


def plancher(m, h, bois):
    # Neuf solives par maison, posées une fois pour les deux rives.
    m.bloc((0, 5.921, 0), (2 * h - 0.897, 0.567, 17.103), NOYER, BOIS)
    if not m.lisible:
        m.bloc((0, 5.371, 0), (2 * h - 1.316, 0.598, 16.58), bois, BOIS)
        return
    for i in range(-4, 5):
        x = i * h * 0.21
        debut = len(m.uv)
        m.bloc((x, 5.544, 0), (0.352, 0.418, 17.471), CHENE, BOIS)
        # La coupe longitudinale des solives suit celle des planches.
        longueur = 0.47 + 0.064 * cos(7.617 * i)
        m.uv[debut:] = [(u * longueur, v) for u, v in m.uv[debut:]]
        if m.pres:
            for s in (-1, 1):
                with m.repere(x, 5.544, 8.437 * s, 0 if s == 1 else pi):
                    m.bloc((0, 0, 0), (0.39, 0.466, 0.159), FONTE, FER)
                    cabochon(m, (0, 0, 0.292), 0.08, BRONZE, n=8)
    if m.pres:
        planches(m, h)


def echoppe(m):
    """Les deux maisons à passage dans l'alignement des toits de la carte."""
    large = m.code == "Echoppe1"
    h = 16.5 if large else 13.0
    bois, menuiserie = (MERISIER, PRUNE) if large else (CHENE, TILLEUL)
    plancher(m, h, bois)
    m.bloc((0, 8.92, 0), (2 * h - 1.38, 6.16, 16.62), CRAIE if large else IVOIRE, CHAUX)
    m.toit(2 * h, 18.0, 12.0, 4.67, "pale" if large else "rouge", 4.95)
    for s in (-1, 1):
        with m.repere(a=pi if s < 0 else 0):
            with m.repere(h - 5, 0, 6):
                pile(m, large, s, menuiserie)
            arcade(m, h, large)
            retour(m, h, bois)
            with m.repere(0, 0, 8.31):
                etages(m, h - 0.69, False, s, large, bois, menuiserie)
            with m.repere(h - 0.69, 0, 0, -pi / 2):
                etages(m, 8.31, True, s, large, bois, menuiserie)
