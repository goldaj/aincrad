"""Original non-canon interior E18230, wave23 prevalidation."""
import sys,os,hashlib
from pathlib import Path
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
sys.path.insert(0,str(ICI/'batch_shared/maison-residentielle'))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
from ensembles_blender import exporter,SCENES
from foyers_batch_v23 import construire as build, export_one
import bpy
PROFILE={'origin': 'E18230', 'entrance_id': '118230', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+06_+17', 'plan_x': '-1255.010000000', 'plan_z': '4720.260000000', 'game_x': '1578.989990234', 'game_y': '-1.759999990', 'game_z': '4502.259765625', 'angle_rad': '2.952748031', 'sx': '0.966666680', 'sy': '0.966264248', 'sz': '1.261206919', 'threshold_x': '1577.777783966', 'threshold_z': '4495.917186890', 'outward_x': '-0.187724184', 'outward_z': '-0.982221783', 'shell_width': '16.085333558', 'shell_depth': '12.914758852', 'ground_storey_height': '3.895011183', 'upper_storey_height': '3.005081811', 'storeys': '2', 'door_width': '2.184666697', 'door_height': '2.649496568', 'door_local_x': '0.000000000', 'door_local_z': '6.457379426', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ROLE_INDEX=20
SEED=3707400385
MODULE_PINS={'batch_shared/maison-residentielle/foyers_batch_v23.py': 'bba37f93125952ecf7535f79889a2577c44191e058745384ba314b593a3a60b4', 'batch_shared/maison-residentielle/foyers_batch_v3.py': 'e28f782e5effd76f04149052591c7f39bb9e0df57f7cdf6118a50d6ccaea0d3b', 'batch_shared/maison-residentielle/foyers_batch_v4.py': '128d83fb9c8601a1cd76d12b4a97cab1e71a1ff7923ecc6e0d02cca2b753c477', 'batch_shared/maison-residentielle/foyers_batch_v8.py': '38a1c546fca4d93a07dce1cb5a348aa7a463719fff2c266f322bd16d0bfd321e', 'batch_shared/maison-residentielle/foyers_details_v8.py': '243eabaa97e010a447975aaa86bec5d9a9a0e3e7477081457bdce8fcaa6b5e84', 'batch_shared/maison-residentielle/foyers_layout_v3.py': '5e98d1e8ac91edecc7f361b25b2adb94715d399ad246cee264cd1fccf891ebff', 'batch_shared/maison-residentielle/foyers_layout_v8.py': '8401bbc165b1fc50e5dad2c452f4da0ce590b45aeaa2ccfc73f424b8b9f040bf', 'batch_shared/maison-residentielle/foyers_roles.py': '20adbd073b3fa24d0aaee63390fd4f0a5d42069e9c5b951a4ab4adfa1a4597e6', 'batch_shared/maison-residentielle/foyers_roles_v2.py': '5bbbaf83198a8b558156116f5789cb8f9172f4cff47a878dba5a37dcec67b3cf', 'batch_shared/maison-residentielle/foyers_roles_v23.py': '684a33cb5ebcff6f31246ef6637885b94c60bfa3113d089d8f41c24311ebe624', 'batch_shared/maison-residentielle/foyers_roles_v3.py': '4b31876cd2bd0d82030c9407943798c909dbe4be539cb12b117c9951766a9f0d', 'batch_shared/maison-residentielle/foyers_roles_v4.py': 'd7c562a577a5c402ca999a6a9efdf82bbf357f9114df193bcf997e00be0de231', 'batch_shared/maison-residentielle/foyers_roles_v5.py': '2860d53c0c719b0a1e642383a0887953d415d38ad29552f6c7f3c70da810a475', 'batch_shared/maison-residentielle/foyers_roles_v6.py': 'fcdd7ee75fad2476f232b725b9565f50e1976f12d858e42f58bb7910d58518c4', 'batch_shared/maison-residentielle/foyers_roles_v7.py': 'a6e35a27fe5fc38646326f82fee84950a997bd221c778d30fb09837ab25b56e7', 'batch_shared/maison-residentielle/foyers_roles_v8.py': 'c46d454a1d9baf76a23883befb5b6fc7c15817bfda866156f2707af3322e427d', 'batch_shared/maison-residentielle/foyers_rugs_v15.py': 'b2275dc9fa43cf1ed3d4b4184dadeb0c3e557db02a01b7147f2370f6c20e1f28', 'batch_shared/maison-residentielle/foyers_seat_detail_v17.py': 'd6875ba817588aceda8d50dcb0172bbefe894c56a0cfe9e601fa05ce7ea57595', 'batch_shared/maison-residentielle/foyers_walltextiles_v14.py': '74beb83f86b9f95202605cf29355c757bf3461d40fd81789d6ef1d01425cde6b', 'interieurs_001_batch_tronc.py': 'f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded'}
CLE='e18230'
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
