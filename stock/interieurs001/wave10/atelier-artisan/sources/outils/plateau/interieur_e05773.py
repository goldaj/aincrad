"""E05773 — Atelier des pots à couvercle nervuré ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E05773', 'entrance_id': '105773', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+09', 'plan_x': '-1642.570000000', 'plan_z': '2658.060000000', 'game_x': '1191.430053711', 'game_y': '0.789999962', 'game_z': '2440.060058594', 'angle_rad': '0.643851972', 'sx': '1.321666620', 'sy': '0.989146471', 'sz': '1.257758659', 'threshold_x': '1187.564411926', 'threshold_z': '2445.210482178', 'outward_x': '-0.600280654', 'outward_z': '0.799789433', 'shell_width': '21.992532558', 'shell_depth': '12.879448669', 'ground_storey_height': '3.987249425', 'upper_storey_height': '3.076245525', 'storeys': '2', 'door_width': '2.986966561', 'door_height': '2.712239624', 'door_local_x': '0.000000000', 'door_local_z': '6.439724334', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=116
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
