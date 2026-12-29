"""Habitations, échoppes et menuiserie des quartiers du premier plateau."""

from math import cos, sin, pi, ceil

from maillage import melange, BOIS, BLOC, CHAUX, GRÈS, VITRE, FER, LAITON, FRUIT, ÉTOFFE, ÉMAIL, GRAVURE
from bati_formes import CALCAIRE, IVOIRE, ASSISE, OMBRE, FER_NOIR, OR, BRONZE, CHENE, NOYER, CHATAIGNE
from bati_plan import HABITAT
from bati_charroi import chariot
from bati_mobilier import siege, puits
from bati_passages import echoppe
from bati_comptoirs import baril, service, remise

FRONTS = {
    # Famille, largeur, profondeur, étages habitables, couverture, élévation de faîtage.
    "Auberge": ("Cite", 48.0, 22.0, 3, "rouge", 6.35),
    "Armes": ("Cite", 31.0, 16.0, 2, "ardoise", 5.33),
    "Occasion": ("Cite", 44.0, 17.0, 2, "pots", 4.29),
    "Ferme": ("Tol", 26.0, 15.0, 2, "pots", 4.998),
    "Ecurie": ("Tol", 19.0, 10.0, 1, "pailles", 3.7),
    "Grange": ("Tol", 16.0, 9.0, 1, "pale", 4.33),
    "Boutique": ("Med", 16.0, 9.0, 2, "pots", 3.624),
    "Remise": ("Med", 12.0, 8.0, 1, "ardoise", 3.4),
    "Remise1": ("Med", 12.0, 8.0, 1, "rouge", 3.4),
    "Cabane": ("Reze", 12.0, 8.0, 1, "pailles", 3.28),
}
OCRES = ("faf0d7", "ffe1b5", "ecdbbc", "ffd49d", "f6e8cd", "f2cea1")
PEINTURES = ("417f83", "7c8c53", "925745", "447192", "a13d39", "61755e")


def console(m, x, y, z, largeur, saillie, ton=CHENE, retrait=0.0):
    """Petit balcon de bois porté par deux corbeaux et une lisse à potelets."""
    with m.repere(x, y, z):
        m.bloc((0, 0, saillie * 0.5), (largeur, 0.17, saillie), ton, BOIS)
        # Au-dessus d'un rez-de-chaussée en retrait, chercher le mur porteur
        # derrière la saillie et garder libre la tête des ouvertures du bas.
        pied, appui = (-0.531, -retrait - 0.052) if retrait else (-0.816, 0)
        for k in (-1, 1):
            u = k * largeur * 0.353
            m.poutre((u, pied, appui), (u, 0, saillie - 0.177), 0.185, NOYER)
        m.bloc((0, 0.965, saillie - 0.065), (largeur, 0.103, 0.119), ton, BOIS)
        for k in (-1, 1):
            m.bloc((k * (largeur * 0.5 - 0.07), 0.965, saillie * 0.5), (0.122, 0.111, saillie), ton, BOIS)
            m.bloc((k * (largeur * 0.5 - 0.07), 0.475, saillie - 0.069), (0.128, 0.966, 0.128), NOYER, BOIS)
        if m.pres:
            n = ceil(largeur / 0.238)
            for i in range(1, n):
                m.bloc((largeur * (i / n - 0.5), 0.483, saillie - 0.074), (0.047, 0.941, 0.064), ton, BOIS)
            for k in (-1, 1):
                m.bloc((k * (largeur * 0.5 - 0.07), 0.51, saillie * 0.5), (0.055, 0.923, 0.051), ton, BOIS)
                m.boule((k * (largeur * 0.5 - 0.07), 1.061, saillie - 0.069), (0.084,) * 3, OR, LAITON, 7, 3)


def store(m, x, y, z, largeur, p, ton, consoles=True):
    """Lambrequin rayé tendu sur deux ferrures. La toile reste hors du passage."""
    with m.repere(x, y, z):
        n = m.echelle(16, 8, 4)
        for j in range(n):
            a = largeur * (j / n - 0.5)
            b = largeur * ((j + 1) / n - 0.5)
            c = ton if j % 2 == 0 else IVOIRE
            ligne = (
                [(0.0, 0.0), (0.4, -0.17), (0.73, -0.325), (1.0, -0.389)]
                if m.pres
                else [(0.0, 0.0), (1.0, -0.389)]
            )
            for (p0, h0), (p1, h1) in zip(ligne, ligne[1:]):
                m.face([(a, h0, p * p0), (b, h0, p * p0), (b, h1, p * p1), (a, h1, p * p1)], c, ÉTOFFE)
            m.face(
                [(a, -0.389, p), (b, -0.389, p), (b, -0.556, p), ((a + b) * 0.5, -0.613, p), (a, -0.556, p)],
                c,
                ÉTOFFE,
                vent=[0, 0, 0.029, 0.039, 0.029],
            )
        if consoles:
            for s in (-1, 1):
                u = largeur * 0.467 * s
                m.poutre((u, -0.843, 0), (u, -0.385, p), 0.068, FER_NOIR, FER)
        m.poutre((-largeur * 0.52, -0.411, p), (largeur * 0.52, -0.411, p), 0.071, NOYER)


