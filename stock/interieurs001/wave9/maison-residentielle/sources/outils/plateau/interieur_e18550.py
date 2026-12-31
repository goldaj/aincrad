"""Original non-canon interior E18550, wave9 prevalidation."""
import sys,os,hashlib
from pathlib import Path
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
sys.path.insert(0,str(ICI/'batch_shared/maison-residentielle'))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
from ensembles_blender import exporter,SCENES
from foyers_batch_v9 import construire as build, export_one
import bpy
PROFILE={'origin': 'E18550', 'entrance_id': '118550', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+12_+17', 'plan_x': '473.330000000', 'plan_z': '4804.000000000', 'game_x': '3307.330078125', 'game_y': '-1.863999963', 'game_z': '4586.000000000', 'angle_rad': '-0.243822510', 'sx': '1.193333287', 'sy': '1.052806973', 'sz': '1.178448306', 'threshold_x': '3308.786685791', 'threshold_z': '4591.855193481', 'outward_x': '0.241413830', 'outward_z': '0.970422260', 'shell_width': '19.857065902', 'shell_depth': '12.067310653', 'ground_storey_height': '4.031197901', 'upper_storey_height': '3.274229687', 'storeys': '2', 'door_width': '2.696933230', 'door_height': '2.886796721', 'door_local_x': '0.000000000', 'door_local_z': '6.033655326', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ROLE_INDEX=29
SEED=55295749
MODULE_PINS={'interieurs_001_batch_tronc.py': 'f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded', 'batch_shared/maison-residentielle/foyers_roles.py': '20adbd073b3fa24d0aaee63390fd4f0a5d42069e9c5b951a4ab4adfa1a4597e6', 'batch_shared/maison-residentielle/foyers_roles_v2.py': '5bbbaf83198a8b558156116f5789cb8f9172f4cff47a878dba5a37dcec67b3cf', 'batch_shared/maison-residentielle/foyers_roles_v3.py': '4b31876cd2bd0d82030c9407943798c909dbe4be539cb12b117c9951766a9f0d', 'batch_shared/maison-residentielle/foyers_roles_v4.py': 'd7c562a577a5c402ca999a6a9efdf82bbf357f9114df193bcf997e00be0de231', 'batch_shared/maison-residentielle/foyers_roles_v5.py': '2860d53c0c719b0a1e642383a0887953d415d38ad29552f6c7f3c70da810a475', 'batch_shared/maison-residentielle/foyers_roles_v6.py': 'fcdd7ee75fad2476f232b725b9565f50e1976f12d858e42f58bb7910d58518c4', 'batch_shared/maison-residentielle/foyers_roles_v7.py': 'a6e35a27fe5fc38646326f82fee84950a997bd221c778d30fb09837ab25b56e7', 'batch_shared/maison-residentielle/foyers_roles_v8.py': 'c46d454a1d9baf76a23883befb5b6fc7c15817bfda866156f2707af3322e427d', 'batch_shared/maison-residentielle/foyers_roles_v9.py': '84cc39c0c91a946ff04be0625f16cbed64bef1f3bc49f22f70a495bf821a6555', 'batch_shared/maison-residentielle/foyers_layout_v3.py': '5e98d1e8ac91edecc7f361b25b2adb94715d399ad246cee264cd1fccf891ebff', 'batch_shared/maison-residentielle/foyers_layout_v5.py': 'a0046e47236efe8eff644a9190e979aa3cd1f09ddc44cbcc138c340b4f49dbf3', 'batch_shared/maison-residentielle/foyers_layout_v8.py': '8401bbc165b1fc50e5dad2c452f4da0ce590b45aeaa2ccfc73f424b8b9f040bf', 'batch_shared/maison-residentielle/foyers_batch_v3.py': 'e28f782e5effd76f04149052591c7f39bb9e0df57f7cdf6118a50d6ccaea0d3b', 'batch_shared/maison-residentielle/foyers_batch_v4.py': '128d83fb9c8601a1cd76d12b4a97cab1e71a1ff7923ecc6e0d02cca2b753c477', 'batch_shared/maison-residentielle/foyers_batch_v8.py': '38a1c546fca4d93a07dce1cb5a348aa7a463719fff2c266f322bd16d0bfd321e', 'batch_shared/maison-residentielle/foyers_batch_v9.py': '15437f991c024d30c9446c1c6f5703f399fda56ab469e7de428c66c015332274', 'batch_shared/maison-residentielle/foyers_details_v8.py': '243eabaa97e010a447975aaa86bec5d9a9a0e3e7477081457bdce8fcaa6b5e84'}
CLE='e18550'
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
