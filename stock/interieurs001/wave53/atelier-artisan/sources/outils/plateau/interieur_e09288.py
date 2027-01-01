"""E09288 — Maison-atelier de maquettes de porches avec poutre cintrée ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E09288', 'entrance_id': '109288', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+11', 'plan_x': '1848.050000000', 'plan_z': '3249.190000000', 'game_x': '4682.049804688', 'game_y': '0.059999999', 'game_z': '3031.189941406', 'angle_rad': '0.392873626', 'sx': '1.241111107', 'sy': '1.071639538', 'sz': '1.041379321', 'threshold_x': '4680.008529663', 'threshold_z': '3036.115583496', 'outward_x': '-0.382844685', 'outward_z': '0.923812723', 'shell_width': '20.652088824', 'shell_depth': '10.663724250', 'ground_storey_height': '4.103307790', 'upper_storey_height': '3.332798963', 'storeys': '2', 'door_width': '2.804911102', 'door_height': '2.938435613', 'door_local_x': '0.000000000', 'door_local_z': '5.331862125', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=348
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
