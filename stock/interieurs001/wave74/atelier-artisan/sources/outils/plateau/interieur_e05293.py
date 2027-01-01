"""E05293 — Maison-atelier de coffrets à devanture à trois pastilles creuses ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E05293', 'entrance_id': '105293', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+09', 'plan_x': '-2071.020000000', 'plan_z': '2580.180000000', 'game_x': '762.979980469', 'game_y': '0.889999986', 'game_z': '2362.179931641', 'angle_rad': '-0.223402141', 'sx': '1.359999985', 'sy': '0.935048997', 'sz': '0.950862042', 'threshold_x': '764.058570251', 'threshold_z': '2366.927362061', 'outward_x': '0.221548495', 'outward_z': '0.975149355', 'shell_width': '22.630399746', 'shell_depth': '9.736827309', 'ground_storey_height': '3.357760950', 'upper_storey_height': '2.908002382', 'storeys': '3', 'door_width': '3.073599966', 'door_height': '2.563904351', 'door_local_x': '0.000000000', 'door_local_z': '4.868413655', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=66
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
