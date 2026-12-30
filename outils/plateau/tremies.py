"""Dégagement des volées dans les volumes visibles, juste avant export Blender.

La marche physique sonde séparément les collisions dans le jeu. Ici une volée
est décrite par ses deux points d'appui et sa largeur, dans le repère du jeu.
"""

from math import ceil
import bpy
from mathutils import Vector


def verifier(volees, *, rayon=0.218, hauteur=1.909, pas=0.131, pied=0.27):
    """Sonder les marches au milieu et à hauteur des deux épaules.

    Les trois lignes obliques par côté attrapent aussi les cloisons verticales
    trop minces pour être décelées entre deux sondes verticales. L'intervalle
    libre au pied absorbe le décalage entre plan incliné et nez de marche.
    """
    if not volees:
        return 0
    if not (hauteur > pied > 0 and pas > 0 and rayon > 0):
        raise ValueError("Gabarit de marche impossible")
    scene = bpy.context.scene
    deps = bpy.context.evaluated_depsgraph_get()
    deps.update()
    haut = Vector((0.0, 0.0, 1.0))
    sondes = 0

    def segment(n, a, b):
        nonlocal sondes
        axe = b - a
        touche, p, _, _, obj, _ = scene.ray_cast(deps, a, axe.normalized(), distance=axe.length)
        sondes += 1
        if touche:
            lieu = f"({p.x:.3f}, {p.z:.3f}, {-p.y:.3f})"
            raise ValueError(f"Volée {n} · {obj.name} traverse le passage en {lieu}")

    for n, (x, y, z, u, v, w, l) in enumerate(volees, 1):
        a, b = Vector((x, -z, y)), Vector((u, -w, v))
        gauche = haut.cross(b - a)
        if gauche.length <= 0.05 or l <= 2 * rayon:
            raise ValueError(f"Volée {n} · dimensions invalides")
        nombre = ceil(gauche.length / pas)
        for t in (-rayon, 0.0, rayon):
            offset = gauche.normalized() * t
            for i in range(nombre + 1):
                q = a.lerp(b, i / nombre) + offset
                segment(n, q + haut * pied, q + haut * hauteur)
            for h in (pied + 0.029, hauteur * 0.583, hauteur - 0.238):
                marge = offset + haut * h
                segment(n, a + marge, b + marge)
    return sondes
