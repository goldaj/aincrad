"""E05640 — Maison-atelier de chandeliers à trois étages de base ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E05640', 'entrance_id': '105640', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+09', 'plan_x': '-358.240000000', 'plan_z': '2636.070000000', 'game_x': '2475.760009766', 'game_y': '0.819999993', 'game_z': '2418.070068359', 'angle_rad': '0.671428180', 'sx': '0.921666680', 'sy': '1.033937573', 'sz': '0.945689661', 'threshold_x': '2472.747821350', 'threshold_z': '2421.860980835', 'outward_x': '-0.622104792', 'outward_z': '0.782933987', 'shell_width': '15.336533555', 'shell_depth': '9.683862132', 'ground_storey_height': '3.863824712', 'upper_storey_height': '3.215545853', 'storeys': '3', 'door_width': '2.082966697', 'door_height': '2.835056826', 'door_local_x': '0.000000000', 'door_local_z': '4.841931066', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=69
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
