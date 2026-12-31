"""E09252 — Atelier des repose-gobelets en bois ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E09252', 'entrance_id': '109252', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+11', 'plan_x': '-1882.560000000', 'plan_z': '3243.480000000', 'game_x': '951.440002441', 'game_y': '0.068080001', 'game_z': '3025.479980469', 'angle_rad': '2.632480101', 'sx': '1.252222248', 'sy': '1.094221354', 'sz': '1.167241365', 'threshold_x': '948.527150574', 'threshold_z': '3020.261631470', 'outward_x': '-0.487402540', 'outward_z': '-0.873177396', 'shell_width': '20.836978199', 'shell_depth': '11.952551573', 'ground_storey_height': '4.089105198', 'upper_storey_height': '3.403028409', 'storeys': '3', 'door_width': '2.830022279', 'door_height': '3.000354951', 'door_local_x': '0.000000000', 'door_local_z': '5.976275787', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=334
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
