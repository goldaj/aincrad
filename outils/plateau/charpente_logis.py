"""Travées en bois, baies, cloisons et escaliers d'intérieur du 001.

Mesures au nu de la façade. Une paroi a son parement intérieur vers +z
avant rotation. Les trémies, les portes et les poses servent aussi aux appuis.
"""

from math import sin, cos, pi, tau, ceil
from dataclasses import dataclass
from maillage import BOIS, FER, LAITON, CHAUX, VITRE, ÉTOFFE, LAMPE, melange
from interieurs_001_blender import cadre, losange, pavage
from mobilier_interieur import CHENE, NOYER, BRONZE, OR, FER_NOIR, BOIS_NOIR, lame, rang, battant
from profils import tour, cercle

OCRE = "dcc497"
CHAUX_CHAUDE = "ebd4a9"
CENDRE = "937960"
PIERRE = "d3bb94"
CHARPENTE = "613720"
MERISIER = "984a35"
CIDRE = "af7546"
PIN = "45594c"
PLANCHES = ("995e3c", "a06b44", "9c6038", "a3663e")
SCHISTE = ("836e62", "78675a", "856f5f", "866e5c")
TOMETTES = ("ae573c", "c26e4a", "cf8452", "b65c39", "c36b42")
MARCHE = "ad734b"
TAPIS = "8d4431"


@dataclass(frozen=True)
class Baie:
    u: float
    w: float = 1.368
    y: float = 1.561
    h: float = 1.391
    type: str = "vue"
    modele: str = "Soleil"
    couleur: str = PIN

    @property
    def bas(self):
        return self.y - self.h * 0.5

    @property
    def haut(self):
        return self.y + self.h * 0.5

    def poser(self, d, origine, a, ep):
        d.serie(
            "Croisee" + self.modele,
            point(origine, a, self.u, self.y, 0),
            a,
            croisee,
            self.w,
            self.h,
            self.type,
            self.couleur,
            ep,
        )


def huis(u=0, w=1.641, h=2.387, *, ferme=False, modele="Simple", couleur=NOYER):
    return Baie(u, w, h * 0.5, h, "porte" if ferme else "vide", modele, couleur)


def place(d, m, x, z, y, w, prof, h, a=0.0, *, plan=True):
    """Pose un objet orthogonal et son socle. Le biais reste compris dans le rectangle projeté."""
    c, s = abs(cos(a)), abs(sin(a))
    d.bloc((x, y + h * 0.5, z), (w * c + prof * s, h, w * s + prof * c), plan=plan)
    return m.repere(x, y, z, a)


def point(origine, a, u, y, z):
    return origine[0] + u * cos(a) - z * sin(a), origine[1] + y, origine[2] + u * sin(a) + z * cos(a)


def appui(d, origine, a, p, taille, plan=True):
    q = point(origine, a, *p)
    w, h, t = taille
    if abs(sin(a)) > 0.7:
        w, t = t, w
    d.bloc(q, (w, h, t), plan=plan)


def niche(m, w, h, teinte, *, ep=0.247, double=True):
    """Chambranles à deux ressauts, clavettes et petits piédroits sculptés."""
    for s in (-1, 1):
        m.taille_douce(
            (s * (w * 0.5 + 0.053), h * 0.5, 0), (0.137, h + 0.036, ep + 0.088), teinte, BOIS, coupe=0.019
        )
        m.bloc((s * (w * 0.5 + 0.071), 0.147, 0), (0.186, 0.295, ep + 0.135), BOIS_NOIR, BOIS)
        m.bloc((s * (w * 0.5 + 0.063), h - 0.092, 0), (0.19, 0.084, ep + 0.177), CIDRE, BOIS)
    lame(m, (0, h + 0.062, 0), (w + 0.402, 0.181, ep + 0.108), teinte)
    lame(m, (0, h + 0.172, 0), (w + 0.457, 0.072, ep + 0.181), CIDRE)
    for sens in (1, -1) if double else (1,):
        with m.repere(z=sens * (ep * 0.5 + 0.067), a=pi if sens < 0 else 0):
            for s in (-1, 1):
                for i in range(3):
                    m.disque(s * (w * 0.5 + 0.057), h - 0.059 - 0.071 * i, 0.0, 0.017, OR, LAITON, 8, 0.021)
                m.bloc((s * (w * 0.5 + 0.091), h * 0.5, 0), (0.029, h - 0.222, 0.032), CHENE, BOIS)
            losange(m, 0, h + 0.064, 0.007, 0.16, 0.069, BRONZE, LAITON, 0.03)


