"""E07990 — Maison-atelier de préparation des brioches à spirale de fruits ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E07990', 'entrance_id': '107990', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+11', 'plan_x': '-2303.260000000', 'plan_z': '3042.290000000', 'game_x': '530.739990234', 'game_y': '0.319999993', 'game_z': '2824.290039062', 'angle_rad': '3.112620187', 'sx': '1.050555521', 'sy': '1.014084935', 'sz': '1.193965473', 'threshold_x': '530.562903328', 'threshold_z': '2818.179501343', 'outward_x': '-0.028968413', 'outward_z': '-0.999580327', 'shell_width': '17.481243869', 'shell_depth': '12.226206443', 'ground_storey_height': '3.641579002', 'upper_storey_height': '3.153804148', 'storeys': '3', 'door_width': '2.374255477', 'door_height': '2.780620892', 'door_local_x': '0.000000000', 'door_local_z': '6.113103221', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=234
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
