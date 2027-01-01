"""E09672 — Maison-atelier de montage des cassettes à couture et deux compartiments ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E09672', 'entrance_id': '109672', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+14_+12', 'plan_x': '914.890000000', 'plan_z': '3303.160000000', 'game_x': '3748.889892578', 'game_y': '-0.000640000', 'game_z': '3085.159912109', 'angle_rad': '2.593908304', 'sx': '0.993888877', 'sy': '0.972529113', 'sz': '0.979310329', 'threshold_x': '3746.279008484', 'threshold_z': '3080.879237976', 'outward_x': '-0.520711680', 'outward_z': '-0.853732596', 'shell_width': '16.538310918', 'shell_depth': '10.028137771', 'ground_storey_height': '3.920264856', 'upper_storey_height': '3.024565542', 'storeys': '2', 'door_width': '2.246188863', 'door_height': '2.666674829', 'door_local_x': '0.000000000', 'door_local_z': '5.014068886', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=355
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
