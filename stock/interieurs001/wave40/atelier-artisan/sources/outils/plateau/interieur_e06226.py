"""E06226 — Maison-atelier de glaçage de vases à trois ceintures ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E06226', 'entrance_id': '106226', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+09', 'plan_x': '-2317.510000000', 'plan_z': '2731.610000000', 'game_x': '516.489990234', 'game_y': '0.705559969', 'game_z': '2513.610107422', 'angle_rad': '-2.768615789', 'sx': '0.985000018', 'sy': '1.076050997', 'sz': '1.261206953', 'threshold_x': '518.842989807', 'threshold_z': '2507.596693726', 'outward_x': '0.364389238', 'outward_z': '-0.931246736', 'shell_width': '16.390400291', 'shell_depth': '12.914759196', 'ground_storey_height': '4.120199267', 'upper_storey_height': '3.346518600', 'storeys': '2', 'door_width': '2.226100040', 'door_height': '2.950531833', 'door_local_x': '0.000000000', 'door_local_z': '6.457379598', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=84
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
