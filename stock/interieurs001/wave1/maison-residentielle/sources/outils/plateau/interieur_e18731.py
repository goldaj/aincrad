"""Original non-canon interior E18731, wave1 prevalidation."""
import sys,os,hashlib
from pathlib import Path
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
sys.path.insert(0,str(ICI/'batch_shared/maison-residentielle'))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
from ensembles_blender import exporter,SCENES
from foyers_batch import construire as build, export_one
import bpy
PROFILE={'origin': 'E18731', 'entrance_id': '118731', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+12_+18', 'plan_x': '264.690000000', 'plan_z': '4857.800000000', 'game_x': '3098.689941406', 'game_y': '-1.929999948', 'game_z': '4639.799804688', 'angle_rad': '-0.004363323', 'sx': '0.821111091', 'sy': '1.144341111', 'sz': '1.265517241', 'threshold_x': '3098.718213243', 'threshold_z': '4646.279191284', 'outward_x': '0.004363309', 'outward_z': '0.999990481', 'shell_width': '13.663288558', 'shell_depth': '12.958896553', 'ground_storey_height': '4.612839019', 'upper_storey_height': '3.558900856', 'storeys': '2', 'door_width': '1.855711066', 'door_height': '3.137783327', 'door_local_x': '0.000000000', 'door_local_z': '6.479448276', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ROLE_INDEX=24
SEED=3578068468
MODULE_PINS={'interieurs_001_batch_tronc.py': 'f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded', 'batch_shared/maison-residentielle/foyers_roles.py': '20adbd073b3fa24d0aaee63390fd4f0a5d42069e9c5b951a4ab4adfa1a4597e6', 'batch_shared/maison-residentielle/foyers_layout.py': '1eebf32f5f0a19f17a5ba8a92ce04e889b3df62602a1440012b9e413f5ec86ed', 'batch_shared/maison-residentielle/foyers_batch.py': '7c50c05a467c69885c1b57f6524e201a9a779b27de3eecfb8cc2797fa1602e52'}
CLE='e18731'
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
