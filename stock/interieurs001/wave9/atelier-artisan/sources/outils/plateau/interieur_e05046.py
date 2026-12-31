"""E05046 — Atelier des rouleaux de cuisine tournés ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E05046', 'entrance_id': '105046', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+09', 'plan_x': '-1758.700000000', 'plan_z': '2541.400000000', 'game_x': '1075.300048828', 'game_y': '0.939999998', 'game_z': '2323.399902344', 'angle_rad': '0.693419317', 'sx': '1.251666636', 'sy': '0.995870948', 'sz': '1.162931015', 'threshold_x': '1071.494295044', 'threshold_z': '2327.979074402', 'outward_x': '-0.639170591', 'outward_z': '0.769064988', 'shell_width': '20.827732821', 'shell_depth': '11.908413598', 'ground_storey_height': '3.576172574', 'upper_storey_height': '3.097158648', 'storeys': '3', 'door_width': '2.828766597', 'door_height': '2.730678139', 'door_local_x': '0.000000000', 'door_local_z': '5.954206799', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=2
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
