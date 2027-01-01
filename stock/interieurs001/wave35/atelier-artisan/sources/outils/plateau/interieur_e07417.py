"""E07417 — Maison-atelier de tressage des rubans à boucle intérieure ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E07417', 'entrance_id': '107417', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+02_+10', 'plan_x': '-2081.830000000', 'plan_z': '2935.150000000', 'game_x': '752.169982910', 'game_y': '0.451399982', 'game_z': '2717.149902344', 'angle_rad': '0.020769418', 'sx': '0.863333340', 'sy': '0.969113111', 'sz': '0.872413801', 'threshold_x': '752.077217598', 'threshold_z': '2721.615697632', 'outward_x': '-0.020767924', 'outward_z': '0.999784323', 'shell_width': '14.365866783', 'shell_depth': '8.933517327', 'ground_storey_height': '3.710734104', 'upper_storey_height': '3.013941777', 'storeys': '2', 'door_width': '1.951133349', 'door_height': '2.657308152', 'door_local_x': '0.000000000', 'door_local_z': '4.466758664', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=155
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
