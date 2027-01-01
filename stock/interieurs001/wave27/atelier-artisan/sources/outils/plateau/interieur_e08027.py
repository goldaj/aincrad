"""E08027 — Maison-atelier de préparation des biscuits en nids garnis ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E08027', 'entrance_id': '108027', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+11', 'plan_x': '2035.570000000', 'plan_z': '3047.350000000', 'game_x': '4869.569824219', 'game_y': '0.310000002', 'game_z': '2829.350097656', 'angle_rad': '-2.645395525', 'sx': '1.205555522', 'sy': '1.106608868', 'sz': '1.057758598', 'threshold_x': '4872.148167725', 'threshold_z': '2824.587513123', 'outward_x': '0.476084747', 'outward_z': '-0.879399405', 'shell_width': '20.060443888', 'shell_depth': '10.831448043', 'ground_storey_height': '3.973832444', 'upper_storey_height': '3.441553578', 'storeys': '3', 'door_width': '2.724555480', 'door_height': '3.034321515', 'door_local_x': '0.000000000', 'door_local_z': '5.415724021', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=271
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
