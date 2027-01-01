"""E08902 — Maison-atelier des poignées de petites valises ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E08902', 'entrance_id': '108902', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+11', 'plan_x': '1916.400000000', 'plan_z': '3192.860000000', 'game_x': '4750.399902344', 'game_y': '0.130559996', 'game_z': '2974.860107422', 'angle_rad': '-2.667037617', 'sx': '0.707222203', 'sy': '1.005807519', 'sz': '1.132758657', 'threshold_x': '4753.050043945', 'threshold_z': '2969.701275024', 'outward_x': '0.456942699', 'outward_z': '-0.889496132', 'shell_width': '11.768177461', 'shell_depth': '11.599448644', 'ground_storey_height': '3.758702698', 'upper_storey_height': '3.128061384', 'storeys': '3', 'door_width': '1.598322179', 'door_height': '2.757924217', 'door_local_x': '0.000000000', 'door_local_z': '5.799724322', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=328
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
