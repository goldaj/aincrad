"""E06551 — Maison-atelier de couture des petits coussins à trois boutons ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E06551', 'entrance_id': '106551', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+10', 'plan_x': '-954.530000000', 'plan_z': '2786.200000000', 'game_x': '1879.469970703', 'game_y': '0.629999995', 'game_z': '2568.199951172', 'angle_rad': '-2.706656628', 'sx': '0.756666676', 'sy': '1.127872586', 'sz': '0.843965534', 'threshold_x': '1881.290678101', 'threshold_z': '2564.281155396', 'outward_x': '0.421352384', 'outward_z': '-0.906897000', 'shell_width': '12.590933490', 'shell_depth': '8.642207071', 'ground_storey_height': '4.050190457', 'upper_storey_height': '3.507683743', 'storeys': '3', 'door_width': '1.710066688', 'door_height': '3.092626631', 'door_local_x': '0.000000000', 'door_local_z': '4.321103535', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=151
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
