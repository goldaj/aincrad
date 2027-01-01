"""Original non-canon interior E16833, wave21 prevalidation."""
import sys,os,hashlib
from pathlib import Path
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
sys.path.insert(0,str(ICI/'batch_shared/maison-residentielle'))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
from ensembles_blender import exporter,SCENES
from foyers_batch_v21 import construire as build, export_one
import bpy
PROFILE={'origin': 'E16833', 'entrance_id': '116833', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+16', 'plan_x': '-1255.280000000', 'plan_z': '4457.700000000', 'game_x': '1578.719970703', 'game_y': '-1.439999938', 'game_z': '4239.700195312', 'angle_rad': '2.973342918', 'sx': '1.390555582', 'sy': '1.035127759', 'sz': '1.144827557', 'threshold_x': '1577.738418274', 'threshold_z': '4233.921446533', 'outward_x': '-0.167457057', 'outward_z': '-0.985879371', 'shell_width': '23.138844877', 'shell_depth': '11.723034185', 'ground_storey_height': '4.172599996', 'upper_storey_height': '3.219247330', 'storeys': '2', 'door_width': '3.142655614', 'door_height': '2.838320315', 'door_local_x': '0.000000000', 'door_local_z': '5.861517092', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ROLE_INDEX=22
SEED=1138132322
MODULE_PINS={'interieurs_001_batch_tronc.py': 'f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded', 'batch_shared/maison-residentielle/foyers_roles.py': '20adbd073b3fa24d0aaee63390fd4f0a5d42069e9c5b951a4ab4adfa1a4597e6', 'batch_shared/maison-residentielle/foyers_roles_v2.py': '5bbbaf83198a8b558156116f5789cb8f9172f4cff47a878dba5a37dcec67b3cf', 'batch_shared/maison-residentielle/foyers_roles_v3.py': '4b31876cd2bd0d82030c9407943798c909dbe4be539cb12b117c9951766a9f0d', 'batch_shared/maison-residentielle/foyers_roles_v4.py': 'd7c562a577a5c402ca999a6a9efdf82bbf357f9114df193bcf997e00be0de231', 'batch_shared/maison-residentielle/foyers_roles_v5.py': '2860d53c0c719b0a1e642383a0887953d415d38ad29552f6c7f3c70da810a475', 'batch_shared/maison-residentielle/foyers_roles_v6.py': 'fcdd7ee75fad2476f232b725b9565f50e1976f12d858e42f58bb7910d58518c4', 'batch_shared/maison-residentielle/foyers_roles_v7.py': 'a6e35a27fe5fc38646326f82fee84950a997bd221c778d30fb09837ab25b56e7', 'batch_shared/maison-residentielle/foyers_roles_v8.py': 'c46d454a1d9baf76a23883befb5b6fc7c15817bfda866156f2707af3322e427d', 'batch_shared/maison-residentielle/foyers_roles_v9.py': '84cc39c0c91a946ff04be0625f16cbed64bef1f3bc49f22f70a495bf821a6555', 'batch_shared/maison-residentielle/foyers_roles_v10.py': '5bfe3beaa0eccb9f66819861fd8635340389b83735902c6f582834bc86f76a4c', 'batch_shared/maison-residentielle/foyers_roles_v11.py': '1abc2b08f35838b95fc5f550e691304a477f3b5e405041214d4f594b928b51ae', 'batch_shared/maison-residentielle/foyers_roles_v12.py': '0aebfea20d5a2af84ff5c11c0b11e6f03733ab9749508d962272ab0208b4b8ad', 'batch_shared/maison-residentielle/foyers_roles_v13.py': 'e2fda64ee32ae5c864119afe662cfb1f878e9e87a49e869d8668d53360533b46', 'batch_shared/maison-residentielle/foyers_roles_v14.py': 'fd2d2f81452a21f0573f144226fe92e2b9c3977b8fb57c4ae23bdc9108234827', 'batch_shared/maison-residentielle/foyers_roles_v15.py': 'a951d467b50cfa745b1098cb97ed270e3fea93eaa236d4ad0648d2947e3dddcf', 'batch_shared/maison-residentielle/foyers_roles_v16.py': 'f39530391c64e505978bdd2476b26a89f52ac03fb0bdc9bc480f6056c857494a', 'batch_shared/maison-residentielle/foyers_roles_v17.py': 'c1f1f98ff2c397f59ca45f3f5c14e39cadd5caae739e8e1ed39aaca5600e311b', 'batch_shared/maison-residentielle/foyers_roles_v18.py': '6a6628f93d7af321ecb279a7da8bd36fb1042556de7db9db71de3e8af1caa424', 'batch_shared/maison-residentielle/foyers_roles_v19.py': 'c7c308920a2c3188484e67330d7697da9d1946dbc5e167c04a0ef9d4ba2d1f5c', 'batch_shared/maison-residentielle/foyers_roles_v20.py': 'e04c7efa934dac46d87f20c7a97dcd37a4d8d896030fb1c1a4b2ed8b590d2564', 'batch_shared/maison-residentielle/foyers_roles_v21.py': 'deb7042cbe92012a49200bc3808c27fb544784bf2a262a18e7b7d9b4f54a8de5', 'batch_shared/maison-residentielle/foyers_layout_v3.py': '5e98d1e8ac91edecc7f361b25b2adb94715d399ad246cee264cd1fccf891ebff', 'batch_shared/maison-residentielle/foyers_layout_v5.py': 'a0046e47236efe8eff644a9190e979aa3cd1f09ddc44cbcc138c340b4f49dbf3', 'batch_shared/maison-residentielle/foyers_layout_v8.py': '8401bbc165b1fc50e5dad2c452f4da0ce590b45aeaa2ccfc73f424b8b9f040bf', 'batch_shared/maison-residentielle/foyers_batch_v3.py': 'e28f782e5effd76f04149052591c7f39bb9e0df57f7cdf6118a50d6ccaea0d3b', 'batch_shared/maison-residentielle/foyers_batch_v4.py': '128d83fb9c8601a1cd76d12b4a97cab1e71a1ff7923ecc6e0d02cca2b753c477', 'batch_shared/maison-residentielle/foyers_batch_v8.py': '38a1c546fca4d93a07dce1cb5a348aa7a463719fff2c266f322bd16d0bfd321e', 'batch_shared/maison-residentielle/foyers_batch_v21.py': '3e93e04cabbad1ffe2186abbd1e21d5348997bf6b7b37ccb52f041ee1d53d186', 'batch_shared/maison-residentielle/foyers_details_v8.py': '243eabaa97e010a447975aaa86bec5d9a9a0e3e7477081457bdce8fcaa6b5e84', 'batch_shared/maison-residentielle/foyers_walltextiles_v14.py': '74beb83f86b9f95202605cf29355c757bf3461d40fd81789d6ef1d01425cde6b', 'batch_shared/maison-residentielle/foyers_rugs_v15.py': 'b2275dc9fa43cf1ed3d4b4184dadeb0c3e557db02a01b7147f2370f6c20e1f28', 'batch_shared/maison-residentielle/foyers_seat_detail_v17.py': 'd6875ba817588aceda8d50dcb0172bbefe894c56a0cfe9e601fa05ce7ea57595'}
CLE='e16833'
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
