"""E09172 — Maison-atelier de sachets à deux plis latéraux ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E09172', 'entrance_id': '109172', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+11', 'plan_x': '2119.640000000', 'plan_z': '3232.350000000', 'game_x': '4953.640136719', 'game_y': '0.082599998', 'game_z': '3014.350097656', 'angle_rad': '-0.432841664', 'sx': '1.052222215', 'sy': '1.073114634', 'sz': '0.939655157', 'threshold_x': '4955.658135223', 'threshold_z': '3018.717446289', 'outward_x': '0.419452091', 'outward_z': '0.907777475', 'shell_width': '17.508977658', 'shell_depth': '9.622068810', 'ground_storey_height': '3.853554649', 'upper_storey_height': '3.337386510', 'storeys': '3', 'door_width': '2.378022206', 'door_height': '2.942480325', 'door_local_x': '0.000000000', 'door_local_z': '4.811034405', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=296
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
