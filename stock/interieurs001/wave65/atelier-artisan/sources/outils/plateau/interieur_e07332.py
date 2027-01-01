"""E07332 — Maison-atelier de paquets à corde latérale et trois cachets ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E07332', 'entrance_id': '107332', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+14_+10', 'plan_x': '817.230000000', 'plan_z': '2920.540000000', 'game_x': '3651.229980469', 'game_y': '0.469999999', 'game_z': '2702.540039062', 'angle_rad': '2.931978597', 'sx': '1.196111064', 'sy': '1.044345140', 'sz': '1.162931017', 'threshold_x': '3649.991014786', 'threshold_z': '2696.716162109', 'outward_x': '-0.208082420', 'outward_z': '-0.978111296', 'shell_width': '19.903288111', 'shell_depth': '11.908413619', 'ground_storey_height': '3.750243399', 'upper_storey_height': '3.247913387', 'storeys': '3', 'door_width': '2.703211005', 'door_height': '2.863594375', 'door_local_x': '0.000000000', 'door_local_z': '5.954206809', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=200
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
