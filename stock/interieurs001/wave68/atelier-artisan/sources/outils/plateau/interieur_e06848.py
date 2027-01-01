"""E06848 — Maison-atelier de cadres à tissage à deux bandes verticales ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E06848', 'entrance_id': '106848', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+10', 'plan_x': '1926.920000000', 'plan_z': '2835.470000000', 'game_x': '4760.919921875', 'game_y': '0.570119977', 'game_z': '2617.469970703', 'angle_rad': '0.242949837', 'sx': '1.145555590', 'sy': '1.018048882', 'sz': '1.091379324', 'threshold_x': '4759.575667419', 'threshold_z': '2622.893731689', 'outward_x': '-0.240566877', 'outward_z': '0.970632566', 'shell_width': '19.062045023', 'shell_depth': '11.175724277', 'ground_storey_height': '3.804448674', 'upper_storey_height': '3.166132025', 'storeys': '3', 'door_width': '2.588955634', 'door_height': '2.791490036', 'door_local_x': '0.000000000', 'door_local_z': '5.587862138', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=168
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
