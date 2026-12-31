"""E08394 — Atelier des jardinières à pieds ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E08394', 'entrance_id': '108394', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+12_+11', 'plan_x': '330.350000000', 'plan_z': '3112.910000000', 'game_x': '3164.350097656', 'game_y': '0.230359986', 'game_z': '2894.909912109', 'angle_rad': '-2.882585775', 'sx': '1.143333286', 'sy': '1.031476378', 'sz': '0.960344837', 'threshold_x': '3165.609434128', 'threshold_z': '2890.156952820', 'outward_x': '0.256120683', 'outward_z': '-0.966644814', 'shell_width': '19.025065878', 'shell_depth': '9.833931128', 'ground_storey_height': '3.949523053', 'upper_storey_height': '3.207891537', 'storeys': '2', 'door_width': '2.583933226', 'door_height': '2.828308230', 'door_local_x': '0.000000000', 'door_local_z': '4.916965564', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=239
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
