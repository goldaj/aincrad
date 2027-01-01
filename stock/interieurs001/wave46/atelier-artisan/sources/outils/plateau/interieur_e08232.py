"""E08232 — Maison-atelier de préparation des petits pains à quatre graines ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E08232', 'entrance_id': '108232', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+11', 'plan_x': '-1988.670000000', 'plan_z': '3084.240000000', 'game_x': '845.330017090', 'game_y': '0.265039980', 'game_z': '2866.239990234', 'angle_rad': '2.666339499', 'sx': '0.856111096', 'sy': '1.073434353', 'sz': '1.037931026', 'threshold_x': '842.898429718', 'threshold_z': '2861.514720154', 'outward_x': '-0.457563561', 'outward_z': '-0.889176916', 'shell_width': '14.245688639', 'shell_depth': '10.628413707', 'ground_storey_height': '4.110180137', 'upper_storey_height': '3.338380837', 'storeys': '2', 'door_width': '1.934811077', 'door_height': '2.943356996', 'door_local_x': '0.000000000', 'door_local_z': '5.314206853', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=282
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
