"""E05601 — Atelier des réparateurs de pieds de tasses ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E05601', 'entrance_id': '105601', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+09', 'plan_x': '1262.830000000', 'plan_z': '2629.800000000', 'game_x': '4096.830078125', 'game_y': '0.829999983', 'game_z': '2411.800048828', 'angle_rad': '2.975262772', 'sx': '0.965000011', 'sy': '1.028304696', 'sz': '0.826724113', 'threshold_x': '4096.129274216', 'threshold_z': '2407.625638428', 'outward_x': '-0.165564005', 'outward_z': '-0.986199047', 'shell_width': '16.057600177', 'shell_depth': '8.465654921', 'ground_storey_height': '3.842774649', 'upper_storey_height': '3.198027605', 'storeys': '3', 'door_width': '2.180900024', 'door_height': '2.819611477', 'door_local_x': '0.000000000', 'door_local_z': '4.232827460', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=105
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
