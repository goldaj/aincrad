"""E06314 — Maison-atelier de plats à trois pieds et bourrelet ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E06314', 'entrance_id': '106314', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+05_+09', 'plan_x': '-1550.600000000', 'plan_z': '2746.300000000', 'game_x': '1283.400024414', 'game_y': '0.680000007', 'game_z': '2528.300048828', 'angle_rad': '0.367391787', 'sx': '0.870555564', 'sy': '1.021426797', 'sz': '0.857758617', 'threshold_x': '1281.822593842', 'threshold_z': '2532.398701477', 'outward_x': '-0.359182497', 'outward_z': '0.933267343', 'shell_width': '14.486044581', 'shell_depth': '8.783448240', 'ground_storey_height': '3.911043205', 'upper_storey_height': '3.176637338', 'storeys': '2', 'door_width': '1.967455574', 'door_height': '2.800752277', 'door_local_x': '0.000000000', 'door_local_z': '4.391724120', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=97
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
