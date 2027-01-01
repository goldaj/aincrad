"""E06462 — Maison-atelier de plats à pied large et double liseré ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E06462', 'entrance_id': '106462', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+12_+09', 'plan_x': '479.710000000', 'plan_z': '2771.000000000', 'game_x': '3313.709960938', 'game_y': '0.657999992', 'game_z': '2553.000000000', 'angle_rad': '0.714014189', 'sx': '0.873888915', 'sy': '1.062170148', 'sz': '1.195689673', 'threshold_x': '3309.700875244', 'threshold_z': '2557.626583252', 'outward_x': '-0.654872719', 'outward_z': '0.755739189', 'shell_width': '14.541511549', 'shell_depth': '12.243862248', 'ground_storey_height': '3.969329843', 'upper_storey_height': '3.303349160', 'storeys': '3', 'door_width': '1.974988948', 'door_height': '2.912470546', 'door_local_x': '0.000000000', 'door_local_z': '6.121931124', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=148
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
