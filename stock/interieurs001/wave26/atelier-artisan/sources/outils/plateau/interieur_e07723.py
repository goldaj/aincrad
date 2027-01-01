"""E07723 — Maison-atelier de montage des étagères pour fiches de commande ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E07723', 'entrance_id': '107723', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+10', 'plan_x': '-899.280000000', 'plan_z': '2990.970000000', 'game_x': '1934.719970703', 'game_y': '0.379999995', 'game_z': '2772.969970703', 'angle_rad': '2.708576453', 'sx': '1.135555557', 'sy': '1.022258282', 'sz': '1.088793084', 'threshold_x': '1932.380801239', 'threshold_z': '2767.909863892', 'outward_x': '-0.419610525', 'outward_z': '-0.907704251', 'shell_width': '18.895644462', 'shell_depth': '11.149241181', 'ground_storey_height': '4.120723134', 'upper_storey_height': '3.179223256', 'storeys': '2', 'door_width': '2.566355558', 'door_height': '2.803032208', 'door_local_x': '0.000000000', 'door_local_z': '5.574620590', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=214
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
