"""E08631 — Maison-atelier de finition des étuis à deux bandes cousues ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E08631', 'entrance_id': '108631', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+19_+11', 'plan_x': '2037.330000000', 'plan_z': '3150.950000000', 'game_x': '4871.330078125', 'game_y': '0.188199997', 'game_z': '2932.949951172', 'angle_rad': '0.412770340', 'sx': '0.835555575', 'sy': '1.163036108', 'sz': '1.246551759', 'threshold_x': '4868.769809570', 'threshold_z': '2938.796262207', 'outward_x': '-0.401148532', 'outward_z': '0.916013021', 'shell_width': '13.903644761', 'shell_depth': '12.764690015', 'ground_storey_height': '4.176462664', 'upper_storey_height': '3.617042296', 'storeys': '3', 'door_width': '1.888355599', 'door_height': '3.189045008', 'door_local_x': '0.000000000', 'door_local_z': '6.382345007', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=337
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
