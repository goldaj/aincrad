"""E08422 — Maison-atelier de treillis à nervures en deux triangles étagés ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E08422', 'entrance_id': '108422', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+11', 'plan_x': '-1177.080000000', 'plan_z': '3117.770000000', 'game_x': '1656.920043945', 'game_y': '0.220919997', 'game_z': '2899.770019531', 'angle_rad': '3.102846343', 'sx': '0.811666640', 'sy': '1.115736365', 'sz': '0.881034495', 'threshold_x': '1656.745307083', 'threshold_z': '2895.262508545', 'outward_x': '-0.038736616', 'outward_z': '-0.999249456', 'shell_width': '13.506132893', 'shell_depth': '9.021793228', 'ground_storey_height': '4.169506797', 'upper_storey_height': '3.469940096', 'storeys': '3', 'door_width': '1.834366607', 'door_height': '3.059349114', 'door_local_x': '0.000000000', 'door_local_z': '4.510896614', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=267
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
