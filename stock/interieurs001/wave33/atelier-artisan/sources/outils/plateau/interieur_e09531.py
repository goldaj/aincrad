"""E09531 — Maison-atelier de sculpture de petites chouettes aux ailes entrouvertes ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E09531', 'entrance_id': '109531', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+12_+11', 'plan_x': '336.660000000', 'plan_z': '3282.580000000', 'game_x': '3170.659912109', 'game_y': '0.020000000', 'game_z': '3064.580078125', 'angle_rad': '-3.102846343', 'sx': '1.204444433', 'sy': '1.100114822', 'sz': '0.983620691', 'threshold_x': '3170.854995041', 'threshold_z': '3059.547720032', 'outward_x': '0.038736616', 'outward_z': '-0.999249456', 'shell_width': '20.041955371', 'shell_depth': '10.072275876', 'ground_storey_height': '3.950512327', 'upper_storey_height': '3.421357098', 'storeys': '3', 'door_width': '2.722044419', 'door_height': '3.016514843', 'door_local_x': '0.000000000', 'door_local_z': '5.036137938', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=289
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
