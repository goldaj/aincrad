"""E05716 — Maison-atelier de lampes de table à base striée ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E05716', 'entrance_id': '105716', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+09_+09', 'plan_x': '-426.040000000', 'plan_z': '2648.560000000', 'game_x': '2407.959960938', 'game_y': '0.810000002', 'game_z': '2430.560058594', 'angle_rad': '0.645771813', 'sx': '1.319999975', 'sy': '0.992360175', 'sz': '1.127586232', 'threshold_x': '2404.485537415', 'threshold_z': '2435.170774231', 'outward_x': '-0.601815015', 'outward_z': '0.798635516', 'shell_width': '21.964799577', 'shell_depth': '11.546483015', 'ground_storey_height': '3.563565387', 'upper_storey_height': '3.086240143', 'storeys': '3', 'door_width': '2.983199943', 'door_height': '2.721051599', 'door_local_x': '0.000000000', 'door_local_z': '5.773241508', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=145
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
