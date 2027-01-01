"""E06327 — Maison-atelier de couture des pochettes à triple pan ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E06327', 'entrance_id': '106327', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+14_+09', 'plan_x': '843.900000000', 'plan_z': '2747.870000000', 'game_x': '3677.899902344', 'game_y': '0.680000007', 'game_z': '2529.870117188', 'angle_rad': '-0.553792974', 'sx': '1.384444490', 'sy': '0.996364057', 'sz': '0.831034454', 'threshold_x': '3680.137624969', 'threshold_z': '2533.489059143', 'outward_x': '0.525917064', 'outward_z': '0.850535856', 'shell_width': '23.037156321', 'shell_depth': '8.509792812', 'ground_storey_height': '3.815077974', 'upper_storey_height': '3.098692217', 'storeys': '2', 'door_width': '3.128844548', 'door_height': '2.732030244', 'door_local_x': '0.000000000', 'door_local_z': '4.254896406', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=121
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
