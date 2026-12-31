"""E09425 — Atelier des saladiers de fruits séchés ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E09425', 'entrance_id': '109425', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+11', 'plan_x': '-1602.930000000', 'plan_z': '3268.370000000', 'game_x': '1231.069946289', 'game_y': '0.039999999', 'game_z': '3050.370117188', 'angle_rad': '-0.259530460', 'sx': '1.356111141', 'sy': '1.087262511', 'sz': '1.037069007', 'threshold_x': '1232.432581329', 'threshold_z': '3055.502088623', 'outward_x': '0.256626764', 'outward_z': '0.966510581', 'shell_width': '22.565689389', 'shell_depth': '10.619586634', 'ground_storey_height': '4.063100005', 'upper_storey_height': '3.381386410', 'storeys': '3', 'door_width': '3.064811179', 'door_height': '2.981273806', 'door_local_x': '0.000000000', 'door_local_z': '5.309793317', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=236
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
