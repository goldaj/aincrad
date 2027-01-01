"""E09839 — Atelier des coffrets pour soins quotidiens ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E09839', 'entrance_id': '109839', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+12', 'plan_x': '1944.270000000', 'plan_z': '3328.900000000', 'game_x': '4778.270019531', 'game_y': '-0.039999999', 'game_z': '3110.899902344', 'angle_rad': '0.479616470', 'sx': '1.082777783', 'sy': '1.030116677', 'sz': '0.967241367', 'threshold_x': '4775.984846497', 'threshold_z': '3115.293422546', 'outward_x': '-0.461438952', 'outward_z': '0.887171964', 'shell_width': '18.017422301', 'shell_depth': '9.904551594', 'ground_storey_height': '3.944316757', 'upper_storey_height': '3.203662866', 'storeys': '2', 'door_width': '2.447077788', 'door_height': '2.824579929', 'door_local_x': '0.000000000', 'door_local_z': '4.952275797', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=350
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
