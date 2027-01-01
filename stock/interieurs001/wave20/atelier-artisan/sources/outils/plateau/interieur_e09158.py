"""E09158 — Atelier des figurines de petits ours en bois ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E09158', 'entrance_id': '109158', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+11', 'plan_x': '-2316.500000000', 'plan_z': '3230.730000000', 'game_x': '517.500000000', 'game_y': '0.089079998', 'game_z': '3012.729980469', 'angle_rad': '0.374896737', 'sx': '0.991666657', 'sy': '1.048233271', 'sz': '0.825000027', 'threshold_x': '515.953270721', 'threshold_z': '3016.660604553', 'outward_x': '-0.366176440', 'outward_z': '0.930545439', 'shell_width': '16.501333174', 'shell_depth': '8.448000273', 'ground_storey_height': '4.013685193', 'upper_storey_height': '3.260005472', 'storeys': '2', 'door_width': '2.241166645', 'door_height': '2.874255628', 'door_local_x': '0.000000000', 'door_local_z': '4.224000137', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=304
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