def enseigne(m, x, y, z, code):
    coloris = {"Armes": "395776", "Auberge": "8c3d30", "Boutique": "43877a", "Occasion": "a06942"}
    with m.repere(x, y, z):
        ton = coloris[code]
        m.poutre((0, 0, -0.112), (0, 0, 1.643), 0.095, FER_NOIR, FER)
        m.poutre((0, 0.38, 0), (0, 0, 0.722), 0.064, FER_NOIR, FER)
        for h in (0.523, 1.36):
            m.poutre((0, 0, h), (0, -0.332, h), 0.041, BRONZE, LAITON)
        m.bloc((0, -0.658, 0.941), (0.175, 0.834, 1.197), NOYER, BOIS)
        for s in (-1, 1):
            with m.repere(0.098 * s, -0.658, 0.941, -s * pi / 2):
                m.bloc((0, 0, 0), (1.095, 0.713, 0.049), ton, BOIS)
                if code == "Armes":
                    for k in (-1, 1):
                        m.poutre((k * 0.348, -0.265, 0.042), (-k * 0.383, 0.254, 0.042), 0.061, IVOIRE, FER)
                        m.poutre((k * 0.26, -0.075, 0.062), (k * 0.117, -0.275, 0.062), 0.043, OR, LAITON)
                elif code == "Auberge":
                    m.disque(0, 0.034, 0.057, 0.244, OR, LAITON, 16, 0.059)
                    m.disque(0.084, 0.092, 0.101, 0.194, ton, BOIS, 16, 0.041)
                elif code == "Boutique":
                    m.disque(0, -0.049, 0.056, 0.205, IVOIRE, ÉMAIL, 16, 0.051)
                    m.bloc((0, 0.138, 0.047), (0.139, 0.15, 0.06), IVOIRE, ÉMAIL)
                    m.bloc((0, 0.229, 0.047), (0.177, 0.055, 0.06), OR, LAITON)
                else:
                    for k in (-1, 0, 1):
                        m.bloc((k * 0.147, 0, 0.05), (0.121, 0.391 + k * 0.054, 0.063), OR, GRAVURE)
                for k in (-1, 1):
                    for j in (-1, 1):
                        m.disque(k * 0.471, j * 0.277, 0.057, 0.027, OR, LAITON, 6, 0.032)


def gousset(m, x, y, pas, largeur, signe, rive, volet, cheville):
    """Relier la sablière basse au poteau. Les volets doivent encore passer devant."""
    from bati_relief import cabochon

    a = (x + signe * largeur * 0.553, y - 1.508, 0.044)
    b = (x + signe * (pas * 0.5 - (0.117 if rive else 0.041)), y - (0.648 if volet else 0.478), 0.044)
    m.poutre(a, b, 0.157, NOYER)
    if cheville:
        for u, v in ((a, b), (b, a)):
            k = 0.047 / ((v[0] - u[0]) ** 2 + (v[1] - u[1]) ** 2) ** 0.5
            p = (u[0] + k * (v[0] - u[0]), u[1] + k * (v[1] - u[1]), 0.121)
            cabochon(m, p, 0.034, CHATAIGNE, BOIS, 7)


def corbeau(m, x, h):
    """Un nez taillé sous la tablette, entre parement et entrait."""
    taille = m.code in ("Cite2", "Cite10", "Rue4")
    profil = [
        (-0.853, -0.738),
        (-0.561, -0.738),
        (-0.376, -0.659) if taille else (-0.303, -0.502),
        (-0.201, -0.471) if taille else (-0.136, -0.342),
        (-0.097, -0.309) if taille else (-0.096, -0.282),
        (-0.071, -0.125),
        (-0.853, -0.125),
    ]
    m.fibres((x, h, 0))
    with m.repere(x, h, 0, pi / 2):
        droite = [(u, v, 0.139) for u, v in profil]
        gauche = [(u, v, -0.139) for u, v in profil]
        ton = CALCAIRE if taille else "daaf87"
        m.face(droite, ton, GRÈS)
        m.face(gauche[::-1], ton, GRÈS)
        for i in range(len(profil)):
            j = (i + 1) % len(profil)
            face = [gauche[i], gauche[j], droite[j], droite[i]]
            m.face(face, melange(ton, 0.871 + 0.037 * i), GRÈS)
    m.bloc((x, h - 0.191, -0.315), (0.382, 0.189, 0.812), IVOIRE, GRÈS)
    if m.code == "Rue4":
        m.disque(x, h - 0.225, 0.103, 0.057, BRONZE, LAITON, 7, 0.059)


