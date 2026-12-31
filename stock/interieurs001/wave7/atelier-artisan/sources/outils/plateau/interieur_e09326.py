"""E09326 — Cuillères de dégustation des cuisines ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E09326', 'entrance_id': '109326', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+07_+11', 'plan_x': '-898.150000000', 'plan_z': '3254.140000000', 'game_x': '1935.849975586', 'game_y': '0.055439997', 'game_z': '3036.139892578', 'angle_rad': '-2.662325241', 'sx': '1.168888885', 'sy': '1.029595971', 'sz': '1.047413783', 'threshold_x': '1938.322900391', 'threshold_z': '3031.381340027', 'outward_x': '0.461129251', 'outward_z': '-0.887332978', 'shell_width': '19.450311055', 'shell_depth': '10.725517139', 'ground_storey_height': '3.942322973', 'upper_storey_height': '3.202043470', 'storeys': '2', 'door_width': '2.641688881', 'door_height': '2.823152153', 'door_local_x': '0.000000000', 'door_local_z': '5.362758569', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=289
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
