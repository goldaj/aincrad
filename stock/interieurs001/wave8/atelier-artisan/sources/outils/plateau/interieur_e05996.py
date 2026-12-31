"""E05996 — Atelier des petits heurtoirs ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E05996', 'entrance_id': '105996', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+09', 'plan_x': '-1505.980000000', 'plan_z': '2694.110000000', 'game_x': '1328.020019531', 'game_y': '0.750000000', 'game_z': '2476.110107422', 'angle_rad': '-2.807187552', 'sx': '1.369999974', 'sy': '1.075505137', 'sz': '1.142241436', 'threshold_x': '1329.939466248', 'threshold_z': '2470.585792236', 'outward_x': '0.328207283', 'outward_z': '-0.944605727', 'shell_width': '22.796799569', 'shell_depth': '11.696552307', 'ground_storey_height': '4.118109171', 'upper_storey_height': '3.344820977', 'storeys': '2', 'door_width': '3.096199941', 'door_height': '2.949035087', 'door_local_x': '0.000000000', 'door_local_z': '5.848276153', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=123
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
