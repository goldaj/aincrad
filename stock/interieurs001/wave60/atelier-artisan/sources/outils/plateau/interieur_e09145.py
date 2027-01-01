"""E09145 — Maison-atelier de broches en étoile à quatre perles ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E09145', 'entrance_id': '109145', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+11', 'plan_x': '1415.700000000', 'plan_z': '3228.540000000', 'game_x': '4249.700195312', 'game_y': '0.089999996', 'game_z': '3010.540039062', 'angle_rad': '2.786767216', 'sx': '1.243888917', 'sy': '1.099868059', 'sz': '1.203448323', 'threshold_x': '4247.559471893', 'threshold_z': '3004.762210693', 'outward_x': '-0.347426682', 'outward_z': '-0.937707151', 'shell_width': '20.698311572', 'shell_depth': '12.323310825', 'ground_storey_height': '3.949626200', 'upper_storey_height': '3.420589664', 'storeys': '3', 'door_width': '2.811188952', 'door_height': '3.015838218', 'door_local_x': '0.000000000', 'door_local_z': '6.161655412', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=291
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
