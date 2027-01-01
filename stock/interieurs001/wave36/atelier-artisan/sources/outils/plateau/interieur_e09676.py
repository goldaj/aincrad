"""E09676 — Maison-atelier de montage des boîtes de linge à plateau supérieur ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E09676', 'entrance_id': '109676', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+12', 'plan_x': '-930.710000000', 'plan_z': '3304.390000000', 'game_x': '1903.290039062', 'game_y': '-0.005560000', 'game_z': '3086.389892578', 'angle_rad': '0.485376074', 'sx': '1.124999990', 'sy': '0.988366723', 'sz': '1.149999976', 'threshold_x': '1900.543045654', 'threshold_z': '3091.597825928', 'outward_x': '-0.466541030', 'outward_z': '0.884499558', 'shell_width': '18.719999832', 'shell_depth': '11.775999755', 'ground_storey_height': '3.984106261', 'upper_storey_height': '3.073820509', 'storeys': '2', 'door_width': '2.542499977', 'door_height': '2.710101555', 'door_local_x': '0.000000000', 'door_local_z': '5.887999878', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=370
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
