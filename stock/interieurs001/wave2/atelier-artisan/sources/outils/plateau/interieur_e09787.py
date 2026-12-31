"""E09787 — Paniers du marché ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E09787', 'entrance_id': '109787', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+12', 'plan_x': '-1526.780000000', 'plan_z': '3320.760000000', 'game_x': '1307.219970703', 'game_y': '-0.021040000', 'game_z': '3102.760009766', 'angle_rad': '-0.299498509', 'sx': '0.858333347', 'sy': '1.041494012', 'sz': '1.135344783', 'threshold_x': '1308.935034332', 'threshold_z': '3108.314208374', 'outward_x': '0.295041077', 'outward_z': '0.955484570', 'shell_width': '14.282666893', 'shell_depth': '11.625930575', 'ground_storey_height': '3.740004997', 'upper_storey_height': '3.239046377', 'storeys': '3', 'door_width': '1.939833364', 'door_height': '2.855776581', 'door_local_x': '0.000000000', 'door_local_z': '5.812965287', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=384
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
