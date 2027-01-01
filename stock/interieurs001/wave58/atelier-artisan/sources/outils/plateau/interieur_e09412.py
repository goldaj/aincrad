"""E09412 — Maison-atelier de boîtes à laine et deux aiguilles courtes ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E09412', 'entrance_id': '109412', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+11', 'plan_x': '-1330.020000000', 'plan_z': '3265.910000000', 'game_x': '1503.979980469', 'game_y': '0.039999999', 'game_z': '3047.909912109', 'angle_rad': '-0.242251689', 'sx': '0.986666688', 'sy': '1.111946344', 'sz': '1.220689641', 'threshold_x': '1505.479271393', 'threshold_z': '3053.977346802', 'outward_x': '0.239889173', 'outward_z': '0.970800281', 'shell_width': '16.418133686', 'shell_depth': '12.499861923', 'ground_storey_height': '4.155343489', 'upper_storey_height': '3.458153131', 'storeys': '3', 'door_width': '2.229866715', 'door_height': '3.048956876', 'door_local_x': '0.000000000', 'door_local_z': '6.249930961', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=289
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