def retombe(m, x, y, w, h, ton, s=1, *, passe=0.0):
    """Voile de lin suspendu. Les plis se resserrent au cordon, avec ourlet et gland tressé."""

    def pli(i, t, dz=0.0):
        f = 0.332 + 0.668 * min(1.0, abs(t - 0.388) * 2.381)
        largeur = w * f
        u = i - 0.5
        a = tau * (u * 4.223 + 0.124 * t + 0.027 * sin(t * 8.15))
        xx = x + s * ((w - largeur) * 0.283 + w * 0.119 * sin(pi * t) + u * largeur)
        yy = y + t * h - 0.021 * cos(5.3 * i) - 0.108 * (1.0 - t) * (0.5 + u * 0.44)
        zz = 0.052 * sin(a) * f + 0.011 * sin(2 * a) + 0.121 * (t - 0.46) ** 2 + passe + dz
        return xx, yy, zz

    vs = [0, 0.017, 0.024, 0.044, 0.057, 0.137, 0.261, 0.364, 0.417, 0.542, 0.72, 0.84, 0.964, 0.977, 1.0]
    for j in range(24):
        u, v = j / 24, (j + 1) / 24
        for k, (b, c) in enumerate(zip(vs, vs[1:])):
            soie = OR if k in (1, 3, 7, 12) or j in (1, 22) else ton
            m.face(
                [pli(u, b), pli(v, b), pli(v, c), pli(u, c)],
                melange(soie, 0.889 + 0.116 * sin(u * tau * 4.2)),
                ÉTOFFE,
            )
    for i in range(5):
        u, v, z = pli(i * 0.205 + 0.09, 1.0)
        m.bloc((u, v + 0.031, z), (0.047, 0.149, 0.05), ton, ÉTOFFE)
    u, v, z = pli(0.5, 0.364)
    for t in (0.0, 0.019):
        rang(
            m,
            (u, v + 0.061, passe + 0.083 + t),
            (u - s * 0.077, v - 0.327, passe + 0.121 + t),
            0.012,
            OR,
            ÉTOFFE,
            6,
        )
    m.boule((u - s * 0.077, v - 0.325, passe + 0.13), (0.044, 0.045, 0.045), BRONZE, LAITON)
    m.fut(
        (u - s * 0.071, v - 0.349, passe + 0.126),
        (u - s * 0.078, v - 0.462, passe + 0.139),
        0.027,
        0.049,
        "dfa84b",
        ÉTOFFE,
        8,
    )


