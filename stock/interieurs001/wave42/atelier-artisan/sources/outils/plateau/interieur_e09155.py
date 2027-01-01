"""E09155 — Maison-atelier de montage des sacoches à semelle rigide ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E09155', 'entrance_id': '109155', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+11', 'plan_x': '-2373.570000000', 'plan_z': '3230.190000000', 'game_x': '460.429992676', 'game_y': '0.089999996', 'game_z': '3012.189941406', 'angle_rad': '-2.792526819', 'sx': '0.992777794', 'sy': '1.008624554', 'sz': '0.962931029', 'threshold_x': '462.116222687', 'threshold_z': '3007.557062378', 'outward_x': '0.342020128', 'outward_z': '-0.939692626', 'shell_width': '16.519822484', 'shell_depth': '9.860413732', 'ground_storey_height': '3.862023416', 'upper_storey_height': '3.136822362', 'storeys': '2', 'door_width': '2.243677813', 'door_height': '2.765648526', 'door_local_x': '0.000000000', 'door_local_z': '4.930206866', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=279
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
