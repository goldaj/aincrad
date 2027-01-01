"""E05296 — Maison-atelier des assembleurs de boîtes à séparation ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E05296', 'entrance_id': '105296', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+09_+09', 'plan_x': '-331.440000000', 'plan_z': '2580.980000000', 'game_x': '2502.560058594', 'game_y': '0.889999986', 'game_z': '2362.979980469', 'angle_rad': '0.668810149', 'sx': '0.888333334', 'sy': '0.999046504', 'sz': '0.848275865', 'threshold_x': '2499.867061768', 'threshold_z': '2366.387459717', 'outward_x': '-0.620052917', 'outward_z': '0.784559992', 'shell_width': '14.781866682', 'shell_depth': '8.686344854', 'ground_storey_height': '3.825349066', 'upper_storey_height': '3.107034629', 'storeys': '2', 'door_width': '2.007633335', 'door_height': '2.739385515', 'door_local_x': '0.000000000', 'door_local_z': '4.343172427', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=80
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
