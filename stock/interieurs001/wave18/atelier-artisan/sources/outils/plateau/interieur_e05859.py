"""E05859 — Atelier des montures de coupelles à anse ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E05859', 'entrance_id': '105859', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+09_+09', 'plan_x': '-490.300000000', 'plan_z': '2672.260000000', 'game_x': '2343.699951172', 'game_y': '0.779999971', 'game_z': '2454.260009766', 'angle_rad': '-2.539628591', 'sx': '1.123888898', 'sy': '0.966350317', 'sz': '1.018965509', 'threshold_x': '2346.654200745', 'threshold_z': '2449.959942627', 'outward_x': '0.566262394', 'outward_z': '-0.824225031', 'shell_width': '18.701511262', 'shell_depth': '10.434206809', 'ground_storey_height': '3.611251135', 'upper_storey_height': '3.005349486', 'storeys': '3', 'door_width': '2.539988909', 'door_height': '2.649732569', 'door_local_x': '0.000000000', 'door_local_z': '5.217103405', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=94
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
