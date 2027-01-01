"""E08056 — Maison-atelier de treillis à nervures en deux bandes ondulées ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E08056', 'entrance_id': '108056', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+11', 'plan_x': '1293.620000000', 'plan_z': '3054.010000000', 'game_x': '4127.620117188', 'game_y': '0.305960000', 'game_z': '2836.010009766', 'angle_rad': '-0.132819549', 'sx': '1.306666689', 'sy': '1.090964317', 'sz': '0.912931051', 'threshold_x': '4128.239119530', 'threshold_z': '2840.643048401', 'outward_x': '0.132429381', 'outward_z': '0.991192443', 'shell_width': '21.742933707', 'shell_depth': '9.348413961', 'ground_storey_height': '3.917652864', 'upper_storey_height': '3.392899027', 'storeys': '3', 'door_width': '2.953066717', 'door_height': '2.991424158', 'door_local_x': '0.000000000', 'door_local_z': '4.674206980', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=192
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
