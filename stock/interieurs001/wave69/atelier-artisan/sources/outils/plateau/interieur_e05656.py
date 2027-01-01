"""E05656 — Maison-atelier de plaques en relief à trois bandes en V ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E05656', 'entrance_id': '105656', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+09', 'plan_x': '-1423.890000000', 'plan_z': '2638.910000000', 'game_x': '1410.109985352', 'game_y': '0.819999993', 'game_z': '2420.909912109', 'angle_rad': '-2.704038615', 'sx': '1.260555511', 'sy': '1.064198971', 'sz': '1.002586188', 'threshold_x': '1412.285069122', 'threshold_z': '2416.260269470', 'outward_x': '0.423725205', 'outward_z': '-0.905790787', 'shell_width': '20.975643709', 'shell_depth': '10.266482568', 'ground_storey_height': '3.976911554', 'upper_storey_height': '3.309658799', 'storeys': '3', 'door_width': '2.848855456', 'door_height': '2.918033578', 'door_local_x': '0.000000000', 'door_local_z': '5.133241284', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=74
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
