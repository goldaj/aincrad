"""E06253 — Reliures des marées ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E06253', 'entrance_id': '106253', 'model': 'Rue4', 'bank': 'ville', 'role_hint': 'Livre', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+09', 'plan_x': '713.900000000', 'plan_z': '2736.310000000', 'game_x': '3547.899902344', 'game_y': '0.696759999', 'game_z': '2518.310058594', 'angle_rad': '-0.495324434', 'sx': '1.170000049', 'sy': '1.124514937', 'sz': '0.874137927', 'threshold_x': '3550.027225037', 'threshold_z': '2522.247744446', 'outward_x': '0.475317118', 'outward_z': '0.879814547', 'shell_width': '19.468800816', 'shell_depth': '8.951172372', 'ground_storey_height': '4.447456577', 'upper_storey_height': '3.497241455', 'storeys': '2', 'door_width': '2.173860091', 'door_height': '3.001330368', 'door_local_x': '0.000000000', 'door_local_z': '4.475586186', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=166
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
