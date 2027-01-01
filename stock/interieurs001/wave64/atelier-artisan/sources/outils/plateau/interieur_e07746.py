"""E07746 — Maison-atelier de pots à fleur à deux branches courtes ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E07746', 'entrance_id': '107746', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+17_+10', 'plan_x': '1610.850000000', 'plan_z': '2995.340000000', 'game_x': '4444.850097656', 'game_y': '0.370640010', 'game_z': '2777.340087891', 'angle_rad': '2.853089726', 'sx': '0.724444426', 'sy': '1.087849975', 'sz': '1.140517245', 'threshold_x': '4443.188673401', 'threshold_z': '2771.741978760', 'outward_x': '-0.284517344', 'outward_z': '-0.958670893', 'shell_width': '12.054755240', 'shell_depth': '11.678896591', 'ground_storey_height': '3.906469259', 'upper_storey_height': '3.383213421', 'storeys': '3', 'door_width': '1.637244402', 'door_height': '2.982884630', 'door_local_x': '0.000000000', 'door_local_z': '5.839448296', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=259
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
