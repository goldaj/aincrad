"""E08801 — Maison-atelier de présentation des petits bols de trois fruits ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E08801', 'entrance_id': '108801', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+11', 'plan_x': '1331.370000000', 'plan_z': '3177.160000000', 'game_x': '4165.370117188', 'game_y': '0.149999991', 'game_z': '2959.159912109', 'angle_rad': '2.949082827', 'sx': '0.862777759', 'sy': '1.037439227', 'sz': '1.133620696', 'threshold_x': '4164.259652405', 'threshold_z': '2953.462993164', 'outward_x': '-0.191322958', 'outward_z': '-0.981527140', 'shell_width': '14.356621904', 'shell_depth': '11.608275928', 'ground_storey_height': '3.972354801', 'upper_storey_height': '3.226435996', 'storeys': '2', 'door_width': '1.949877735', 'door_height': '2.844658361', 'door_local_x': '0.000000000', 'door_local_z': '5.804137964', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=291
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
