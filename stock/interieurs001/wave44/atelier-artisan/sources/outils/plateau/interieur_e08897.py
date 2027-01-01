"""E08897 — Maison-atelier de sculpture des petits lapins à deux oreilles courbes ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E08897', 'entrance_id': '108897', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+11', 'plan_x': '-1336.010000000', 'plan_z': '3192.080000000', 'game_x': '1497.989990234', 'game_y': '0.133680001', 'game_z': '2974.080078125', 'angle_rad': '-0.332310676', 'sx': '1.218333362', 'sy': '1.027396560', 'sz': '1.143103439', 'threshold_x': '1499.899302521', 'threshold_z': '2979.612573242', 'outward_x': '0.326228159', 'outward_z': '0.945291060', 'shell_width': '20.273067137', 'shell_depth': '11.705379213', 'ground_storey_height': '4.141435532', 'upper_storey_height': '3.195203301', 'storeys': '2', 'door_width': '2.753433397', 'door_height': '2.817121367', 'door_local_x': '0.000000000', 'door_local_z': '5.852689606', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=323
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
