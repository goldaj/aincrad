"""E08876 — Maison-atelier de figurines d’écureuils à queue recourbée ; invention non canonique, recette métier v57."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v57 import construire_candidat,run
ROW={'origin': 'E08876', 'entrance_id': '108876', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+20_+11', 'plan_x': '2479.790000000', 'plan_z': '3189.160000000', 'game_x': '5313.790039062', 'game_y': '0.140000001', 'game_z': '2971.159912109', 'angle_rad': '-2.493551903', 'sx': '0.942222207', 'sy': '1.066266418', 'sz': '0.888793114', 'threshold_x': '5316.536909790', 'threshold_z': '2967.531847839', 'outward_x': '0.603625518', 'outward_z': '-0.797267981', 'shell_width': '15.678577524', 'shell_depth': '9.101241485', 'ground_storey_height': '3.984637602', 'upper_storey_height': '3.316088558', 'storeys': '3', 'door_width': '2.129422188', 'door_height': '2.923702517', 'door_local_x': '0.000000000', 'door_local_z': '4.550620742', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=302
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
