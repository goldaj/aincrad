"""Exécuté par Blender en arrière-plan. Pas d'extension externe."""

import json
from pathlib import Path
import sys

import bpy
import numpy as np

ICI = Path(__file__).resolve().parent
# Le lancement direct du script ne place pas les modules locaux dans le chemin de recherche.
sys.path.insert(0, str(ICI))
from maillage import (  # noqa: E402
    BLOC,
    BOIS,
    CHAUX,
    TUILE,
    TRONC,
    ARDOISE,
    LAITON,
    LAMPE,
    FER,
    FEUILLE,
    BRANCHE,
    TOUFFE,
    BLE,
    FLEUR,
    LIERRE,
    GLYCINE,
    LUPIN,
    FOUGERE,
    GRÈS,
    ÉTOFFE,
    GRAVURE,
    CUIVRE,
    ÉMAIL,
    FEU,
    NOMS,
    COLLISIONS,
    HERBE_FINE,
    FLEURS_SAUVAGES,
    EPI,
    POTAGER,
    CHENE_VERT,
    HETRE_VERT,
    POMMIER,
    FLORAISON,
    decoupe,
)
from maisons import LANTERNES, maison  # noqa: E402
from place import rue, amenagements  # noqa: E402
from lisiere import campagne  # noqa: E402
from recolte import provisions  # noqa: E402
from terrasse import service  # noqa: E402
from volets import reserves  # noqa: E402
from jardins import jardins  # noqa: E402
from venelles import cours  # noqa: E402
from ferronnerie import luminaires  # noqa: E402
from fontaine import bassin  # noqa: E402
from toits import toitures  # noqa: E402
from parvis import parvis  # noqa: E402
from etable import etable  # noqa: E402
from auberge import galerie  # noqa: E402
from comptoir import affaires  # noqa: E402
from instances import enregistrer  # noqa: E402
from vegetation import pepiniere  # noqa: E402
from balcons import horizons  # noqa: E402

ROOT = ICI.parents[1]
ART = ROOT / "jeu/art"
MONDE = ROOT / "jeu/monde"
SOURCE = ROOT / "sources/horunka"
PROFIL = json.loads((MONDE / "quartier.json").read_text(encoding="utf-8"))
TEXTURES = {
    TUILE: ("architecture", 0),
    BOIS: ("architecture", 1),
    CHAUX: ("architecture", 2),
    BLOC: ("architecture", 3),
    TRONC: ("prairie", 3),
    ARDOISE: ("architecture", 0),
    HERBE_FINE: ("campagne", 0),
    FLEURS_SAUVAGES: ("campagne", 1),
    EPI: ("campagne", 2),
    POTAGER: ("campagne", 3),
    CHENE_VERT: ("ramures", 0),
    HETRE_VERT: ("ramures", 1),
    POMMIER: ("ramures", 2),
    FLORAISON: ("ramures", 3),
    FEUILLE: ("feuillage", 0),
    BRANCHE: ("feuillage", 1),
    TOUFFE: ("feuillage", 2),
    BLE: ("feuillage", 2),
    FLEUR: ("feuillage", 3),
    LIERRE: ("botanique", 0),
    GLYCINE: ("botanique", 1),
    LUPIN: ("botanique", 2),
    FOUGERE: ("botanique", 3),
    GRÈS: ("architecture", 2),
    ÉTOFFE: ("architecture", 2),
    GRAVURE: ("architecture", 1),
}


