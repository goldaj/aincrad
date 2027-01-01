"""E05342 — Maison-atelier de tournage de petits pieds de lampe bombés ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E05342', 'entrance_id': '105342', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+10_+09', 'plan_x': '-208.840000000', 'plan_z': '2588.320000000', 'game_x': '2625.159912109', 'game_y': '0.879999995', 'game_z': '2370.320068359', 'angle_rad': '-2.454980117', 'sx': '0.701111117', 'sy': '0.978385806', 'sz': '1.042241376', 'threshold_x': '2628.542689209', 'threshold_z': '2366.193004150', 'outward_x': '0.633920967', 'outward_z': '-0.773397833', 'shell_width': '11.666488986', 'shell_depth': '10.672551689', 'ground_storey_height': '3.943873184', 'upper_storey_height': '3.042779857', 'storeys': '2', 'door_width': '1.584511124', 'door_height': '2.682733880', 'door_local_x': '0.000000000', 'door_local_z': '5.336275845', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=18
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
