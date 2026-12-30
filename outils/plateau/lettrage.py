"""Lettres du projet, en relief sur une surface définie par le modeleur.

Le texte fourni est éditable dans la recette. Le GLB reçoit uniquement les
triangles de la ligne composée avec la police intégrée de Blender.
"""

import bpy
from maillage import PLEIN


def ligne(m, poser, texte, centre, largeur, hauteur, ombre, revers, approche=1.1):
    """Placer une ligne centrée sur une plaque, front et contre-taille décalée.

    'poser' ramène les mètres du cartouche (X, Y, saillie) dans le repère
    de l'objet. La hauteur est une limite, sans déformation des lettres.
    """
    if not texte.strip() or min(largeur, hauteur) <= 0:
        raise ValueError("Surface de lecture vide")
    courbe = bpy.data.curves.new("Épreuve", type="FONT")
    courbe.body = texte
    courbe.align_x = "CENTER"
    courbe.align_y = "CENTER"
    courbe.space_character = approche
    courbe.resolution_u = 4
    courbe.fill_mode = "FRONT"
    objet = bpy.data.objects.new("Épreuve", courbe)
    bpy.context.scene.collection.objects.link(objet)
    try:
        bpy.context.view_layer.update()
        mesh = objet.to_mesh()
        mesh.calc_loop_triangles()
        points = [(v.co[0], v.co[1]) for v in mesh.vertices]
        u, v = zip(*points)
        x0, y0 = (min(u) + max(u)) * 0.5, (min(v) + max(v)) * 0.5
        k = min(largeur / (max(u) - min(u)), hauteur / (max(v) - min(v)))
        for tri in mesh.loop_triangles:
            (a, b), (c, d), (e, f) = q = [points[i] for i in tri.vertices]
            determinant = ((c - a) * (f - b) - (d - b) * (e - a)) * k * k
            if abs(determinant) <= 3.0e-9:
                continue
            if determinant < 0:
                q.reverse()
            for dy, dz, teinte in ((-0.006, 0.003, revers), (0.0, 0.0067, ombre)):
                m.face(
                    [poser(centre[0] + k * (x - x0), centre[1] + dy + k * (y - y0), dz) for x, y in q],
                    teinte,
                    PLEIN,
                )
    finally:
        objet.to_mesh_clear()
        bpy.data.objects.remove(objet, do_unlink=True)
        bpy.data.curves.remove(courbe)
