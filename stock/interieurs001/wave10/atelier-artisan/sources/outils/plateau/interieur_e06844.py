"""E06844 — Atelier des dossiers de reçus pliés ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E06844', 'entrance_id': '106844', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+19_+10', 'plan_x': '2076.220000000', 'plan_z': '2835.100000000', 'game_x': '4910.220214844', 'game_y': '0.571600020', 'game_z': '2617.100097656', 'angle_rad': '0.258483258', 'sx': '0.719444461', 'sy': '1.127587676', 'sz': '1.194827578', 'threshold_x': '4908.656488800', 'threshold_z': '2623.014383545', 'outward_x': '-0.255614492', 'outward_z': '0.966778791', 'shell_width': '11.971555838', 'shell_depth': '12.235034403', 'ground_storey_height': '4.049167345', 'upper_storey_height': '3.506797673', 'storeys': '3', 'door_width': '1.625944483', 'door_height': '3.091845408', 'door_local_x': '0.000000000', 'door_local_z': '6.117517202', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=186
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
