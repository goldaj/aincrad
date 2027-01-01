"""E09422 — Maison-atelier de montage des boîtes à laine et aiguilles ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E09422', 'entrance_id': '109422', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+17_+11', 'plan_x': '1637.390000000', 'plan_z': '3268.070000000', 'game_x': '4471.390136719', 'game_y': '0.039999999', 'game_z': '3050.070068359', 'angle_rad': '0.489913917', 'sx': '0.843888901', 'sy': '1.135206461', 'sz': '1.103448276', 'threshold_x': '4468.731691895', 'threshold_z': '3055.055173645', 'outward_x': '-0.470549933', 'outward_z': '0.882373368', 'shell_width': '14.042311307', 'shell_depth': '11.299310349', 'ground_storey_height': '4.076526401', 'upper_storey_height': '3.530492094', 'storeys': '3', 'door_width': '1.907188915', 'door_height': '3.112736116', 'door_local_x': '0.000000000', 'door_local_z': '5.649655175', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=299
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
