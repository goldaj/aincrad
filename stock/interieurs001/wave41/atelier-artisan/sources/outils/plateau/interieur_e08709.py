"""E08709 — Maison-atelier de sculpture des petits chats à queue recourbée ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E08709', 'entrance_id': '108709', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+11', 'plan_x': '-930.870000000', 'plan_z': '3163.500000000', 'game_x': '1903.130004883', 'game_y': '0.167999998', 'game_z': '2945.500000000', 'angle_rad': '0.541401157', 'sx': '1.204444446', 'sy': '1.084864140', 'sz': '1.098275871', 'threshold_x': '1900.232174683', 'threshold_z': '2950.318988342', 'outward_x': '-0.515337271', 'outward_z': '0.856987454', 'shell_width': '20.041955585', 'shell_depth': '11.246344920', 'ground_storey_height': '4.054137290', 'upper_storey_height': '3.373927474', 'storeys': '3', 'door_width': '2.722044448', 'door_height': '2.974697471', 'door_local_x': '0.000000000', 'door_local_z': '5.623172460', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=329
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
