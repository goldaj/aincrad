"""E08387 — Maison-atelier de broches à trois perles et feuille centrale ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E08387', 'entrance_id': '108387', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+11', 'plan_x': '2070.780000000', 'plan_z': '3112.440000000', 'game_x': '4904.779785156', 'game_y': '0.232239991', 'game_z': '2894.439941406', 'angle_rad': '2.697755404', 'sx': '0.912222208', 'sy': '1.063686848', 'sz': '0.891379305', 'threshold_x': '4902.820025940', 'threshold_z': '2890.318269348', 'outward_x': '-0.429408079', 'outward_z': '-0.903110570', 'shell_width': '15.179377549', 'shell_depth': '9.127724084', 'ground_storey_height': '3.819699470', 'upper_storey_height': '3.308066096', 'storeys': '3', 'door_width': '2.061622191', 'door_height': '2.916629336', 'door_local_x': '0.000000000', 'door_local_z': '4.563862042', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=309
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
