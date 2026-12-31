"""E09645 — Cartes de jeu illustrées abstraites ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E09645', 'entrance_id': '109645', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+12', 'plan_x': '1289.810000000', 'plan_z': '3299.170000000', 'game_x': '4123.810058594', 'game_y': '0.000000000', 'game_z': '3081.169921875', 'angle_rad': '-2.847679212', 'sx': '1.286666715', 'sy': '1.058424711', 'sz': '1.051724089', 'threshold_x': '4125.370043488', 'threshold_z': '3076.016009521', 'outward_x': '0.289700057', 'outward_z': '-0.957117483', 'shell_width': '21.410134139', 'shell_depth': '10.769654668', 'ground_storey_height': '3.800803138', 'upper_storey_height': '3.291700852', 'storeys': '3', 'door_width': '2.907866776', 'door_height': '2.902200558', 'door_local_x': '0.000000000', 'door_local_z': '5.384827334', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=339
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
