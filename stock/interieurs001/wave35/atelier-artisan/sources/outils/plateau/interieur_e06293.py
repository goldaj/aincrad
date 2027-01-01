"""E06293 — Maison-atelier de glaçage de vases à col court renflé ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E06293', 'entrance_id': '106293', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+09', 'plan_x': '-612.170000000', 'plan_z': '2743.590000000', 'game_x': '2221.830078125', 'game_y': '0.687640011', 'game_z': '2525.590087891', 'angle_rad': '-2.717303099', 'sx': '0.691111083', 'sy': '1.041591644', 'sz': '1.084482742', 'threshold_x': '2224.115916138', 'threshold_z': '2520.529873047', 'outward_x': '0.411673434', 'outward_z': '-0.911331435', 'shell_width': '11.500088417', 'shell_depth': '11.105103275', 'ground_storey_height': '4.198655918', 'upper_storey_height': '3.239350014', 'storeys': '2', 'door_width': '1.561911047', 'door_height': '2.856044289', 'door_local_x': '0.000000000', 'door_local_z': '5.552551637', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=151
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
