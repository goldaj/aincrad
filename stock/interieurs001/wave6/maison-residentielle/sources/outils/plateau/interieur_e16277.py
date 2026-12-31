"""Original non-canon interior E16277, wave6 prevalidation."""
import sys,os,hashlib
from pathlib import Path
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
sys.path.insert(0,str(ICI/'batch_shared/maison-residentielle'))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
from ensembles_blender import exporter,SCENES
from foyers_batch_v6 import construire as build, export_one
import bpy
PROFILE={'origin': 'E16277', 'entrance_id': '116277', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+01_+16', 'plan_x': '-2335.550000000', 'plan_z': '4365.730000000', 'game_x': '498.450012207', 'game_y': '-1.320919991', 'game_z': '4147.729980469', 'angle_rad': '-0.687834291', 'sx': '0.799999990', 'sy': '0.975837409', 'sz': '1.205172401', 'threshold_x': '502.367438049', 'threshold_z': '4152.497435913', 'outward_x': '0.634865397', 'outward_z': '0.772622759', 'shell_width': '13.311999826', 'shell_depth': '12.340965383', 'ground_storey_height': '3.736481441', 'upper_storey_height': '3.034854344', 'storeys': '2', 'door_width': '1.807999976', 'door_height': '2.675746177', 'door_local_x': '0.000000000', 'door_local_z': '6.170482691', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ROLE_INDEX=29
SEED=1243321991
MODULE_PINS={'interieurs_001_batch_tronc.py': 'f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded', 'batch_shared/maison-residentielle/foyers_roles.py': '20adbd073b3fa24d0aaee63390fd4f0a5d42069e9c5b951a4ab4adfa1a4597e6', 'batch_shared/maison-residentielle/foyers_roles_v2.py': '5bbbaf83198a8b558156116f5789cb8f9172f4cff47a878dba5a37dcec67b3cf', 'batch_shared/maison-residentielle/foyers_roles_v3.py': '4b31876cd2bd0d82030c9407943798c909dbe4be539cb12b117c9951766a9f0d', 'batch_shared/maison-residentielle/foyers_roles_v4.py': 'd7c562a577a5c402ca999a6a9efdf82bbf357f9114df193bcf997e00be0de231', 'batch_shared/maison-residentielle/foyers_roles_v5.py': '2860d53c0c719b0a1e642383a0887953d415d38ad29552f6c7f3c70da810a475', 'batch_shared/maison-residentielle/foyers_roles_v6.py': 'fcdd7ee75fad2476f232b725b9565f50e1976f12d858e42f58bb7910d58518c4', 'batch_shared/maison-residentielle/foyers_layout_v3.py': '5e98d1e8ac91edecc7f361b25b2adb94715d399ad246cee264cd1fccf891ebff', 'batch_shared/maison-residentielle/foyers_layout_v5.py': 'a0046e47236efe8eff644a9190e979aa3cd1f09ddc44cbcc138c340b4f49dbf3', 'batch_shared/maison-residentielle/foyers_batch_v3.py': 'e28f782e5effd76f04149052591c7f39bb9e0df57f7cdf6118a50d6ccaea0d3b', 'batch_shared/maison-residentielle/foyers_batch_v4.py': '128d83fb9c8601a1cd76d12b4a97cab1e71a1ff7923ecc6e0d02cca2b753c477', 'batch_shared/maison-residentielle/foyers_batch_v5.py': 'b45873c32580f3a1d3be2eacfa4d91f477b54cd3d1015fdf6f6786f745c5e03a', 'batch_shared/maison-residentielle/foyers_batch_v6.py': 'cc436f0f14358047a7cbc3f6fee8d302ca06d41386e9f4c1fc09028bce4209b2'}
CLE='e16277'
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
