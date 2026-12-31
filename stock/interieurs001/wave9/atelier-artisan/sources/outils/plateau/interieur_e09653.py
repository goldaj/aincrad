"""E09653 — Atelier des petites tables de chevet ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E09653', 'entrance_id': '109653', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+05_+12', 'plan_x': '-1379.460000000', 'plan_z': '3300.480000000', 'game_x': '1454.540039062', 'game_y': '0.000000000', 'game_z': '3082.479980469', 'angle_rad': '-0.301592899', 'sx': '1.095555574', 'sy': '1.078749061', 'sz': '1.235344857', 'threshold_x': '1456.418816833', 'threshold_z': '3088.519465942', 'outward_x': '0.297041586', 'outward_z': '0.954864543', 'shell_width': '18.230044752', 'shell_depth': '12.649931336', 'ground_storey_height': '4.031285240', 'upper_storey_height': '3.354909579', 'storeys': '3', 'door_width': '2.475955597', 'door_height': '2.957929924', 'door_local_x': '0.000000000', 'door_local_z': '6.324965668', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=358
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
