"""E09763 — Atelier des petits coffrets de linge à couvercle ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E09763', 'entrance_id': '109763', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+12', 'plan_x': '-599.120000000', 'plan_z': '3316.870000000', 'game_x': '2234.879882812', 'game_y': '-0.020000000', 'game_z': '3098.870117188', 'angle_rad': '-2.814692492', 'sx': '1.211666668', 'sy': '1.062927127', 'sz': '0.864655173', 'threshold_x': '2236.301443024', 'threshold_z': '3094.677528381', 'outward_x': '0.321108898', 'outward_z': '-0.947042278', 'shell_width': '20.162133359', 'shell_depth': '8.854068970', 'ground_storey_height': '3.816971313', 'upper_storey_height': '3.305703365', 'storeys': '3', 'door_width': '2.738366670', 'door_height': '2.914546182', 'door_local_x': '0.000000000', 'door_local_z': '4.427034485', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=371
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
