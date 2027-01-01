"""E07243 — Maison-atelier de tressage des rubans à boucle latérale allongée ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E07243', 'entrance_id': '107243', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+14_+10', 'plan_x': '867.220000000', 'plan_z': '2905.480000000', 'game_x': '3701.219970703', 'game_y': '0.489999980', 'game_z': '2687.479980469', 'angle_rad': '2.689203292', 'sx': '0.931666660', 'sy': '1.088038445', 'sz': '1.037068967', 'threshold_x': '3698.898976440', 'threshold_z': '2682.704324646', 'outward_x': '-0.437115784', 'outward_z': '-0.899405243', 'shell_width': '15.502933215', 'shell_depth': '10.619586226', 'ground_storey_height': '3.907146054', 'upper_storey_height': '3.383799562', 'storeys': '3', 'door_width': '2.105566651', 'door_height': '2.983401415', 'door_local_x': '0.000000000', 'door_local_z': '5.309793113', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=186
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
