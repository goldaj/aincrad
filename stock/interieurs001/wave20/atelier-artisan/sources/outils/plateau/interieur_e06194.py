"""E06194 — Atelier des crochets courbes de rangement ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E06194', 'entrance_id': '106194', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+05_+09', 'plan_x': '-1499.990000000', 'plan_z': '2726.550000000', 'game_x': '1334.010009766', 'game_y': '0.709999979', 'game_z': '2508.550048828', 'angle_rad': '-2.743483038', 'sx': '1.066666667', 'sy': '0.936358988', 'sz': '0.958620717', 'threshold_x': '1335.912779388', 'threshold_z': '2504.025749207', 'outward_x': '0.387676488', 'outward_z': '-0.921795498', 'shell_width': '17.749333342', 'shell_depth': '9.816276138', 'ground_storey_height': '3.774463082', 'upper_storey_height': '2.912076454', 'storeys': '2', 'door_width': '2.410666668', 'door_height': '2.567496346', 'door_local_x': '0.000000000', 'door_local_z': '4.908138069', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=138
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
