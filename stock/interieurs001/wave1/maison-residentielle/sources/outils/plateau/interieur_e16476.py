"""Original non-canon interior E16476, wave1 prevalidation."""
import sys,os,hashlib
from pathlib import Path
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
sys.path.insert(0,str(ICI/'batch_shared/maison-residentielle'))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
from ensembles_blender import exporter,SCENES
from foyers_batch import construire as build, export_one
import bpy
PROFILE={'origin': 'E16476', 'entrance_id': '116476', 'model': 'Rue4', 'bank': 'ville', 'role_hint': 'Livre', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+16', 'plan_x': '-1632.500000000', 'plan_z': '4398.850000000', 'game_x': '1201.500000000', 'game_y': '-1.360000014', 'game_z': '4180.850097656', 'angle_rad': '-2.625498780', 'sx': '1.108333358', 'sy': '1.021529794', 'sz': '1.230172393', 'threshold_x': '1204.608216553', 'threshold_z': '4175.371970825', 'outward_x': '0.493486544', 'outward_z': '-0.869753431', 'shell_width': '18.442667076', 'shell_depth': '12.596965304', 'ground_storey_height': '4.040150334', 'upper_storey_height': '3.176957659', 'storeys': '2', 'door_width': '2.059283379', 'door_height': '2.726463019', 'door_local_x': '0.000000000', 'door_local_z': '6.298482652', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ROLE_INDEX=16
SEED=2120026503
MODULE_PINS={'interieurs_001_batch_tronc.py': 'f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded', 'batch_shared/maison-residentielle/foyers_roles.py': '20adbd073b3fa24d0aaee63390fd4f0a5d42069e9c5b951a4ab4adfa1a4597e6', 'batch_shared/maison-residentielle/foyers_layout.py': '1eebf32f5f0a19f17a5ba8a92ce04e889b3df62602a1440012b9e413f5ec86ed', 'batch_shared/maison-residentielle/foyers_batch.py': '7c50c05a467c69885c1b57f6524e201a9a779b27de3eecfb8cc2797fa1602e52'}
CLE='e16476'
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
