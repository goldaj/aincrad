"""E06645 — Maison-atelier de montage des petits registres à deux marque-pages ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E06645', 'entrance_id': '106645', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+10', 'plan_x': '1513.260000000', 'plan_z': '2802.280000000', 'game_x': '4347.259765625', 'game_y': '0.620000005', 'game_z': '2584.280029297', 'angle_rad': '2.837730819', 'sx': '1.316111057', 'sy': '1.035373688', 'sz': '0.960344850', 'threshold_x': '4345.788573456', 'threshold_z': '2579.588319092', 'outward_x': '-0.299207346', 'outward_z': '-0.954188118', 'shell_width': '21.900087991', 'shell_depth': '9.833931268', 'ground_storey_height': '3.869191471', 'upper_storey_height': '3.220012169', 'storeys': '3', 'door_width': '2.974410989', 'door_height': '2.838994652', 'door_local_x': '0.000000000', 'door_local_z': '4.916965634', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=181
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
