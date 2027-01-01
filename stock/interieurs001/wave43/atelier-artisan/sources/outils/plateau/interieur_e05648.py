"""E05648 — Maison-atelier de montage de bougeoirs à poignée plate ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E05648', 'entrance_id': '105648', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+09', 'plan_x': '1211.820000000', 'plan_z': '2637.900000000', 'game_x': '4045.820068359', 'game_y': '0.819999993', 'game_z': '2419.899902344', 'angle_rad': '3.061831107', 'sx': '1.293888869', 'sy': '0.946910977', 'sz': '1.192241385', 'threshold_x': '4045.333697968', 'threshold_z': '2413.815033569', 'outward_x': '-0.079677001', 'outward_z': '-0.996820734', 'shell_width': '21.530310786', 'shell_depth': '12.208551783', 'ground_storey_height': '3.625722132', 'upper_storey_height': '2.944893140', 'storeys': '2', 'door_width': '2.924188845', 'door_height': '2.596429900', 'door_local_x': '0.000000000', 'door_local_z': '6.104275892', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=77
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