def bras_pignon(m, d, h, pan):
    """L'entrait franchit les 69,8 cm du nu du mur au nu de l'enduit du pignon."""
    from bati_relief import cabochon

    if not m.pres:
        # Au premier relais, seuls le chant et le dessous sont visibles.
        a = d * 0.5 - 0.057
        y = h - 0.162
        m.face([(-a, y, 0.105), (a, y, 0.105), (a, y + 0.226, 0.105), (-a, y + 0.226, 0.105)], pan, BOIS)
        m.face([(-a, y, -0.797), (a, y, -0.797), (a, y, 0.105), (-a, y, 0.105)], pan, BOIS)
        return
    m.bloc((0, h - 0.049, -0.346), (d - 0.114, 0.226, 0.903), pan, BOIS)
    bout = d * 0.5 - 0.857
    appuis = (-bout, 0.0, bout) if m.code != "Armes" else (-bout, -2.44, 2.44, bout)
    for u in appuis:
        if m.code in ("Cite2", "Cite4", "Cite8", "Cite10", "Rue4"):
            corbeau(m, u, h)
            continue
        m.bloc((u, h - 0.48, -0.665), (0.247, 0.696, 0.228), pan, BOIS)
        m.bloc((u, h - 0.163, -0.24), (0.238, 0.158, 0.759), NOYER, BOIS)
        m.poutre((u, h - 0.704, -0.626), (u, h - 0.139, -0.075), 0.163, NOYER)
        cabochon(m, (u, h - 0.171, 0.138), 0.037, CHATAIGNE, BOIS, 7)


def fleuron(m, y, ton):
    """Marguerite de bois peint sur le disque des deux pignons de la margelle."""
    from bati_relief import anneau, cabochon, palmette

    m.disque(0, y, 0.169, 0.448, CALCAIRE, GRÈS, 20, 0.14)
    m.disque(0, y, 0.244, 0.31, ton, BOIS, 20, 0.036)
    anneau(m, (0, y, 0.2645), 0.299, 0.024, 0.028, BRONZE, LAITON, 20)
    for j in range(8):
        a = j * pi * 0.25
        palmette(m, (-0.023 * sin(a), y + 0.023 * cos(a), 0.26), 0.234, 0.101, 0.016, a, IVOIRE, BOIS)
    cabochon(m, (0, y, 0.259), 0.048, OR, LAITON, 8, 0.387)


def jour_grenier(m, y, ton):
    """Un abat-vent dans le disque du pignon. Les lames penchent vers la rue."""
    from bati_relief import anneau
    from maillage import V

    m.disque(0, y, 0.118, 0.448, CALCAIRE, GRÈS, 20, 0.146)
    m.disque(0, y, 0.181, 0.286, "302932", BOIS, 20, 0.045)
    anneau(m, (0, y, 0.227), 0.343, 0.085, 0.092, ton, BOIS, 20)
    axes = V((1, 0, 0)), V((0, 0.8, -0.6)), V((0, 0.6, 0.8))
    double = m.code == "Rue4"
    nb = 2 if double else 3
    pas = 0.488 / (2 * nb + 1)
    for i in range(-nb, nb + 1):
        haut = max(0, abs(i * pas) - 0.32 * pas - 0.0063)
        longueur = 2 * (0.277**2 - haut**2) ** 0.5
        taille = (longueur, 0.8 * pas, 0.021)
        m.bloc((0, y + i * pas, 0.235), taille, ton if double else CHATAIGNE, BOIS, axes)
    if double:
        m.bloc((0, y, 0.263), (0.041, 0.64, 0.031), NOYER, BOIS)
    for s in (-1, 1):
        m.disque(s * 0.301, y, 0.264, 0.021, OR, LAITON, 8, 0.029)


