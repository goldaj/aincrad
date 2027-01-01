"""E08785 — Maison-atelier de montage des petits pains tressés ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E08785', 'entrance_id': '108785', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+11', 'plan_x': '-1344.870000000', 'plan_z': '3175.550000000', 'game_x': '1489.130004883', 'game_y': '0.149999991', 'game_z': '2957.550048828', 'angle_rad': '-0.251152885', 'sx': '0.794999988', 'sy': '0.939832926', 'sz': '1.126724099', 'threshold_x': '1490.563678741', 'threshold_z': '2963.137888184', 'outward_x': '0.248520839', 'outward_z': '0.968626550', 'shell_width': '13.228799803', 'shell_depth': '11.537654770', 'ground_storey_height': '3.374940037', 'upper_storey_height': '2.922880399', 'storeys': '3', 'door_width': '1.796699973', 'door_height': '2.577021883', 'door_local_x': '0.000000000', 'door_local_z': '5.768827385', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=264
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
