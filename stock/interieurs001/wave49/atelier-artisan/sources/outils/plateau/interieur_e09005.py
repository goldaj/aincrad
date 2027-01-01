"""E09005 — Maison-atelier de montage des boîtes à laine et fil en compartiment ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E09005', 'entrance_id': '109005', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+20_+11', 'plan_x': '2318.970000000', 'plan_z': '3208.320000000', 'game_x': '5152.970214844', 'game_y': '0.109999999', 'game_z': '2990.320068359', 'angle_rad': '2.684141858', 'sx': '1.389999988', 'sy': '1.054837704', 'sz': '1.229310304', 'threshold_x': '5150.190361023', 'threshold_z': '2984.673147583', 'outward_x': '-0.441662446', 'outward_z': '-0.897181299', 'shell_width': '23.129599794', 'shell_depth': '12.588137514', 'ground_storey_height': '3.941928499', 'upper_storey_height': '3.280545259', 'storeys': '3', 'door_width': '3.141399972', 'door_height': '2.892364984', 'door_local_x': '0.000000000', 'door_local_z': '6.294068757', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=367
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
