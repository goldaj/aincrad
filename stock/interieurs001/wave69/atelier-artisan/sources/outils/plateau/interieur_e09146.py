"""E09146 — Maison-atelier de boîtes à laine et paire de navettes ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E09146', 'entrance_id': '109146', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+11', 'plan_x': '842.940000000', 'plan_z': '3228.770000000', 'game_x': '3676.939941406', 'game_y': '0.089999996', 'game_z': '3010.770019531', 'angle_rad': '-0.167726149', 'sx': '0.894444437', 'sy': '0.974524617', 'sz': '1.194827530', 'threshold_x': '3677.961204834', 'threshold_z': '3016.801688843', 'outward_x': '0.166940840', 'outward_z': '0.985966914', 'shell_width': '14.883555433', 'shell_depth': '12.235033906', 'ground_storey_height': '3.641798494', 'upper_storey_height': '3.030771559', 'storeys': '3', 'door_width': '2.021444428', 'door_height': '2.672146500', 'door_local_x': '0.000000000', 'door_local_z': '6.117516953', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=314
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
