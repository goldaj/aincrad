"""E05611 — Maison-atelier de poignées tournées à bouton et trois anneaux ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E05611', 'entrance_id': '105611', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+09', 'plan_x': '1926.190000000', 'plan_z': '2630.930000000', 'game_x': '4760.189941406', 'game_y': '0.829999983', 'game_z': '2412.929931641', 'angle_rad': '0.242949836', 'sx': '1.146666707', 'sy': '1.030659676', 'sz': '1.206896570', 'threshold_x': '4758.703404083', 'threshold_z': '2418.927771606', 'outward_x': '-0.240566876', 'outward_z': '0.970632566', 'shell_width': '19.080534007', 'shell_depth': '12.358620873', 'ground_storey_height': '3.701098895', 'upper_storey_height': '3.205351591', 'storeys': '3', 'door_width': '2.591466758', 'door_height': '2.826068830', 'door_local_x': '0.000000000', 'door_local_z': '6.179310436', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=104
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
