"""Original non-canon interior E16508, wave1 prevalidation."""
import sys,os,hashlib
from pathlib import Path
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
sys.path.insert(0,str(ICI/'batch_shared/maison-residentielle'))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
from ensembles_blender import exporter,SCENES
from foyers_batch import construire as build, export_one
import bpy
PROFILE={'origin': 'E16508', 'entrance_id': '116508', 'model': 'Rue1', 'bank': 'ville', 'role_hint': 'Pain', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+16', 'plan_x': '-1770.580000000', 'plan_z': '4403.940000000', 'game_x': '1063.420043945', 'game_y': '-1.370000005', 'game_z': '4185.939941406', 'angle_rad': '0.612785074', 'sx': '1.188333348', 'sy': '1.063891888', 'sz': '1.093965521', 'threshold_x': '1060.198580322', 'threshold_z': '4190.521920471', 'outward_x': '-0.575148016', 'outward_z': '0.818049363', 'shell_width': '19.773866905', 'shell_depth': '11.202206930', 'ground_storey_height': '3.977891768', 'upper_storey_height': '3.308703771', 'storeys': '3', 'door_width': '2.207923360', 'door_height': '2.839527448', 'door_local_x': '0.000000000', 'door_local_z': '5.601103465', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ROLE_INDEX=25
SEED=2659037687
MODULE_PINS={'interieurs_001_batch_tronc.py': 'f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded', 'batch_shared/maison-residentielle/foyers_roles.py': '20adbd073b3fa24d0aaee63390fd4f0a5d42069e9c5b951a4ab4adfa1a4597e6', 'batch_shared/maison-residentielle/foyers_layout.py': '1eebf32f5f0a19f17a5ba8a92ce04e889b3df62602a1440012b9e413f5ec86ed', 'batch_shared/maison-residentielle/foyers_batch.py': '7c50c05a467c69885c1b57f6524e201a9a779b27de3eecfb8cc2797fa1602e52'}
CLE='e16508'
def construire(cle):
    if cle!=CLE:raise ValueError("unexpected address")
    for n,h in MODULE_PINS.items():
        if hashlib.sha256((ICI/n).read_bytes()).hexdigest()!=h:raise ValueError("module pin mismatch "+n)
    d=build(PROFILE,ROLE_INDEX,SEED)
    global META
    META=d._production_meta
    return d
def main():
    sortie=Path(sys.argv[sys.argv.index("--")+1])
    if "--reexport" in sys.argv[sys.argv.index("--")+2:]:
        SCENES[CLE.upper()]="interieurs_001"
        bpy.ops.wm.open_mainfile(filepath=str((sortie/"sources/plateau"/(CLE.upper()+".blend")).resolve()),load_ui=False,use_scripts=False)
        exporter(sortie)
        return
    return export_one(CLE,PROFILE,ROLE_INDEX,SEED,sortie,"interieur_"+CLE)
if __name__=="__main__":main()
