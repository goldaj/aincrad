"""E09648 — Maison-atelier de maquettes de porches à trois traverses ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E09648', 'entrance_id': '109648', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+12', 'plan_x': '2143.340000000', 'plan_z': '3299.720000000', 'game_x': '4977.339843750', 'game_y': '0.000000000', 'game_z': '3081.719970703', 'angle_rad': '-0.457625357', 'sx': '1.154444425', 'sy': '1.095188141', 'sz': '0.828448270', 'threshold_x': '4979.213887787', 'threshold_z': '3085.525177307', 'outward_x': '0.441819052', 'outward_z': '0.897104188', 'shell_width': '19.209955233', 'shell_depth': '8.483310286', 'ground_storey_height': '3.932820614', 'upper_storey_height': '3.406035118', 'storeys': '3', 'door_width': '2.609044401', 'door_height': '3.003005882', 'door_local_x': '0.000000000', 'door_local_z': '4.241655143', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=364
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
