"""E09135 — Maison-atelier de pochettes à insert en arc et trois grains ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E09135', 'entrance_id': '109135', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+11', 'plan_x': '-1686.910000000', 'plan_z': '3227.040000000', 'game_x': '1147.089965820', 'game_y': '0.089999996', 'game_z': '3009.040039062', 'angle_rad': '-2.962696400', 'sx': '1.081111097', 'sy': '0.984532237', 'sz': '1.078448259', 'threshold_x': '1148.072508698', 'threshold_z': '3003.606505737', 'outward_x': '0.177943551', 'outward_z': '-0.984040697', 'shell_width': '17.989688653', 'shell_depth': '11.043310174', 'ground_storey_height': '3.679196970', 'upper_storey_height': '3.061895257', 'storeys': '3', 'door_width': '2.443311079', 'door_height': '2.699587394', 'door_local_x': '0.000000000', 'door_local_z': '5.521655087', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=259
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
