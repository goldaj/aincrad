"""E06815 — Maison-atelier de montage de pots à deux anses divergentes ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E06815', 'entrance_id': '106815', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+12_+10', 'plan_x': '381.810000000', 'plan_z': '2829.080000000', 'game_x': '3215.810058594', 'game_y': '0.579999983', 'game_z': '2611.080078125', 'angle_rad': '-2.392497336', 'sx': '1.038888914', 'sy': '1.128897429', 'sz': '1.189655184', 'threshold_x': '3219.957910156', 'threshold_z': '2606.619581604', 'outward_x': '0.680976535', 'outward_z': '-0.732305236', 'shell_width': '17.287111531', 'shell_depth': '12.182069085', 'ground_storey_height': '4.053870666', 'upper_storey_height': '3.510871003', 'storeys': '3', 'door_width': '2.347888946', 'door_height': '3.095436749', 'door_local_x': '0.000000000', 'door_local_z': '6.091034543', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=102
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
