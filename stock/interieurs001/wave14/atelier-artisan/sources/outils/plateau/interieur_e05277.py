"""E05277 — Atelier des ronds de table à deux niveaux ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E05277', 'entrance_id': '105277', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+11_+09', 'plan_x': '166.070000000', 'plan_z': '2577.750000000', 'game_x': '3000.070068359', 'game_y': '0.890999973', 'game_z': '2359.750000000', 'angle_rad': '-0.423940467', 'sx': '1.223888852', 'sy': '0.981514990', 'sz': '1.037068989', 'threshold_x': '3002.254279785', 'threshold_z': '2364.589744263', 'outward_x': '0.411355275', 'outward_z': '0.911475089', 'shell_width': '20.365510495', 'shell_depth': '10.619586448', 'ground_storey_height': '3.956486926', 'upper_storey_height': '3.052511620', 'storeys': '2', 'door_width': '2.765988805', 'door_height': '2.691314103', 'door_local_x': '0.000000000', 'door_local_z': '5.309793224', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=39
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
