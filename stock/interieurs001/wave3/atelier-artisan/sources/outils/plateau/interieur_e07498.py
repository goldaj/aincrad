"""E07498 — Coupes émaillées du jardin ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E07498', 'entrance_id': '107498', 'model': 'Rue3', 'bank': 'ville', 'role_hint': 'Poterie', 'roof': 'pale', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+10', 'plan_x': '2343.230000000', 'plan_z': '2947.870000000', 'game_x': '5177.229980469', 'game_y': '0.430519968', 'game_z': '2729.870117188', 'angle_rad': '0.282568810', 'sx': '1.132777795', 'sy': '0.956119061', 'sz': '0.935344805', 'threshold_x': '5175.894704285', 'threshold_z': '2734.469163513', 'outward_x': '-0.278823502', 'outward_z': '0.960342363', 'shell_width': '18.849422509', 'shell_depth': '9.577930798', 'ground_storey_height': '3.685838978', 'upper_storey_height': '2.973530278', 'storeys': '3', 'door_width': '2.104701143', 'door_height': '2.551881773', 'door_local_x': '0.000000000', 'door_local_z': '4.788965399', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=238
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
