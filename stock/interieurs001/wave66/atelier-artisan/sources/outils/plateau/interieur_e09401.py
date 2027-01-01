"""E09401 — Maison-atelier de pochettes à boucle de trois perles ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E09401', 'entrance_id': '109401', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+11', 'plan_x': '-2448.600000000', 'plan_z': '3264.530000000', 'game_x': '385.399993896', 'game_y': '0.043879997', 'game_z': '3046.530029297', 'angle_rad': '-2.831796701', 'sx': '1.016111099', 'sy': '1.077598214', 'sz': '1.074137892', 'threshold_x': '387.076621399', 'threshold_z': '3041.292246704', 'outward_x': '0.304864309', 'outward_z': '-0.952395796', 'shell_width': '16.908088692', 'shell_depth': '10.999172018', 'ground_storey_height': '4.026984526', 'upper_storey_height': '3.351330446', 'storeys': '3', 'door_width': '2.296411084', 'door_height': '2.954774303', 'door_local_x': '0.000000000', 'door_local_z': '5.499586009', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=331
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
