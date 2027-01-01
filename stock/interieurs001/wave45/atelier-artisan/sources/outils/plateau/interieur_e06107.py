"""E06107 — Maison-atelier de montage de pots à poignée triangulaire ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E06107', 'entrance_id': '106107', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+09', 'plan_x': '-1977.100000000', 'plan_z': '2711.830000000', 'game_x': '856.900024414', 'game_y': '0.729999959', 'game_z': '2493.830078125', 'angle_rad': '2.908591212', 'sx': '1.433333358', 'sy': '1.041324019', 'sz': '0.909482746', 'threshold_x': '855.824831696', 'threshold_z': '2489.299356995', 'outward_x': '-0.230898895', 'outward_z': '-0.972977749', 'shell_width': '23.850667073', 'shell_depth': '9.313103316', 'ground_storey_height': '3.739394554', 'upper_storey_height': '3.238517700', 'storeys': '3', 'door_width': '3.239333389', 'door_height': '2.855310461', 'door_local_x': '0.000000000', 'door_local_z': '4.656551658', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=170
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
