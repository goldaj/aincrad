"""E07924 — Atelier des petits carnets de cuisine ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E07924', 'entrance_id': '107924', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+21_+10', 'plan_x': '2548.490000000', 'plan_z': '3028.430000000', 'game_x': '5382.490234375', 'game_y': '0.329999983', 'game_z': '2810.429931641', 'angle_rad': '0.614704952', 'sx': '1.050000005', 'sy': '1.121993780', 'sz': '1.141379289', 'threshold_x': '5379.119976807', 'threshold_z': '2815.204037476', 'outward_x': '-0.576717510', 'outward_z': '0.816943642', 'shell_width': '17.472000084', 'shell_depth': '11.687723919', 'ground_storey_height': '4.029079664', 'upper_storey_height': '3.489400656', 'storeys': '3', 'door_width': '2.373000011', 'door_height': '3.076506945', 'door_local_x': '0.000000000', 'door_local_z': '5.843861959', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=221
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
