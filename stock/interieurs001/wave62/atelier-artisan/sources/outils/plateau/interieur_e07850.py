"""E07850 — Maison-atelier de jardinières à casiers en deux diagonales ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E07850', 'entrance_id': '107850', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+10', 'plan_x': '-1663.700000000', 'plan_z': '3015.080000000', 'game_x': '1170.300048828', 'game_y': '0.351679981', 'game_z': '2797.080078125', 'angle_rad': '0.688706893', 'sx': '1.389444465', 'sy': '1.117891788', 'sz': '0.847413781', 'threshold_x': '1167.542597046', 'threshold_z': '2800.429896851', 'outward_x': '-0.635539347', 'outward_z': '0.772068481', 'shell_width': '23.120355890', 'shell_depth': '8.677517116', 'ground_storey_height': '4.014349412', 'upper_storey_height': '3.476643462', 'storeys': '3', 'door_width': '3.140144490', 'door_height': '3.065259284', 'door_local_x': '0.000000000', 'door_local_z': '4.338758558', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=255
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
