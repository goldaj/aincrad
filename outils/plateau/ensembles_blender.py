"""Conserver les scènes métriques éditables et réexporter les retouches."""
import json
from math import cos, sin, tau
from pathlib import Path
import re
import sys

import bpy

ICI = Path(__file__).resolve().parent
ROOT = ICI.parents[1]
sys.path.insert(0,str(ICI))
from ateliers_004 import SCENES_004
from ateliers_005 import SCENES_005
sys.path.insert(0,str(ICI.parent/"horunka"))
from source_blender import enregistrer_source
from blender import materiau
from maillage import NOMS, X, Z, LIMBE, melange

REGISTRE = "Aincrad_ensembles_1"
SCENES = {"Urbus": "urbus", "Marome": "urbus", "Bassin": "urbus", "Foret": "urbus", "Taran": "urbus", "Mare": "urbus", "Brume": "urbus", "Craie": "urbus", "Falun": "urbus", "Terrasses": "urbus", "Oued": "urbus", "Jardin": "urbus", "Tranche": "urbus", "Ascension": "ascension",
          "Labyrinthe002": "labyrinthe",
          "Sylve": "zumfut", "Zumfut": "zumfut", "Defile": "zumfut", "Camps003": "zumfut", "Bois003": "zumfut", "Dessell": "zumfut", "Anse": "zumfut", "Porche003": "zumfut",
          "TourSombre": "sombre",
          "TourGranit": "granit",
          **dict.fromkeys(SCENES_004.values(), "rovia"),
          **dict.fromkeys(SCENES_005.values(), "karluin"),
          "Passages": "passages", "Seuils001": "seuils_001",
          "Palais001": "interieurs_001", "Douves001": "interieurs_001",
          "Eglise001": "interieurs_001", "Ferme001": "interieurs_001",
          "Grange001": "interieurs_001", "Ecurie001": "interieurs_001",
          "Auberge001": "interieurs_001",
          "Armurerie001": "interieurs_001",
          "Occasion001": "interieurs_001",
          "Horloger001": "interieurs_001",
          "Boulanger001": "interieurs_001",
          "Drapier001": "interieurs_001",
          "Potier001": "interieurs_001",
          "Libraire001": "interieurs_001",
          "Primeur001": "interieurs_001",
          "Cuivres001": "interieurs_001",
          "Epices001": "interieurs_001",
          "Enseignes001": "interieurs_001",
          "Infusions001": "interieurs_001",
          "Pavillon001": "interieurs_001",
          "Carillon001": "interieurs_001",
          "Huilerie001": "interieurs_001",
          "Papeterie001": "interieurs_001",
          "Beffroi001": "interieurs_001",
          "Lueurs001": "interieurs_001",
          "Reliure001": "interieurs_001",
          "LogisHorunka": "logis", "Ouvrages": "ouvrages", "Dalhari": "dalhari", "Tables": "tables",
          "Parcs": "parcs", "Balcons": "balcons", "Rocailles": "rocailles"}


def dossier_scene(nom, lots):
    """Les nouvelles scènes n'exigent pas une modification du registre global.

    Un nom stable et ses banques strictement associées évitent d'écraser une
    autre livraison même lors d'un réexport d'une source .blend éditée.
    """
    if (re.fullmatch(r"E[0-9]{5}", nom) and int(nom[1:]) > 0) or re.fullmatch(r"[RL][0-9]{4}", nom):
        cle = nom.lower()
        if cle not in lots or not set(lots) <= {cle, cle + "_series"}:
            raise ValueError(f"Banques indépendantes invalides pour {nom}")
        return "interieurs_001"
    return SCENES[nom]


