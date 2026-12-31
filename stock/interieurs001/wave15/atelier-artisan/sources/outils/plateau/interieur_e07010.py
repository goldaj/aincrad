"""E07010 — Atelier des coupes à mousses et cailloux ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E07010', 'entrance_id': '107010', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+20_+10', 'plan_x': '2343.680000000', 'plan_z': '2864.840000000', 'game_x': '5177.680175781', 'game_y': '0.539999962', 'game_z': '2646.840087891', 'angle_rad': '0.246964081', 'sx': '0.839444456', 'sy': '1.014610887', 'sz': '0.936206915', 'threshold_x': '5176.508380051', 'threshold_z': '2651.488031616', 'outward_x': '-0.244461284', 'outward_z': '0.969659054', 'shell_width': '13.968355747', 'shell_depth': '9.586758808', 'ground_storey_height': '3.643467694', 'upper_storey_height': '3.155439857', 'storeys': '3', 'door_width': '1.897144470', 'door_height': '2.782063051', 'door_local_x': '0.000000000', 'door_local_z': '4.793379404', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=191
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
