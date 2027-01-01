"""E07185 — Maison-atelier de cadres à tissage à deux bandes obliques ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E07185', 'entrance_id': '107185', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+10', 'plan_x': '-345.530000000', 'plan_z': '2896.150000000', 'game_x': '2488.469970703', 'game_y': '0.500000000', 'game_z': '2678.149902344', 'angle_rad': '0.383448853', 'sx': '0.911666665', 'sy': '1.049824953', 'sz': '1.216379297', 'threshold_x': '2486.139996338', 'threshold_z': '2683.925496216', 'outward_x': '-0.374121085', 'outward_z': '0.927379865', 'shell_width': '15.170133310', 'shell_depth': '12.455724004', 'ground_storey_height': '3.769921407', 'upper_storey_height': '3.264955604', 'storeys': '3', 'door_width': '2.060366663', 'door_height': '2.878620021', 'door_local_x': '0.000000000', 'door_local_z': '6.227862002', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=117
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
