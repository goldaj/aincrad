"""E05580 — Maison-atelier de supports pour lampes à double anneau ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E05580', 'entrance_id': '105580', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+09', 'plan_x': '-916.130000000', 'plan_z': '2626.100000000', 'game_x': '1917.869995117', 'game_y': '0.829999983', 'game_z': '2408.100097656', 'angle_rad': '-0.758869142', 'sx': '1.387777804', 'sy': '0.958773851', 'sz': '0.968103436', 'threshold_x': '1921.280699768', 'threshold_z': '2411.696744080', 'outward_x': '0.688101318', 'outward_z': '0.725614620', 'shell_width': '23.092622657', 'shell_depth': '9.913379184', 'ground_storey_height': '3.442956900', 'upper_storey_height': '2.981786678', 'storeys': '3', 'door_width': '3.136377837', 'door_height': '2.628957901', 'door_local_x': '0.000000000', 'door_local_z': '4.956689592', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=84
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
