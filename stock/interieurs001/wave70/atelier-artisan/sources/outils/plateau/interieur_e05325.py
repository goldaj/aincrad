"""E05325 — Maison-atelier de poignées tournées à collerette triple ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E05325', 'entrance_id': '105325', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+09', 'plan_x': '584.240000000', 'plan_z': '2585.780000000', 'game_x': '3418.239990234', 'game_y': '0.879999995', 'game_z': '2367.780029297', 'angle_rad': '-2.431941812', 'sx': '0.698888898', 'sy': '0.974927723', 'sz': '1.001724130', 'threshold_x': '3421.581775208', 'threshold_z': '2363.889355164', 'outward_x': '0.651568943', 'outward_z': '-0.758589423', 'shell_width': '11.629511257', 'shell_depth': '10.257655096', 'ground_storey_height': '3.643304902', 'upper_storey_height': '3.032025220', 'storeys': '3', 'door_width': '1.579488909', 'door_height': '2.673251818', 'door_local_x': '0.000000000', 'door_local_z': '5.128827548', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=109
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
