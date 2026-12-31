"""E08082 — Atelier des pots suspendus ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E08082', 'entrance_id': '108082', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+11', 'plan_x': '-1997.390000000', 'plan_z': '3059.270000000', 'game_x': '836.609985352', 'game_y': '0.299999982', 'game_z': '2841.270019531', 'angle_rad': '-0.003490658', 'sx': '1.422777738', 'sy': '1.015080929', 'sz': '0.956896532', 'threshold_x': '836.627087137', 'threshold_z': '2846.169299927', 'outward_x': '0.003490651', 'outward_z': '0.999993908', 'shell_width': '23.675021556', 'shell_depth': '9.798620488', 'ground_storey_height': '3.645155615', 'upper_storey_height': '3.156901689', 'storeys': '3', 'door_width': '3.215477687', 'door_height': '2.783351907', 'door_local_x': '0.000000000', 'door_local_z': '4.899310244', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=196
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
