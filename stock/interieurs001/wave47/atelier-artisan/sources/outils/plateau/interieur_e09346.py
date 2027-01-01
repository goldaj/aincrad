"""E09346 — Maison-atelier de montage des petites boîtes à pelote et navette ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E09346', 'entrance_id': '109346', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+01_+11', 'plan_x': '-2406.580000000', 'plan_z': '3257.800000000', 'game_x': '427.420013428', 'game_y': '0.049999997', 'game_z': '3039.800048828', 'angle_rad': '-2.841570537', 'sx': '1.269999953', 'sy': '1.010030627', 'sz': '1.185344791', 'threshold_x': '429.213643494', 'threshold_z': '3034.002184448', 'outward_x': '0.295541335', 'outward_z': '-0.955329953', 'shell_width': '21.132799213', 'shell_depth': '12.137930661', 'ground_storey_height': '3.774484454', 'upper_storey_height': '3.141195251', 'storeys': '3', 'door_width': '2.870199893', 'door_height': '2.769503980', 'door_local_x': '0.000000000', 'door_local_z': '6.068965330', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=320
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
