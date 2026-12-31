"""Original non-canon interior E15847, wave2 prevalidation."""
import sys,os,hashlib
from pathlib import Path
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
sys.path.insert(0,str(ICI/'batch_shared/maison-residentielle'))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
from ensembles_blender import exporter,SCENES
from foyers_batch_v2 import construire as build, export_one
import bpy
PROFILE={'origin': 'E15847', 'entrance_id': '115847', 'model': 'Rue7', 'bank': 'ville', 'role_hint': 'Epices', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+15', 'plan_x': '2110.310000000', 'plan_z': '4289.880000000', 'game_x': '4944.310058594', 'game_y': '-1.230000019', 'game_z': '4071.879882812', 'angle_rad': '3.091850772', 'sx': '1.060555570', 'sy': '0.994950294', 'sz': '1.069827574', 'threshold_x': '4944.037708912', 'threshold_z': '4066.409140625', 'outward_x': '-0.049721372', 'outward_z': '-0.998763128', 'shell_width': '17.647644686', 'shell_depth': '10.955034355', 'ground_storey_height': '4.093225512', 'upper_storey_height': '3.094295416', 'storeys': '2', 'door_width': '1.970512249', 'door_height': '2.655522336', 'door_local_x': '0.000000000', 'door_local_z': '5.477517178', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ROLE_INDEX=20
SEED=217519538
MODULE_PINS={'interieurs_001_batch_tronc.py': 'f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded', 'batch_shared/maison-residentielle/foyers_roles.py': '20adbd073b3fa24d0aaee63390fd4f0a5d42069e9c5b951a4ab4adfa1a4597e6', 'batch_shared/maison-residentielle/foyers_layout_v2.py': '5296bd9c685a5f14f9507bb4a3db19d855b0501ecdbce1f98ba497c5366357dd', 'batch_shared/maison-residentielle/foyers_roles_v2.py': '5bbbaf83198a8b558156116f5789cb8f9172f4cff47a878dba5a37dcec67b3cf', 'batch_shared/maison-residentielle/foyers_batch_v2.py': 'a9c47b86959ab3590b1ce21f7cafa28f11001db19feb0e12e5e8576d6ffc7f46'}
CLE='e15847'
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
