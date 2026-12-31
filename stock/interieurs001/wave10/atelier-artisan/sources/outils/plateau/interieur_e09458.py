"""E09458 — Atelier des chevalets à recettes ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E09458', 'entrance_id': '109458', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+11', 'plan_x': '1896.770000000', 'plan_z': '3272.980000000', 'game_x': '4730.770019531', 'game_y': '0.030080000', 'game_z': '3054.979980469', 'angle_rad': '0.477696640', 'sx': '1.347777739', 'sy': '1.030671358', 'sz': '1.255172453', 'threshold_x': '4727.815541382', 'threshold_z': '3060.687058716', 'outward_x': '-0.459734884', 'outward_z': '0.888056212', 'shell_width': '22.427021579', 'shell_depth': '12.852965923', 'ground_storey_height': '4.154636245', 'upper_storey_height': '3.205387924', 'storeys': '2', 'door_width': '3.045977690', 'door_height': '2.826100864', 'door_local_x': '0.000000000', 'door_local_z': '6.426482961', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=368
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
