"""E05589 — Jouets des lucioles ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E05589', 'entrance_id': '105589', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+09', 'plan_x': '2296.840000000', 'plan_z': '2627.810000000', 'game_x': '5130.839843750', 'game_y': '0.829999983', 'game_z': '2409.810058594', 'angle_rad': '0.273842153', 'sx': '0.656111121', 'sy': '1.023258567', 'sz': '1.175000031', 'threshold_x': '5129.212922363', 'threshold_z': '2415.601896362', 'outward_x': '-0.270432414', 'outward_z': '0.962738962', 'shell_width': '10.917689052', 'shell_depth': '12.032000322', 'ground_storey_height': '4.124755283', 'upper_storey_height': '3.182334143', 'storeys': '2', 'door_width': '1.482811133', 'door_height': '2.805774990', 'door_local_x': '0.000000000', 'door_local_z': '6.016000161', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=82
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
