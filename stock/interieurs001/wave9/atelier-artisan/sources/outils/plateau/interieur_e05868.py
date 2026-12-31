"""E05868 — Atelier des rondelles à motifs ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E05868', 'entrance_id': '105868', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+05_+09', 'plan_x': '-1392.770000000', 'plan_z': '2673.700000000', 'game_x': '1441.229980469', 'game_y': '0.777199984', 'game_z': '2455.699951172', 'angle_rad': '-2.817135953', 'sx': '1.032222221', 'sy': '1.008045554', 'sz': '1.163793087', 'threshold_x': '1443.129552307', 'threshold_z': '2450.052227173', 'outward_x': '0.318793881', 'outward_z': '-0.947824067', 'shell_width': '17.176177762', 'shell_depth': '11.917241214', 'ground_storey_height': '3.767066236', 'upper_storey_height': '3.135021673', 'storeys': '3', 'door_width': '2.332822220', 'door_height': '2.764060910', 'door_local_x': '0.000000000', 'door_local_z': '5.958620607', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=81
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
