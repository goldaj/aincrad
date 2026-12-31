"""E09421 — Brosserie des sentiers ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E09421', 'entrance_id': '109421', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+11', 'plan_x': '1929.430000000', 'plan_z': '3267.930000000', 'game_x': '4763.430175781', 'game_y': '0.039999999', 'game_z': '3049.929931641', 'angle_rad': '0.407534403', 'sx': '1.224999947', 'sy': '1.177189469', 'sz': '0.838793104', 'threshold_x': '4761.728016357', 'threshold_z': '3053.872826538', 'outward_x': '-0.396346868', 'outward_z': '0.918100844', 'shell_width': '20.383999125', 'shell_depth': '8.589241381', 'ground_storey_height': '4.507458478', 'upper_storey_height': '3.661059250', 'storeys': '2', 'door_width': '2.768499881', 'door_height': '3.227853525', 'door_local_x': '0.000000000', 'door_local_z': '4.294620691', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=309
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
