"""E05803 — Maison-atelier de plaques à relief en trois chevrons ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E05803', 'entrance_id': '105803', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+09_+09', 'plan_x': '-352.950000000', 'plan_z': '2662.880000000', 'game_x': '2481.050048828', 'game_y': '0.789999962', 'game_z': '2444.879882812', 'angle_rad': '-2.550449648', 'sx': '1.104444415', 'sy': '1.005567193', 'sz': '0.911206911', 'threshold_x': '2483.650113525', 'threshold_z': '2441.006198730', 'outward_x': '0.557310429', 'outward_z': '-0.830304213', 'shell_width': '18.377955074', 'shell_depth': '9.330758768', 'ground_storey_height': '3.757804600', 'upper_storey_height': '3.127313970', 'storeys': '3', 'door_width': '2.496044379', 'door_height': '2.757265243', 'door_local_x': '0.000000000', 'door_local_z': '4.665379384', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=124
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
