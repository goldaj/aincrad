"""E08509 — Atelier des préparateurs de pains en couronne ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E08509', 'entrance_id': '108509', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+19_+11', 'plan_x': '2155.760000000', 'plan_z': '3132.900000000', 'game_x': '4989.759765625', 'game_y': '0.209999993', 'game_z': '2914.899902344', 'angle_rad': '-0.403345606', 'sx': '1.144999967', 'sy': '1.006844282', 'sz': '1.262931035', 'threshold_x': '4992.297736664', 'threshold_z': '2920.847215576', 'outward_x': '0.392497664', 'outward_z': '0.919753001', 'shell_width': '19.052799448', 'shell_depth': '12.932413801', 'ground_storey_height': '4.058589301', 'upper_storey_height': '3.131285717', 'storeys': '2', 'door_width': '2.587699925', 'door_height': '2.760767022', 'door_local_x': '0.000000000', 'door_local_z': '6.466206900', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=268
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
