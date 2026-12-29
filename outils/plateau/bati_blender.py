"""Blender 4.5 en arrière-plan, sans dépendance d'extension ni téléchargement.

Le dossier de sortie peut viser une racine d'essai hors du dépôt. Les GLB ne
réembarquent ni les textures partagées ni leurs matériaux de prévisualisation.
"""

import argparse
from pathlib import Path
import sys

import bpy
from mathutils import Matrix

sys.dont_write_bytecode = True
ICI = Path(__file__).resolve().parent
sys.path[:0] = [str(ICI), str(ICI.parent / "horunka")]
from source_blender import enregistrer_source  # noqa: E402

from bati_plan import RACINE, ENSEMBLES, famille, produits  # noqa: E402
from bati_formes import Facade  # noqa: E402
from bati_maisons import decor  # noqa: E402
from bati_cours import objet_cour  # noqa: E402
from bati_ville import objet_ville  # noqa: E402
from bati_enceinte import fortification  # noqa: E402
from blender import materiau  # noqa: E402
from maillage import NOMS  # noqa: E402


def geometre(nom, collection):
    m = Facade(nom, collection)
    if m.code in ("Arche", "Primeurs", "Bannes"):
        from bati_halle import construire

        construire(m)
    elif famille(m.code) == "logettes":
        from bati_logettes import atelier

        atelier(m)
    elif famille(m.code) == "fontainiers":
        from bati_tilleul import lieu

        lieu(m)
    elif famille(m.code) in ("rosaces", "cypres", "pension"):
        from bati_eglise import edifice

        edifice(m)
    elif famille(m.code) in ("ferrures", "margelle"):
        from bati_venelles_cite import ouvrages

        ouvrages(m)
    elif not decor(m) and not fortification(m) and not objet_cour(m) and not objet_ville(m):
        from bati_monuments import monument

        if not monument(m):
            from bati_places import objet

            if not objet(m):
                raise KeyError(m.nom)
    if not m.faces:
        raise ValueError(f"{nom} est vide")
    return m


def exporter(nom, objets, destination):
    """Séparer la banque en mémoire du fichier Blender éditable, avec un seul matériau."""
    mat = bpy.data.materials.new(name="Parement")
    bpy.ops.object.select_all(action="DESELECT")
    for objet in objets:
        objet.location = (0, 0, 0)
        objet.data.materials.clear()
        objet.data.materials.append(mat)
        objet.select_set(True)
    bpy.context.view_layer.objects.active = next(iter(objets))
    bpy.ops.export_scene.gltf(
        filepath=str(destination / f"bati-{nom}.glb"),
        use_selection=True,
        export_format="GLB",
        export_texcoords=True,
        export_normals=True,
        export_cameras=False,
        export_lights=False,
        export_vertex_color="ACTIVE",
        export_materials="EXPORT",
        export_animations=False,
        export_yup=True,
        export_skins=False,
        export_morph=False,
    )


def reprendre(banque, noms, dossier, destination):
    """Relire les sources, y compris les retouches de l'artiste, sans les réécrire."""
    source = dossier / f"Bati-{banque}.blend"
    bpy.ops.wm.open_mainfile(filepath=str(source.resolve()), load_ui=False, use_scripts=False)
    scene = bpy.context.scene
    formes = {o.name for o in scene.objects if o.type == "MESH"}
    if formes != set(noms):
        raise ValueError(f"{banque} · répertoire des maillages modifié {formes ^ set(noms)}")
    for image in bpy.data.images:
        if image.source == "FILE" and image.filepath and not image.packed_file:
            raise ValueError(f"{banque} · texture externe {image.name}")
    objets = [scene.objects[n] for n in noms]
    for objet in objets:
        mesh = objet.data
        if list(mesh.uv_layers.keys()) != ["Tissu", "Surface"] or "Patine" not in mesh.color_attributes:
            raise ValueError(f"{objet.name} · UV ou teinte absente")
        # L'assemblage du jeu utilise directement les maillages des GLB.
        # Seule la translation de présentation peut différer sur la planche.
        base = objet.matrix_world.to_3x3()
        if objet.parent or base != Matrix.Identity(3):
            raise ValueError(f"{objet.name} · appliquer la rotation et l'échelle avant export")
    art = destination / "jeu/art"
    art.mkdir(parents=True, exist_ok=True)
    exporter(banque, objets, art)
    print(f"REPRISE {banque} · {len(objets)} maillages depuis la source éditable", flush=True)


def fabrication(banque, noms, destination):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.filepaths.save_version = 0
    bpy.context.scene.unit_settings.system = "METRIC"
    bpy.context.scene.unit_settings.scale_length = 1
    mats = {}
    objets = []
    triangles = [0, 0, 0]
    # Trois rangées par maillage, triées par niveau de détail. Les matrices
    # exportées sont recentrées au pied après la sauvegarde du nuancier.
    x = y = largeur = 0.0
    profondeur = 0.0
    for i, nom in enumerate(noms):
        nom_court, suffixe = nom.rsplit("_", 1)
        if int(suffixe) == 0 and i > 0:
            x += largeur + 4.0
            if x > 435:
                x = 0
                y += profondeur + 22.0
                profondeur = 0.0
        collection = ("A · Proximité", "B · Quartier", "C · Silhouette")[int(suffixe)]
        m = geometre(nom, collection)
        for i in sorted(set(m.types) - mats.keys()):
            mats[i] = materiau(i, NOMS[i])
        objet = m.finir(mats)
        objets.append(objet)
        nb = sum(len(f) - 2 for f in m.faces)
        triangles[m.lod] += nb
        if m.lod == 0:
            coordonnees = list(objet.bound_box)
            largeur = max(p[0] for p in coordonnees) - min(p[0] for p in coordonnees)
            d = max(p[1] for p in coordonnees) - min(p[1] for p in coordonnees) + 6
            milieu = x - min(p[0] for p in coordonnees)
            profondeur = max(profondeur, 3 * d)
        objet.location = (milieu, -y - m.lod * d, 0)
        print(f"  {nom}  {nb} triangles")
    if not objets:
        raise ValueError(f"Banque vide {banque}")
    for image in bpy.data.images:
        if image.source == "FILE" and image.filepath:
            image.pack()
            image.filepath_raw = "//../../jeu/art/" + Path(image.filepath).name
    for ecran in bpy.data.screens:
        for zone in ecran.areas:
            if zone.type == "VIEW_3D":
                espace = zone.spaces.active
                espace.region_3d.view_distance = 180
                espace.shading.color_type = "VERTEX"
                espace.overlay.show_floor = False
    sources = destination / "sources/plateau"
    art = destination / "jeu/art"
    for chemin in (art, sources):
        chemin.mkdir(parents=True, exist_ok=True)
    enregistrer_source(sources / f"Bati-{banque}.blend")
    exporter(banque, objets, art)
    print(f"BANQUE {banque} : {len(noms)} maillages · triangles {triangles}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sortie", type=Path, default=RACINE)
    parser.add_argument("--banque", choices=sorted(ENSEMBLES), action="append")
    parser.add_argument("--reprendre", type=Path, help="Dossier contenant les sources Blender à réexporter")
    a = parser.parse_args(sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else [])
    noms = sorted(set(produits()) | {f"Ailes_{i}" for i in range(3)})
    for cle in a.banque or sorted(ENSEMBLES):
        lot = [n for n in noms if famille(n.split("_")[0]) == cle]
        if a.reprendre:
            reprendre(cle, lot, a.reprendre, a.sortie)
        else:
            fabrication(cle, lot, a.sortie)


if __name__ == "__main__":
    main()
