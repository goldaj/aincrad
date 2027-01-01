"""E06416 — Maison-atelier de façonnage des bols de service ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E06416', 'entrance_id': '106416', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+09', 'plan_x': '1303.550000000', 'plan_z': '2763.970000000', 'game_x': '4137.549804688', 'game_y': '0.666119933', 'game_z': '2545.969970703', 'angle_rad': '-0.106814153', 'sx': '1.132777731', 'sy': '1.027756929', 'sz': '1.190517278', 'threshold_x': '4138.199647446', 'threshold_z': '2552.030679932', 'outward_x': '0.106611157', 'outward_z': '0.994300790', 'shell_width': '18.849421437', 'shell_depth': '12.190896926', 'ground_storey_height': '3.935281283', 'upper_storey_height': '3.196324050', 'storeys': '2', 'door_width': '2.560077671', 'door_height': '2.818109500', 'door_local_x': '0.000000000', 'door_local_z': '6.095448463', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=91
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
