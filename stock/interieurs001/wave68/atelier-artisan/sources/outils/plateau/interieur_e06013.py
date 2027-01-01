"""E06013 — Maison-atelier de chandeliers à trois coupelles en arc ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E06013', 'entrance_id': '106013', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+09', 'plan_x': '583.570000000', 'plan_z': '2696.580000000', 'game_x': '3417.570068359', 'game_y': '0.745679975', 'game_z': '2478.580078125', 'angle_rad': '-2.496868002', 'sx': '0.784999982', 'sy': '0.972953558', 'sz': '1.049137937', 'threshold_x': '3420.798275452', 'threshold_z': '2474.286755676', 'outward_x': '0.600978385', 'outward_z': '-0.799265275', 'shell_width': '13.062399701', 'shell_depth': '10.743172470', 'ground_storey_height': '3.493876227', 'upper_storey_height': '3.025885565', 'storeys': '3', 'door_width': '1.774099959', 'door_height': '2.667838656', 'door_local_x': '0.000000000', 'door_local_z': '5.371586235', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=151
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
