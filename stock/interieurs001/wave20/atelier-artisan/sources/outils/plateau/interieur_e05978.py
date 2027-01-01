"""E05978 — Atelier des ferrures de petites caisses de voyage ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E05978', 'entrance_id': '105978', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+09_+09', 'plan_x': '-430.390000000', 'plan_z': '2691.730000000', 'game_x': '2403.610107422', 'game_y': '0.755079985', 'game_z': '2473.729980469', 'angle_rad': '0.690277717', 'sx': '1.372222205', 'sy': '1.021460176', 'sz': '0.907758629', 'threshold_x': '2400.650662842', 'threshold_z': '2477.313697510', 'outward_x': '-0.636751346', 'outward_z': '0.771069208', 'shell_width': '22.833777497', 'shell_depth': '9.295448360', 'ground_storey_height': '3.817196676', 'upper_storey_height': '3.176741146', 'storeys': '3', 'door_width': '3.101222184', 'door_height': '2.800843801', 'door_local_x': '0.000000000', 'door_local_z': '4.647724180', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=105
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
