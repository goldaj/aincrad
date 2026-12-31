"""E09631 — Atelier des paniers à torchons ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E09631', 'entrance_id': '109631', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+12', 'plan_x': '-2254.460000000', 'plan_z': '3297.060000000', 'game_x': '579.539978027', 'game_y': '0.000000000', 'game_z': '3079.060058594', 'angle_rad': '-2.760063678', 'sx': '0.958888876', 'sy': '1.083362818', 'sz': '1.242241364', 'threshold_x': '581.908162689', 'threshold_z': '3073.157109375', 'outward_x': '0.372339940', 'outward_z': '-0.928096422', 'shell_width': '15.955910891', 'shell_depth': '12.720551572', 'ground_storey_height': '4.048526850', 'upper_storey_height': '3.369258363', 'storeys': '3', 'door_width': '2.167088859', 'door_height': '2.970580846', 'door_local_x': '0.000000000', 'door_local_z': '6.360275786', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=325
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
