"""E09378 — Étamage des gobelets ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E09378', 'entrance_id': '109378', 'model': 'Rue6', 'bank': 'ville', 'role_hint': 'Cuivre', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+12_+11', 'plan_x': '466.190000000', 'plan_z': '3262.000000000', 'game_x': '3300.189941406', 'game_y': '0.049999997', 'game_z': '3044.000000000', 'angle_rad': '-2.823593671', 'sx': '1.240555613', 'sy': '0.922667205', 'sz': '0.845689667', 'threshold_x': '3301.543765869', 'threshold_z': '3039.887158813', 'outward_x': '0.312666496', 'outward_z': '-0.949862970', 'shell_width': '20.642845403', 'shell_depth': '8.659862193', 'ground_storey_height': '3.453543350', 'upper_storey_height': '2.869495009', 'storeys': '3', 'door_width': '2.675878458', 'door_height': '2.462598771', 'door_local_x': '0.000000000', 'door_local_z': '4.329931097', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=352
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