def croisee(m, w, h, typ, ton, ep):
    """Laisser la vue ouverte, garder les gonds et la traverse à l'intérieur."""
    r, t = w * 0.5, h * 0.5
    cadre(m, 0, 0, 0, w + 0.047, h + 0.047, 0.097, BOIS_NOIR, profondeur=ep + 0.018)
    cadre(m, 0, 0, ep * 0.5, w + 0.218, h + 0.202, 0.104, CHENE, profondeur=0.132)
    cadre(m, 0, 0, ep * 0.5 + 0.068, w + 0.255, h + 0.249, 0.029, CIDRE, profondeur=0.035)
    lame(m, (0, -t - 0.072, 0.139), (w + 0.383, 0.125, ep + 0.298), CHENE)
    m.bloc((0, -t - 0.149, 0.181), (w + 0.157, 0.036, 0.217), BOIS_NOIR, BOIS)
    if typ == "clos":
        for i in range(8):
            x = w * ((i + 0.5) / 8 - 0.5)
            m.bloc((x, 0, -0.021), (w * 0.125 - 0.004, h, 0.074), melange(ton, 0.78 + 0.19 * (i % 3)), BOIS)
        for s in (-1, 1):
            m.bloc((0, h * s * 0.321, 0.06), (w - 0.018, 0.076, 0.054), NOYER, BOIS)
            for x in (-0.37, 0.37):
                m.disque(x * w, h * s * 0.321, 0.094, 0.018, FER_NOIR, FER, 6, 0.037)
        return
    if typ == "jour":
        m.bloc((0, 0, -0.049), (w, h, 0.019), "f4d18c", VITRE)
    for s in (-1, 1):
        m.bloc((s * (r - 0.031), 0, 0), (0.044, h, 0.078), ton, BOIS)
        m.bloc((0, t * s * 0.912, 0.012), (w - 0.061, 0.036, 0.064), ton, BOIS)
        m.bloc((s * 0.449 * w, -t - 0.219, 0.151), (0.082, 0.188, 0.225), BOIS_NOIR, BOIS)
        for j in (-1, 1):
            m.bloc((s * (r - 0.014), h * j * 0.351, 0.047), (0.093, 0.126, 0.041), FER_NOIR, FER)
            m.disque(s * (r - 0.03), h * j * 0.351, 0.073, 0.014, OR, LAITON, 6, 0.017)
    if typ != "libre":
        m.bloc((0, h * 0.219, 0.029), (w, 0.041, 0.045), NOYER, BOIS)
        m.bloc((0, 0, 0.029), (0.042, h, 0.059), NOYER, BOIS)
        m.bloc((0.0, -0.101, 0.086), (0.066, 0.142, 0.052), FER_NOIR, FER)
        rang(m, (0.0, -0.077, 0.123), (0.091, -0.17, 0.142), 0.018, BRONZE, LAITON, 7)
    if typ in ("jour", "rideau", "libre"):
        rang(m, (-r - 0.374, t + 0.247, 0.265), (r + 0.374, t + 0.247, 0.265), 0.023, NOYER, BOIS, 9)
        for s in (-1, 1):
            u = s * (r + 0.069)
            m.boule((s * (r + 0.374), t + 0.247, 0.265), (0.058, 0.041, 0.041), OR, LAITON)
            retombe(m, u, -t - 0.236, 0.497, h + 0.416, ton, s, passe=0.267)


def mur(
    d,
    x,
    z,
    largeur,
    haut,
    *,
    y=0.0,
    a=0.0,
    baies=(),
    ton=CHAUX_CHAUDE,
    mat=CHAUX,
    ep=0.247,
    bois=CHARPENTE,
    lambris=0.827,
    cloison=False,
    lisse=True,
):
    """Placer les piédroits, linteaux et allèges en laissant ouvertes les seules portes intérieures."""
    if abs(sin(2 * a)) > 1.0e-6:
        raise ValueError("Appuis de murs orthogonaux")
    origine = (x, y, z)
    m = d.lot("Pans")
    jo = d.lot("Boiseries")
    baies = sorted(baies, key=lambda v: v.u)

    def panneau(u, t, w, h, contact=True):
        if w < 0.001 or h < 0.001:
            return
        m.bloc((u, t, 0), (w, h, ep), ton, mat)
        if contact:
            appui(d, origine, a, (u, t, 0), (w, h, ep), plan=t - h * 0.5 < 1.88)

    def dessus(u, v):
        b = v - u
        if b < 0.075:
            return
        t = (u + v) * 0.5
        for signe in (1, -1) if cloison else (1,):
            k = signe * (ep * 0.5 + 0.014)
            if lambris:
                jo.bloc((t, lambris * 0.5, k), (b, lambris, 0.051), NOYER, BOIS)
                n = max(1, round(b / 0.274))
                for i in range(n):
                    xx = u + (i + 0.5) * b / n
                    jo.bloc(
                        (xx, lambris * 0.515, k + signe * 0.032),
                        (b / n - 0.005, lambris * 0.876, 0.032),
                        melange(bois, 1.116 + 0.225 * sin(i * 1.585 + t)),
                        BOIS,
                    )
                for hauteur, e, ton_bois in (
                    (0.061, 0.119, BOIS_NOIR),
                    (lambris - 0.051, 0.072, bois),
                    (lambris + 0.013, 0.041, CHENE),
                ):
                    jo.bloc((t, hauteur, k + signe * 0.047), (b, e, 0.106), ton_bois, BOIS)
            if lisse:
                jo.bloc((t, haut - 0.122, k), (b, 0.247, 0.097), bois, BOIS)
                jo.bloc((t, haut - 0.268, k), (b, 0.048, 0.045), NOYER, BOIS)

    with m.repere(x, y, z, a), jo.repere(x, y, z, a):
        depart = -largeur * 0.5
        depart_bois = depart
        for f in baies:
            u = f.u - f.w * 0.5
            v = f.u + f.w * 0.5
            if u < depart - 0.0001 or v > largeur * 0.5 or f.bas < -0.00001 or f.haut > haut + 0.0001:
                raise ValueError(f"Baie {f} en conflit à {origine}")
            panneau((u + depart) * 0.5, haut * 0.5, u - depart, haut)
            panneau(f.u, (haut + f.haut) * 0.5, f.w, haut - f.haut)
            panneau(f.u, f.bas * 0.5, f.w, f.bas)
            if f.type in ("porte", "vide", "seuil"):
                dessus(depart_bois, u - 0.073)
                depart_bois = v + 0.073
                with jo.repere(f.u, 0, 0):
                    if f.type != "seuil":
                        niche(jo, f.w, f.h, f.couleur, ep=ep, double=cloison)
                    if f.type == "porte":
                        battant(jo, f.w - 0.043, f.h - 0.023, teinte=f.couleur, soleil=True)
            if f.type not in ("porte", "vide"):
                f.poser(d, origine, a, ep)
            if f.type == "vide":
                d.passe_libre(point(origine, a, f.u, 0, 0), a, f.w, f.h, ep)
            if f.type != "vide":
                appui(d, origine, a, (f.u, f.y, 0), (f.w, f.h, ep), plan=f.type in ("porte", "seuil"))
            depart = v
        panneau((largeur * 0.5 + depart) * 0.5, haut * 0.5, largeur * 0.5 - depart, haut)
        dessus(depart_bois, largeur * 0.5)


