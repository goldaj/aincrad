"""E07414 — Maison-atelier de paquets de cartes à coins marqués ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E07414', 'entrance_id': '107414', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+10', 'plan_x': '1801.230000000', 'plan_z': '2934.680000000', 'game_x': '4635.229980469', 'game_y': '0.453279972', 'game_z': '2716.679931641', 'angle_rad': '-2.913827179', 'sx': '1.036111091', 'sy': '1.076284409', 'sz': '0.954310322', 'threshold_x': '4636.333261032', 'threshold_z': '2711.920053406', 'outward_x': '0.225801274', 'outward_z': '-0.974173385', 'shell_width': '17.240888562', 'shell_depth': '9.772137701', 'ground_storey_height': '4.022074835', 'upper_storey_height': '3.347244511', 'storeys': '3', 'door_width': '2.341611067', 'door_height': '2.951171848', 'door_local_x': '0.000000000', 'door_local_z': '4.886068851', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=185
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
