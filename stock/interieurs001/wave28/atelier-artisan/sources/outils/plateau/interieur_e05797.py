"""E05797 — Maison-atelier de glaçage de vases étroits à deux niveaux ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E05797', 'entrance_id': '105797', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+17_+09', 'plan_x': '1612.790000000', 'plan_z': '2662.030000000', 'game_x': '4446.790039062', 'game_y': '0.789999962', 'game_z': '2444.030029297', 'angle_rad': '-2.846632002', 'sx': '1.144444391', 'sy': '1.011628628', 'sz': '1.167241345', 'threshold_x': '4448.527355499', 'threshold_z': '2438.311847534', 'outward_x': '0.290702202', 'outward_z': '-0.956813582', 'shell_width': '19.043554663', 'shell_depth': '11.952551372', 'ground_storey_height': '4.077874999', 'upper_storey_height': '3.146165032', 'storeys': '2', 'door_width': '2.586444323', 'door_height': '2.773885697', 'door_local_x': '0.000000000', 'door_local_z': '5.976275686', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=140
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
