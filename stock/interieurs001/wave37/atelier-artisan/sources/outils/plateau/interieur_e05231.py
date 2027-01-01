"""E05231 — Maison-atelier de tournage de supports de petits bols à deux niveaux ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E05231', 'entrance_id': '105231', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+12_+09', 'plan_x': '397.650000000', 'plan_z': '2570.660000000', 'game_x': '3231.649902344', 'game_y': '0.909359992', 'game_z': '2352.659912109', 'angle_rad': '0.676140549', 'sx': '1.156111089', 'sy': '1.061915874', 'sz': '0.923275880', 'threshold_x': '3228.691697693', 'threshold_z': '2356.347077026', 'outward_x': '-0.625787344', 'outward_z': '0.779993718', 'shell_width': '19.237688517', 'shell_depth': '9.454345008', 'ground_storey_height': '3.813339905', 'upper_storey_height': '3.302558370', 'storeys': '3', 'door_width': '2.612811061', 'door_height': '2.911773328', 'door_local_x': '0.000000000', 'door_local_z': '4.727172504', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=101
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
