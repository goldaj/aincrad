"""E06296 — Atelier des tasses de cérémonie de jardin ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E06296', 'entrance_id': '106296', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+09', 'plan_x': '809.330000000', 'plan_z': '2744.080000000', 'game_x': '3643.330078125', 'game_y': '0.685679972', 'game_z': '2526.080078125', 'angle_rad': '-0.525867717', 'sx': '0.917777760', 'sy': '0.934554100', 'sz': '0.943965541', 'threshold_x': '3645.756120453', 'threshold_z': '2530.260174866', 'outward_x': '0.501963672', 'outward_z': '0.864888705', 'shell_width': '15.271821922', 'shell_depth': '9.666207144', 'ground_storey_height': '3.767187577', 'upper_storey_height': '2.906463251', 'storeys': '2', 'door_width': '2.074177737', 'door_height': '2.562547342', 'door_local_x': '0.000000000', 'door_local_z': '4.833103572', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=176
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
