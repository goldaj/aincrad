"""E08891 — Maison-atelier de finition des étuis décoratifs à cordon ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E08891', 'entrance_id': '108891', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+20_+11', 'plan_x': '2531.920000000', 'plan_z': '3191.730000000', 'game_x': '5365.919921875', 'game_y': '0.135079995', 'game_z': '2973.729980469', 'angle_rad': '0.571071713', 'sx': '0.968888894', 'sy': '1.095743895', 'sz': '1.123275895', 'threshold_x': '5362.811217346', 'threshold_z': '2978.568569336', 'outward_x': '-0.540534015', 'outward_z': '0.841322161', 'shell_width': '16.122311189', 'shell_depth': '11.502345165', 'ground_storey_height': '4.195603372', 'upper_storey_height': '3.407763512', 'storeys': '2', 'door_width': '2.189688899', 'door_height': '3.004529759', 'door_local_x': '0.000000000', 'door_local_z': '5.751172582', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=306
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
