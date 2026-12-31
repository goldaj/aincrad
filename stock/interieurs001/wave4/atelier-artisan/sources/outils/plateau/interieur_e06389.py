"""E06389 — Bols et gamelles des voyageurs ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E06389', 'entrance_id': '106389', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+19_+09', 'plan_x': '2150.480000000', 'plan_z': '2759.370000000', 'game_x': '4984.479980469', 'game_y': '0.669999957', 'game_z': '2541.370117188', 'angle_rad': '-2.891661502', 'sx': '0.694444424', 'sy': '1.097725868', 'sz': '0.909482757', 'threshold_x': '4985.631719131', 'threshold_z': '2536.858247070', 'outward_x': '0.247337251', 'outward_z': '-0.968929453', 'shell_width': '11.555555216', 'shell_depth': '9.313103436', 'ground_storey_height': '4.102201570', 'upper_storey_height': '3.413927450', 'storeys': '3', 'door_width': '1.569444398', 'door_height': '3.009964331', 'door_local_x': '0.000000000', 'door_local_z': '4.656551718', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=162
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
