"""E07495 — Pions de stratégie ; invention non canonique, recette métier v3."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v3 import construire_candidat,run
ROW={'origin': 'E07495', 'entrance_id': '107495', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+10', 'plan_x': '-2362.890000000', 'plan_z': '2947.000000000', 'game_x': '471.109985352', 'game_y': '0.433999985', 'game_z': '2729.000000000', 'angle_rad': '0.233525049', 'sx': '1.404444469', 'sy': '1.076851606', 'sz': '1.039655167', 'threshold_x': '469.878190842', 'threshold_z': '2734.178549805', 'outward_x': '-0.231408321', 'outward_z': '0.972856715', 'shell_width': '23.369955956', 'shell_depth': '10.646068907', 'ground_storey_height': '4.123264801', 'upper_storey_height': '3.349008496', 'storeys': '2', 'door_width': '3.174044499', 'door_height': '2.952727105', 'door_local_x': '0.000000000', 'door_local_z': '5.323034454', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=224
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
