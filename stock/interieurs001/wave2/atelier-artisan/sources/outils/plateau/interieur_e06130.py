"""E06130 — Filatures des vallons ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E06130', 'entrance_id': '106130', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+09', 'plan_x': '1980.070000000', 'plan_z': '2715.830000000', 'game_x': '4814.069824219', 'game_y': '0.719999969', 'game_z': '2497.830078125', 'angle_rad': '0.287979308', 'sx': '1.092777812', 'sy': '1.082813978', 'sz': '0.916379306', 'threshold_x': '4812.737263336', 'threshold_z': '2502.328728027', 'outward_x': '-0.284015327', 'outward_z': '0.958819740', 'shell_width': '18.183822786', 'shell_depth': '9.383724090', 'ground_storey_height': '3.888384996', 'upper_storey_height': '3.367551472', 'storeys': '3', 'door_width': '2.469677854', 'door_height': '2.969075928', 'door_local_x': '0.000000000', 'door_local_z': '4.691862045', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=85
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
