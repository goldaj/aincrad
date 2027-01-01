"""E09875 — Maison-atelier de maquettes de pontons avec rambarde à trois poteaux ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E09875', 'entrance_id': '109875', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+12', 'plan_x': '-1506.810000000', 'plan_z': '3334.930000000', 'game_x': '1327.189941406', 'game_y': '-0.047719996', 'game_z': '3116.929931641', 'angle_rad': '2.858500239', 'sx': '0.904444436', 'sy': '0.971953690', 'sz': '1.143965475', 'threshold_x': '1325.553898468', 'threshold_z': '3111.305963135', 'outward_x': '-0.279326304', 'outward_z': '-0.960196238', 'shell_width': '15.049955408', 'shell_depth': '11.714206461', 'ground_storey_height': '3.490285701', 'upper_storey_height': '3.022775976', 'storeys': '3', 'door_width': '2.044044424', 'door_height': '2.665097018', 'door_local_x': '0.000000000', 'door_local_z': '5.857103230', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=397
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
