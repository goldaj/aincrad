"""E08000 — Maison-atelier de montage des petits supports de boutures à traverse ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E08000', 'entrance_id': '108000', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+06_+11', 'plan_x': '-1118.940000000', 'plan_z': '3043.680000000', 'game_x': '1715.060058594', 'game_y': '0.317279994', 'game_z': '2825.679931641', 'angle_rad': '2.994635920', 'sx': '0.879444422', 'sy': '0.966602325', 'sz': '1.024999968', 'threshold_x': '1714.291602631', 'threshold_z': '2820.488498535', 'outward_x': '-0.146428351', 'outward_z': '-0.989221279', 'shell_width': '14.633955190', 'shell_depth': '10.495999668', 'ground_storey_height': '3.612192890', 'upper_storey_height': '3.006133232', 'storeys': '3', 'door_width': '1.987544395', 'door_height': '2.650423576', 'door_local_x': '0.000000000', 'door_local_z': '5.247999834', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=211
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
