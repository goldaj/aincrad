"""E09080 — Pots de fleurs miniatures de chevet ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E09080', 'entrance_id': '109080', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+11', 'plan_x': '636.370000000', 'plan_z': '3219.130000000', 'game_x': '3470.370117188', 'game_y': '0.099999994', 'game_z': '3001.129882812', 'angle_rad': '0.251152878', 'sx': '0.700555552', 'sy': '1.092309475', 'sz': '0.961206913', 'threshold_x': '3469.147051926', 'threshold_z': '3005.896861572', 'outward_x': '-0.248520833', 'outward_z': '0.968626551', 'shell_width': '11.657244378', 'shell_depth': '9.842758786', 'ground_storey_height': '3.922483325', 'upper_storey_height': '3.397082467', 'storeys': '3', 'door_width': '1.583255547', 'door_height': '2.995112580', 'door_local_x': '0.000000000', 'door_local_z': '4.921379393', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=302
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
