"""E05222 — Sachets d’épices de cuisine ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E05222', 'entrance_id': '105222', 'model': 'Rue7', 'bank': 'ville', 'role_hint': 'Epices', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+04_+09', 'plan_x': '-1581.850000000', 'plan_z': '2569.230000000', 'game_x': '1252.150024414', 'game_y': '0.909999967', 'game_z': '2351.229980469', 'angle_rad': '-2.752907835', 'sx': '1.354999967', 'sy': '0.984041154', 'sz': '1.121551775', 'threshold_x': '1254.326210480', 'threshold_z': '2345.915966797', 'outward_x': '0.378971663', 'outward_z': '-0.925408277', 'shell_width': '22.547199455', 'shell_depth': '11.484690174', 'ground_storey_height': '4.048345309', 'upper_storey_height': '3.060367990', 'storeys': '2', 'door_width': '2.517589939', 'door_height': '2.626405841', 'door_local_x': '0.000000000', 'door_local_z': '5.742345087', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=92
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
