"""E08086 — Atelier des petits jardins de galets ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E08086', 'entrance_id': '108086', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+11', 'plan_x': '-644.870000000', 'plan_z': '3060.220000000', 'game_x': '2189.129882812', 'game_y': '0.299999982', 'game_z': '2842.219970703', 'angle_rad': '-2.838603499', 'sx': '1.270000038', 'sy': '1.054022074', 'sz': '1.049137923', 'threshold_x': '2190.732627411', 'threshold_z': '2837.093066406', 'outward_x': '0.298374530', 'outward_z': '-0.954448867', 'shell_width': '21.132800626', 'shell_depth': '10.743172328', 'ground_storey_height': '3.938880490', 'upper_storey_height': '3.278008649', 'storeys': '3', 'door_width': '2.870200085', 'door_height': '2.890128526', 'door_local_x': '0.000000000', 'door_local_z': '5.371586164', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=211
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