def pignon(m, d, hauteur, montee, ton, pan, pente):
    """Pans de bois sous le retour de toit. Les ouvertures reprennent la pente."""
    if not m.lisible:
        return
    m.face([(-d * 0.5, hauteur, 0), (d * 0.5, hauteur, 0), (0, hauteur + montee, 0)], ton, CHAUX)
    for k in (-1, 1):
        m.poutre((k * d * 0.5, hauteur, 0.085), (0, hauteur + montee, 0.085), 0.165, NOYER)
    m.bloc((0, hauteur + montee * 0.5, 0.071), (0.174, montee, 0.155), NOYER, BOIS)
    # Les lucarnes passent aussi ici, sur leur propre charpente.
    if d > 10.0 and (m.code.startswith(("Cite", "Rue")) or m.code == "Armes"):
        bras_pignon(m, d, hauteur, pan)
    if m.pres:
        for i in (-1, 1):
            m.poutre((i * d * 0.42, hauteur, 0.117), (0, hauteur + montee * 0.713, 0.117), 0.122, pan)
            m.bloc((i * d * 0.173, hauteur + montee * 0.315, 0.092), (0.107, montee * 0.618, 0.17), pan, BOIS)
        if d > 10.0 and m.code == "Cite6":
            fleuron(m, hauteur + montee * 0.38, pente)
        elif d > 10.0 and m.code in ("Rue4", "Cite2"):
            jour_grenier(m, hauteur + montee * 0.38, pente)
        else:
            m.disque(0, hauteur + montee * 0.38, 0.189, min(0.448, d * 0.163), CALCAIRE, GRÈS, 20, 0.14)
            m.disque(0, hauteur + montee * 0.38, 0.261, min(0.31, d * 0.129), pente, BOIS, 20, 0.035)


