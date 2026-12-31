"""E07834 — Atelier des anneaux de pain aux graines ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E07834', 'entrance_id': '107834', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+13_+10', 'plan_x': '709.220000000', 'plan_z': '3011.580000000', 'game_x': '3543.219970703', 'game_y': '0.359999985', 'game_z': '2793.580078125', 'angle_rad': '-0.150272843', 'sx': '1.010000019', 'sy': '1.066830397', 'sz': '0.990517246', 'threshold_x': '3543.979206619', 'threshold_z': '2798.594372559', 'outward_x': '0.149707906', 'outward_z': '0.988730268', 'shell_width': '16.806400317', 'shell_depth': '10.142896597', 'ground_storey_height': '3.986745192', 'upper_storey_height': '3.317842534', 'storeys': '3', 'door_width': '2.282600043', 'door_height': '2.925248948', 'door_local_x': '0.000000000', 'door_local_z': '5.071448298', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=272
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
