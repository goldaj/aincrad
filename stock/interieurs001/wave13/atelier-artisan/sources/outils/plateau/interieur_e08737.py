"""E08737 — Atelier des petites tartelettes quadrillées ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E08737', 'entrance_id': '108737', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+01_+11', 'plan_x': '-2336.230000000', 'plan_z': '3167.850000000', 'game_x': '497.769989014', 'game_y': '0.159999996', 'game_z': '2949.850097656', 'angle_rad': '-2.848551861', 'sx': '1.421666612', 'sy': '1.037958145', 'sz': '1.051724175', 'threshold_x': '499.325475616', 'threshold_z': '2944.694825439', 'outward_x': '0.288864719', 'outward_z': '-0.957369925', 'shell_width': '23.656532417', 'shell_depth': '10.769655556', 'ground_storey_height': '3.727307699', 'upper_storey_height': '3.228049831', 'storeys': '3', 'door_width': '3.212966542', 'door_height': '2.846081234', 'door_local_x': '0.000000000', 'door_local_z': '5.384827778', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=216
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
