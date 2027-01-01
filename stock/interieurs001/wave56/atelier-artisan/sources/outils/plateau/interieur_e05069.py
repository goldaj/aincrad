"""E05069 — Maison-atelier de tournage de petites coupes à pied conique ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E05069', 'entrance_id': '105069', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+09', 'plan_x': '-1100.370000000', 'plan_z': '2544.880000000', 'game_x': '1733.630004883', 'game_y': '0.932479978', 'game_z': '2326.879882812', 'angle_rad': '-0.691324942', 'sx': '0.793888905', 'sy': '1.036180496', 'sz': '0.893965502', 'threshold_x': '1736.548175964', 'threshold_z': '2330.406092224', 'outward_x': '0.637558479', 'outward_z': '0.770401964', 'shell_width': '13.210311387', 'shell_depth': '9.154206744', 'ground_storey_height': '3.967535120', 'upper_storey_height': '3.222521343', 'storeys': '2', 'door_width': '1.794188926', 'door_height': '2.841206921', 'door_local_x': '0.000000000', 'door_local_z': '4.577103372', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=47
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
