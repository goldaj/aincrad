"""E09806 — Atelier des présentoirs de petites brosses rondes ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E09806', 'entrance_id': '109806', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+20_+12', 'plan_x': '2523.380000000', 'plan_z': '3323.520000000', 'game_x': '5357.379882812', 'game_y': '-0.029999999', 'game_z': '3105.520019531', 'angle_rad': '0.615403102', 'sx': '1.426666647', 'sy': '0.994764984', 'sz': '1.262931025', 'threshold_x': '5353.647021179', 'threshold_z': '3110.799941406', 'outward_x': '-0.577287718', 'outward_z': '0.816540808', 'shell_width': '23.739733000', 'shell_depth': '12.932413693', 'ground_storey_height': '4.009897649', 'upper_storey_height': '3.093719099', 'storeys': '2', 'door_width': '3.224266621', 'door_height': '2.727645585', 'door_local_x': '0.000000000', 'door_local_z': '6.466206846', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=306
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
