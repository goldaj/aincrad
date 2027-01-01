"""E05689 — Maison-atelier de supports de petites bassines à trois pieds ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E05689', 'entrance_id': '105689', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+12_+09', 'plan_x': '491.290000000', 'plan_z': '2644.980000000', 'game_x': '3325.290039062', 'game_y': '0.812080026', 'game_z': '2426.979980469', 'angle_rad': '-2.444682687', 'sx': '1.225555515', 'sy': '0.954526365', 'sz': '0.966379306', 'threshold_x': '3328.465830383', 'threshold_z': '2423.185815430', 'outward_x': '0.641851228', 'outward_z': '-0.766829187', 'shell_width': '20.393243778', 'shell_depth': '9.895724098', 'ground_storey_height': '3.567065025', 'upper_storey_height': '2.968576995', 'storeys': '3', 'door_width': '2.769755465', 'door_height': '2.617311292', 'door_local_x': '0.000000000', 'door_local_z': '4.947862049', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=96
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
