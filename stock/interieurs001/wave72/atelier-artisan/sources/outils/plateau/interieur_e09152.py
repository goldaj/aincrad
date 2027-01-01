"""E09152 — Maison-atelier de figurines de petits chats assis ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E09152', 'entrance_id': '109152', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+11', 'plan_x': '-1392.990000000', 'plan_z': '3229.530000000', 'game_x': '1441.010009766', 'game_y': '0.089999996', 'game_z': '3011.530029297', 'angle_rad': '-0.302814623', 'sx': '1.056111100', 'sy': '1.073215842', 'sz': '1.153448235', 'threshold_x': '1442.771123047', 'threshold_z': '3017.166982422', 'outward_x': '0.298207945', 'outward_z': '0.954500928', 'shell_width': '17.573688701', 'shell_depth': '11.811309923', 'ground_storey_height': '4.010607602', 'upper_storey_height': '3.337701269', 'storeys': '3', 'door_width': '2.386811086', 'door_height': '2.942757839', 'door_local_x': '0.000000000', 'door_local_z': '5.905654961', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=287
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
