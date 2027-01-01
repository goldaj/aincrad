"""E05989 — Maison-atelier de décor des pots à col incliné ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E05989', 'entrance_id': '105989', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+09', 'plan_x': '-2157.190000000', 'plan_z': '2692.790000000', 'game_x': '676.809997559', 'game_y': '0.750840008', 'game_z': '2474.790039062', 'angle_rad': '-2.791654143', 'sx': '1.027222217', 'sy': '0.941041172', 'sz': '0.880172390', 'threshold_x': '678.355000305', 'threshold_z': '2470.556677246', 'outward_x': '0.342840045', 'outward_z': '-0.939393796', 'shell_width': '17.092977698', 'shell_depth': '9.012965274', 'ground_storey_height': '3.793336963', 'upper_storey_height': '2.926638044', 'storeys': '2', 'door_width': '2.321522211', 'door_height': '2.580334892', 'door_local_x': '0.000000000', 'door_local_z': '4.506482637', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=138
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
