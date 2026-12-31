"""E09965 — Atelier des petits plateaux de chevet à tiroir ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E09965', 'entrance_id': '109965', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+12', 'plan_x': '1962.170000000', 'plan_z': '3349.480000000', 'game_x': '4796.169921875', 'game_y': '-0.059999999', 'game_z': '3131.479980469', 'angle_rad': '2.626720519', 'sx': '0.937222207', 'sy': '0.991600335', 'sz': '0.961206903', 'threshold_x': '4793.746518707', 'threshold_z': '3127.196629944', 'outward_x': '-0.492423565', 'outward_z': '-0.870355693', 'shell_width': '15.595377530', 'shell_depth': '9.842758685', 'ground_storey_height': '3.705610451', 'upper_storey_height': '3.083877041', 'storeys': '3', 'door_width': '2.118122189', 'door_height': '2.718968118', 'door_local_x': '0.000000000', 'door_local_z': '4.921379342', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=390
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
