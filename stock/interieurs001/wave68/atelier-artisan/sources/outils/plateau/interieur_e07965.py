"""E07965 — Maison-atelier de pots à feuilles rondes sur deux tiges ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E07965', 'entrance_id': '107965', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+11', 'plan_x': '-1702.720000000', 'plan_z': '3035.590000000', 'game_x': '1131.280029297', 'game_y': '0.319999993', 'game_z': '2817.590087891', 'angle_rad': '-2.548529767', 'sx': '1.388333355', 'sy': '1.027927160', 'sz': '0.834482772', 'threshold_x': '1133.667973328', 'threshold_z': '2814.047148132', 'outward_x': '0.558903486', 'outward_z': '-0.829232713', 'shell_width': '23.101867029', 'shell_depth': '8.545103586', 'ground_storey_height': '3.841363798', 'upper_storey_height': '3.196853468', 'storeys': '3', 'door_width': '3.137633383', 'door_height': '2.818576273', 'door_local_x': '0.000000000', 'door_local_z': '4.272551793', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=187
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
