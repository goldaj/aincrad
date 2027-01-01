"""E05511 — Maison-atelier de montage des petits bougeoirs ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E05511', 'entrance_id': '105511', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+09', 'plan_x': '1062.580000000', 'plan_z': '2615.350000000', 'game_x': '3896.580078125', 'game_y': '0.849999964', 'game_z': '2397.350097656', 'angle_rad': '-0.115366264', 'sx': '1.330000047', 'sy': '1.097387195', 'sz': '0.968965488', 'threshold_x': '3897.151153336', 'threshold_z': '2402.278222961', 'outward_x': '0.115110525', 'outward_z': '0.993352690', 'shell_width': '22.131200779', 'shell_depth': '9.922206593', 'ground_storey_height': '4.100935946', 'upper_storey_height': '3.412874175', 'storeys': '3', 'door_width': '3.005800106', 'door_height': '3.009035688', 'door_local_x': '0.000000000', 'door_local_z': '4.961103297', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=134
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
