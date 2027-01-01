"""E08682 — Maison-atelier de pochettes à double ligne de couture diagonale ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E08682', 'entrance_id': '108682', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+11', 'plan_x': '-2003.340000000', 'plan_z': '3159.990000000', 'game_x': '830.659973145', 'game_y': '0.170000002', 'game_z': '2941.989990234', 'angle_rad': '2.590592238', 'sx': '1.303333348', 'sy': '1.100588441', 'sz': '1.094827602', 'threshold_x': '827.725261230', 'threshold_z': '2937.214082947', 'outward_x': '-0.523539846', 'outward_z': '-0.852001191', 'shell_width': '21.687466917', 'shell_depth': '11.211034642', 'ground_storey_height': '4.112899004', 'upper_storey_height': '3.422830051', 'storeys': '3', 'door_width': '2.945533367', 'door_height': '3.017813505', 'door_local_x': '0.000000000', 'door_local_z': '5.605517321', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=291
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
