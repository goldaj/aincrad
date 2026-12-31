"""E07738 — Plats et assiettes de fête ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E07738', 'entrance_id': '107738', 'model': 'Rue3', 'bank': 'ville', 'role_hint': 'Poterie', 'roof': 'pale', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+10', 'plan_x': '2431.420000000', 'plan_z': '2994.420000000', 'game_x': '5265.419921875', 'game_y': '0.374320000', 'game_z': '2776.419921875', 'angle_rad': '-2.492155635', 'sx': '0.903888891', 'sy': '1.039882421', 'sz': '0.933620676', 'threshold_x': '5268.310653381', 'threshold_z': '2772.612903442', 'outward_x': '0.604738130', 'outward_z': '-0.796424381', 'shell_width': '15.040711146', 'shell_depth': '9.560275726', 'ground_storey_height': '4.008746735', 'upper_storey_height': '3.234034331', 'storeys': '3', 'door_width': '1.679425559', 'door_height': '2.775446183', 'door_local_x': '0.000000000', 'door_local_z': '4.780137863', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=306
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
