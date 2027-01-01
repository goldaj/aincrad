"""E06558 — Maison-atelier de compotiers à pied étroit et double bague ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E06558', 'entrance_id': '106558', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+10', 'plan_x': '1830.330000000', 'plan_z': '2787.570000000', 'game_x': '4664.330078125', 'game_y': '0.629999995', 'game_z': '2569.570068359', 'angle_rad': '-2.939658058', 'sx': '1.191666645', 'sy': '1.113592386', 'sz': '0.992241404', 'threshold_x': '4665.349003601', 'threshold_z': '2564.593021545', 'outward_x': '0.200564990', 'outward_z': '-0.979680399', 'shell_width': '19.829332972', 'shell_depth': '10.160551976', 'ground_storey_height': '4.161494747', 'upper_storey_height': '3.463272321', 'storeys': '3', 'door_width': '2.693166618', 'door_height': '3.053470323', 'door_local_x': '0.000000000', 'door_local_z': '5.080275988', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=147
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
