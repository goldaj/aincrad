"""E08984 — Maison-atelier de montage des petites sacoches à boucle externe ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E08984', 'entrance_id': '108984', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+11', 'plan_x': '1761.960000000', 'plan_z': '3205.170000000', 'game_x': '4595.959960938', 'game_y': '0.111319996', 'game_z': '2987.169921875', 'angle_rad': '-2.644522876', 'sx': '1.090000013', 'sy': '0.968537867', 'sz': '1.050862091', 'threshold_x': '4598.525621948', 'threshold_z': '2982.440626221', 'outward_x': '0.476851972', 'outward_z': '-0.878983616', 'shell_width': '18.137600220', 'shell_depth': '10.760827813', 'ground_storey_height': '3.904176142', 'upper_storey_height': '3.012152767', 'storeys': '2', 'door_width': '2.463400030', 'door_height': '2.655730832', 'door_local_x': '0.000000000', 'door_local_z': '5.380413907', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=302
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
