"""E05362 — Maison-atelier de tabourets bas à pied tourné et couronne de siège ; invention non canonique, recette métier v77."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v77 import construire_candidat,run
ROW={'origin': 'E05362', 'entrance_id': '105362', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+13_+09', 'plan_x': '500.870000000', 'plan_z': '2591.230000000', 'game_x': '3334.870117188', 'game_y': '0.879999995', 'game_z': '2373.229980469', 'angle_rad': '0.704589447', 'sx': '1.096111114', 'sy': '1.125022650', 'sz': '1.074999990', 'threshold_x': '3331.305060425', 'threshold_z': '2377.423354492', 'outward_x': '-0.647721093', 'outward_z': '0.761877540', 'shell_width': '18.239288939', 'shell_depth': '11.007999895', 'ground_storey_height': '4.039956335', 'upper_storey_height': '3.498820441', 'storeys': '3', 'door_width': '2.477211118', 'door_height': '3.084812106', 'door_local_x': '0.000000000', 'door_local_z': '5.503999947', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=27
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
