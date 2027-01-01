"""E06348 — Maison-atelier de peinture de petites coupelles à double motif croisé ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E06348', 'entrance_id': '106348', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+09', 'plan_x': '878.060000000', 'plan_z': '2751.790000000', 'game_x': '3712.060058594', 'game_y': '0.680000007', 'game_z': '2533.790039062', 'angle_rad': '2.683618250', 'sx': '0.946111102', 'sy': '1.009086609', 'sz': '1.214655120', 'threshold_x': '3709.310423584', 'threshold_z': '2528.211876831', 'outward_x': '-0.442132157', 'outward_z': '-0.896949918', 'shell_width': '15.743288735', 'shell_depth': '12.438068430', 'ground_storey_height': '3.863792625', 'upper_storey_height': '3.138259354', 'storeys': '2', 'door_width': '2.138211090', 'door_height': '2.766915482', 'door_local_x': '0.000000000', 'door_local_z': '6.219034215', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=131
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
