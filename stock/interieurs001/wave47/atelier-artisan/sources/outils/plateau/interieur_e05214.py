"""E05214 — Maison-atelier de montage de petits crochets pour manteaux à branche courte ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E05214', 'entrance_id': '105214', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+09_+09', 'plan_x': '-479.470000000', 'plan_z': '2568.000000000', 'game_x': '2354.530029297', 'game_y': '0.909999967', 'game_z': '2350.000000000', 'angle_rad': '0.655022058', 'sx': '0.763888915', 'sy': '1.065068841', 'sz': '1.181034517', 'threshold_x': '2350.846400452', 'threshold_z': '2354.795397644', 'outward_x': '-0.609176736', 'outward_z': '0.793034491', 'shell_width': '12.711111553', 'shell_depth': '12.093793455', 'ground_storey_height': '4.078148592', 'upper_storey_height': '3.312364095', 'storeys': '2', 'door_width': '1.726388949', 'door_height': '2.920418762', 'door_local_x': '0.000000000', 'door_local_z': '6.046896728', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=106
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
