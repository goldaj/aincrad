"""E09054 — Maison-atelier de pochettes à double passant transversal ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E09054', 'entrance_id': '109054', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+11', 'plan_x': '-1638.470000000', 'plan_z': '3215.350000000', 'game_x': '1195.530029297', 'game_y': '0.100599997', 'game_z': '2997.350097656', 'angle_rad': '-2.972993837', 'sx': '1.201666615', 'sy': '1.054813981', 'sz': '0.828448277', 'threshold_x': '1196.241784058', 'threshold_z': '2993.168585510', 'outward_x': '0.167801198', 'outward_z': '-0.985820855', 'shell_width': '19.995732475', 'shell_depth': '8.483310360', 'ground_storey_height': '4.038882733', 'upper_storey_height': '3.280471481', 'storeys': '2', 'door_width': '2.715766550', 'door_height': '2.892299936', 'door_local_x': '0.000000000', 'door_local_z': '4.241655180', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=275
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
