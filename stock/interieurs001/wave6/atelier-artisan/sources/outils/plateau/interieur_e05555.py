"""E05555 — Couvertures à galons des haltes ; invention non canonique, recette métier v6."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v6 import construire_candidat,run
ROW={'origin': 'E05555', 'entrance_id': '105555', 'model': 'Rue2', 'bank': 'ville', 'role_hint': 'Drap', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+09', 'plan_x': '-1467.430000000', 'plan_z': '2620.990000000', 'game_x': '1366.569946289', 'game_y': '0.839999974', 'game_z': '2402.989990234', 'angle_rad': '-2.689203310', 'sx': '1.221111121', 'sy': '1.050788879', 'sz': '1.211206880', 'threshold_x': '1369.280666809', 'threshold_z': '2397.412437134', 'outward_x': '0.437115768', 'outward_z': '-0.899405251', 'shell_width': '20.319289052', 'shell_depth': '12.402758456', 'ground_storey_height': '4.016115097', 'upper_storey_height': '3.267953415', 'storeys': '2', 'door_width': '2.268824463', 'door_height': '2.804555519', 'door_local_x': '0.000000000', 'door_local_z': '6.201379228', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=92
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
