"""E08099 — Maison-atelier de plateaux avec coupe et deux petites tranches obliques ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E08099', 'entrance_id': '108099', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+11', 'plan_x': '-2279.580000000', 'plan_z': '3061.230000000', 'game_x': '554.419982910', 'game_y': '0.299999982', 'game_z': '2843.229980469', 'angle_rad': '0.043982294', 'sx': '1.322222269', 'sy': '1.054044008', 'sz': '0.821551704', 'threshold_x': '554.235037842', 'threshold_z': '2847.432257385', 'outward_x': '-0.043968115', 'outward_z': '0.999032935', 'shell_width': '22.001778558', 'shell_depth': '8.412689454', 'ground_storey_height': '3.785072034', 'upper_storey_height': '3.278076866', 'storeys': '3', 'door_width': '2.988222328', 'door_height': '2.890188671', 'door_local_x': '0.000000000', 'door_local_z': '4.206344727', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=268
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
