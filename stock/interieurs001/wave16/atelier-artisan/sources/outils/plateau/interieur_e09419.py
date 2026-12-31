"""E09419 — Atelier des mosaïstes de rosaces à six feuilles ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E09419', 'entrance_id': '109419', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+01_+11', 'plan_x': '-2381.230000000', 'plan_z': '3267.340000000', 'game_x': '452.769989014', 'game_y': '0.039999999', 'game_z': '3049.340087891', 'angle_rad': '0.385717754', 'sx': '1.377777743', 'sy': '1.036722064', 'sz': '0.924999991', 'threshold_x': '450.988190918', 'threshold_z': '3053.728127441', 'outward_x': '-0.376224253', 'outward_z': '0.926528635', 'shell_width': '22.926221644', 'shell_depth': '9.471999906', 'ground_storey_height': '3.722868932', 'upper_storey_height': '3.224205619', 'storeys': '3', 'door_width': '3.113777699', 'door_height': '2.842691900', 'door_local_x': '0.000000000', 'door_local_z': '4.735999953', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=285
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
