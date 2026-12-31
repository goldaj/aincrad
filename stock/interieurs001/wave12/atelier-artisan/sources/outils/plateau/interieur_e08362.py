"""E08362 — Atelier des étuis pour outils à manche ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E08362', 'entrance_id': '108362', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+13_+11', 'plan_x': '653.610000000', 'plan_z': '3108.000000000', 'game_x': '3487.610107422', 'game_y': '0.239999995', 'game_z': '2890.000000000', 'angle_rad': '-0.169995072', 'sx': '1.160000018', 'sy': '1.059188008', 'sz': '1.068103503', 'threshold_x': '3488.535286636', 'threshold_z': '2895.389862061', 'outward_x': '0.169177492', 'outward_z': '0.985585601', 'shell_width': '19.302400292', 'shell_depth': '10.937379871', 'ground_storey_height': '3.803544138', 'upper_storey_height': '3.294074706', 'storeys': '3', 'door_width': '2.621600040', 'door_height': '2.904293519', 'door_local_x': '0.000000000', 'door_local_z': '5.468689935', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=262
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
