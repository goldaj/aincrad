"""E08625 — Atelier des pains torsadés ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E08625', 'entrance_id': '108625', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+17_+11', 'plan_x': '1741.440000000', 'plan_z': '3150.130000000', 'game_x': '4575.439941406', 'game_y': '0.189999998', 'game_z': '2932.129882812', 'angle_rad': '-2.738072540', 'sx': '0.987777802', 'sy': '1.071551800', 'sz': '1.195689611', 'threshold_x': '4577.843767700', 'threshold_z': '2926.499638062', 'outward_x': '0.392658162', 'outward_z': '-0.919684493', 'shell_width': '16.436622630', 'shell_depth': '12.243861614', 'ground_storey_height': '3.847942513', 'upper_storey_height': '3.332526097', 'storeys': '3', 'door_width': '2.232377833', 'door_height': '2.938195035', 'door_local_x': '0.000000000', 'door_local_z': '6.121930807', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=287
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
