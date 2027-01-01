"""E06135 — Maison-atelier de décoration de petites coupelles à motifs alternés ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E06135', 'entrance_id': '106135', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+09', 'plan_x': '1424.490000000', 'plan_z': '2716.330000000', 'game_x': '4258.490234375', 'game_y': '0.719999969', 'game_z': '2498.330078125', 'angle_rad': '3.046646749', 'sx': '1.020555584', 'sy': '1.069747210', 'sz': '0.853448281', 'threshold_x': '4258.075976524', 'threshold_z': '2493.980103760', 'outward_x': '-0.094803317', 'outward_z': '-0.995496023', 'shell_width': '16.982044913', 'shell_depth': '8.739310395', 'ground_storey_height': '4.096062065', 'upper_storey_height': '3.326913822', 'storeys': '2', 'door_width': '2.306455619', 'door_height': '2.933246849', 'door_local_x': '0.000000000', 'door_local_z': '4.369655197', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=112
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