def maison(m):
    from bati_rues import RETRAIT, dessin, seuil, couverture, devanture, baies_occupees

    base = m.code.rstrip("0123456789")
    variante = int(m.code[len(base) :] or "0")
    principal = m.code in FRONTS
    profil = dessin(m.code)
    if base == "Rue":
        base = "Cite"
    if principal:
        base, w, d, etages, teinte, montee = FRONTS[m.code]
    else:
        w, d, _ = HABITAT[base]
        etages = 2 + variante % 2 if base == "Cite" else 2 if variante % 2 == 0 or base == "Tol" else 1
        teinte = {
            "Cite": ("pots", "rouge", "pale", "ardoise"),
            "Tol": ("rouge", "pots", "rouge", "ardoise"),
            "Med": ("ardoise", "pots", "rouge", "ardoise"),
            "Reze": ("pale", "ardoise", "pailles", "pots"),
        }[base][variante % 4]
        montee = d * (0.369 if variante % 2 and base != "Reze" else 0.318)
    ferme = m.code in ("Grange", "Ecurie", "Remise", "Remise1")
    hangar = m.code == "Grange"
    if ferme:
        rez = 4.26 if not hangar else 5.08
    elif m.code == "Auberge":
        rez = 4.08
    else:
        rez = 3.68 if etages == 1 else 3.72
    coupe = min(w * 0.291, d * 0.47) if variante % 2 or m.code in ("Auberge", "Occasion", "Boutique") else 0
    revenu = {"Tol": "fff2d6", "Med": "ebd0a6", "Reze": "b9b2a1", "Cite": OCRES[variante % len(OCRES)]}
    fond = revenu[base]
    menuiserie = PEINTURES[(variante + int(m.code == "Boutique")) % 6]
    chene = NOYER if base in ("Med", "Reze") else CHENE
    socle = ASSISE if base == "Reze" else "dfc49d"
    x, z = w * 0.5 - 0.68, d * 0.5 - 0.68
    sous_sol = 3.9 if base == "Reze" else 1.24
    mat = BLOC if base == "Reze" else BOIS if ferme else CHAUX
    if profil:
        etages, teinte, montee, coupe, rez = (
            profil.niveaux,
            profil.toit,
            profil.hausse,
            profil.coupe,
            profil.rez,
        )
        fond, menuiserie = profil.enduit, profil.volets
        chene = NOYER if profil.metier in ("Cadran", "Drap", "Livre", "Armes", "Auberge") else CHENE
        socle = "bba784" if profil.metier in ("Cuivre", "Poterie", "Armes") else "d3bb94"
    elif base == "Cite":
        # Le gabarit et les grandes lignes restent partagés par les quatre
        # relais lointains. Les parements et les décors changent à leurs pieds.
        rez = (3.829, 3.737, 4.031, 3.591)[variante % 4]
        socle = ("d5bf98", "e3c592", "bca98f", "c5af89")[variante % 4]
        chene = (CHENE, NOYER, "936348", "714834")[variante % 4]
    hauteur = rez + (etages - 1) * 3.11
    corps = CHATAIGNE if ferme else fond
    if m.code == "Remise1":
        corps, fond = "618c78", "efd7a9"
    retrait = RETRAIT if profil else 0
    if profil:
        linteau = rez - 0.218
        m.bloc(
            (0, (linteau - sous_sol) * 0.5, -retrait * 0.5),
            (2 * x, linteau + sous_sol, 2 * z - retrait),
            corps,
            mat,
            dessous=False,
        )
        m.bloc((0, (hauteur + linteau) * 0.5, 0), (2 * x, hauteur - linteau, 2 * z), corps, mat)
    else:
        m.bloc(
            (0, (hauteur - sous_sol) * 0.5, 0), (x * 2, hauteur + sous_sol, z * 2), corps, mat, dessous=False
        )
    dalle = m.code.startswith("Cite") and variante % 4 != 1
    if dalle:
        from bati_toits import terrasse
        terrasse(m, variante, w, d, hauteur)
    else:
        m.toit(w, d, hauteur, montee, teinte, coupe)
    if profil:
        couverture(m, profil, x, z, hauteur, chene)
    # Les souches et les lucarnes modifient la ligne de faîte à toute distance.
    if not ferme and not dalle:
        cheminee = (0.24 if variante % 2 else -0.234) * w
        m.bloc(
            (cheminee, hauteur + montee * 0.873, -d * 0.109),
            (1.07, montee * 0.61 + 1.0, 0.945),
            "dac9ae",
            BLOC,
        )
        m.bloc((cheminee, hauteur + montee * 1.178 + 0.57, -d * 0.109), (1.29, 0.19, 1.092), ASSISE, GRÈS)
    if not m.lisible:
        # Au-dessus des toits, les ouvertures restent visibles jusqu'au voile
        # atmosphérique. Chaque baie ne demande plus qu'une face.
        for cote in range(4):
            recul, rayon = (z, x) if cote % 2 == 0 else (x, z)
            with m.repere(a=pi * cote * 0.5):
                nb = 5 if cote % 2 == 0 else 2
                if cote == 0 and profil:
                    nb = max(3, round(2 * x / (4.8 if principal else 3.87)))
                    nb += int(nb % 2 == 0)
                    with m.repere(z=z):
                        devanture(m, profil, 2 * x / nb, 2 * x)
                for j in range(etages):
                    for i in range(nb):
                        u = rayon * (2 * (i + 0.5) / nb - 1.0)
                        porte = (not cote or cote == 2 and m.code == "Occasion") and not j and i == nb // 2
                        if profil and not cote and not j and i - nb // 2 in baies_occupees(profil):
                            continue
                        m.panneau(
                            (
                                u,
                                1.311 if porte else 1.937 if not j else rez + 1.548 + (j - 1) * 3.11,
                                recul + 0.043,
                            ),
                            (2.196 if porte else 1.382, 0, 0),
                            (0, 2.664 if porte else 1.57, 0),
                            CHENE if porte else "5e727c",
                            BOIS if porte else GRÈS,
                        )
        return
    m.bloc(
        (0, (0.59 - sous_sol) * 0.5, -retrait * 0.5),
        (x * 2 + 0.123, 0.59 + sous_sol, z * 2 + 0.123 - retrait),
        socle,
        BLOC,
        dessous=False,
    )
    if m.code == "Cite1" and m.pres:
        # Retour de la plinthe sous les chaînes d'angle, sur chaque pignon.
        # Les baies et le seuil du devant restent libres.
        for s in (-1, 1):
            m.bloc((s * (x + 0.045), -0.144, 0), (0.271, 0.613, 2 * z + 0.281), ASSISE, GRÈS)
            m.bloc((s * (x + 0.073), 0.176, 0), (0.246, 0.083, 2 * z + 0.303), CALCAIRE, GRÈS)
            for k in (-1, 1):
                m.bloc((s * (x - 0.101), -0.09, k * (z - 0.10)), (0.574, 0.56, 0.58), ASSISE, GRÈS)
    for b in range(etages):
        y = rez + b * 3.11
        m.bloc((0, y - 0.211, 0), (x * 2 + 0.33, 0.211, z * 2 + 0.33), chene, BOIS)
        if m.pres and b < etages - 1:
            m.bloc((0, y + 0.04, 0), (x * 2 + 0.147, 0.176, z * 2 + 0.147), CHATAIGNE, BOIS)
    for k in (-1, 1):
        for j in (-1, 1):
            m.bloc(
                (k * (x - 0.087), hauteur * 0.506, j * (z - 0.087)),
                (0.328, hauteur, 0.328),
                socle if base != "Med" else chene,
                GRÈS if base != "Med" else BOIS,
            )
            if m.pres and base != "Med":
                for i in range(ceil(hauteur / 0.641)):
                    m.bloc(
                        (k * (x - 0.145), 0.31 + i * 0.641, j * (z - 0.145)),
                        (0.604 if i % 2 else 0.484, 0.544, 0.485 if i % 2 else 0.601),
                        melange(CALCAIRE, 1.0 + 0.117 * sin(i * 9.71)),
                        GRÈS,
                    )
    if coupe == 0 and not dalle:
        for signe in (-1, 1):
            with m.repere(signe * (w * 0.5 + 0.018), 0, 0, -signe * pi / 2):
                pignon(m, d, hauteur, montee, fond, chene, menuiserie)
    for j in range(4):
        avant = j == 0
        lat = j % 2 == 1
        largeur = 2 * (z if lat else x)
        # La façade regardant vers +Z est celle des enseignes.
        with m.repere(*((0, 0, z, 0), (x, 0, 0, -pi / 2), (0, 0, -z, pi), (-x, 0, 0, pi / 2))[j]):
            nombre = max(2, round(largeur / (4.8 if principal else 3.87)))
            if avant and nombre % 2 == 0:
                nombre += 1
            if lat and not principal:
                nombre = 2
            pas = largeur / nombre
            baie_l = min(1.37, pas * 0.426)
            bois = (base == "Med" or (base == "Cite" and variante % 3 == 0)) and not ferme
            if m.pres or bois:
                for i in range(1, nombre):
                    u = -largeur * 0.5 + i * pas
                    m.bloc(
                        (u, hauteur * 0.5, 0.032),
                        (0.131, hauteur, 0.128),
                        chene if bois else CALCAIRE,
                        BOIS if bois else GRÈS,
                    )
            if m.code.startswith("Remise"):
                remise(m, j, largeur)
            if avant and profil:
                devanture(m, profil, pas, largeur)
            elif j == 2 and m.code == "Occasion":
                service(m, largeur, rez)
                # La légende V2 place une seconde sortie vers la terre battue.
                m.vantaux(0, -0.151, 2.127, 2.553, NOYER, CALCAIRE)
                seuil(m, 2.127, 3, "c1a684")
                m.lanterne(-1.697, 2.437, 0.041)
                if m.pres:
                    m.bloc((0, 2.918, 0.047), (3.119, 0.227, 0.391), CHENE, BOIS)
                    for k in (-1, 1):
                        m.bloc((k * 1.169, 1.204, 0.166), (0.271, 0.093, 0.098), FER_NOIR, FER)
                        m.disque(k * 1.169, 1.204, 0.214, 0.051, BRONZE, LAITON, 6, 0.034)
            elif avant:
                m.vantaux(
                    0,
                    -0.197 if base == "Cite" else -0.084 if m.code == "Cabane" else 0,
                    3.8 if ferme else 2.26,
                    3.5 if ferme else 2.742,
                    menuiserie if base == "Cite" and variante in (2, 4, 5, 9, 10) else chene,
                    CALCAIRE if not ferme else CHATAIGNE,
                )
                if not ferme:
                    if base == "Cite":
                        seuil(m, 2.26, variante)
                        if m.pres and variante % 4 in (1, 2):
                            m.arc(0, 3.064, 0.131, 1.187, 0.173, 0.395, CALCAIRE, GRÈS, 0.344, 11)
                            m.bloc((0, 3.478, 0.272), (0.233, 0.217, 0.205), socle, GRÈS)
                    m.lanterne(
                        -1.615, 2.426 if base == "Cite" else 2.184, 0.058 if base == "Cite" else 0.145, 0.983
                    )
                    if m.code in ("Boutique", "Occasion", "Armes", "Auberge"):
                        enseigne(m, 1.63, 3.293, 0.09, m.code)
                    if m.code == "Boutique" or m.code == "Armes" or (not principal and variante % 4 == 0):
                        with m.repere(0, 2.935, 0.774):
                            m.toit(3.616, 1.707, 0, 0.384, teinte, tuiles=False)
                    elif m.code in ("Occasion", "Auberge") or (base == "Cite" and variante % 4 == 3):
                        store(m, -pas, 2.984, 0.0, min(pas * 1.2, 5.6), 1.44, menuiserie)
            for b in range(etages):
                y = 1.937 if b == 0 else rez + 1.548 + (b - 1) * 3.11
                for i in range(nombre):
                    if (avant or j == 2 and m.code == "Occasion") and b == 0 and i == nombre // 2:
                        continue
                    if avant and profil:
                        if b == 0 and i - nombre // 2 in baies_occupees(profil):
                            continue
                        if b == 1 and i == nombre // 2 and profil.metier in ("Armes", "Cadran"):
                            continue
                    u = (i + 0.5) * pas - largeur * 0.5
                    if ferme:
                        if m.code == "Remise1" and j != 0:
                            continue
                        if m.pres:
                            m.bloc((u, 2.49, 0.082), (baie_l, 0.812, 0.126), OMBRE, BOIS)
                            for t in range(4):
                                m.bloc(
                                    (u + (t - 1.5) * baie_l * 0.224, 2.49, 0.157),
                                    (0.079, 0.91, 0.088),
                                    CHENE,
                                    BOIS,
                                )
                        continue
                    volet = menuiserie if not lat and base != "Reze" and b >= 1 else None
                    if j == 2 and m.code == "Occasion":
                        from bati_bourgs import volet as battants
                        teinte_volet = ("597465", "884e35", "4f6362", "83412e")[(i + 2*b) % 4]
                        if (b and i in (0, 3, 5, 6, 8)) or (not b and i in (2, 7)):
                            with m.repere(z=0 if b else -.106):
                                battants(m, u, y, baie_l, 1.376 if b else 1.481, teinte_volet,
                                         i in (2, 3, 8), False)
                            continue
                    if avant and profil and b == 0:
                        m.bloc(
                            (u, 1.703, -0.216),
                            (pas - 0.038, 3.867, 0.418),
                            profil.enduit,
                            GRÈS if profil.metier == "Armes" else CHAUX,
                        )
                    if base == "Cite" and b == 0:
                        volet = menuiserie if avant and (variante + i) % 3 == 0 else None
                    arc = (
                        base == "Tol" or m.code == "Auberge" or base == "Cite" and variante in (2, 6, 9)
                    ) and b == 0
                    if m.pres:
                        if (
                            base == "Cite"
                            and (i + variante * 4 + j * 5 + b * 3) % 11 == 3
                            and not (profil and avant)
                        ):
                            from bati_bourgs import volet as fermer

                            with m.repere(z=-0.116 if b == 0 else 0.0):
                                fermer(m, u, y, baie_l, 1.481 if b == 0 else 1.376, menuiserie, True, arc)
                            continue
                        m.baie(
                            u,
                            y,
                            -0.094 if base == "Cite" and b == 0 else 0,
                            baie_l,
                            1.481 if b == 0 else 1.376,
                            volet,
                            barres=base in ("Reze", "Cite")
                            and b == 0
                            and (not avant or variante % 3 == 0)
                            and (m.code != "Cabane" or not avant)
                            and m.code != "Auberge",
                            arc=arc,
                        )
                        paire = m.code == "Cite6" and lat
                        if bois and b and (paire or (i + variante) % 2):
                            signe = (1 if i == 0 else -1) if paire else (-1 if i <= nombre * 0.5 else 1)
                            rive = (signe < 0 and not i) or (signe > 0 and i == nombre - 1)
                            gousset(m, u, y, pas, baie_l, signe, rive, volet, lat or avant)
                    else:
                        m.panneau((u, y, 0.084), (baie_l, 0, 0), (0, 1.482, 0), FER_NOIR, VITRE)
            if avant and not profil and etages > 1 and (m.code in ("Auberge", "Ferme") or variante % 3 == 1):
                console(m, 0.0, rez + 0.294, 0.0, min(largeur * 0.66, 6.886), 1.283, chene)
            if not lat and m.pres and base == "Reze" and not (m.code == "Cabane" and avant):
                for i in range(7):
                    k = (-1) ** i
                    m.bloc(
                        (k * (largeur * 0.481 - 0.296), i * 0.396 + 0.482, 0.057),
                        (0.598 + 0.056 * sin(i * 4.44), 0.331, 0.226),
                        ASSISE,
                        BLOC,
                    )

    if m.pres and m.code == "Ferme":
        for i in (-1, 1):
            with m.repere(i * w * 0.219, hauteur - 0.3, d * 0.324):
                m.bloc((0, 1.21, 0), (3.36, 2.42, 3.2), fond, CHAUX)
                m.toit(3.92, 3.48, 2.39, 1.287, teinte, 0.71, tuiles=False)
                m.baie(0, 1.37, 1.6, 1.16, 1.22, menuiserie)


