"""E08622 — Atelier des préparateurs de bouchées en caissettes ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E08622', 'entrance_id': '108622', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+11', 'plan_x': '-1309.610000000', 'plan_z': '3149.880000000', 'game_x': '1524.390014648', 'game_y': '0.189999998', 'game_z': '2931.879882812', 'angle_rad': '-0.121649448', 'sx': '1.280000018', 'sy': '0.986987829', 'sz': '0.957758616', 'threshold_x': '1524.985079765', 'threshold_z': '2936.747367554', 'outward_x': '0.121349630', 'outward_z': '0.992609826', 'shell_width': '21.299200292', 'shell_depth': '9.807448231', 'ground_storey_height': '3.779176398', 'upper_storey_height': '3.069532149', 'storeys': '2', 'door_width': '2.892800040', 'door_height': '2.706320628', 'door_local_x': '0.000000000', 'door_local_z': '4.903724115', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=295
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
