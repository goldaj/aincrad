"""E08837 — Maison-atelier de montage des broches à trois perles triangulées ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E08837', 'entrance_id': '108837', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+11', 'plan_x': '-804.000000000', 'plan_z': '3183.160000000', 'game_x': '2030.000000000', 'game_y': '0.149359986', 'game_z': '2965.159912109', 'angle_rad': '-2.765125136', 'sx': '1.358888884', 'sy': '1.021893024', 'sz': '0.987931030', 'threshold_x': '2031.859587402', 'threshold_z': '2960.455935974', 'outward_x': '0.367637671', 'outward_z': '-0.929969109', 'shell_width': '22.611911038', 'shell_depth': '10.116413750', 'ground_storey_height': '3.818814232', 'upper_storey_height': '3.178087306', 'storeys': '3', 'door_width': '3.071088879', 'door_height': '2.802030673', 'door_local_x': '0.000000000', 'door_local_z': '5.058206875', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=274
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
