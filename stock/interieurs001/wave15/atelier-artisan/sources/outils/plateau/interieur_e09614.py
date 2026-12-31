"""E09614 — Atelier des porte-serviettes à deux anneaux ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E09614', 'entrance_id': '109614', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+12', 'plan_x': '1826.180000000', 'plan_z': '3295.090000000', 'game_x': '4660.180175781', 'game_y': '0.001639999', 'game_z': '3077.090087891', 'angle_rad': '0.489041254', 'sx': '0.873333316', 'sy': '0.961235285', 'sz': '0.931034493', 'threshold_x': '4657.940784302', 'threshold_z': '3081.298226318', 'outward_x': '-0.469779739', 'outward_z': '0.882783664', 'shell_width': '14.532266373', 'shell_depth': '9.533793206', 'ground_storey_height': '3.451795908', 'upper_storey_height': '2.989441736', 'storeys': '3', 'door_width': '1.973733293', 'door_height': '2.635707151', 'door_local_x': '0.000000000', 'door_local_z': '4.766896603', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=308
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
