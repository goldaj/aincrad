"""E05449 — Maison-atelier de supports pour lampes à deux tiges ouvertes ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E05449', 'entrance_id': '105449', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+09', 'plan_x': '-2226.100000000', 'plan_z': '2605.720000000', 'game_x': '607.900024414', 'game_y': '0.859999955', 'game_z': '2387.719970703', 'angle_rad': '-2.774026336', 'sx': '1.360555605', 'sy': '1.011756539', 'sz': '1.049999971', 'threshold_x': '609.831865234', 'threshold_z': '2382.703062744', 'outward_x': '0.359345375', 'outward_z': '-0.933204641', 'shell_width': '22.639645265', 'shell_depth': '10.751999707', 'ground_storey_height': '3.633217733', 'upper_storey_height': '3.146562837', 'storeys': '3', 'door_width': '3.074855667', 'door_height': '2.774236431', 'door_local_x': '0.000000000', 'door_local_z': '5.375999853', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=50
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
