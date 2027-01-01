"""E08120 — Maison-atelier des petits supports de fleurs de tailles variées ; invention non canonique, recette métier v24."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v24 import construire_candidat,run
ROW={'origin': 'E08120', 'entrance_id': '108120', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+11', 'plan_x': '-837.350000000', 'plan_z': '3064.050000000', 'game_x': '1996.650024414', 'game_y': '0.295800000', 'game_z': '2846.050048828', 'angle_rad': '-0.131772356', 'sx': '0.710555579', 'sy': '1.037439823', 'sz': '1.041379293', 'threshold_x': '1997.350584946', 'threshold_z': '2851.335686646', 'outward_x': '0.131391339', 'outward_z': '0.991330579', 'shell_width': '11.823644830', 'shell_depth': '10.663723964', 'ground_storey_height': '3.972357083', 'upper_storey_height': '3.226437850', 'storeys': '2', 'door_width': '1.605855608', 'door_height': '2.844659995', 'door_local_x': '0.000000000', 'door_local_z': '5.331861982', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=256
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
