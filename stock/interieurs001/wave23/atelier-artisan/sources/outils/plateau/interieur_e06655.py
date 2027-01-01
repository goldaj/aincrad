"""E06655 — Maison-atelier de tissage des petits bandeaux à croix ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E06655', 'entrance_id': '106655', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+10', 'plan_x': '871.340000000', 'plan_z': '2803.690000000', 'game_x': '3705.340087891', 'game_y': '0.617240012', 'game_z': '2585.689941406', 'angle_rad': '2.630734781', 'sx': '1.307222249', 'sy': '1.033511400', 'sz': '1.124999977', 'threshold_x': '3702.523875427', 'threshold_z': '2580.665347290', 'outward_x': '-0.488925771', 'outward_z': '-0.872325393', 'shell_width': '21.752178228', 'shell_depth': '11.519999769', 'ground_storey_height': '3.957315151', 'upper_storey_height': '3.214220455', 'storeys': '2', 'door_width': '2.954322283', 'door_height': '2.833888259', 'door_local_x': '0.000000000', 'door_local_z': '5.759999885', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=169
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