def surface_pierre(o,debut=0,*,trianguler=False):
    """Points d'attache sur le premier relief visible, dans le repère du lot."""
    from mathutils.bvhtree import BVHTree
    from mathutils import Vector
    from maillage import ROC, ARDOISE, GRÈS, BLOC, CUIVRE
    # Les sommets du lot sont déjà en coordonnées Blender. Revenir au
    # repère du jeu avant le lancer, sans y appliquer deux fois le centre.
    faces=[tuple(i-debut for i in f) for t,f in zip(o.types,o.faces)
           if t in (ROC,ARDOISE,GRÈS,BLOC,CUIVRE) and f[0]>=debut]
    if trianguler:
        # Sur une grande face gauche, les deux diagonales donnent des cotes
        # différentes. Lire celle que l'export glTF tirera du maillage Blender.
        essai=bpy.data.meshes.new("Appuis")
        try:
            essai.from_pydata(o.sommets[debut:],[],faces)
            essai.update()
            essai.calc_loop_triangles()
            faces=[tuple(f.vertices) for f in essai.loop_triangles]
        finally:
            bpy.data.meshes.remove(essai)
    arbre=BVHTree.FromPolygons([(x,z,-y) for x,y,z in o.sommets[debut:]],faces,all_triangles=trianguler)
    def ancrer(q,n,distance=1.,profondeur=.018):
        direction=Vector(n).normalized()
        point,_,_,_=arbre.ray_cast(q+direction*distance,-direction,2.*distance)
        return point-direction*profondeur if point is not None else None
    return ancrer


def radial(a):
    return X*cos(a)+Z*sin(a)