def sol(d, x0, x1, z0, z1, *, y=0.0, teintes=PLANCHES, mat=BOIS, module=None, joindre=0.003, avec_appui=True):
    w, t = x1 - x0, z1 - z0
    if min(w, t) < 0.007:
        return
    x, z = (x0 + x1) * 0.5, (z0 + z1) * 0.5
    d.piece(x, z, w, t, y=y, sol=avec_appui)
    m = d.lot("Sols")
    if module is None:
        module = (2.663, 0.237) if mat == BOIS else (0.681, 0.474)
    pavage(m, x, z, w, t, teintes, y=y, module=module, mat=mat, joint=joindre)
    m.bloc((x, y - 0.224, z), (w, 0.164, t), BOIS_NOIR, BOIS)


def poutres(d, x0, x1, z0, z1, h, *, fermer=True, ton=CHARPENTE, portee=2.2, aisseliers=True):
    """Solives à sous-face à mi-bois sur leurs consoles latérales."""
    w, t = x1 - x0, z1 - z0
    if w < 0.04 or t < 0.04:
        return
    m = d.lot("Solives", "Charpente")
    x, z = (x0 + x1) * 0.5, (z0 + z1) * 0.5
    with m.repere(x, h, z):
        if fermer:
            m.bloc((0, 0.079, 0), (w, 0.158, t), "73462e", BOIS)
            d.bloc((x, h + 0.079, z), (w, 0.158, t), plan=False)
        n = max(1, round(t / portee))
        for i in range(n):
            u = (i + 0.5) * t / n - t * 0.5
            m.taille_douce((0, -0.093, u), (w, 0.219, 0.176), ton, BOIS, k=0)
            for s in (-1, 1):
                e = s * (w * 0.5 - 0.103)
                m.taille_douce((e, -0.179, u), (0.251, 0.183, 0.217), NOYER, BOIS)
                if aisseliers and w > 1.86:
                    m.poutre((e, -0.799, u), (e - s * 0.608, -0.176, u), 0.113, ton)
                    for signe in (-1, 1):
                        m.disque(e - s * 0.103, -0.691, u + signe * 0.065, 0.023, BRONZE, LAITON, 8, 0.021)
        for i in range(1, ceil(w / 1.741)):
            m.bloc((i * w / ceil(w / 1.741) - w * 0.5, -0.039, 0), (0.117, 0.109, t), CHENE, BOIS)


