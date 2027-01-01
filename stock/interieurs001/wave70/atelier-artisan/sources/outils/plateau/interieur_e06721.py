"""E06721 — Maison-atelier de cahiers à couverture barrée et insigne triangulaire ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E06721', 'entrance_id': '106721', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+10', 'plan_x': '1061.780000000', 'plan_z': '2812.870000000', 'game_x': '3895.780029297', 'game_y': '0.610000014', 'game_z': '2594.870117188', 'angle_rad': '2.962172798', 'sx': '1.018333291', 'sy': '1.049978137', 'sz': '0.961206876', 'threshold_x': '3894.901766052', 'threshold_z': '2590.027738953', 'outward_x': '-0.178458772', 'outward_z': '-0.983947390', 'shell_width': '16.945065969', 'shell_depth': '9.842758413', 'ground_storey_height': '3.923768298', 'upper_storey_height': '3.265432006', 'storeys': '3', 'door_width': '2.301433239', 'door_height': '2.879040052', 'door_local_x': '0.000000000', 'door_local_z': '4.921379207', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=160
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
