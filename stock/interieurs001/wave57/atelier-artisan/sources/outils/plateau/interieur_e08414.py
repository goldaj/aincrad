"""E08414 — Maison-atelier de plateaux avec coupe de fruits et biscuit ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E08414', 'entrance_id': '108414', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+01_+11', 'plan_x': '-2420.540000000', 'plan_z': '3116.400000000', 'game_x': '413.459991455', 'game_y': '0.226399988', 'game_z': '2898.399902344', 'angle_rad': '0.397585998', 'sx': '1.321666685', 'sy': '1.092231870', 'sz': '0.974137949', 'threshold_x': '411.528829193', 'threshold_z': '2902.998448792', 'outward_x': '-0.387193767', 'outward_z': '0.921998366', 'shell_width': '21.992533634', 'shell_depth': '9.975172603', 'ground_storey_height': '4.081670497', 'upper_storey_height': '3.396841115', 'storeys': '3', 'door_width': '2.986966708', 'door_height': '2.994899787', 'door_local_x': '0.000000000', 'door_local_z': '4.987586301', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=292
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
