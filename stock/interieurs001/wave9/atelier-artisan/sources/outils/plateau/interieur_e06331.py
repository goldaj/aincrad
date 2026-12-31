"""E06331 — Atelier des crochets pour ustensiles ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E06331', 'entrance_id': '106331', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+09', 'plan_x': '1044.590000000', 'plan_z': '2748.690000000', 'game_x': '3878.590087891', 'game_y': '0.680000007', 'game_z': '2530.689941406', 'angle_rad': '-0.165980811', 'sx': '1.259444466', 'sy': '1.065621614', 'sz': '1.189655204', 'threshold_x': '3879.596447067', 'threshold_z': '2536.697265625', 'outward_x': '0.165219742', 'outward_z': '0.986256780', 'shell_width': '20.957155912', 'shell_depth': '12.182069292', 'ground_storey_height': '3.982227973', 'upper_storey_height': '3.314083221', 'storeys': '3', 'door_width': '2.846344493', 'door_height': '2.921934467', 'door_local_x': '0.000000000', 'door_local_z': '6.091034646', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=81
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
