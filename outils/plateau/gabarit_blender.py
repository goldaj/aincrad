"""Employer le gabarit d'un trajet directement dans Blender avant l'export.

Les objets d'une Fabrique sont déjà orientés dans le repère du jeu. L'export
les remet à l'origine. Reprendre le maillage local, avec Y vertical dans le
jeu, puis les matrices des seules poses utilisées. Aucun fichier n'est écrit.
"""
import numpy as np
from gabarit_trajet import transformations


def triangles_locaux(maillage):
    maillage.calc_loop_triangles()
    coords=np.empty((len(maillage.vertices),3),dtype=np.float32)
    maillage.vertices.foreach_get("co",coords.ravel())
    indices=np.empty((len(maillage.loop_triangles),3),dtype=np.int32)
    maillage.loop_triangles.foreach_get("vertices",indices.ravel())
    points=coords[:,[0,2,1]]
    points[:,2]*=-1.
    return points[indices]


def examiner(espace,fabrique,art):
    """Les modèles empruntés viennent de leurs GLB, les autres de la scène en cours."""
    doc={"chantiers":{fabrique.nom:{"instances":fabrique.instances}}}
    for cle,objets in fabrique.lots.items():
        local=cle in fabrique.banques
        poses=transformations(doc,cle) if local else {}
        noms=set()
        for objet in objets:
            nom=objet.name
            modele=nom.removeprefix("Appuis")
            noms.add(modele)
            if local and modele not in poses:continue
            if objet.parent or objet.modifiers:
                raise ValueError(f"{nom} · contrôle sur géométrie locale uniquement")
            espace.objet(nom,triangles_locaux(objet.data),poses.get(modele))
        if poses.keys()-noms:raise ValueError(f"{cle} · modèles absents {sorted(poses.keys()-noms)}")
    espace.lire(art,sorted(fabrique.instances.keys()-fabrique.banques),doc)
