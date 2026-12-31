"""E05988 — Pots couverts pour les confitures ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E05988', 'entrance_id': '105988', 'model': 'Rue3', 'bank': 'ville', 'role_hint': 'Poterie', 'roof': 'pale', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+09', 'plan_x': '907.040000000', 'plan_z': '2692.730000000', 'game_x': '3741.040039062', 'game_y': '0.751079977', 'game_z': '2474.729980469', 'angle_rad': '2.629338550', 'sx': '1.231666687', 'sy': '1.011572599', 'sz': '1.187931063', 'threshold_x': '3738.058886108', 'threshold_z': '2469.428474121', 'outward_x': '-0.490143262', 'outward_z': '-0.871641889', 'shell_width': '20.494933676', 'shell_depth': '12.164414082', 'ground_storey_height': '3.899612371', 'upper_storey_height': '3.145990784', 'storeys': '3', 'door_width': '2.288436705', 'door_height': '2.699887268', 'door_local_x': '0.000000000', 'door_local_z': '6.082207041', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=126
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
