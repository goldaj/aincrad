"""Entresols commerciaux, escaliers et baies de la Cité du Départ et des bourgs du 001."""

from math import pi, cos, sin
from maillage import BOIS, FER, LAITON, ÉTOFFE, GRÈS
from mobilier_interieur import CHENE, NOYER, OR, BRONZE
from profils import tour
from charpente_logis import poutres, sol, escalier, garde, PLANCHES
from orfevrerie_logis import applique


def galerie(
    d,
    adresse,
    montee,
    *,
    jour=None,
    teinte=NOYER,
    lames=PLANCHES,
    ouvert=False,
    couvrir=True,
    bas_sol=0.0,
    face_rue=False,
):
    """Trémie de l'escalier à l'arrière. Le vide éventuel du magasin arrive devant elle."""
    bord, fond, rue = adresse.emprise
    x0, x1, z, w = montee
    h = adresse.front.rez if bas_sol == 0 else bas_sol + adresse.etage
    suffixe = "" if not bas_sol else "Haut"
    bas, haut = sorted((x0, x1))
    u, v = z - 0.5 * w, z + 0.5 * w
    if not -bord < bas < haut < bord or not fond < u < v < rue:
        raise ValueError(f"{adresse.nom} · trémie hors du plan")
    surfaces = [(-bord, bord, fond, u), (-bord, bas, u, v), (haut, bord, u, v)]
    if jour:
        a, b, n, s = jour
        if not (-bord < a < b < bord and v <= n < s <= rue):
            raise ValueError(f"{adresse.nom} · ouverture en conflit avec le plan ou l'escalier")
        surfaces.extend([(-bord, bord, v, n), (-bord, a, n, s), (b, bord, n, s), (-bord, bord, s, rue)])
    else:
        surfaces.append((-bord, bord, v, rue))
    for x1a, x2a, n, s in surfaces:
        sol(d, x1a, x2a, n, s, y=h, teintes=lames, module=(2.891, 0.278))
        poutres(d, x1a, x2a, n, s, h - 0.282, fermer=False, portee=1.644, aisseliers=False)
    escalier(d, x0, x1, z, w, h, bas=bas_sol, ouvert=ouvert, retour=0, couleur=teinte)
    if couvrir:
        poutres(d, -bord, bord, fond, rue, h + adresse.etage - 0.152, portee=1.783, aisseliers=False)
    mur = rue if face_rue else fond
    signe = -1 if face_rue else 1
    for k in (0.197, 0.712):
        x = x0 + (x1 - x0) * k
        y = bas_sol + k * (h - bas_sol)
        d.serie("AppliqueEscalier", (x, 2.273 + y, mur + signe * 0.131), pi if face_rue else 0, applique)
        d.lumiere((x, 2.114 + y, mur + signe * 0.896), "ffd193", 4.213, 1.951, 0.71)
    sens = 1 if x1 > x0 else -1
    d.repere("Escalier haut" if bas_sol else "Escalier", x0 - sens * 0.936, z, bas_sol)
    d.repere("Palier haut" if bas_sol else "Palier", x1 + sens * 0.966, z, h)
    d.vue("montee" + suffixe, (x0 - sens * 1.261, bas_sol + 1.67, z), (x1, h + 0.707, z), 62)
    d.vue("descente" + suffixe, (x1 + sens * 1.311, h + 1.67, z), (x0, bas_sol + 1.097, z), 62)


def pilier(m, h, *, teinte=NOYER, socle="a58a6c", fer=BRONZE):
    """Poteau de bois taillé sur un dé octogonal, assemblé par frettes et écharpes."""
    tour(
        m,
        (0, 0, 0),
        [(0, 0.321), (0.141, 0.327), (0.191, 0.289), (0.384, 0.267), (0.427, 0.316), (0.473, 0.296)],
        socle,
        GRÈS,
        8,
    )
    m.taille_douce((0, (h + 0.393) * 0.5, 0), (0.369, h - 0.366, 0.369), teinte, BOIS, coupe=0.056)
    for v in (0.525, 0.754, h - 0.733, h - 0.315):
        m.taille_douce((0, v, 0), (0.424, 0.097, 0.424), fer, FER, coupe=0.052)
        for k in (-1, 1):
            m.disque(0, v, 0.211 * k, 0.029, OR, LAITON, 8, 0.026)
    for k in range(4):
        with m.repere(a=k * 0.5 * pi):
            m.poutre((0, h - 1.026, 0.109), (0, h - 0.136, 1.021), 0.139, teinte)
            m.poutre((0, h - 0.344, 0.092), (0, h - 0.137, 0.562), 0.124, CHENE)
            m.bloc((0, h - 0.177, 0.536), (0.206, 0.194, 1.269), teinte, BOIS)
            m.disque(0, h - 0.862, 0.236, 0.071, BRONZE, LAITON, 8, 0.057)
            m.poutre((0, 0.749, 0.193), (0, h - 0.750, 0.193), 0.026, BRONZE, LAITON)


def bastingage(d, x, z, l, y, *, a=0.0, orne=True):
    cle = "Barriere" + str(round(l * 1000)) + str(int(orne))
    d.serie(cle, (x, y, z), a, garde, l, ornes=orne)
    c, s = abs(cos(a)), abs(sin(a))
    d.bloc((x, y + 0.524, z), (c * l + s * 0.147, 1.059, s * l + c * 0.147), plan=False)
    with d.lot("Corniches").repere(x, y, z, a):
        m = d.lots["Corniches"]
        m.bloc((0, -0.176, 0), (l, 0.363, 0.261), NOYER, BOIS)
        for k in (-1, 1):
            m.bloc((0, -0.182 + 0.118 * k, 0), (l, 0.034, 0.279), BRONZE, LAITON)


def pendants(d, x, z, y, w, *, couleur):
    m = d.lot("Rabats", "Décors")
    with m.repere(x, y, z):
        m.bloc((0, 0.0, 0), (w, 0.168, 0.247), NOYER, BOIS)
        for i in range(7):
            u = (i - 3) * w / 7
            m.bloc((u, -0.118, 0.099), (w / 7 - 0.018, 0.24, 0.039), couleur, ÉTOFFE)
            m.face(
                [(u - w / 14 + 0.009, -0.224, 0.12), (u, -0.39, 0.128), (u + w / 14 - 0.009, -0.224, 0.12)],
                couleur,
                ÉTOFFE,
            )
            m.disque(u, -0.201, 0.134, 0.037, OR, LAITON, 4, 0.018)
