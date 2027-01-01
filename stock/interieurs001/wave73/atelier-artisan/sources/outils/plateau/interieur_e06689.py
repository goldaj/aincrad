"""E06689 — Maison-atelier de bourses à cordon en deux zigzags ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E06689', 'entrance_id': '106689', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+10', 'plan_x': '-2201.830000000', 'plan_z': '2809.060000000', 'game_x': '632.169982910', 'game_y': '0.610000014', 'game_z': '2591.060058594', 'angle_rad': '-0.004886922', 'sx': '1.032222199', 'sy': '1.071429968', 'sz': '0.880172392', 'threshold_x': '632.192005651', 'threshold_z': '2595.566487427', 'outward_x': '0.004886903', 'outward_z': '0.999988059', 'shell_width': '17.176177390', 'shell_depth': '9.012965290', 'ground_storey_height': '3.847505015', 'upper_storey_height': '3.332147200', 'storeys': '3', 'door_width': '2.332822170', 'door_height': '2.937860972', 'door_local_x': '0.000000000', 'door_local_z': '4.506482645', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=192
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
