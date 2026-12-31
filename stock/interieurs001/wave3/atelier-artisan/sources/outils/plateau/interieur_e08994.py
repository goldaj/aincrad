"""E08994 — Carnets de route reliés ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E08994', 'entrance_id': '108994', 'model': 'Rue4', 'bank': 'ville', 'role_hint': 'Livre', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+10_+11', 'plan_x': '-249.970000000', 'plan_z': '3207.220000000', 'game_x': '2584.030029297', 'game_y': '0.109999999', 'game_z': '2989.219970703', 'angle_rad': '-2.804045975', 'sx': '0.818333315', 'sy': '0.969102442', 'sz': '0.839655157', 'threshold_x': '2585.453754272', 'threshold_z': '2985.163530884', 'outward_x': '0.331173210', 'outward_z': '-0.943569979', 'shell_width': '13.617066359', 'shell_depth': '8.598068810', 'ground_storey_height': '3.832800159', 'upper_storey_height': '3.013908595', 'storeys': '2', 'door_width': '1.520463299', 'door_height': '2.586534418', 'door_local_x': '0.000000000', 'door_local_z': '4.299034405', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=367
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
