"""E05380 — Atelier des petits récipients à anses ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E05380', 'entrance_id': '105380', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+09', 'plan_x': '1089.180000000', 'plan_z': '2593.850000000', 'game_x': '3923.179931641', 'game_y': '0.876600027', 'game_z': '2375.850097656', 'angle_rad': '2.949780961', 'sx': '0.986666666', 'sy': '1.014589190', 'sz': '0.878448275', 'threshold_x': '3922.322509155', 'threshold_z': '2371.434927368', 'outward_x': '-0.190637674', 'outward_z': '-0.981660470', 'shell_width': '16.418133327', 'shell_depth': '8.995310332', 'ground_storey_height': '3.791519805', 'upper_storey_height': '3.155372382', 'storeys': '3', 'door_width': '2.229866666', 'door_height': '2.782003560', 'door_local_x': '0.000000000', 'door_local_z': '4.497655166', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=78
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
