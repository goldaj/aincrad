"""E06576 — Maison-atelier de bourses à cordon oblique et deux médaillons ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E06576', 'entrance_id': '106576', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+10', 'plan_x': '1258.020000000', 'plan_z': '2789.670000000', 'game_x': '4092.020019531', 'game_y': '0.629999995', 'game_z': '2571.669921875', 'angle_rad': '-0.181863305', 'sx': '0.897777796', 'sy': '1.004701138', 'sz': '1.155172395', 'threshold_x': '4093.089727478', 'threshold_z': '2577.486865234', 'outward_x': '0.180862462', 'outward_z': '0.983508398', 'shell_width': '14.939022521', 'shell_depth': '11.828965320', 'ground_storey_height': '3.607881785', 'upper_storey_height': '3.124620538', 'storeys': '3', 'door_width': '2.028977818', 'door_height': '2.754890519', 'door_local_x': '0.000000000', 'door_local_z': '5.914482660', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=176
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
