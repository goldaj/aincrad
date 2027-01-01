"""E05205 — Maison-atelier de montage de petites tables à deux tréteaux ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E05205', 'entrance_id': '105205', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+09', 'plan_x': '-659.510000000', 'plan_z': '2566.670000000', 'game_x': '2174.489990234', 'game_y': '0.909999967', 'game_z': '2348.669921875', 'angle_rad': '0.579972905', 'sx': '1.386666646', 'sy': '1.042474389', 'sz': '0.908620698', 'threshold_x': '2171.940612640', 'threshold_z': '2352.561330566', 'outward_x': '-0.548001272', 'outward_z': '0.836477499', 'shell_width': '23.074132988', 'shell_depth': '9.304275946', 'ground_storey_height': '3.895726792', 'upper_storey_height': '3.242095350', 'storeys': '3', 'door_width': '3.133866620', 'door_height': '2.858464775', 'door_local_x': '0.000000000', 'door_local_z': '4.652137973', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=64
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
