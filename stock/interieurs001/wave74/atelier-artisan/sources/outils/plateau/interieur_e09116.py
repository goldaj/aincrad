"""E09116 — Maison-atelier de petits étuis à fermoir et double bride parallèle ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E09116', 'entrance_id': '109116', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+19_+11', 'plan_x': '2085.120000000', 'plan_z': '3224.450000000', 'game_x': '4919.120117188', 'game_y': '0.094199993', 'game_z': '3006.449951172', 'angle_rad': '-0.522900611', 'sx': '1.139444450', 'sy': '0.974637032', 'sz': '0.908620695', 'threshold_x': '4921.443372955', 'threshold_z': '3010.480443726', 'outward_x': '0.499395250', 'outward_z': '0.866374275', 'shell_width': '18.960355645', 'shell_depth': '9.304275918', 'ground_storey_height': '3.499921580', 'upper_storey_height': '3.031121168', 'storeys': '3', 'door_width': '2.575144457', 'door_height': '2.672454741', 'door_local_x': '0.000000000', 'door_local_z': '4.652137959', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=326
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
