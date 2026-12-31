"""E08300 — Tonnellerie des cercles ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E08300', 'entrance_id': '108300', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+11', 'plan_x': '-1975.090000000', 'plan_z': '3097.140000000', 'game_x': '858.909973145', 'game_y': '0.250000000', 'game_z': '2879.139892578', 'angle_rad': '-0.464432129', 'sx': '0.831666650', 'sy': '1.134766221', 'sz': '1.237931012', 'threshold_x': '861.748952026', 'threshold_z': '2884.806731567', 'outward_x': '0.447915154', 'outward_z': '0.894076068', 'shell_width': '13.838933061', 'shell_depth': '12.676413566', 'ground_storey_height': '4.240621368', 'upper_storey_height': '3.529122947', 'storeys': '3', 'door_width': '1.879566630', 'door_height': '3.111528978', 'door_local_x': '0.000000000', 'door_local_z': '6.338206783', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=264
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
