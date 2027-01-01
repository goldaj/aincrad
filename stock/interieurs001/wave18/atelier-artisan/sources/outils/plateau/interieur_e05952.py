"""E05952 — Atelier des potiers de vases à double renflement ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E05952', 'entrance_id': '105952', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+09', 'plan_x': '-2265.190000000', 'plan_z': '2687.110000000', 'game_x': '568.809997559', 'game_y': '0.759999990', 'game_z': '2469.110107422', 'angle_rad': '0.326551116', 'sx': '1.096111067', 'sy': '0.999865115', 'sz': '1.087931010', 'threshold_x': '567.023196106', 'threshold_z': '2474.385952759', 'outward_x': '-0.320778318', 'outward_z': '0.947154302', 'shell_width': '18.239288148', 'shell_depth': '11.140413538', 'ground_storey_height': '3.736495934', 'upper_storey_height': '3.109580507', 'storeys': '3', 'door_width': '2.477211010', 'door_height': '2.741630144', 'door_local_x': '0.000000000', 'door_local_z': '5.570206769', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=112
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
