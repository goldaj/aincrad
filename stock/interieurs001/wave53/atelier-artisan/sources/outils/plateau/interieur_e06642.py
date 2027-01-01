"""E06642 — Maison-atelier de bourses à deux cordons traversants ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E06642', 'entrance_id': '106642', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+04_+10', 'plan_x': '-1614.950000000', 'plan_z': '2801.070000000', 'game_x': '1219.050048828', 'game_y': '0.620000005', 'game_z': '2583.070068359', 'angle_rad': '-2.846981075', 'sx': '0.845555528', 'sy': '1.079012513', 'sz': '1.025000006', 'threshold_x': '1220.573901062', 'threshold_z': '2578.048178406', 'outward_x': '0.290368186', 'outward_z': '-0.956915000', 'shell_width': '14.070043985', 'shell_depth': '10.496000064', 'ground_storey_height': '3.874733935', 'upper_storey_height': '3.355728916', 'storeys': '3', 'door_width': '1.910955493', 'door_height': '2.958652311', 'door_local_x': '0.000000000', 'door_local_z': '5.248000032', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=145
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
