"""E05577 — Maison-atelier de supports pour anneau à tige courbe ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E05577', 'entrance_id': '105577', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+09_+09', 'plan_x': '-484.950000000', 'plan_z': '2625.400000000', 'game_x': '2349.050048828', 'game_y': '0.830399990', 'game_z': '2407.399902344', 'angle_rad': '0.637743297', 'sx': '0.960555537', 'sy': '1.068009257', 'sz': '0.913793106', 'threshold_x': '2346.264473572', 'threshold_z': '2411.158899841', 'outward_x': '-0.595383830', 'outward_z': '0.803441407', 'shell_width': '15.983644143', 'shell_depth': '9.357241409', 'ground_storey_height': '3.991150595', 'upper_storey_height': '3.321508790', 'storeys': '3', 'door_width': '2.170855515', 'door_height': '2.928481384', 'door_local_x': '0.000000000', 'door_local_z': '4.678620704', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=81
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
