"""E07546 — Herbes de la colline ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E07546', 'entrance_id': '107546', 'model': 'Rue7', 'bank': 'ville', 'role_hint': 'Epices', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+10', 'plan_x': '-751.290000000', 'plan_z': '2956.580000000', 'game_x': '2082.709960938', 'game_y': '0.419999987', 'game_z': '2738.580078125', 'angle_rad': '-2.731963861', 'sx': '1.278888838', 'sy': '1.178414822', 'sz': '1.072413786', 'threshold_x': '2084.896759033', 'threshold_z': '2733.543576965', 'outward_x': '0.398268858', 'outward_z': '-0.917268726', 'shell_width': '21.280710268', 'shell_depth': '10.981517171', 'ground_storey_height': '4.847998576', 'upper_storey_height': '3.664870095', 'storeys': '2', 'door_width': '2.376175461', 'door_height': '3.145189159', 'door_local_x': '0.000000000', 'door_local_z': '5.490758585', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=220
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
