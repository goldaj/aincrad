"""E07555 — Maison-atelier de porte-registres à deux traverses en Y ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E07555', 'entrance_id': '107555', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+10', 'plan_x': '1366.070000000', 'plan_z': '2958.130000000', 'game_x': '4200.069824219', 'game_y': '0.419999987', 'game_z': '2740.129882812', 'angle_rad': '2.836509112', 'sx': '0.841111119', 'sy': '0.976500630', 'sz': '1.022413819', 'threshold_x': '4198.497444763', 'threshold_z': '2735.136855469', 'outward_x': '-0.300372860', 'outward_z': '-0.953821862', 'shell_width': '13.996089024', 'shell_depth': '10.469517507', 'ground_storey_height': '3.649182856', 'upper_storey_height': '3.036916960', 'storeys': '3', 'door_width': '1.900911130', 'door_height': '2.677564728', 'door_local_x': '0.000000000', 'door_local_z': '5.234758754', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=240
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
