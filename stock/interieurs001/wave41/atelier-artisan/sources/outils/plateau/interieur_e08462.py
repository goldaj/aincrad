"""E08462 — Maison-atelier de montage des étuis à languette arquée ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E08462', 'entrance_id': '108462', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+14_+11', 'plan_x': '818.520000000', 'plan_z': '3125.130000000', 'game_x': '3652.520019531', 'game_y': '0.211479992', 'game_z': '2907.129882812', 'angle_rad': '-0.206123388', 'sx': '1.203888872', 'sy': '1.066934705', 'sz': '1.023275838', 'threshold_x': '3653.592304688', 'threshold_z': '2912.258150635', 'outward_x': '0.204666896', 'outward_z': '0.978831682', 'shell_width': '20.032710833', 'shell_depth': '10.478344586', 'ground_storey_height': '4.085292985', 'upper_storey_height': '3.318166932', 'storeys': '2', 'door_width': '2.720788851', 'door_height': '2.925534961', 'door_local_x': '0.000000000', 'door_local_z': '5.239172293', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=254
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
