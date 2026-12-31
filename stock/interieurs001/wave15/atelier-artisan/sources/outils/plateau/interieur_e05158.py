"""E05158 — Atelier des patères à trois chevilles ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E05158', 'entrance_id': '105158', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+09', 'plan_x': '1206.440000000', 'plan_z': '2558.880000000', 'game_x': '4040.439941406', 'game_y': '0.919999957', 'game_z': '2340.879882812', 'angle_rad': '-0.128456234', 'sx': '1.225000025', 'sy': '1.027717948', 'sz': '0.931034511', 'threshold_x': '4041.050596352', 'threshold_z': '2345.607504272', 'outward_x': '0.128103249', 'outward_z': '0.991760837', 'shell_width': '20.384000418', 'shell_depth': '9.533793396', 'ground_storey_height': '3.690535151', 'upper_storey_height': '3.196202818', 'storeys': '3', 'door_width': '2.768500057', 'door_height': '2.818002613', 'door_local_x': '0.000000000', 'door_local_z': '4.766896698', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=39
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
