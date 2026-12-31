"""E06776 — Bougeoirs de terre cuite ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E06776', 'entrance_id': '106776', 'model': 'Rue3', 'bank': 'ville', 'role_hint': 'Poterie', 'roof': 'pale', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+12_+10', 'plan_x': '311.420000000', 'plan_z': '2823.150000000', 'game_x': '3145.419921875', 'game_y': '0.589999974', 'game_z': '2605.149902344', 'angle_rad': '2.699849836', 'sx': '0.728333339', 'sy': '0.967337489', 'sz': '0.918103438', 'threshold_x': '3143.410303497', 'threshold_z': '2600.900441589', 'outward_x': '-0.427515634', 'outward_z': '-0.904007955', 'shell_width': '12.119466761', 'shell_depth': '9.401379202', 'ground_storey_height': '3.729086021', 'upper_storey_height': '3.008419591', 'storeys': '3', 'door_width': '1.353243344', 'door_height': '2.581823758', 'door_local_x': '0.000000000', 'door_local_z': '4.700689601', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=204
ROLE_INDEX=36
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
