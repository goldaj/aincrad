"""E05828 — Maison-atelier de montage de lanternes de table ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E05828', 'entrance_id': '105828', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+09', 'plan_x': '-1841.840000000', 'plan_z': '2666.620000000', 'game_x': '992.159973145', 'game_y': '0.779999971', 'game_z': '2448.620117188', 'angle_rad': '0.660258076', 'sx': '1.356111099', 'sy': '1.024748683', 'sz': '0.851724146', 'threshold_x': '989.485387268', 'threshold_z': '2452.064447021', 'outward_x': '-0.613320710', 'outward_z': '0.789833975', 'shell_width': '22.565688687', 'shell_depth': '8.721655259', 'ground_storey_height': '3.679872521', 'upper_storey_height': '3.186968404', 'storeys': '3', 'door_width': '3.064811084', 'door_height': '2.809860889', 'door_local_x': '0.000000000', 'door_local_z': '4.360827630', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=52
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
