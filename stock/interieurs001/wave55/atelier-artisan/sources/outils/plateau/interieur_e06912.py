"""E06912 — Maison-atelier de bourses à ourlet en festons ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E06912', 'entrance_id': '106912', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+10', 'plan_x': '1365.620000000', 'plan_z': '2847.020000000', 'game_x': '4199.620117188', 'game_y': '0.560000002', 'game_z': '2629.020019531', 'angle_rad': '2.841919635', 'sx': '1.183888940', 'sy': '1.012841463', 'sz': '1.220689698', 'threshold_x': '4197.775088654', 'threshold_z': '2623.048628540', 'outward_x': '-0.295207813', 'outward_z': '-0.955433068', 'shell_width': '19.699911968', 'shell_depth': '12.499862505', 'ground_storey_height': '3.878169962', 'upper_storey_height': '3.149936950', 'storeys': '2', 'door_width': '2.675589005', 'door_height': '2.777211292', 'door_local_x': '0.000000000', 'door_local_z': '6.249931252', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=124
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
