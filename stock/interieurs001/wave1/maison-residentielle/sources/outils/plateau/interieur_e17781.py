"""Original non-canon interior E17781, wave1 prevalidation."""
import sys,os,hashlib
from pathlib import Path
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
sys.path.insert(0,str(ICI/'batch_shared/maison-residentielle'))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
from ensembles_blender import exporter,SCENES
from foyers_batch import construire as build, export_one
import bpy
PROFILE={'origin': 'E17781', 'entrance_id': '117781', 'model': 'Rue7', 'bank': 'ville', 'role_hint': 'Epices', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+17', 'plan_x': '-719.620000000', 'plan_z': '4618.120000000', 'game_x': '2114.379882812', 'game_y': '-1.639999986', 'game_z': '4400.120117188', 'angle_rad': '-0.659385394', 'sx': '1.361111127', 'sy': '1.014088154', 'sz': '1.103448298', 'threshold_x': '2117.841037903', 'threshold_z': '4404.585429077', 'outward_x': '0.612631202', 'outward_z': '0.790368908', 'shell_width': '22.648889153', 'shell_depth': '11.299310569', 'ground_storey_height': '4.171958665', 'upper_storey_height': '3.153814158', 'storeys': '2', 'door_width': '2.528944474', 'door_height': '2.706601283', 'door_local_x': '0.000000000', 'door_local_z': '5.649655284', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ROLE_INDEX=4
SEED=3028962191
MODULE_PINS={'interieurs_001_batch_tronc.py': 'f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded', 'batch_shared/maison-residentielle/foyers_roles.py': '20adbd073b3fa24d0aaee63390fd4f0a5d42069e9c5b951a4ab4adfa1a4597e6', 'batch_shared/maison-residentielle/foyers_layout.py': '1eebf32f5f0a19f17a5ba8a92ce04e889b3df62602a1440012b9e413f5ec86ed', 'batch_shared/maison-residentielle/foyers_batch.py': '7c50c05a467c69885c1b57f6524e201a9a779b27de3eecfb8cc2797fa1602e52'}
CLE='e17781'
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
