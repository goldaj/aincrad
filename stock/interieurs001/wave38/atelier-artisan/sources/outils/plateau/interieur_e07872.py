"""E07872 — Maison-atelier de montage des petits supports de fleurs à deux potences ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E07872', 'entrance_id': '107872', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+10', 'plan_x': '-1974.490000000', 'plan_z': '3019.580000000', 'game_x': '859.510009766', 'game_y': '0.349999994', 'game_z': '2801.580078125', 'angle_rad': '-0.050265484', 'sx': '0.806666645', 'sy': '1.048099637', 'sz': '0.843965526', 'threshold_x': '859.727120667', 'threshold_z': '2805.895723877', 'outward_x': '0.050244320', 'outward_z': '0.998736957', 'shell_width': '13.422932981', 'shell_depth': '8.642206987', 'ground_storey_height': '3.763725797', 'upper_storey_height': '3.259589871', 'storeys': '3', 'door_width': '1.823066619', 'door_height': '2.873889205', 'door_local_x': '0.000000000', 'door_local_z': '4.321103493', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=180
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
