"""Objets suspendus. Repère au sol, altitude des attaches exprimée en mètres.

Les courbes, profils de révolution et motifs proviennent des ateliers de volumes.
Les petits disques de verre sont émissifs et ne créent pas de source de lumière.
"""

from math import cos, sin, tau

from ensembles_blender import anneau
from maillage import X, Y, Z, FER, LAITON, ÉMAIL, LAMPE, ÉTOFFE, melange


def attache(o, p, plafond, metal, *, r=0.021):
    """Tringle à deux viroles. p est le point inférieur de la tringle."""
    tete = p + Y * (plafond - p.y)
    if plafond - p.y < 0.039:
        raise ValueError("L'attache doit passer sous la voûte")
    o.fut(p, tete, r, r * 0.79, "46384b", FER, n=7)
    o.fut(p - Y * 0.017, p + Y * 0.093, 2.4 * r, r * 1.93, metal, LAITON, n=8)
    o.fut(tete - Y * 0.217, tete, r * 1.73, r * 3.86, metal, LAITON, n=8)


def tulipe(o, p, teinte, metal, *, k=1.0, n=9):
    """Verre soufflé, de la goutte au culot, p à la retombée du verre."""
    h = p + Y * (0.248 * k)
    o.fut(p, h, 0.033 * k, 0.185 * k, teinte, LAMPE, n)
    o.fut(h, p + Y * (0.37 * k), 0.185 * k, 0.139 * k, melange(teinte, 0.691), LAMPE, n, cap=False)
    o.fut(p + Y * (0.358 * k), p + Y * (0.43 * k), 0.168 * k, 0.051 * k, metal, LAITON, n)
    o.fut(p - Y * (0.044 * k), p + Y * (0.035 * k), 0.008 * k, 0.061 * k, metal, LAITON, n)
    for j in range(3):
        q = (X * cos(j * tau / 3) + Z * sin(j * tau / 3)) * k
        o.courbe([p + q * 0.029, h + q * 0.192, p + Y * (0.379 * k) + q * 0.147], k * 0.011, metal, LAITON, n=4)


def feston(o, a, b, h, teinte, metal, *, frange=0.318, ondes=3, largeur=0.072, motifs=5):
    """Toile plissée le long d'une corde. Les deux faces lisent le même jour."""
    corde = b - a
    travers = Y.cross(corde).normalized()
    if travers.length_squared < 0.99:
        raise ValueError("Tenture verticale")
    n = motifs * 6
    support = []
    avant = None
    for i in range(n + 1):
        t = i / n
        pli = sin(ondes * tau * t)
        p = a + corde * t - Y * (h * 4 * t * (1 - t))
        support.append(p)
        k = frange * (0.79 + 0.209 * sin(tau * t * motifs))
        q = p + travers * (largeur * pli)
        gauche = travers * (largeur * 0.718 * pli)
        courant = (p, q - Y * 0.043, q + gauche - Y * k, q + gauche - Y * (k + 0.036))
        if avant is not None:
            for j in range(3):
                ton, mat = (melange(teinte, 0.83 + 0.198 * pli), ÉTOFFE) if j == 1 else (metal, LAITON)
                o.face([avant[j], courant[j], courant[j + 1], avant[j + 1]], ton, mat)
        avant = courant
        if i % 6 == 1:
            bout = courant[-1]
            o.fut(bout, bout - Y * 0.112, 0.047, 0.009, metal, LAITON, 6)
    o.courbe(support, 0.029, metal, LAITON, 6)


def cloche(o, p, r, ton, metal):
    """Pavillon libre à l'intérieur. Le battant dépasse sous la lèvre."""
    profil = (
        (0.0, 1.0),
        (0.137, 1.02),
        (0.25, 0.864),
        (0.566, 0.701),
        (1.43, 0.523),
        (1.663, 0.326),
        (1.813, 0.086),
    )
    for j, ((h, x), (k, y)) in enumerate(zip(profil, profil[1:])):
        o.fut(p + Y * (h * r), p + Y * (k * r), x * r, y * r, ton if j else metal, LAITON, 14, cap=False)
    for k in (0, 2, 4):
        h, x = profil[k]
        anneau(o, p + Y * (h * r), X, Z, x * r, 0.044 * r, metal, LAITON, 16)
    o.fut(p - Y * 0.103 * r, p + Y * (1.847 * r), r * 0.069, r * 0.081, "472b26", FER, 6)
    o.boule(p - Y * (0.087 * r), (0.225 * r, 0.233 * r, 0.225 * r), metal, ÉMAIL, 8, 4)
