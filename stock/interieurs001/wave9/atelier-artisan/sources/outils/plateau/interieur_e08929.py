"""E08929 — Atelier des étuis d’outils souples ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E08929', 'entrance_id': '108929', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+11', 'plan_x': '-909.580000000', 'plan_z': '3197.520000000', 'game_x': '1924.420043945', 'game_y': '0.121919997', 'game_z': '2979.520019531', 'angle_rad': '0.516442933', 'sx': '1.231666658', 'sy': '0.940942764', 'sz': '1.045689685', 'threshold_x': '1921.776325684', 'threshold_z': '2984.175697021', 'outward_x': '-0.493790110', 'outward_z': '0.869581122', 'shell_width': '20.494933185', 'shell_depth': '10.707862371', 'ground_storey_height': '3.792940283', 'upper_storey_height': '2.926331997', 'storeys': '2', 'door_width': '2.783566647', 'door_height': '2.580065060', 'door_local_x': '0.000000000', 'door_local_z': '5.353931186', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=258
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
