"""E08083 — Maison-atelier de préparation des tartes à trois tranches ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E08083', 'entrance_id': '108083', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+11', 'plan_x': '2369.450000000', 'plan_z': '3059.670000000', 'game_x': '5203.450195312', 'game_y': '0.299999982', 'game_z': '2841.669921875', 'angle_rad': '-2.574709745', 'sx': '1.193888901', 'sy': '1.005461454', 'sz': '1.120689661', 'threshold_x': '5206.531493835', 'threshold_z': '2836.829523926', 'outward_x': '0.537005149', 'outward_z': '-0.843578965', 'shell_width': '19.866311315', 'shell_depth': '11.475862128', 'ground_storey_height': '4.053015123', 'upper_storey_height': '3.126985123', 'storeys': '2', 'door_width': '2.698188917', 'door_height': '2.756975308', 'door_local_x': '0.000000000', 'door_local_z': '5.737931064', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=241
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
