"""E09266 — Maison-atelier de figurines de petits écureuils assis ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E09266', 'entrance_id': '109266', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+11', 'plan_x': '-2574.700000000', 'plan_z': '3246.670000000', 'game_x': '259.299987793', 'game_y': '0.059999999', 'game_z': '3028.669921875', 'angle_rad': '-2.561619734', 'sx': '0.698333343', 'sy': '1.117594719', 'sz': '0.839655154', 'threshold_x': '261.655864105', 'threshold_z': '3025.073876343', 'outward_x': '0.548001284', 'outward_z': '-0.836477491', 'shell_width': '11.620266819', 'shell_depth': '8.598068776', 'ground_storey_height': '4.013282636', 'upper_storey_height': '3.475719576', 'storeys': '3', 'door_width': '1.578233354', 'door_height': '3.064444719', 'door_local_x': '0.000000000', 'door_local_z': '4.299034388', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=304
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
