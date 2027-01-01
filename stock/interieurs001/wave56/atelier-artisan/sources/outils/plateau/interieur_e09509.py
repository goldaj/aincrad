"""E09509 — Maison-atelier de supports à torchons à deux entretoises ; invention non canonique, recette métier v56."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v56 import construire_candidat,run
ROW={'origin': 'E09509', 'entrance_id': '109509', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+11', 'plan_x': '1451.200000000', 'plan_z': '3279.810000000', 'game_x': '4285.200195312', 'game_y': '0.020000000', 'game_z': '3061.810058594', 'angle_rad': '-0.366519134', 'sx': '0.750555556', 'sy': '1.105486512', 'sz': '0.993103469', 'threshold_x': '4287.022385101', 'threshold_z': '3066.557025452', 'outward_x': '0.358367941', 'outward_z': '0.933580430', 'shell_width': '12.489244452', 'shell_depth': '10.169379524', 'ground_storey_height': '4.131203096', 'upper_storey_height': '3.438063053', 'storeys': '3', 'door_width': '1.696255557', 'door_height': '3.031244016', 'door_local_x': '0.000000000', 'door_local_z': '5.084689762', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=300
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
