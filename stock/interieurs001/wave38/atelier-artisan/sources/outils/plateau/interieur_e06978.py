"""E06978 — Maison-atelier de montage des bobines de laine à plateau coulissant ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E06978', 'entrance_id': '106978', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+01_+10', 'plan_x': '-2390.460000000', 'plan_z': '2858.620000000', 'game_x': '443.540008545', 'game_y': '0.550000012', 'game_z': '2640.620117188', 'angle_rad': '-2.877873401', 'sx': '1.289444474', 'sy': '0.964048266', 'sz': '1.158620710', 'threshold_x': '445.086356812', 'threshold_z': '2634.893070068', 'outward_x': '0.260673014', 'outward_z': '-0.965427149', 'shell_width': '21.456356047', 'shell_depth': '11.864276070', 'ground_storey_height': '3.886078562', 'upper_storey_height': '2.998190109', 'storeys': '2', 'door_width': '2.914144511', 'door_height': '2.643420346', 'door_local_x': '0.000000000', 'door_local_z': '5.932138035', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=212
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
