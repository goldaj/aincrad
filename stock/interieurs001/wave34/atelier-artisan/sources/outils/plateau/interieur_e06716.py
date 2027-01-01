"""E06716 — Maison-atelier de tressage des rubans à bandes inversées ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E06716', 'entrance_id': '106716', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+10', 'plan_x': '-1311.280000000', 'plan_z': '2812.140000000', 'game_x': '1522.719970703', 'game_y': '0.610000014', 'game_z': '2594.139892578', 'angle_rad': '-0.345051603', 'sx': '0.866111116', 'sy': '1.099107504', 'sz': '0.995689645', 'threshold_x': '1524.444321594', 'threshold_z': '2598.937341309', 'outward_x': '0.338245239', 'outward_z': '0.941057999', 'shell_width': '14.412088975', 'shell_depth': '10.195861968', 'ground_storey_height': '3.946895046', 'upper_storey_height': '3.418224337', 'storeys': '3', 'door_width': '1.957411123', 'door_height': '3.013752776', 'door_local_x': '0.000000000', 'door_local_z': '5.097930984', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=133
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
