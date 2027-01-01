"""E08081 — Maison-atelier de petits gâteaux à trois noix et bord cranté ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E08081', 'entrance_id': '108081', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+11', 'plan_x': '-540.170000000', 'plan_z': '3059.260000000', 'game_x': '2293.830078125', 'game_y': '0.299999982', 'game_z': '2841.260009766', 'angle_rad': '0.394269891', 'sx': '0.705555542', 'sy': '1.112400651', 'sz': '0.850000006', 'threshold_x': '2292.158326111', 'threshold_z': '2845.278112488', 'outward_x': '-0.384134198', 'outward_z': '0.923277270', 'shell_width': '11.740444214', 'shell_depth': '8.704000065', 'ground_storey_height': '3.994630738', 'upper_storey_height': '3.459566025', 'storeys': '3', 'door_width': '1.594555524', 'door_height': '3.050202585', 'door_local_x': '0.000000000', 'door_local_z': '4.352000032', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=239
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
