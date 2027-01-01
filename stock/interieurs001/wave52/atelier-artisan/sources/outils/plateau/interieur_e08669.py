"""E08669 — Maison-atelier de figurines de hérissons stylisés ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E08669', 'entrance_id': '108669', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+01_+11', 'plan_x': '-2363.290000000', 'plan_z': '3157.550000000', 'game_x': '470.709991455', 'game_y': '0.171800002', 'game_z': '2939.550048828', 'angle_rad': '0.324805769', 'sx': '1.362222244', 'sy': '1.008092523', 'sz': '1.133620718', 'threshold_x': '468.857747498', 'threshold_z': '2945.050704346', 'outward_x': '-0.319124717', 'outward_z': '0.947712728', 'shell_width': '22.667378142', 'shell_depth': '11.608276151', 'ground_storey_height': '3.859986269', 'upper_storey_height': '3.135167745', 'storeys': '2', 'door_width': '3.078622272', 'door_height': '2.764189697', 'door_local_x': '0.000000000', 'door_local_z': '5.804138076', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=289
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
