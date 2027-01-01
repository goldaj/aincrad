"""E09833 — Maison-atelier de montage des plateaux de repas avec coupelle et cruche ; invention non canonique, recette métier v44."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v44 import construire_candidat,run
ROW={'origin': 'E09833', 'entrance_id': '109833', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+12', 'plan_x': '-977.790000000', 'plan_z': '3327.530000000', 'game_x': '1856.209960938', 'game_y': '-0.038119998', 'game_z': '3109.530029297', 'angle_rad': '2.750115317', 'sx': '1.023888898', 'sy': '0.997107923', 'sz': '1.022413792', 'threshold_x': '1854.212615662', 'threshold_z': '3104.691299133', 'outward_x': '-0.381554402', 'outward_z': '-0.924346384', 'shell_width': '17.037511263', 'shell_depth': '10.469517228', 'ground_storey_height': '3.817926237', 'upper_storey_height': '3.101005641', 'storeys': '2', 'door_width': '2.313988909', 'door_height': '2.734069925', 'door_local_x': '0.000000000', 'door_local_z': '5.234758614', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=344
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
