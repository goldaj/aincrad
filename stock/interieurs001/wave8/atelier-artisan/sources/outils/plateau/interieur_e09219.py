"""E09219 — Atelier des lacets de voyage ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E09219', 'entrance_id': '109219', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+11', 'plan_x': '-795.780000000', 'plan_z': '3238.500000000', 'game_x': '2038.219970703', 'game_y': '0.070000000', 'game_z': '3020.500000000', 'angle_rad': '0.388510282', 'sx': '0.700555564', 'sy': '1.011609077', 'sz': '0.913793074', 'threshold_x': '2036.447661743', 'threshold_z': '3024.829943542', 'outward_x': '-0.378810140', 'outward_z': '0.925474407', 'shell_width': '11.657244588', 'shell_depth': '9.357241074', 'ground_storey_height': '3.780383122', 'upper_storey_height': '3.146104231', 'storeys': '3', 'door_width': '1.583255575', 'door_height': '2.773832090', 'door_local_x': '0.000000000', 'door_local_z': '4.678620537', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=257
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
