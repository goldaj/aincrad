"""E09788 — Maison-atelier de montage des plateaux à pain et pot à lait ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E09788', 'entrance_id': '109788', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+16_+12', 'plan_x': '1297.530000000', 'plan_z': '3320.950000000', 'game_x': '4131.529785156', 'game_y': '-0.021800000', 'game_z': '3102.949951172', 'angle_rad': '-2.850646262', 'sx': '0.778888868', 'sy': '0.962451994', 'sz': '0.964655184', 'threshold_x': '4132.946591492', 'threshold_z': '3098.218490295', 'outward_x': '0.286858971', 'outward_z': '-0.957972824', 'shell_width': '12.960710761', 'shell_depth': '9.878069086', 'ground_storey_height': '3.596683103', 'upper_storey_height': '2.993225703', 'storeys': '3', 'door_width': '1.760288841', 'door_height': '2.639043369', 'door_local_x': '0.000000000', 'door_local_z': '4.939034543', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=396
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