def materiau(index, nom):
    mat = bpy.data.materials.new(name=nom)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    relier = mat.node_tree.links.new

    def noeud(type_, x, y):
        n = nodes.new("ShaderNode" + type_)
        n.location = (x, y)
        return n

    pbr = nodes.get("Principled BSDF")
    pbr.location = (300, 200)
    nodes.get("Material Output").location = (664, 200)
    ton = noeud("VertexColor", -179, 403)
    ton.layer_name = "Patine"
    resultat = ton.outputs["Color"]
    if index in TEXTURES:
        fichier, numero = TEXTURES[index]
        uv = noeud("UVMap", -1180, 0)
        uv.uv_map = "Tissu"
        fract = noeud("VectorMath", -962, 0)
        fract.operation = "FRACTION"
        relier(uv.outputs[0], fract.inputs[0])
        mad = noeud("VectorMath", -754, 0)
        mad.operation = "MULTIPLY_ADD"
        mad.inputs[1].default_value = (0.489, 0.489, 1)
        mad.inputs[2].default_value = (0.0055 + 0.5 * (numero % 2), 0.5055 - 0.5 * (numero // 2), 0)
        relier(fract.outputs[0], mad.inputs[0])
        image = noeud("TexImage", -510, 0)
        chemin = ART / (fichier + ".png")
        image.image = bpy.data.images.load(str(chemin), check_existing=True)
        relier(mad.outputs[0], image.inputs["Vector"])
        source = image.outputs["Color"]
        if index in (BOIS, ARDOISE):
            gris = noeud("RGBToBW", -193, 95)
            relier(source, gris.inputs[0])
            source = gris.outputs[0]
        if decoupe(index):
            relier(image.outputs["Alpha"], pbr.inputs["Alpha"])
            mat.surface_render_method = "DITHERED"
        mix = noeud("MixRGB", 57, 259)
        mix.blend_type = "MULTIPLY"
        mix.inputs[0].default_value = 0.51 if index in (BOIS, BLOC, CHAUX, ARDOISE) else 1.0
        relier(resultat, mix.inputs[1])
        relier(source, mix.inputs[2])
        resultat = mix.outputs[0]
    relier(resultat, pbr.inputs["Base Color"])
    pbr.inputs["Roughness"].default_value = 0.41 if index in (FER, LAITON, CUIVRE, ÉMAIL) else 0.833
    pbr.inputs["Metallic"].default_value = 0.57 if index in (FER, LAITON, CUIVRE) else 0.018
    if index in (LAMPE, FEU):
        relier(resultat, pbr.inputs["Emission Color"])
        pbr.inputs["Emission Strength"].default_value = 0.79
    return mat


def exporter():
    """Un matériau animé et un opaque par lot dans le jeu, sans copie des images."""
    opaques = bpy.data.materials.new("Boiseries")
    decoupes = bpy.data.materials.new("Dentelles")
    for objet in bpy.context.scene.objects:
        if objet.type != "MESH":
            continue
        mesh = objet.data
        alpha = [decoupe(NOMS.index(m.name)) for m in mesh.materials]
        anciens = [int(alpha[p.material_index]) for p in mesh.polygons]
        mesh.materials.clear()
        if 0 in anciens:
            mesh.materials.append(opaques)
        if 1 in anciens:
            mesh.materials.append(decoupes)
        if len(mesh.materials) > 1:
            mesh.polygons.foreach_set("material_index", anciens)

    # Isoler les ressources stables. Un changement de poignée de porte ne réécrit
    # ni la forêt ni l'horizon dans l'historique du projet.
    def lot(objet):
        nom = objet.name
        if nom.startswith(("Modele_Horizon", "Modele_Balcon")):
            return "horizons"
        if nom.startswith(("Modele_", "Massif", "Recolte", "Enclos", "Porte_")):
            return "modeles"
        if nom.startswith(("Maison_", "Fleurs_", "Patine_")):
            return "hameau"
        return "accessoires"

    groupes = {}
    for objet in bpy.context.scene.objects:
        if objet.type == "MESH":
            groupes.setdefault(lot(objet), []).append(objet)
    for nom, objets in sorted(groupes.items()):
        bpy.ops.object.select_all(action="DESELECT")
        for objet in objets:
            objet.select_set(True)
        bpy.context.view_layer.objects.active = objets[0]
        bpy.ops.export_scene.gltf(
            filepath=str(ART / f"{nom}.glb"),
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
    (MONDE / "lanternes.json").write_text(
        json.dumps(LANTERNES, separators=(",", ":")) + "\n", encoding="utf-8", newline="\n"
    )
    (MONDE / "obstacles.json").write_text(
        json.dumps(COLLISIONS, ensure_ascii=False, separators=(",", ":")) + "\n",
        encoding="utf-8",
        newline="\n",
    )


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.filepaths.save_version = 0
    bpy.context.scene.unit_settings.system = "METRIC"
    bpy.context.scene.unit_settings.scale_length = 1
    SOURCE.mkdir(parents=True, exist_ok=True)
    materiaux = [materiau(i, nom) for i, nom in enumerate(NOMS)]
    pieces = []
    reserves(materiaux)
    for plan in PROFIL["batis"]:
        maison(plan, materiaux, pieces)
    sol = np.fromfile(MONDE / "relief.bin", dtype="<f4")
    n = round(len(sol) ** 0.5)

    def altitude(x, z):
        i, j = (x + PROFIL["demi"]) / PROFIL["pas"], (z + PROFIL["demi"]) / PROFIL["pas"]
        a, b = int(i), int(j)
        k = b * n + a
        u, v = i - a, j - b
        if u + v <= 1.0:
            return float(sol[k] + (sol[k + 1] - sol[k]) * u + (sol[k + n] - sol[k]) * v)
        return float(
            sol[k + n + 1]
            + (sol[k + n] - sol[k + n + 1]) * (1 - u)
            + (sol[k + 1] - sol[k + n + 1]) * (1 - v)
        )

    toitures(PROFIL["batis"], materiaux, pieces)
    affaires(PROFIL["batis"], materiaux, pieces)
    etable(PROFIL, materiaux, pieces, altitude)
    parvis(PROFIL, materiaux, MONDE, altitude, pieces)
    campagne(PROFIL, materiaux, altitude, pieces)
    galerie(PROFIL, materiaux)
    bassin(PROFIL, materiaux)
    rue(PROFIL, materiaux, pieces)
    provisions(materiaux)
    service(materiaux)
    amenagements(PROFIL, materiaux, altitude, pieces)
    cours(PROFIL["batis"], materiaux, pieces)
    jardins(materiaux, pieces, altitude, PROFIL["jardin"])
    luminaires(materiaux, LANTERNES, pieces)
    enregistrer(pieces, MONDE)
    pepiniere(materiaux)
    horizons(materiaux, sol, PROFIL, MONDE)
    bpy.data.collections["Horizons"].hide_render = True
    bpy.data.collections["Pépinière"].hide_render = True
    for image in bpy.data.images:
        if image.source == "FILE" and image.filepath:
            image.pack()
            image.filepath_raw = "//../../jeu/art/" + Path(image.filepath).name
    for ecran in bpy.data.screens:
        for zone in ecran.areas:
            if zone.type == "VIEW_3D":
                espace = zone.spaces.active
                espace.region_3d.view_distance = 88
                espace.shading.color_type = "VERTEX"
                espace.overlay.show_floor = False
    bpy.ops.wm.save_as_mainfile(filepath=str(SOURCE / "Horunka.blend"), compress=True, relative_remap=False)
    exporter()
    print("Horunka", len(bpy.context.scene.objects), "objets,", len(COLLISIONS), "collisions")


if __name__ == "__main__":
    main()
