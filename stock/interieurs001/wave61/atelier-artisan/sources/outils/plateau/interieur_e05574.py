"""E05574 — Maison-atelier de chandeliers à deux branches obliques ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E05574', 'entrance_id': '105574', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+09', 'plan_x': '-875.610000000', 'plan_z': '2624.870000000', 'game_x': '1958.390014648', 'game_y': '0.832520008', 'game_z': '2406.870117188', 'angle_rad': '-2.743133985', 'sx': '0.921111133', 'sy': '1.024167418', 'sz': '0.901724142', 'threshold_x': '1960.181335602', 'threshold_z': '2402.614971313', 'outward_x': '0.387998220', 'outward_z': '-0.921660122', 'shell_width': '15.327289248', 'shell_depth': '9.233655217', 'ground_storey_height': '3.677785200', 'upper_storey_height': '3.185160671', 'storeys': '3', 'door_width': '2.081711160', 'door_height': '2.808267061', 'door_local_x': '0.000000000', 'door_local_z': '4.616827609', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=100
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
