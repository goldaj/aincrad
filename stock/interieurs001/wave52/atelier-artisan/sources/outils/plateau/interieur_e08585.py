"""E08585 — Maison-atelier de housses à couture double périphérique ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E08585', 'entrance_id': '108585', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+20_+11', 'plan_x': '2375.200000000', 'plan_z': '3144.500000000', 'game_x': '5209.200195312', 'game_y': '0.193999991', 'game_z': '2926.500000000', 'angle_rad': '0.579100276', 'sx': '0.730555536', 'sy': '1.117982745', 'sz': '1.068965499', 'threshold_x': '5206.204924011', 'threshold_z': '2931.080743408', 'outward_x': '-0.547271130', 'outward_z': '0.836955382', 'shell_width': '12.156444114', 'shell_depth': '10.946206711', 'ground_storey_height': '4.177901519', 'upper_storey_height': '3.476926337', 'storeys': '3', 'door_width': '1.651055511', 'door_height': '3.065508687', 'door_local_x': '0.000000000', 'door_local_z': '5.473103356', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=291
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
