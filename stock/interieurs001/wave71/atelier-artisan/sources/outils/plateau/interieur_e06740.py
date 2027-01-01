"""E06740 — Maison-atelier de bourses à cordon en deux diagonales et pastille ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E06740', 'entrance_id': '106740', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+10', 'plan_x': '-1630.460000000', 'plan_z': '2816.470000000', 'game_x': '1203.540039062', 'game_y': '0.599999964', 'game_z': '2598.469970703', 'angle_rad': '0.343829853', 'sx': '1.187222258', 'sy': '1.008705616', 'sz': '0.893103427', 'threshold_x': '1201.998607025', 'threshold_z': '2602.775023193', 'outward_x': '-0.337095249', 'outward_z': '0.941470548', 'shell_width': '19.755378372', 'shell_depth': '9.145379089', 'ground_storey_height': '3.622261867', 'upper_storey_height': '3.137074466', 'storeys': '3', 'door_width': '2.683122303', 'door_height': '2.765870799', 'door_local_x': '0.000000000', 'door_local_z': '4.572689544', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=146
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
