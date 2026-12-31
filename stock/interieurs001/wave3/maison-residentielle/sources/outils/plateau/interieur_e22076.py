"""Original non-canon interior E22076, wave3 prevalidation."""
import sys,os,hashlib
from pathlib import Path
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
sys.path.insert(0,str(ICI/'batch_shared/maison-residentielle'))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
from ensembles_blender import exporter,SCENES
from foyers_batch_v3 import construire as build, export_one
import bpy
PROFILE={'origin': 'E22076', 'entrance_id': '122076', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+13', 'plan_x': '1133.000000000', 'plan_z': '3779.000000000', 'game_x': '3967.000000000', 'game_y': '-0.599999964', 'game_z': '3561.000000000', 'angle_rad': '0.000000000', 'sx': '1.000000000', 'sy': '1.061433554', 'sz': '0.948275864', 'threshold_x': '3967.000000000', 'threshold_z': '3565.855172424', 'outward_x': '-0.000000000', 'outward_z': '1.000000000', 'shell_width': '16.640000000', 'shell_depth': '9.710344849', 'ground_storey_height': '3.966577190', 'upper_storey_height': '3.301058352', 'storeys': '3', 'door_width': '2.260000000', 'door_height': '2.910450804', 'door_local_x': '0.000000000', 'door_local_z': '4.855172424', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ROLE_INDEX=29
SEED=222511730
MODULE_PINS={'interieurs_001_batch_tronc.py': 'f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded', 'batch_shared/maison-residentielle/foyers_roles.py': '20adbd073b3fa24d0aaee63390fd4f0a5d42069e9c5b951a4ab4adfa1a4597e6', 'batch_shared/maison-residentielle/foyers_roles_v2.py': '5bbbaf83198a8b558156116f5789cb8f9172f4cff47a878dba5a37dcec67b3cf', 'batch_shared/maison-residentielle/foyers_roles_v3.py': '4b31876cd2bd0d82030c9407943798c909dbe4be539cb12b117c9951766a9f0d', 'batch_shared/maison-residentielle/foyers_layout_v3.py': '5e98d1e8ac91edecc7f361b25b2adb94715d399ad246cee264cd1fccf891ebff', 'batch_shared/maison-residentielle/foyers_batch_v3.py': 'e28f782e5effd76f04149052591c7f39bb9e0df57f7cdf6118a50d6ccaea0d3b'}
CLE='e22076'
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
