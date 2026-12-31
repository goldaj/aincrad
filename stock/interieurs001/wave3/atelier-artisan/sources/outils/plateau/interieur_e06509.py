"""E06509 — Mosaïques des seuils ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E06509', 'entrance_id': '106509', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+10', 'plan_x': '1321.320000000', 'plan_z': '2779.120000000', 'game_x': '4155.319824219', 'game_y': '0.639999986', 'game_z': '2561.120117188', 'angle_rad': '2.955889622', 'sx': '0.692222213', 'sy': '0.977243483', 'sz': '1.074137894', 'threshold_x': '4154.304394226', 'threshold_z': '2555.715087280', 'outward_x': '-0.184637523', 'outward_z': '-0.982806687', 'shell_width': '11.518577631', 'shell_depth': '10.999172036', 'ground_storey_height': '3.509281348', 'upper_storey_height': '3.039227232', 'storeys': '3', 'door_width': '1.564422202', 'door_height': '2.679601631', 'door_local_x': '0.000000000', 'door_local_z': '5.499586018', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=131
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
