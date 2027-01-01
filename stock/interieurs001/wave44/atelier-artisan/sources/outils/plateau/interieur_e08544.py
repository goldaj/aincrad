"""E08544 — Maison-atelier de montage des étuis à bride oblique ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E08544', 'entrance_id': '108544', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+11', 'plan_x': '-2175.120000000', 'plan_z': '3137.620000000', 'game_x': '658.880004883', 'game_y': '0.199999988', 'game_z': '2919.620117188', 'angle_rad': '0.352556524', 'sx': '0.737222215', 'sy': '1.071388006', 'sz': '1.039655186', 'threshold_x': '657.041970673', 'threshold_z': '2924.615747986', 'outward_x': '-0.345298213', 'outward_z': '0.938493018', 'shell_width': '12.267377664', 'shell_depth': '10.646069102', 'ground_storey_height': '4.102344676', 'upper_storey_height': '3.332016699', 'storeys': '2', 'door_width': '1.666122207', 'door_height': '2.937745913', 'door_local_x': '0.000000000', 'door_local_z': '5.323034551', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=239
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
