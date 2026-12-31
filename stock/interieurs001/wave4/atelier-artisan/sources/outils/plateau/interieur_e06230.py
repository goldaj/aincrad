"""E06230 — Entonnoirs de cuisine ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E06230', 'entrance_id': '106230', 'model': 'Rue6', 'bank': 'ville', 'role_hint': 'Cuivre', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+09', 'plan_x': '-373.140000000', 'plan_z': '2732.590000000', 'game_x': '2460.860107422', 'game_y': '0.701640010', 'game_z': '2514.590087891', 'angle_rad': '-2.493202835', 'sx': '1.277222220', 'sy': '0.968136132', 'sz': '1.231896542', 'threshold_x': '2464.669115906', 'threshold_z': '2509.562800598', 'outward_x': '0.603903783', 'outward_z': '-0.797057226', 'shell_width': '21.252977737', 'shell_depth': '12.614620589', 'ground_storey_height': '3.623733541', 'upper_storey_height': '3.010903370', 'storeys': '3', 'door_width': '2.754968328', 'door_height': '2.583955336', 'door_local_x': '0.000000000', 'door_local_z': '6.307310295', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=88
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
