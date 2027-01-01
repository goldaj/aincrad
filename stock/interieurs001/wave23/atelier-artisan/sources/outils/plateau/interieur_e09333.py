"""E09333 — Maison-atelier de montage des petits tirants en cuir ; invention non canonique, recette métier v23."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v23 import construire_candidat,run
ROW={'origin': 'E09333', 'entrance_id': '109333', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+11', 'plan_x': '-1683.760000000', 'plan_z': '3256.630000000', 'game_x': '1150.239990234', 'game_y': '0.049999997', 'game_z': '3038.629882812', 'angle_rad': '0.141371668', 'sx': '1.141111121', 'sy': '1.075029612', 'sz': '1.092241416', 'threshold_x': '1149.452031708', 'threshold_z': '3044.166368408', 'outward_x': '-0.140901231', 'outward_z': '0.990023658', 'shell_width': '18.988089052', 'shell_depth': '11.184552095', 'ground_storey_height': '4.116288383', 'upper_storey_height': '3.343342092', 'storeys': '2', 'door_width': '2.578911133', 'door_height': '2.947731195', 'door_local_x': '0.000000000', 'door_local_z': '5.592276047', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=274
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
