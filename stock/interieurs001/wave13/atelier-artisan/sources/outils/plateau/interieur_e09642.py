"""E09642 — Atelier des figurines de lièvres stylisés ; invention non canonique, recette métier v13."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v13 import construire_candidat,run
ROW={'origin': 'E09642', 'entrance_id': '109642', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+12', 'plan_x': '-1210.880000000', 'plan_z': '3298.500000000', 'game_x': '1623.119995117', 'game_y': '0.000000000', 'game_z': '3080.500000000', 'angle_rad': '2.714685158', 'sx': '1.240000036', 'sy': '1.150233030', 'sz': '1.068965507', 'threshold_x': '1620.853813629', 'threshold_z': '3075.518104553', 'outward_x': '-0.414057833', 'outward_z': '-0.910250576', 'shell_width': '20.633600598', 'shell_depth': '10.946206791', 'ground_storey_height': '4.130486812', 'upper_storey_height': '3.577224724', 'storeys': '3', 'door_width': '2.802400081', 'door_height': '3.153938969', 'door_local_x': '0.000000000', 'door_local_z': '5.473103396', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=303
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
