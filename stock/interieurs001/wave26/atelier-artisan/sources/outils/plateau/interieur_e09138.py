"""E09138 — Maison-atelier de montage des petites housses à passant ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E09138', 'entrance_id': '109138', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+11', 'plan_x': '-2178.320000000', 'plan_z': '3227.630000000', 'game_x': '655.679992676', 'game_y': '0.089999996', 'game_z': '3009.629882812', 'angle_rad': '-2.834414693', 'sx': '0.981666661', 'sy': '1.112659693', 'sz': '1.050862064', 'threshold_x': '657.306867828', 'threshold_z': '3004.501322632', 'outward_x': '0.302369902', 'outward_z': '-0.953190664', 'shell_width': '16.334933237', 'shell_depth': '10.760827531', 'ground_storey_height': '4.158009272', 'upper_storey_height': '3.460371644', 'storeys': '3', 'door_width': '2.218566654', 'door_height': '3.050912878', 'door_local_x': '0.000000000', 'door_local_z': '5.380413766', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=251
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