def etal(m):
    from bati_ville import marche, pavillon_etal

    tons = ("367e91", "c4523c", "ce7c38", "458777")
    style = int(m.code[-1])
    ton = tons[style]
    for k in (-1, 1):
        for j in (-1, 1):
            m.bloc((k * 4.124, 1.64, j * 1.892), (0.203, 3.81, 0.211), NOYER, BOIS)
        m.bloc((0, 3.42, k * 1.892), (8.93, 0.243, 0.196), CHENE, BOIS)
    m.bloc((0, 0.56, 1.683), (8.66, 0.911, 0.991), CHATAIGNE, BOIS)
    m.bloc((0, 1.061, 1.683), (8.874, 0.12, 1.085), "bf945e", BOIS)
    m.bloc((0, 0.621, -1.69), (8.17, 1.29, 0.56), NOYER, BOIS)
    pavillon_etal(m, ton, style)
    marche(m, ton)
    if m.lisible:
        for i in range(8 if m.code == "Etal0" else 0):
            x = (i - 3.5) * 1.045
            m.bloc((x, 1.21, 1.674), (0.931, 0.235, 0.883), NOYER, BOIS)
            m.bloc((x, 1.327, 2.096), (0.946, 0.147, 0.079), CHATAIGNE, BOIS)
            m.bloc((x, 1.338, 1.264), (0.946, 0.247, 0.079), CHATAIGNE, BOIS)
            ton_fruit = ("cf4732", "f6be5e", "90ae4d", "b53740", "de8f44", "e8d26d", "706597", "abc060")[i]
            if m.pres:
                for j in range(14):
                    u = x + (j % 4 - 1.5) * 0.198 + m.r.uniform(-0.023, 0.023)
                    v = 1.674 + (j // 4 - 1.46) * 0.19 + m.r.uniform(-0.023, 0.023)
                    m.boule(
                        (u, 1.431 + m.r.uniform(-0.032, 0.021), v),
                        (0.106, 0.111, 0.106),
                        melange(ton_fruit, m.r.uniform(0.898, 1.083)),
                        FRUIT,
                        7,
                        4,
                    )
            else:
                m.bloc((x, 1.35, 1.67), (0.876, 0.19, 0.696), ton_fruit, FRUIT)
        for i in range(1 if style == 2 else 4):
            m.bloc((0, 1.162 + i * 0.471, -1.652), (8.43, 0.107, 0.949), CHENE, BOIS)
        m.lanterne(-4.128, 2.647, 1.874)


def decor(m):
    if m.code in ("Ferme", "Ecurie", "Grange"):
        from bati_bourgs import ferme

        ferme(m)
    elif m.code == "Boutique":
        from bati_bourgs import boutique

        boutique(m)
    elif m.code.startswith(("Tol", "Med")):
        from bati_bourgs import habitation

        habitation(m)
    elif m.code.startswith("Reze"):
        from bati_rezeru import rue

        rue(m)
    elif m.code.startswith("MuretSec") or m.code in ("Tombereau", "Treuil", "Etabli", "Buches"):
        from bati_venelle import accessoire

        accessoire(m)
    elif m.code in FRONTS or m.code.rstrip("0123456789") in HABITAT:
        maison(m)
        if m.code == "Cabane":
            from bati_rivages import attirail

            attirail(m)
    elif m.code.startswith("Echoppe"):
        echoppe(m)
    elif m.code.startswith("Etal"):
        etal(m)
    elif m.code.startswith("Baril"):
        baril(m)
    elif m.code == "Chariot":
        chariot(m)
    elif m.code in ("Banc", "Blanc"):
        siege(m)
    elif m.code == "Puits":
        puits(m)
    elif m.code == "PuitsClair":
        from bati_mobilier import puits_clair

        puits_clair(m)
    elif m.code == "Clos":
        m.bloc((0, 1.47, 0), (20, 4.14, 0.757), CALCAIRE, BLOC)
        m.bloc((0, 3.575, 0), (20, 0.198, 0.988), ASSISE, GRÈS)
        if m.lisible:
            for k in (-1, 0, 1):
                m.bloc((k * 6.66, 1.69, 0), (0.41, 3.9, 0.888), ASSISE, BLOC)
    elif m.code.startswith("Table"):
        from bati_terrasse import terrasse

        terrasse(m)
    elif m.code == "Enclos":
        for k in range(-2, 3):
            m.bloc((k * 2.307, 0.574, 0), (0.208, 1.615, 0.229), NOYER, BOIS)
        for h in (0.534, 1.108):
            m.bloc((0, h, 0.113), (11.501, 0.147, 0.067), CHATAIGNE, BOIS)
    else:
        return False
    return True
