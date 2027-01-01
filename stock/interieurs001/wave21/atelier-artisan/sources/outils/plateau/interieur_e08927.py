"""E08927 — Maison-atelier de réparation des courroies de bagage ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E08927', 'entrance_id': '108927', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+11', 'plan_x': '-1051.940000000', 'plan_z': '3196.980000000', 'game_x': '1782.060058594', 'game_y': '0.124079995', 'game_z': '2978.979980469', 'angle_rad': '0.535117943', 'sx': '1.407222254', 'sy': '1.006621361', 'sz': '1.080172410', 'threshold_x': '1779.239830322', 'threshold_z': '2983.737348633', 'outward_x': '-0.509942498', 'outward_z': '0.860208491', 'shell_width': '23.416178304', 'shell_depth': '11.060965483', 'ground_storey_height': '4.057690705', 'upper_storey_height': '3.130592432', 'storeys': '2', 'door_width': '3.180322294', 'door_height': '2.760155771', 'door_local_x': '0.000000000', 'door_local_z': '5.530482741', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=234
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
