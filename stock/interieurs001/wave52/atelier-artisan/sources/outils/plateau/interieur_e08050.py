"""E08050 — Maison-atelier de petits treillis à échelons alternés ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E08050', 'entrance_id': '108050', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+11', 'plan_x': '-1682.070000000', 'plan_z': '3052.090000000', 'game_x': '1151.930053711', 'game_y': '0.310000002', 'game_z': '2834.090087891', 'angle_rad': '0.664272312', 'sx': '1.031111078', 'sy': '1.051004171', 'sz': '1.163793078', 'threshold_x': '1148.256645508', 'threshold_z': '2838.781700745', 'outward_x': '-0.616486339', 'outward_z': '0.787365603', 'shell_width': '17.157688331', 'shell_depth': '11.917241123', 'ground_storey_height': '4.024294972', 'upper_storey_height': '3.268622973', 'storeys': '2', 'door_width': '2.330311035', 'door_height': '2.881853438', 'door_local_x': '0.000000000', 'door_local_z': '5.958620562', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=283
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
