"""E06561 — Maison-atelier de décoration de petites coupelles à double incrustation latérale ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E06561', 'entrance_id': '106561', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+10', 'plan_x': '-761.290000000', 'plan_z': '2787.980000000', 'game_x': '2072.709960938', 'game_y': '0.629999995', 'game_z': '2569.979980469', 'angle_rad': '-2.691472235', 'sx': '0.818333346', 'sy': '0.990737140', 'sz': '0.874999993', 'threshold_x': '2074.659092255', 'threshold_z': '2565.946212158', 'outward_x': '0.435073961', 'outward_z': '-0.900394718', 'shell_width': '13.617066879', 'shell_depth': '8.959999927', 'ground_storey_height': '3.702384693', 'upper_storey_height': '3.081192506', 'storeys': '3', 'door_width': '1.849433362', 'door_height': '2.716601238', 'door_local_x': '0.000000000', 'door_local_z': '4.479999964', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=150
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
