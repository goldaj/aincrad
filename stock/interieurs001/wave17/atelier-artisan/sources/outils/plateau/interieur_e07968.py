"""E07968 — Atelier des contenants de fleurs à deux niveaux ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E07968', 'entrance_id': '107968', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+11', 'plan_x': '-854.960000000', 'plan_z': '3036.090000000', 'game_x': '1979.040039062', 'game_y': '0.319999993', 'game_z': '2818.090087891', 'angle_rad': '-0.099832831', 'sx': '1.051111107', 'sy': '1.072344899', 'sz': '1.262931035', 'threshold_x': '1979.684507065', 'threshold_z': '2824.524098511', 'outward_x': '0.099667081', 'outward_z': '0.995020840', 'shell_width': '17.490488813', 'shell_depth': '12.932413799', 'ground_storey_height': '4.007352888', 'upper_storey_height': '3.334992636', 'storeys': '3', 'door_width': '2.375511101', 'door_height': '2.940369714', 'door_local_x': '0.000000000', 'door_local_z': '6.466206899', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=201
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
