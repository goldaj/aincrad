"""E07754 — Fournil des épis dorés ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E07754', 'entrance_id': '107754', 'model': 'Rue1', 'bank': 'ville', 'role_hint': 'Pain', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+10', 'plan_x': '2020.130000000', 'plan_z': '2996.880000000', 'game_x': '4854.129882812', 'game_y': '0.370000005', 'game_z': '2778.879882812', 'angle_rad': '0.269827900', 'sx': '0.899999989', 'sy': '1.157500267', 'sz': '0.792241394', 'threshold_x': '4853.048619308', 'threshold_z': '2782.789389648', 'outward_x': '-0.266565568', 'outward_z': '0.963816787', 'shell_width': '14.975999823', 'shell_depth': '8.112551871', 'ground_storey_height': '4.327893498', 'upper_storey_height': '3.599825830', 'storeys': '3', 'door_width': '1.672199980', 'door_height': '3.089368213', 'door_local_x': '0.000000000', 'door_local_z': '4.056275936', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=256
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
