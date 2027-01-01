"""E05573 — Maison-atelier de plaques à relief en éventail double ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E05573', 'entrance_id': '105573', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+09', 'plan_x': '1159.330000000', 'plan_z': '2624.560000000', 'game_x': '3993.330078125', 'game_y': '0.833759964', 'game_z': '2406.560058594', 'angle_rad': '-0.167900672', 'sx': '1.005555562', 'sy': '1.135785818', 'sz': '1.163793093', 'threshold_x': '3994.325840607', 'threshold_z': '2412.434887695', 'outward_x': '0.167112912', 'outward_z': '0.985937764', 'shell_width': '16.732444556', 'shell_depth': '11.917241273', 'ground_storey_height': '4.078606873', 'upper_storey_height': '3.532293894', 'storeys': '3', 'door_width': '2.272555571', 'door_height': '3.114324713', 'door_local_x': '0.000000000', 'door_local_z': '5.958620637', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=88
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
