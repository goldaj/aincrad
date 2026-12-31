"""E09287 — Boîtes à trois formes emboîtées ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E09287', 'entrance_id': '109287', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+00_+11', 'plan_x': '-2610.960000000', 'plan_z': '3248.950000000', 'game_x': '223.039993286', 'game_y': '0.059999999', 'game_z': '3030.949951172', 'angle_rad': '0.606851003', 'sx': '0.763888890', 'sy': '1.020134091', 'sz': '0.992241370', 'threshold_x': '220.142795715', 'threshold_z': '3035.123133240', 'outward_x': '-0.570283555', 'outward_z': '0.821447909', 'shell_width': '12.711111130', 'shell_depth': '10.160551626', 'ground_storey_height': '3.906093436', 'upper_storey_height': '3.172617024', 'storeys': '2', 'door_width': '1.726388891', 'door_height': '2.797207679', 'door_local_x': '0.000000000', 'door_local_z': '5.080275813', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=325
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
