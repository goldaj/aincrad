"""E09827 — Maison-atelier de plateaux à soucoupe et tasse haute ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E09827', 'entrance_id': '109827', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+12', 'plan_x': '1362.350000000', 'plan_z': '3326.820000000', 'game_x': '4196.350097656', 'game_y': '-0.035280000', 'game_z': '3108.820068359', 'angle_rad': '-2.766870454', 'sx': '0.819444454', 'sy': '1.046131968', 'sz': '0.998275864', 'threshold_x': '4198.220858307', 'threshold_z': '3104.063563538', 'outward_x': '0.366014020', 'outward_z': '-0.930609337', 'shell_width': '13.635555714', 'shell_depth': '10.222344845', 'ground_storey_height': '3.756659899', 'upper_storey_height': '3.253470422', 'storeys': '3', 'door_width': '1.851944466', 'door_height': '2.868493858', 'door_local_x': '0.000000000', 'door_local_z': '5.111172422', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=338
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
