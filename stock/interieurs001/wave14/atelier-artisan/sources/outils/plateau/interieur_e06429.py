"""E06429 — Atelier des registres à coins renforcés ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E06429', 'entrance_id': '106429', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+09', 'plan_x': '-2276.820000000', 'plan_z': '2765.870000000', 'game_x': '557.179992676', 'game_y': '0.659999967', 'game_z': '2547.870117188', 'angle_rad': '0.284837725', 'sx': '0.928888907', 'sy': '1.049037218', 'sz': '1.056896572', 'threshold_x': '555.659405060', 'threshold_z': '2553.063391113', 'outward_x': '-0.281001718', 'outward_z': '0.959707265', 'shell_width': '15.456711406', 'shell_depth': '10.822620896', 'ground_storey_height': '4.016763508', 'upper_storey_height': '3.262505748', 'storeys': '2', 'door_width': '2.099288929', 'door_height': '2.876460052', 'door_local_x': '0.000000000', 'door_local_z': '5.411310448', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=159
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
