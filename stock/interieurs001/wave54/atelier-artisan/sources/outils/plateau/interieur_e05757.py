"""E05757 — Maison-atelier de supports de clochettes à trois branches ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E05757', 'entrance_id': '105757', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+12_+09', 'plan_x': '476.940000000', 'plan_z': '2655.640000000', 'game_x': '3310.939941406', 'game_y': '0.799439967', 'game_z': '2437.639892578', 'angle_rad': '0.721693610', 'sx': '0.723333347', 'sy': '1.059503675', 'sz': '1.002586221', 'threshold_x': '3307.548629456', 'threshold_z': '2441.493354797', 'outward_x': '-0.660656992', 'outward_z': '0.750687911', 'shell_width': '12.036266886', 'shell_depth': '10.266482907', 'ground_storey_height': '4.056839570', 'upper_storey_height': '3.295056428', 'storeys': '2', 'door_width': '1.634733363', 'door_height': '2.905159075', 'door_local_x': '0.000000000', 'door_local_z': '5.133241454', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=67
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
