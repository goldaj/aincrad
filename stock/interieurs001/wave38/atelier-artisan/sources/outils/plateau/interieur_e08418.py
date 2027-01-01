"""E08418 — Maison-atelier de montage des petites housses à deux coutures verticales ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E08418', 'entrance_id': '108418', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+17_+11', 'plan_x': '1716.940000000', 'plan_z': '3116.590000000', 'game_x': '4550.939941406', 'game_y': '0.225639999', 'game_z': '2898.590087891', 'angle_rad': '-2.651155131', 'sx': '1.347222196', 'sy': '1.080411196', 'sz': '1.075862069', 'threshold_x': '4553.534469604', 'threshold_z': '2893.730968018', 'outward_x': '0.471011884', 'outward_z': '-0.882126865', 'shell_width': '22.417777342', 'shell_depth': '11.016827585', 'ground_storey_height': '4.136894469', 'upper_storey_height': '3.360078819', 'storeys': '2', 'door_width': '3.044722163', 'door_height': '2.962487499', 'door_local_x': '0.000000000', 'door_local_z': '5.508413793', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=307
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
