"""E05326 — Maison-atelier de supports pour lampes à anneau oblique ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E05326', 'entrance_id': '105326', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+19_+09', 'plan_x': '2251.880000000', 'plan_z': '2585.830000000', 'game_x': '5085.879882812', 'game_y': '0.879999995', 'game_z': '2367.830078125', 'angle_rad': '0.207170582', 'sx': '0.934999971', 'sy': '1.098322749', 'sz': '1.263793115', 'threshold_x': '5084.548929138', 'threshold_z': '2374.162336426', 'outward_x': '-0.205691811', 'outward_z': '0.978616819', 'shell_width': '15.558399509', 'shell_depth': '12.941241497', 'ground_storey_height': '3.944076992', 'upper_storey_height': '3.415783750', 'storeys': '3', 'door_width': '2.113099933', 'door_height': '3.011600978', 'door_local_x': '0.000000000', 'door_local_z': '6.470620749', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=121
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
