"""E06577 — Atelier des reliures de carnets à trois onglets ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E06577', 'entrance_id': '106577', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+10', 'plan_x': '-1828.130000000', 'plan_z': '2789.730000000', 'game_x': '1005.869995117', 'game_y': '0.629999995', 'game_z': '2571.729980469', 'angle_rad': '-2.557430928', 'sx': '0.961111119', 'sy': '1.091159821', 'sz': '1.211206859', 'threshold_x': '1009.290057678', 'threshold_z': '2566.556947021', 'outward_x': '0.551500309', 'outward_z': '-0.834174687', 'shell_width': '15.992889012', 'shell_depth': '12.402758236', 'ground_storey_height': '4.077664249', 'upper_storey_height': '3.393507042', 'storeys': '3', 'door_width': '2.172111128', 'door_height': '2.991960228', 'door_local_x': '0.000000000', 'door_local_z': '6.201379118', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=210
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
