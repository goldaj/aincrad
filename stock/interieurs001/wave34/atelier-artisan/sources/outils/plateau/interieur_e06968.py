"""E06968 — Maison-atelier de préparation des plis à fil croisé ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E06968', 'entrance_id': '106968', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+12_+10', 'plan_x': '442.470000000', 'plan_z': '2856.590000000', 'game_x': '3276.469970703', 'game_y': '0.550000012', 'game_z': '2638.590087891', 'angle_rad': '-2.394068112', 'sx': '1.386666629', 'sy': '1.011607170', 'sz': '0.920689661', 'threshold_x': '3279.674620667', 'threshold_z': '2635.133013306', 'outward_x': '0.679825408', 'outward_z': '-0.733373993', 'shell_width': '23.074132699', 'shell_depth': '9.427862127', 'ground_storey_height': '3.780375995', 'upper_storey_height': '3.146098299', 'storeys': '3', 'door_width': '3.133866580', 'door_height': '2.773826860', 'door_local_x': '0.000000000', 'door_local_z': '4.713931064', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=224
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