def garde(m, w, haut=1.054, *, barre=NOYER, ornes=True):
    """Garde-corps le long de l'axe x."""
    n = ceil(w / 0.186)
    for h, e, c in [(0.126, 0.059, barre), (haut - 0.089, 0.047, CHENE), (haut, 0.087, barre)]:
        lame(m, (0, h, 0.0), (w + 0.051, e, 0.106), c)
    for i in range(n + 1):
        x = w * (i / n - 0.5)
        if i in (0, n) or i % 11 == 0:
            m.taille_douce((x, haut * 0.51, 0.0), (0.121, haut + 0.049, 0.121), barre, BOIS, coupe=0.019)
            m.boule((x, haut + 0.064, 0), (0.069, 0.086, 0.069), BRONZE, LAITON, 9, 5)
        elif ornes:
            tour(
                m,
                (x, 0.124, 0),
                [
                    (0, 0.037),
                    (haut * 0.17, 0.031),
                    (haut * 0.256, 0.048),
                    (haut * 0.394, 0.018),
                    (haut * 0.641, 0.036),
                    (haut * 0.74, 0.043),
                    (haut * 0.782, 0.029),
                ],
                CHENE,
                BOIS,
                7,
            )
        else:
            m.bloc((x, haut * 0.482, 0), (0.059, 0.84 * haut, 0.059), CHENE, BOIS)


def escalier(d, x0, x1, z, w, y, *, bas=0.0, n=None, ouvert=False, retour=-1, couleur=CHENE):
    """Monter de x0 à x1, trémie incluse. Retour de galerie au nord (-1), au sud (+1) ou aux deux côtés (0)."""
    if y <= bas or retour not in (-1, 0, 1, None):
        raise ValueError("Volée invalide")
    sens = 1 if x1 > x0 else -1
    t = abs(x1 - x0)
    h = y - bas
    if not n:
        n = round(h / 0.177)
    if t / n < 0.258 or h / n > 0.202 or w < 1.173:
        raise ValueError("Volée trop raide ou étroite")
    m = d.lot("Degres", "Charpente")
    d.rampe((x0, bas + 0.001, z), (x1, y + 0.001, z), w)
    with m.repere(x0, bas, z, 0 if sens > 0 else pi):
        pas = t / n
        for i in range(n):
            u = pas * (i + 0.5)
            v = (i + 1) * h / n
            lame(m, (u - 0.013, v - 0.03, 0.0), (pas + 0.028, 0.061, w - 0.017), couleur)
            m.bloc(
                (u - pas * 0.5 + 0.011, v - h / (2 * n) - 0.042, 0),
                (0.046, h / n - 0.021, w - 0.061),
                NOYER,
                BOIS,
            )
            m.bloc((u - pas * 0.5 - 0.027, v - 0.021, 0), (0.009, 0.021, w - 0.032), CIDRE, BOIS)
            for s in (-1, 1):
                m.disque(u - pas * 0.5 + 0.033, v - 0.097, s * (w * 0.5 - 0.024), 0.017, OR, LAITON, 8, 0.013)
        for s in (-1, 1):
            v = s * (w * 0.5 - 0.058)
            if not ouvert:
                m.face([(0, 0, v), (t, 0, v), (t, h, v)], BOIS_NOIR, BOIS)
                for i in range(1, n):
                    k = h * i / n
                    m.bloc(
                        ((i + 0.5) * pas, k * 0.476, v),
                        (pas - 0.006, k * 0.957, 0.046),
                        melange(NOYER, 1.0 + 0.093 * cos(i * 4.22)),
                        BOIS,
                    )
            for k, ep, c in [
                (-0.106, 0.198, NOYER),
                (0.132, 0.052, couleur),
                (0.944, 0.065, BRONZE),
                (1.021, 0.096, couleur),
            ]:
                m.poutre((0, k, v), (t, k + h, v), ep, c, BOIS if c != BRONZE else LAITON, ep * 0.97)
            for i in range(n + 1):
                k = i / n
                if i % 7 == 0 or i == n:
                    m.taille_douce((t * k, h * k + 0.509, v), (0.119, 1.228, 0.12), NOYER, BOIS)
                    m.boule((t * k, h * k + 1.141, v), (0.071, 0.083, 0.071), BRONZE, LAITON, 10, 5)
                else:
                    for j in (0, 0.5):
                        a = (i - 0.5 + j) / n
                        m.bloc((a * t, a * h + 0.578, v), (0.052, 0.798, 0.051), couleur, BOIS)
            d.bloc(
                ((x0 + x1) / 2, bas + (h + 1.14) * 0.5, z + sens * v), (t + 0.075, h + 1.122, 0.096), plan=False
            )
            if s * sens == retour or retour == 0:
                with m.repere(t * 0.5, h, v):
                    garde(m, t)
        m.bloc((t - 0.05, h * 0.5 - 0.107, 0), (0.101, h - 0.195, w), NOYER, BOIS)
        d.bloc((x1 - sens * 0.061, bas + h * 0.5 - 0.165, z), (0.105, h - 0.317, w), plan=False)
        # Le palier d'une mezzanine ouverte ne surplombe pas le pied de la volée.
        if retour is not None:
            with m.repere(0, h, 0, pi * 0.5):
                garde(m, w)
            d.bloc((x0, y + 0.524, z), (0.104, 1.051, w), plan=False)


