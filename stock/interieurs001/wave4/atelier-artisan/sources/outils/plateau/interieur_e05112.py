"""E05112 — Tasses à deux anses des haltes ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E05112', 'entrance_id': '105112', 'model': 'Rue3', 'bank': 'ville', 'role_hint': 'Poterie', 'roof': 'pale', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+09', 'plan_x': '-1411.200000000', 'plan_z': '2552.300000000', 'game_x': '1422.800048828', 'game_y': '0.930000007', 'game_z': '2334.300048828', 'angle_rad': '0.461115985', 'sx': '1.135555583', 'sy': '1.077119589', 'sz': '1.266379342', 'threshold_x': '1419.915068665', 'threshold_z': '2340.106713867', 'outward_x': '-0.444947811', 'outward_z': '0.895556500', 'shell_width': '18.895644895', 'shell_depth': '12.967724460', 'ground_storey_height': '4.152296015', 'upper_storey_height': '3.349841921', 'storeys': '3', 'door_width': '2.109862273', 'door_height': '2.874832183', 'door_local_x': '0.000000000', 'door_local_z': '6.483862230', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=68
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
