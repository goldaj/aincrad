"""E05920 — Maison-atelier de tasses à anse circulaire décentrée ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E05920', 'entrance_id': '105920', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+09', 'plan_x': '-749.570000000', 'plan_z': '2682.250000000', 'game_x': '2084.429931641', 'game_y': '0.769999981', 'game_z': '2464.250000000', 'angle_rad': '-2.680302104', 'sx': '1.253333288', 'sy': '0.984072328', 'sz': '1.126724152', 'threshold_x': '2086.997660522', 'threshold_z': '2459.084136963', 'outward_x': '0.445104137', 'outward_z': '-0.895478815', 'shell_width': '20.855465919', 'shell_depth': '11.537655313', 'ground_storey_height': '3.533803728', 'upper_storey_height': '3.060464939', 'storeys': '3', 'door_width': '2.832533232', 'door_height': '2.698326322', 'door_local_x': '0.000000000', 'door_local_z': '5.768827656', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=80
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
