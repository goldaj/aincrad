"""E08533 — Atelier des petites corbeilles de pain ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E08533', 'entrance_id': '108533', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+05_+11', 'plan_x': '-1382.170000000', 'plan_z': '3136.200000000', 'game_x': '1451.829956055', 'game_y': '0.199999988', 'game_z': '2918.199951172', 'angle_rad': '2.801078918', 'sx': '1.203888936', 'sy': '1.066172004', 'sz': '1.165517293', 'threshold_x': '1449.836999207', 'threshold_z': '2912.575134277', 'outward_x': '-0.333971375', 'outward_z': '-0.942583217', 'shell_width': '20.032711888', 'shell_depth': '11.934897083', 'ground_storey_height': '3.984284778', 'upper_storey_height': '3.315794932', 'storeys': '3', 'door_width': '2.720788994', 'door_height': '2.923443634', 'door_local_x': '0.000000000', 'door_local_z': '5.967448542', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=314
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
