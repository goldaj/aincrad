"""E06333 — Atelier des petites capuches pliées ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E06333', 'entrance_id': '106333', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+09', 'plan_x': '1945.770000000', 'plan_z': '2749.140000000', 'game_x': '4779.770019531', 'game_y': '0.680000007', 'game_z': '2531.139892578', 'angle_rad': '0.246615033', 'sx': '1.071111110', 'sy': '1.089458942', 'sz': '1.215517269', 'threshold_x': '4778.250733948', 'threshold_z': '2537.175046387', 'outward_x': '-0.244122812', 'outward_z': '0.969744323', 'shell_width': '17.823288868', 'shell_depth': '12.446896831', 'ground_storey_height': '4.171538291', 'upper_storey_height': '3.388217311', 'storeys': '2', 'door_width': '2.420711108', 'door_height': '2.987296420', 'door_local_x': '0.000000000', 'door_local_z': '6.223448415', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=138
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
