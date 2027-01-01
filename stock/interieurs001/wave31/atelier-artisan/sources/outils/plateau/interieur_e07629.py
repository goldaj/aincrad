"""E07629 — Maison-atelier de montage des supports de pots à arceau incliné ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E07629', 'entrance_id': '107629', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+10', 'plan_x': '930.980000000', 'plan_z': '2972.130000000', 'game_x': '3764.979980469', 'game_y': '0.409999996', 'game_z': '2754.129882812', 'angle_rad': '2.997428459', 'sx': '0.755555564', 'sy': '1.060785055', 'sz': '0.828448251', 'threshold_x': '3764.370601616', 'threshold_z': '2749.932229309', 'outward_x': '-0.143665345', 'outward_z': '-0.989626328', 'shell_width': '12.572444591', 'shell_depth': '8.483310090', 'ground_storey_height': '3.964153751', 'upper_storey_height': '3.299041522', 'storeys': '3', 'door_width': '1.707555575', 'door_height': '2.908672621', 'door_local_x': '0.000000000', 'door_local_z': '4.241655045', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=228
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
