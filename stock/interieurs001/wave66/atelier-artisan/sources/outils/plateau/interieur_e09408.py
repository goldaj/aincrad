"""E09408 — Maison-atelier de figurines de petits lapins assis ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E09408', 'entrance_id': '109408', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+11', 'plan_x': '-667.920000000', 'plan_z': '3265.610000000', 'game_x': '2166.080078125', 'game_y': '0.039999999', 'game_z': '3047.610107422', 'angle_rad': '0.420275262', 'sx': '1.404444453', 'sy': '0.998706222', 'sz': '0.918965536', 'threshold_x': '2164.160340424', 'threshold_z': '3051.905757141', 'outward_x': '-0.408011776', 'outward_z': '0.912976665', 'shell_width': '23.369955700', 'shell_depth': '9.410207086', 'ground_storey_height': '3.732165150', 'upper_storey_height': '3.105976349', 'storeys': '3', 'door_width': '3.174044464', 'door_height': '2.738452460', 'door_local_x': '0.000000000', 'door_local_z': '4.705103543', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=349
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
