"""Original non-canon interior E16235, wave2 prevalidation."""
import sys,os,hashlib
from pathlib import Path
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
sys.path.insert(0,str(ICI/'batch_shared/maison-residentielle'))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
from ensembles_blender import exporter,SCENES
from foyers_batch_v2 import construire as build, export_one
import bpy
PROFILE={'origin': 'E16235', 'entrance_id': '116235', 'model': 'Rue3', 'bank': 'ville', 'role_hint': 'Poterie', 'roof': 'pale', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+16', 'plan_x': '-1696.100000000', 'plan_z': '4359.000000000', 'game_x': '1137.900024414', 'game_y': '-1.309999943', 'game_z': '4141.000000000', 'angle_rad': '0.535816077', 'sx': '1.186111064', 'sy': '0.923457623', 'sz': '0.994827578', 'threshold_x': '1135.299565125', 'threshold_z': '4145.379672241', 'outward_x': '-0.510542915', 'outward_z': '0.859852273', 'shell_width': '19.736888110', 'shell_depth': '10.187034398', 'ground_storey_height': '3.559929135', 'upper_storey_height': '2.871953206', 'storeys': '3', 'door_width': '2.203794358', 'door_height': '2.464708395', 'door_local_x': '0.000000000', 'door_local_z': '5.093517199', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ROLE_INDEX=21
SEED=1983119572
MODULE_PINS={'interieurs_001_batch_tronc.py': 'f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded', 'batch_shared/maison-residentielle/foyers_roles.py': '20adbd073b3fa24d0aaee63390fd4f0a5d42069e9c5b951a4ab4adfa1a4597e6', 'batch_shared/maison-residentielle/foyers_layout_v2.py': '5296bd9c685a5f14f9507bb4a3db19d855b0501ecdbce1f98ba497c5366357dd', 'batch_shared/maison-residentielle/foyers_roles_v2.py': '5bbbaf83198a8b558156116f5789cb8f9172f4cff47a878dba5a37dcec67b3cf', 'batch_shared/maison-residentielle/foyers_batch_v2.py': 'a9c47b86959ab3590b1ce21f7cafa28f11001db19feb0e12e5e8576d6ffc7f46'}
CLE='e16235'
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
