"""Original non-canon interior E16281, wave1 prevalidation."""
import sys,os,hashlib
from pathlib import Path
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
sys.path.insert(0,str(ICI/'batch_shared/maison-residentielle'))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
from ensembles_blender import exporter,SCENES
from foyers_w1_compact_recovery import construire as build, export_one
import bpy
PROFILE={'origin': 'E16281', 'entrance_id': '116281', 'model': 'Rue3', 'bank': 'ville', 'role_hint': 'Poterie', 'roof': 'pale', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+16', 'plan_x': '1201.750000000', 'plan_z': '4366.220000000', 'game_x': '4035.750000000', 'game_y': '-1.322879910', 'game_z': '4148.220214844', 'angle_rad': '-2.693217566', 'sx': '0.642222237', 'sy': '1.047497749', 'sz': '0.891379299', 'threshold_x': '4037.728442535', 'threshold_z': '4144.107478333', 'outward_x': '0.433501813', 'outward_z': '-0.901152694', 'shell_width': '10.686578018', 'shell_depth': '9.127724027', 'ground_storey_height': '4.038103824', 'upper_storey_height': '3.257718000', 'storeys': '3', 'door_width': '1.193248916', 'door_height': '2.795771493', 'door_local_x': '0.000000000', 'door_local_z': '4.563862013', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ROLE_INDEX=21
SEED=2230952831
MODULE_PINS={'interieurs_001_batch_tronc.py': 'f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded', 'batch_shared/maison-residentielle/foyers_roles.py': '20adbd073b3fa24d0aaee63390fd4f0a5d42069e9c5b951a4ab4adfa1a4597e6', 'batch_shared/maison-residentielle/foyers_layout.py': '1eebf32f5f0a19f17a5ba8a92ce04e889b3df62602a1440012b9e413f5ec86ed', 'batch_shared/maison-residentielle/foyers_batch.py': '7c50c05a467c69885c1b57f6524e201a9a779b27de3eecfb8cc2797fa1602e52', 'interieurs_001_batch_tronc_v2.py': '783e0a4fda4ee55ebbe1ba5356dbbfe6322dc9ac3ffe76f751c5ab6331cbff90', 'batch_shared/maison-residentielle/foyers_roles_v2.py': '5bbbaf83198a8b558156116f5789cb8f9172f4cff47a878dba5a37dcec67b3cf', 'batch_shared/maison-residentielle/foyers_roles_v3.py': '4b31876cd2bd0d82030c9407943798c909dbe4be539cb12b117c9951766a9f0d', 'batch_shared/maison-residentielle/foyers_layout_v5.py': 'a0046e47236efe8eff644a9190e979aa3cd1f09ddc44cbcc138c340b4f49dbf3', 'batch_shared/maison-residentielle/foyers_w1_compact_recovery.py': '9769a35d9956dc86cbb2733c0a7b8fa48ce90fe3edf66c551bcd63add551e403'}
CLE='e16281'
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
