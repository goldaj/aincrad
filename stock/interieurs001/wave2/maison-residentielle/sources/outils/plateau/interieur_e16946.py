"""Original non-canon interior E16946, wave2 prevalidation."""
import sys,os,hashlib
from pathlib import Path
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
sys.path.insert(0,str(ICI/'batch_shared/maison-residentielle'))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
from ensembles_blender import exporter,SCENES
from foyers_batch_v2 import construire as build, export_one
import bpy
PROFILE={'origin': 'E16946', 'entrance_id': '116946', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+16', 'plan_x': '-1611.510000000', 'plan_z': '4474.970000000', 'game_x': '1222.489990234', 'game_y': '-1.457879901', 'game_z': '4256.970214844', 'angle_rad': '-2.564412295', 'sx': '0.967777790', 'sy': '1.092782855', 'sz': '1.067241365', 'threshold_x': '1225.471644897', 'threshold_z': '4252.391127014', 'outward_x': '0.545663237', 'outward_z': '-0.838004554', 'shell_width': '16.103822425', 'shell_depth': '10.928551575', 'ground_storey_height': '4.184265552', 'upper_storey_height': '3.398554679', 'storeys': '2', 'door_width': '2.187177805', 'door_height': '2.996410589', 'door_local_x': '0.000000000', 'door_local_z': '5.464275787', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ROLE_INDEX=10
SEED=1473535340
MODULE_PINS={'interieurs_001_batch_tronc.py': 'f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded', 'batch_shared/maison-residentielle/foyers_roles.py': '20adbd073b3fa24d0aaee63390fd4f0a5d42069e9c5b951a4ab4adfa1a4597e6', 'batch_shared/maison-residentielle/foyers_layout_v2.py': '5296bd9c685a5f14f9507bb4a3db19d855b0501ecdbce1f98ba497c5366357dd', 'batch_shared/maison-residentielle/foyers_roles_v2.py': '5bbbaf83198a8b558156116f5789cb8f9172f4cff47a878dba5a37dcec67b3cf', 'batch_shared/maison-residentielle/foyers_batch_v2.py': 'a9c47b86959ab3590b1ce21f7cafa28f11001db19feb0e12e5e8576d6ffc7f46'}
CLE='e16946'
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
