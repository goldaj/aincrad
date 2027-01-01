"""E08227 — Maison-atelier de préparation des tartes à crème en double couronne ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E08227', 'entrance_id': '108227', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+11', 'plan_x': '-1005.990000000', 'plan_z': '3083.650000000', 'game_x': '1828.010009766', 'game_y': '0.267399997', 'game_z': '2865.649902344', 'angle_rad': '-0.106988676', 'sx': '1.028333383', 'sy': '1.004691839', 'sz': '1.194827615', 'threshold_x': '1828.663266983', 'threshold_z': '2871.732440796', 'outward_x': '0.106784684', 'outward_z': '0.994282169', 'shell_width': '17.111467496', 'shell_depth': '12.235034780', 'ground_storey_height': '3.846965052', 'upper_storey_height': '3.124591620', 'storeys': '2', 'door_width': '2.324033446', 'door_height': '2.754865023', 'door_local_x': '0.000000000', 'door_local_z': '6.117517390', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=288
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