def lanterne(m, h=0.519, lien=0.463, *, teinte="ffd184", fer=FER_NOIR):
    """Lampe octogonale, anse et suspension depuis son centre lumineux."""
    r = h * 0.293
    tour(m, (0, 0, 0), [(-h * 0.337, r * 0.853), (h * 0.263, r)], teinte, LAMPE, 8)
    for k in range(8):
        t = k * tau / 8
        rang(
            m,
            (r * 0.86 * sin(t), -h * 0.364, r * 0.86 * cos(t)),
            (r * sin(t), h * 0.27, r * cos(t)),
            h * 0.023,
            fer,
            FER,
            6,
        )
    tour(
        m,
        (0, 0, 0),
        [
            (h * 0.25, r * 1.078),
            (h * 0.306, r * 1.294),
            (h * 0.403, r * 0.464),
            (h * 0.438, r * 0.447),
            (h * 0.483, r * 0.203),
        ],
        fer,
        FER,
        8,
        boucher=True,
    )
    tour(
        m,
        (0, 0, 0),
        [(-h * 0.481, r * 0.124), (-h * 0.378, r * 1.067), (-h * 0.323, r * 1.052)],
        BRONZE,
        LAITON,
        8,
        boucher=True,
    )
    cercle(m, (0, h * 0.577, 0), h * 0.121, h * 0.023, BRONZE, LAITON, 12)
    if lien > h * 0.659:
        rang(m, (0, h * 0.653, 0.0), (0, lien, 0), 0.014, fer, FER, 6)
        tour(m, (0, lien - 0.112, 0), [(0, 0.036), (0.074, 0.131), (0.113, 0.139)], fer, FER, 10, boucher=True)


def suspension(
    d, x, z, haut, plafond, *, taille=0.535, teinte="ffca81", niveau=2.314, rayon=5.56, mouvement=1.151
):
    with d.lot("Suspensions", "Lumières").repere(x, haut, z):
        lanterne(d.lots["Suspensions"], taille, plafond - haut, teinte=teinte)
    d.lumiere((x, haut - 0.239, z), teinte, rayon, niveau, mouvement)


def lambrisser(d, x, z, w, y, h, a, teinte=NOYER):
    m = d.lot("Lambris")
    n = ceil(w / 0.19)
    with m.repere(x, y, z, a):
        for i in range(n):
            m.bloc(
                (w * ((i + 0.5) / n - 0.5), h * 0.5, 0.014),
                (w / n - 0.004, h, 0.051),
                melange(teinte, 1.0 + 0.171 * sin(i * 3.86)),
                BOIS,
            )
        for s in (h * 0.119, h * 0.571, h * 0.927):
            m.bloc((0, s, 0.083), (w, 0.128, 0.097), BOIS_NOIR, BOIS)
