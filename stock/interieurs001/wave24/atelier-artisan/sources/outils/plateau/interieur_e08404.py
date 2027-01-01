"""E08404 — Maison-atelier de préparation des coupes de quatre baies ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E08404', 'entrance_id': '108404', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+06_+11', 'plan_x': '-1109.480000000', 'plan_z': '3114.000000000', 'game_x': '1724.520019531', 'game_y': '0.229999989', 'game_z': '2896.000000000', 'angle_rad': '2.994810458', 'sx': '1.340555518', 'sy': '1.013096929', 'sz': '0.912931049', 'threshold_x': '1723.836390228', 'threshold_z': '2891.376055603', 'outward_x': '-0.146255693', 'outward_z': '-0.989246821', 'shell_width': '22.306843826', 'shell_depth': '9.348413943', 'ground_storey_height': '3.638031071', 'upper_storey_height': '3.150731448', 'storeys': '3', 'door_width': '3.029655471', 'door_height': '2.777911778', 'door_local_x': '0.000000000', 'door_local_z': '4.674206971', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=282
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
