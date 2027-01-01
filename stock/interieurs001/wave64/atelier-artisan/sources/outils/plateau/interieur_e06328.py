"""E06328 — Maison-atelier de plats à double rebord et trois rainures ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E06328', 'entrance_id': '106328', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+02_+09', 'plan_x': '-2213.140000000', 'plan_z': '2747.900000000', 'game_x': '620.859985352', 'game_y': '0.680000007', 'game_z': '2529.899902344', 'angle_rad': '-2.765648734', 'sx': '0.957222253', 'sy': '1.074615479', 'sz': '1.011206877', 'threshold_x': '622.760863800', 'threshold_z': '2525.084103699', 'outward_x': '0.367150690', 'outward_z': '-0.930161476', 'shell_width': '15.928178284', 'shell_depth': '10.354758416', 'ground_storey_height': '4.015838043', 'upper_storey_height': '3.342054138', 'storeys': '3', 'door_width': '2.163322291', 'door_height': '2.946595642', 'door_local_x': '0.000000000', 'door_local_z': '5.177379208', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=111
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
