"""E05038 — Atelier des tourneurs de bobines à gorge ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E05038', 'entrance_id': '105038', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+12_+09', 'plan_x': '437.040000000', 'plan_z': '2540.840000000', 'game_x': '3271.040039062', 'game_y': '0.939999998', 'game_z': '2322.840087891', 'angle_rad': '0.678234953', 'sx': '1.145555524', 'sy': '1.026411772', 'sz': '1.003448286', 'threshold_x': '3267.816573486', 'threshold_z': '2326.840684204', 'outward_x': '-0.627419593', 'outward_z': '0.778681356', 'shell_width': '19.062043912', 'shell_depth': '10.275310445', 'ground_storey_height': '3.835700791', 'upper_storey_height': '3.192140610', 'storeys': '3', 'door_width': '2.588955483', 'door_height': '2.814421078', 'door_local_x': '0.000000000', 'door_local_z': '5.137655222', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=102
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
