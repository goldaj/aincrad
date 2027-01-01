"""E09760 — Maison-atelier de montage des petites broches à demi-lune ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E09760', 'entrance_id': '109760', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+12', 'plan_x': '-701.670000000', 'plan_z': '3316.240000000', 'game_x': '2132.330078125', 'game_y': '-0.020000000', 'game_z': '3098.239990234', 'angle_rad': '0.349240371', 'sx': '0.848333352', 'sy': '1.035292387', 'sz': '1.031034476', 'threshold_x': '2130.523723450', 'threshold_z': '3103.200215149', 'outward_x': '-0.342184134', 'outward_z': '0.939632917', 'shell_width': '14.116266977', 'shell_depth': '10.557793030', 'ground_storey_height': '3.964134550', 'upper_storey_height': '3.219759324', 'storeys': '2', 'door_width': '1.917233375', 'door_height': '2.838771725', 'door_local_x': '0.000000000', 'door_local_z': '5.278896515', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=335
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
