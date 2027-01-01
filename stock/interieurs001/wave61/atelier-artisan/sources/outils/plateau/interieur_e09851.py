"""E09851 — Maison-atelier de porte-linges à barres obliques alternées ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E09851', 'entrance_id': '109851', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+12', 'plan_x': '1999.130000000', 'plan_z': '3331.230000000', 'game_x': '4833.129882812', 'game_y': '-0.039999999', 'game_z': '3113.229980469', 'angle_rad': '2.619564664', 'sx': '0.960000008', 'sy': '1.035814762', 'sz': '1.112068963', 'threshold_x': '4830.290735168', 'threshold_z': '3108.294545288', 'outward_x': '-0.498639043', 'outward_z': '-0.866809728', 'shell_width': '15.974400138', 'shell_depth': '11.387586183', 'ground_storey_height': '3.719610811', 'upper_storey_height': '3.221383910', 'storeys': '3', 'door_width': '2.169600019', 'door_height': '2.840204078', 'door_local_x': '0.000000000', 'door_local_z': '5.693793091', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=351
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
