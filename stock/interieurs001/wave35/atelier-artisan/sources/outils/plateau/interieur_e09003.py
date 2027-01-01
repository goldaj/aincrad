"""E09003 — Maison-atelier de préparation des petits pains à double croûte ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E09003', 'entrance_id': '109003', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+11', 'plan_x': '-1253.650000000', 'plan_z': '3208.190000000', 'game_x': '1580.349975586', 'game_y': '0.109999999', 'game_z': '2990.189941406', 'angle_rad': '-2.677684143', 'sx': '0.797222208', 'sy': '0.950477064', 'sz': '0.850862094', 'threshold_x': '1582.299239655', 'threshold_z': '2986.293954773', 'outward_x': '0.447446938', 'outward_z': '-0.894310482', 'shell_width': '13.265777547', 'shell_depth': '8.712827843', 'ground_storey_height': '3.413163136', 'upper_storey_height': '2.955983668', 'storeys': '3', 'door_width': '1.801722191', 'door_height': '2.606208109', 'door_local_x': '0.000000000', 'door_local_z': '4.356413922', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=277
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
