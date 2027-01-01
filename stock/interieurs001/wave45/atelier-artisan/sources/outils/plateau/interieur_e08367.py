"""E08367 — Maison-atelier de fabrication des petits treillages en arc ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E08367', 'entrance_id': '108367', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+04_+11', 'plan_x': '-1620.070000000', 'plan_z': '3108.420000000', 'game_x': '1213.930053711', 'game_y': '0.239999995', 'game_z': '2890.419921875', 'angle_rad': '-3.000046449', 'sx': '0.735555557', 'sy': '1.111258984', 'sz': '1.048275840', 'threshold_x': '1214.687222290', 'threshold_z': '2885.106426392', 'outward_x': '0.141074024', 'outward_z': '-0.989999050', 'shell_width': '12.239644472', 'shell_depth': '10.734344602', 'ground_storey_height': '3.990531010', 'upper_storey_height': '3.456015439', 'storeys': '3', 'door_width': '1.662355559', 'door_height': '3.047072133', 'door_local_x': '0.000000000', 'door_local_z': '5.367172301', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=212
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
