"""Original non-canon interior E15512, wave2 prevalidation."""
import sys,os,hashlib
from pathlib import Path
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
sys.path.insert(0,str(ICI/'batch_shared/maison-residentielle'))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
from ensembles_blender import exporter,SCENES
from foyers_batch_v2 import construire as build, export_one
import bpy
PROFILE={'origin': 'E15512', 'entrance_id': '115512', 'model': 'Rue1', 'bank': 'ville', 'role_hint': 'Pain', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+15', 'plan_x': '-1520.920000000', 'plan_z': '4230.510000000', 'game_x': '1313.079956055', 'game_y': '-1.150040030', 'game_z': '4012.510009766', 'angle_rad': '0.301767423', 'sx': '1.416666719', 'sy': '1.115551949', 'sz': '1.174999948', 'threshold_x': '1311.291951294', 'threshold_z': '4018.254162598', 'outward_x': '-0.297208228', 'outward_z': '0.954812688', 'shell_width': '23.573334199', 'shell_depth': '12.031999465', 'ground_storey_height': '4.171048736', 'upper_storey_height': '3.469366560', 'storeys': '3', 'door_width': '2.632166763', 'door_height': '2.977408151', 'door_local_x': '0.000000000', 'door_local_z': '6.015999733', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ROLE_INDEX=26
SEED=562413974
MODULE_PINS={'interieurs_001_batch_tronc.py': 'f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded', 'batch_shared/maison-residentielle/foyers_roles.py': '20adbd073b3fa24d0aaee63390fd4f0a5d42069e9c5b951a4ab4adfa1a4597e6', 'batch_shared/maison-residentielle/foyers_layout_v2.py': '5296bd9c685a5f14f9507bb4a3db19d855b0501ecdbce1f98ba497c5366357dd', 'batch_shared/maison-residentielle/foyers_roles_v2.py': '5bbbaf83198a8b558156116f5789cb8f9172f4cff47a878dba5a37dcec67b3cf', 'batch_shared/maison-residentielle/foyers_batch_v2.py': 'a9c47b86959ab3590b1ce21f7cafa28f11001db19feb0e12e5e8576d6ffc7f46'}
CLE='e15512'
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
