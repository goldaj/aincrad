"""Original non-canon interior E18020, wave55 prevalidation."""
import sys,os,hashlib
from pathlib import Path
ICI=Path(__file__).resolve().parent
sys.path.insert(0,str(ICI))
sys.path.insert(0,str(ICI/'batch_shared/maison-residentielle'))
if os.getenv("AINCRAD_RECETTES"):sys.path.append(os.environ["AINCRAD_RECETTES"])
from ensembles_blender import exporter,SCENES
from foyers_batch_v55 import export_one
import bpy
PROFILE={'origin': 'E18020', 'entrance_id': '118020', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+17', 'plan_x': '-500.130000000', 'plan_z': '4666.200000000', 'game_x': '2333.870117188', 'game_y': '-1.699999928', 'game_z': '4448.200195312', 'angle_rad': '0.530231028', 'sx': '1.208333351', 'sy': '1.012361050', 'sz': '1.121551732', 'threshold_x': '2330.966026001', 'threshold_z': '4453.154060364', 'outward_x': '-0.505732660', 'outward_z': '0.862690255', 'shell_width': '20.106666965', 'shell_depth': '11.484689733', 'ground_storey_height': '3.635388529', 'upper_storey_height': '3.148442864', 'storeys': '3', 'door_width': '2.730833374', 'door_height': '2.775893998', 'door_local_x': '0.000000000', 'door_local_z': '5.742344867', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ROLE_INDEX=16
SEED=1825860105
MODULE_PINS={'batch_shared/maison-residentielle/foyers_batch_v3.py': 'e28f782e5effd76f04149052591c7f39bb9e0df57f7cdf6118a50d6ccaea0d3b', 'batch_shared/maison-residentielle/foyers_batch_v4.py': '128d83fb9c8601a1cd76d12b4a97cab1e71a1ff7923ecc6e0d02cca2b753c477', 'batch_shared/maison-residentielle/foyers_batch_v55.py': '5e5ae906e7c72543a65e59f81c344b873031233f83d53024552a345cad321321', 'batch_shared/maison-residentielle/foyers_batch_v8.py': '38a1c546fca4d93a07dce1cb5a348aa7a463719fff2c266f322bd16d0bfd321e', 'batch_shared/maison-residentielle/foyers_details_v8.py': '243eabaa97e010a447975aaa86bec5d9a9a0e3e7477081457bdce8fcaa6b5e84', 'batch_shared/maison-residentielle/foyers_lamp_support_v28.py': 'f99e9b71209fcd1af0d4b40d033dca4fb8eb383dc2d9199c0991b6aa24e56836', 'batch_shared/maison-residentielle/foyers_layout_v3.py': '5e98d1e8ac91edecc7f361b25b2adb94715d399ad246cee264cd1fccf891ebff', 'batch_shared/maison-residentielle/foyers_layout_v8.py': '8401bbc165b1fc50e5dad2c452f4da0ce590b45aeaa2ccfc73f424b8b9f040bf', 'batch_shared/maison-residentielle/foyers_roles.py': '20adbd073b3fa24d0aaee63390fd4f0a5d42069e9c5b951a4ab4adfa1a4597e6', 'batch_shared/maison-residentielle/foyers_roles_v2.py': '5bbbaf83198a8b558156116f5789cb8f9172f4cff47a878dba5a37dcec67b3cf', 'batch_shared/maison-residentielle/foyers_roles_v3.py': '4b31876cd2bd0d82030c9407943798c909dbe4be539cb12b117c9951766a9f0d', 'batch_shared/maison-residentielle/foyers_roles_v4.py': 'd7c562a577a5c402ca999a6a9efdf82bbf357f9114df193bcf997e00be0de231', 'batch_shared/maison-residentielle/foyers_roles_v5.py': '2860d53c0c719b0a1e642383a0887953d415d38ad29552f6c7f3c70da810a475', 'batch_shared/maison-residentielle/foyers_roles_v55.py': '660d857c59aaeee6f5cd99989c03d1d1c271a2017fdd30d4150a358a9bafd150', 'batch_shared/maison-residentielle/foyers_roles_v6.py': 'fcdd7ee75fad2476f232b725b9565f50e1976f12d858e42f58bb7910d58518c4', 'batch_shared/maison-residentielle/foyers_roles_v7.py': 'a6e35a27fe5fc38646326f82fee84950a997bd221c778d30fb09837ab25b56e7', 'batch_shared/maison-residentielle/foyers_roles_v8.py': 'c46d454a1d9baf76a23883befb5b6fc7c15817bfda866156f2707af3322e427d', 'batch_shared/maison-residentielle/foyers_rugs_v15.py': 'b2275dc9fa43cf1ed3d4b4184dadeb0c3e557db02a01b7147f2370f6c20e1f28', 'batch_shared/maison-residentielle/foyers_seat_detail_v17.py': 'd6875ba817588aceda8d50dcb0172bbefe894c56a0cfe9e601fa05ce7ea57595', 'batch_shared/maison-residentielle/foyers_walltextiles_v14.py': '74beb83f86b9f95202605cf29355c757bf3461d40fd81789d6ef1d01425cde6b', 'batch_shared/maison-residentielle/foyers_walltextiles_v24.py': '46c570cb47811622aa7a4eba065e7f050c8f04310c6293dc6b84c4737ee0bfbd', 'interieurs_001_batch_tronc.py': 'f3eda43421e0fd149f13188ef4845ac7bddbbc2fdc428f50f28a4b6b2fc9fded'}
CLE='e18020'
# E18020 targeted retry: central pedestal 1.81 x .90 violates exact aspect rule.
# Preserve ID, profile, seed, role identity, dimensions and all shared module pins.
# Trestles are structurally admissible for this aspect. No guard is changed.
from dataclasses import replace
from foyers_batch_v8 import construire as build_core
from foyers_batch_v55 import repair_effective_seed,decorate_textiles,decorate_rugs,decorate_seats,decorate_lamp_support
from foyers_roles_v55 import role as original_role, add_hero
from foyers_roles import meubler
from mobilier_variantes import signature_structure

def local_role(idx):
    if idx!=ROLE_INDEX:raise ValueError("unexpected corrected role")
    r=original_role(idx)
    if r.table!="pied_central" or min(r.table_w,r.table_d)/max(r.table_w,r.table_d)>=.50:raise ValueError("prior correction not applicable")
    return replace(r,table="treteaux")

def local_fingerprint(idx,seed):
    r=local_role(idx)
    return dict(title=r.title,occupants=r.occupants,ritual=r.ritual,hero=r.hero,private=r.private,motif=r.motif,geometry={k:signature_structure(meubler(r,seed+i,k))for i,k in enumerate(("table","bed","stock","bench"))})

def local_build(profile,idx,seed):
    d=build_core(profile,idx,seed,5,role_resolver=local_role,hero_placer=add_hero,fingerprinter=local_fingerprint);r=local_role(idx)
    repair_effective_seed(d._production_meta,seed)
    d._production_meta["wall_textiles"]=decorate_textiles(d,r,seed)
    d._production_meta["private_rugs"]=decorate_rugs(d,r,seed)
    seats=decorate_seats(d,r,seed);d._production_meta["seat_accessories"]=seats
    d._production_meta["occupancy_details"].extend(seats)
    d._production_meta["lamp_supports_v28"]=decorate_lamp_support(d)
    d.verifier();return d

def construire(cle):
    if cle!=CLE:raise ValueError("unexpected address")
    for n,h in MODULE_PINS.items():
        if hashlib.sha256((ICI/n).read_bytes()).hexdigest()!=h:raise ValueError("module pin mismatch "+n)
    d=local_build(PROFILE,ROLE_INDEX,SEED)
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
