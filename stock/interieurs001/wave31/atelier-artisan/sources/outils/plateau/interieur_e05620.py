"""E05620 — Maison-atelier de montage de supports de boîtes à pieds évasés ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E05620', 'entrance_id': '105620', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+09', 'plan_x': '1089.980000000', 'plan_z': '2632.110000000', 'game_x': '3923.979980469', 'game_y': '0.829999983', 'game_z': '2414.110107422', 'angle_rad': '-0.098960172', 'sx': '1.410555569', 'sy': '0.987032831', 'sz': '0.985344805', 'threshold_x': '3924.478416634', 'threshold_z': '2419.130390015', 'outward_x': '0.098798730', 'outward_z': '0.995107437', 'shell_width': '23.471644669', 'shell_depth': '10.089930807', 'ground_storey_height': '3.779348709', 'upper_storey_height': '3.069672104', 'storeys': '2', 'door_width': '3.187855586', 'door_height': '2.706444022', 'door_local_x': '0.000000000', 'door_local_z': '5.044965403', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=113
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
