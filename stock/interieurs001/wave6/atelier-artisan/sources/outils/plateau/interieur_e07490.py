"""E07490 — Bouillies de voyage en bols ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E07490', 'entrance_id': '107490', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+10', 'plan_x': '-2466.710000000', 'plan_z': '2946.360000000', 'game_x': '367.290008545', 'game_y': '0.436560005', 'game_z': '2728.360107422', 'angle_rad': '-2.856056790', 'sx': '0.970555525', 'sy': '1.016858220', 'sz': '0.958620692', 'threshold_x': '368.672491913', 'threshold_z': '2723.650695801', 'outward_x': '0.281671659', 'outward_z': '-0.959510853', 'shell_width': '16.150043932', 'shell_depth': '9.816275888', 'ground_storey_height': '4.098955485', 'upper_storey_height': '3.162429065', 'storeys': '2', 'door_width': '2.193455486', 'door_height': '2.788225240', 'door_local_x': '0.000000000', 'door_local_z': '4.908137944', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=175
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
