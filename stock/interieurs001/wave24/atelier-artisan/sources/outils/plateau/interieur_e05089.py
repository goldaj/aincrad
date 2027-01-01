"""E05089 — Maison-atelier de montage des petits tabourets en pièces ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E05089', 'entrance_id': '105089', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+13_+09', 'plan_x': '509.900000000', 'plan_z': '2548.120000000', 'game_x': '3343.899902344', 'game_y': '0.930000007', 'game_z': '2330.120117188', 'angle_rad': '0.691324914', 'sx': '1.268333367', 'sy': '1.069962621', 'sz': '1.087068941', 'threshold_x': '3340.351383972', 'threshold_z': '2334.408015137', 'outward_x': '-0.637558458', 'outward_z': '0.770401981', 'shell_width': '21.105067223', 'shell_depth': '11.131585953', 'ground_storey_height': '3.842235771', 'upper_storey_height': '3.327583750', 'storeys': '3', 'door_width': '2.866433409', 'door_height': '2.933837506', 'door_local_x': '0.000000000', 'door_local_z': '5.565792976', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=45
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
