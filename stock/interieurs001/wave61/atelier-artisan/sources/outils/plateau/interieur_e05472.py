"""E05472 — Maison-atelier de tournage de petites boules à collerette ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E05472', 'entrance_id': '105472', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+13_+09', 'plan_x': '687.670000000', 'plan_z': '2609.580000000', 'game_x': '3521.669921875', 'game_y': '0.859999955', 'game_z': '2391.580078125', 'angle_rad': '-2.460216109', 'sx': '0.916666658', 'sy': '1.023257613', 'sz': '1.243965527', 'threshold_x': '3525.681583252', 'threshold_z': '2386.633154602', 'outward_x': '0.629862791', 'outward_z': '-0.776706421', 'shell_width': '15.253333193', 'shell_depth': '12.738206992', 'ground_storey_height': '3.823913700', 'upper_storey_height': '3.182331177', 'storeys': '3', 'door_width': '2.071666648', 'door_height': '2.805772375', 'door_local_x': '0.000000000', 'door_local_z': '6.369103496', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=62
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
