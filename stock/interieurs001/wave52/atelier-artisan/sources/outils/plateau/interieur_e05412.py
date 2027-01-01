"""E05412 — Maison-atelier de petits cadres de fenêtre à arcs ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E05412', 'entrance_id': '105412', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+09', 'plan_x': '1320.690000000', 'plan_z': '2599.460000000', 'game_x': '4154.689941406', 'game_y': '0.870000005', 'game_z': '2381.459960938', 'angle_rad': '2.975088240', 'sx': '1.017777773', 'sy': '1.109045386', 'sz': '0.881034460', 'threshold_x': '4153.942322922', 'threshold_z': '2377.011449585', 'outward_x': '-0.165736126', 'outward_z': '-0.986170136', 'shell_width': '16.935822143', 'shell_depth': '9.021792871', 'ground_storey_height': '4.144502609', 'upper_storey_height': '3.449131151', 'storeys': '3', 'door_width': '2.300177767', 'door_height': '3.041002449', 'door_local_x': '0.000000000', 'door_local_z': '4.510896436', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=88
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
