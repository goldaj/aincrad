"""Original non-canon interior E17452, wave45 prevalidation."""
import sys,os,hashlib
from pathlib import Path
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
sys.path.insert(0,str(ICI/'batch_shared/maison-residentielle'))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
from ensembles_blender import exporter,SCENES
from foyers_batch_v45 import construire as build, export_one
import bpy
PROFILE={'origin': 'E17452', 'entrance_id': '117452', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+16', 'plan_x': '1336.160000000', 'plan_z': '4556.530000000', 'game_x': '4170.160156250', 'game_y': '-1.559999943', 'game_z': '4338.529785156', 'angle_rad': '-2.630211188', 'sx': '0.919999998', 'sy': '1.074450135', 'sz': '1.206034514', 'threshold_x': '4173.182042236', 'threshold_z': '4333.144847412', 'outward_x': '0.489382447', 'outward_z': '-0.872069275', 'shell_width': '15.308799967', 'shell_depth': '12.349793427', 'ground_storey_height': '3.858350436', 'upper_storey_height': '3.341539921', 'storeys': '3', 'door_width': '2.079199996', 'door_height': '2.946142271', 'door_local_x': '0.000000000', 'door_local_z': '6.174896714', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ROLE_INDEX=21
SEED=2829124331
MODULE_PINS={'batch_shared/maison-residentielle/foyers_batch_v3.py': 'e28f782e5effd76f04149052591c7f39bb9e0df57f7cdf6118a50d6ccaea0d3b', 'batch_shared/maison-residentielle/foyers_batch_v4.py': '128d83fb9c8601a1cd76d12b4a97cab1e71a1ff7923ecc6e0d02cca2b753c477', 'batch_shared/maison-residentielle/foyers_batch_v45.py': '20399439d3e567f26e6aadddb82ed96dec0ded86d0e4a746e75a9c4666cadaf3', 'batch_shared/maison-residentielle/foyers_batch_v8.py': '38a1c546fca4d93a07dce1cb5a348aa7a463719fff2c266f322bd16d0bfd321e', 'batch_shared/maison-residentielle/foyers_details_v8.py': '243eabaa97e010a447975aaa86bec5d9a9a0e3e7477081457bdce8fcaa6b5e84', 'batch_shared/maison-residentielle/foyers_lamp_support_v28.py': 'f99e9b71209fcd1af0d4b40d033dca4fb8eb383dc2d9199c0991b6aa24e56836', 'batch_shared/maison-residentielle/foyers_layout_v3.py': '5e98d1e8ac91edecc7f361b25b2adb94715d399ad246cee264cd1fccf891ebff', 'batch_shared/maison-residentielle/foyers_layout_v8.py': '8401bbc165b1fc50e5dad2c452f4da0ce590b45aeaa2ccfc73f424b8b9f040bf', 'batch_shared/maison-residentielle/foyers_roles.py': '20adbd073b3fa24d0aaee63390fd4f0a5d42069e9c5b951a4ab4adfa1a4597e6', 'batch_shared/maison-residentielle/foyers_roles_v2.py': '5bbbaf83198a8b558156116f5789cb8f9172f4cff47a878dba5a37dcec67b3cf', 'batch_shared/maison-residentielle/foyers_roles_v3.py': '4b31876cd2bd0d82030c9407943798c909dbe4be539cb12b117c9951766a9f0d', 'batch_shared/maison-residentielle/foyers_roles_v4.py': 'd7c562a577a5c402ca999a6a9efdf82bbf357f9114df193bcf997e00be0de231', 'batch_shared/maison-residentielle/foyers_roles_v45.py': '9c1892fd579b0e9414a517b053114d7f5ff9357a9c046bcc9b70d006a265b907', 'batch_shared/maison-residentielle/foyers_roles_v5.py': '2860d53c0c719b0a1e642383a0887953d415d38ad29552f6c7f3c70da810a475', 'batch_shared/maison-residentielle/foyers_roles_v6.py': 'fcdd7ee75fad2476f232b725b9565f50e1976f12d858e42f58bb7910d58518c4', 'batch_shared/maison-residentielle/foyers_roles_v7.py': 'a6e35a27fe5fc38646326f82fee84950a997bd221c778d30fb09837ab25b56e7', 'batch_shared/maison-residentielle/foyers_roles_v8.py': 'c46d454a1d9baf76a23883befb5b6fc7c15817bfda866156f2707af3322e427d', 'batch_shared/maison-residentielle/foyers_rugs_v15.py': 'b2275dc9fa43cf1ed3d4b4184dadeb0c3e557db02a01b7147f2370f6c20e1f28', 'batch_shared/maison-residentielle/foyers_seat_detail_v17.py': 'd6875ba817588aceda8d50dcb0172bbefe894c56a0cfe9e601fa05ce7ea57595', 'batch_shared/maison-residentielle/foyers_walltextiles_v14.py': '74beb83f86b9f95202605cf29355c757bf3461d40fd81789d6ef1d01425cde6b', 'batch_shared/maison-residentielle/foyers_walltextiles_v24.py': '46c570cb47811622aa7a4eba065e7f050c8f04310c6293dc6b84c4737ee0bfbd', 'interieurs_001_batch_tronc.py': 'f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded'}
CLE='e17452'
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