def limbe(o, contour, ton, mat=LIMBE, *, coeur=None, uv=None, nervure=(.5, .5), tons=None, souffle=13.):
    """Deux plis distincts se rejoignent sur la tranche de chaque feuille."""
    n = len(contour)
    if coeur is None:
        coeur = sum(contour, X*0.)/n
    normale = sum(((contour[i-1]-coeur).cross(q-coeur) for i, q in enumerate(contour)), X*0.)
    normale.normalize()
    # La nervure aide à lire le relief en incidence rasante. Garder les
    # attaches et les pointes aux mêmes positions sur les deux faces.
    largeur = min((q-contour[i-n//2]).length for i, q in enumerate(contour))
    pli = normale*largeur
    signe = 1 if normale.y>=0. else -1
    arrete = coeur+pli*(.047*signe)
    dos = arrete-pli*(.037*signe)
    tons = tons if tons is not None else [ton]*n
    for i in range(n):
        for face, clef, sens, lueur in ((arrete, 1.15, signe, 1.), (dos, .688, -signe, .754)):
            a, b = (i-1, i) if sens>0 else (i, i-1)
            couleurs = [melange(tons[a], lueur), melange(tons[b], lueur), melange(ton, clef)]
            # UV2.y à 13 pour la liane, à 14 pour les petites feuilles des bacs.
            bloc = [uv[a], uv[b], nervure] if uv else None
            o.face([contour[a], contour[b], face], mat=mat, uv=bloc, vent=souffle if uv else 0., tons=couleurs)


def anneau(o,p,u,v,rayon,epaisseur,teinte,mat,n,depart=0,fin=tau,rayon_v=None):
    """Profil circulaire dans un plan quelconque, ouvert ou refermé."""
    rv=rayon_v if rayon_v else rayon
    pts=[p+u*(rayon*cos(depart+(fin-depart)*j/n))+v*(rv*sin(depart+(fin-depart)*j/n)) for j in range(n+1)]
    o.courbe(pts,epaisseur,teinte,mat,6,cap=fin-depart<tau,lisser=True)


def preparer():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.preferences.filepaths.save_version=0
    bpy.context.scene.unit_settings.system="METRIC"
    return [materiau(i,m) for i,m in enumerate(NOMS)]


def livrer(nom,identifiant,lots,centre,distance=50.,masques=("Silhouettes",)):
    """La scène garde les coordonnées de pose. Les GLB livrent la géométrie locale."""
    sortie = Path(sys.argv[sys.argv.index("--")+1]) if "--" in sys.argv else ROOT
    source = sortie/"sources/plateau"
    if dossier_scene(nom, lots) != identifiant:
        raise ValueError(f"Le dossier {identifiant} ne correspond pas à {nom}")
    source.mkdir(parents=True,exist_ok=True)
    # Un seul registre dans la scène. Les retouches en mode Édition conservent
    # les pivots de pose, l'ordre des maillages et les noms attendus par le jeu.
    banques = {lot: [[o.name, *o.location, *o.rotation_euler] for o in objets]
               for lot, objets in lots.items()}
    bpy.context.scene[REGISTRE] = json.dumps([nom, banques, masques], ensure_ascii=False)
    for image in bpy.data.images:
        if image.source=="FILE" and image.filepath:
            image.filepath="//../../jeu/art/"+Path(image.filepath).name
    for c in masques:
        bpy.data.collections[c].hide_viewport=True
        bpy.data.collections[c].hide_render=True
    for ecran in bpy.data.screens:
        for zone in ecran.areas:
            if zone.type=="VIEW_3D":
                espace=zone.spaces.active
                espace.clip_end=22000.
                espace.region_3d.view_distance=distance
                espace.region_3d.view_location=centre
                espace.shading.color_type="VERTEX"
    enregistrer_source(source/f"{nom}.blend")
    exporter(sortie)


def exporter(sortie):
    scene = bpy.context.scene
    nom, banques, masques = json.loads(scene[REGISTRE])
    art = sortie/"jeu/art"/dossier_scene(nom, banques)
    art.mkdir(parents=True, exist_ok=True)
    for c in masques:
        bpy.data.collections[c].hide_viewport=False
        bpy.data.collections[c].hide_render=False
    bpy.context.view_layer.update()
    lots = {}
    for lot, registre in banques.items():
        if not re.fullmatch(r"[a-z0-9_]+", lot):
            raise ValueError(f"Nom de lot invalide dans {nom}")
        lots[lot] = []
        for cle, *pose in registre:
            objet = scene.objects[cle]
            if (objet.type != "MESH" or objet.parent or objet.modifiers or not objet.visible_get()
                    or objet.rotation_mode != "XYZ"
                    or max(abs(a-b) for a,b in zip([*objet.location, *objet.rotation_euler],pose)) > 1e-5
                    or any(abs(s-1.) > 1e-6 for s in objet.scale)):
                raise ValueError(f"{cle} doit garder sa pose et rester un maillage visible sans modificateur")
            mesh = objet.data
            if (list(mesh.uv_layers.keys()) != ["Tissu", "Surface"] or
                    "Patine" not in mesh.color_attributes or not mesh.polygons):
                raise ValueError(f"Faces, UV ou couleurs absentes dans {cle}")
            mesh.uv_layers.active_index = 0
            mesh.color_attributes.active_color_index = mesh.color_attributes.find("Patine")
            mesh.color_attributes.render_color_index = mesh.color_attributes.active_color_index
            lots[lot].append(objet)
    enduit=bpy.data.materials.new(name=f"Patine {nom}")
    for lot, objets in lots.items():
        bpy.ops.object.select_all(action="DESELECT")
        for objet in objets:
            objet.data.materials.clear()
            objet.data.materials.append(enduit)
            objet.location=(0,0,0)
            objet.rotation_euler=(0,0,0)
            objet.select_set(True)
        if len(bpy.context.selected_objects) != len(objets):
            raise ValueError(f"Vérifier la sélection des objets de {lot}")
        bpy.context.view_layer.objects.active=objets[0]
        bpy.ops.export_scene.gltf(
            filepath=str(art/f"{lot}.glb"), use_selection=True, export_format="GLB",
            export_texcoords=True, export_normals=True, export_cameras=False, export_lights=False,
            export_vertex_color="ACTIVE", export_materials="EXPORT", export_animations=False,
        )
    print(nom,sum(map(len,lots.values())),"objets",len(lots),"banques")


if __name__ == "__main__":
    projet, destination = sys.argv[sys.argv.index("--")+1:]
    bpy.ops.wm.open_mainfile(filepath=str(Path(projet).resolve()),load_ui=False,use_scripts=False)
    exporter(Path(destination))
