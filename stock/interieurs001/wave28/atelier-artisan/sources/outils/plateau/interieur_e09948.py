"""E09948 — Maison-atelier de montage des petits casiers de pots de toilette ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E09948', 'entrance_id': '109948', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+12', 'plan_x': '2465.900000000', 'plan_z': '3346.440000000', 'game_x': '5299.899902344', 'game_y': '-0.059999999', 'game_z': '3128.439941406', 'angle_rad': '-2.468942740', 'sx': '0.781111109', 'sy': '1.015883088', 'sz': '1.249137954', 'threshold_x': '5303.884741821', 'threshold_z': '3123.437484131', 'outward_x': '0.623060864', 'outward_z': '-0.782173357', 'shell_width': '12.997688859', 'shell_depth': '12.791172652', 'ground_storey_height': '3.889816344', 'upper_storey_height': '3.159396404', 'storeys': '2', 'door_width': '1.765311107', 'door_height': '2.785551428', 'door_local_x': '0.000000000', 'door_local_z': '6.395586326', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=362
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
