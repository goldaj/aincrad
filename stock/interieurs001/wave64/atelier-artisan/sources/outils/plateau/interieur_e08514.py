"""E08514 — Maison-atelier de pochettes à double pli en arc ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E08514', 'entrance_id': '108514', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+11', 'plan_x': '-1098.040000000', 'plan_z': '3133.820000000', 'game_x': '1735.959960938', 'game_y': '0.206719995', 'game_z': '2915.820068359', 'angle_rad': '-0.072605699', 'sx': '1.102222220', 'sy': '1.063609242', 'sz': '0.866379295', 'threshold_x': '1736.281746902', 'threshold_z': '2920.244243469', 'outward_x': '0.072541925', 'outward_z': '0.997365364', 'shell_width': '18.340977746', 'shell_depth': '8.871723984', 'ground_storey_height': '3.974707739', 'upper_storey_height': '3.307824744', 'storeys': '3', 'door_width': '2.491022218', 'door_height': '2.916416543', 'door_local_x': '0.000000000', 'door_local_z': '4.435861992', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=317
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
