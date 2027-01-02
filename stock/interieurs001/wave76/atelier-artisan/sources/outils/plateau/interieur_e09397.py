"""E09397 — Maison-atelier de plateaux à coupelle et deux poires de taille inégale ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E09397', 'entrance_id': '109397', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+13_+11', 'plan_x': '538.810000000', 'plan_z': '3264.100000000', 'game_x': '3372.810058594', 'game_y': '0.045599997', 'game_z': '3046.100097656', 'angle_rad': '-2.893581373', 'sx': '1.277222270', 'sy': '1.115900636', 'sz': '1.200862114', 'threshold_x': '3374.319350128', 'threshold_z': '3040.139809570', 'outward_x': '0.245476576', 'outward_z': '-0.969402522', 'shell_width': '21.252978576', 'shell_depth': '12.296828047', 'ground_storey_height': '4.007199183', 'upper_storey_height': '3.470450977', 'storeys': '3', 'door_width': '2.886522331', 'door_height': '3.059799543', 'door_local_x': '0.000000000', 'door_local_z': '6.148414023', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=393
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
