"""E09254 — Maison-atelier de maquettes de galeries à double arche ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E09254', 'entrance_id': '109254', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+08_+11', 'plan_x': '-719.970000000', 'plan_z': '3244.370000000', 'game_x': '2114.030029297', 'game_y': '0.064520001', 'game_z': '3026.370117188', 'angle_rad': '0.314857382', 'sx': '1.354444491', 'sy': '1.167187095', 'sz': '0.957758594', 'threshold_x': '2112.511439667', 'threshold_z': '3031.032776794', 'outward_x': '-0.309680867', 'outward_z': '0.950840555', 'shell_width': '22.537956330', 'shell_depth': '9.807448001', 'ground_storey_height': '4.191368857', 'upper_storey_height': '3.629951864', 'storeys': '3', 'door_width': '3.061044550', 'door_height': '3.200427014', 'door_local_x': '0.000000000', 'door_local_z': '4.903724001', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=314
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
