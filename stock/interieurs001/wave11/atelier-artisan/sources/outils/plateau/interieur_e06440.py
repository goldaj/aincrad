"""E06440 — Atelier des plats ovalisés ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E06440', 'entrance_id': '106440', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+09', 'plan_x': '1391.410000000', 'plan_z': '2767.610000000', 'game_x': '4225.410156250', 'game_y': '0.659999967', 'game_z': '2549.610107422', 'angle_rad': '3.023259327', 'sx': '0.790555558', 'sy': '1.034686923', 'sz': '1.019827551', 'threshold_x': '4224.793717766', 'threshold_z': '2544.425105591', 'outward_x': '-0.118057354', 'outward_z': '-0.993006778', 'shell_width': '13.154844479', 'shell_depth': '10.443034117', 'ground_storey_height': '4.170822987', 'upper_storey_height': '3.217876331', 'storeys': '2', 'door_width': '1.786655560', 'door_height': '2.837111543', 'door_local_x': '0.000000000', 'door_local_z': '5.221517059', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=115
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
