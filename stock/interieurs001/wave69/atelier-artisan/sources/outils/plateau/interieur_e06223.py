"""E06223 — Maison-atelier de tasses à anse angulaire et double nervure ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E06223', 'entrance_id': '106223', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+09', 'plan_x': '-1922.150000000', 'plan_z': '2731.210000000', 'game_x': '911.849975586', 'game_y': '0.707159996', 'game_z': '2513.209960938', 'angle_rad': '2.871241154', 'sx': '1.078333355', 'sy': '1.087305784', 'sz': '1.241379342', 'threshold_x': '910.152514343', 'threshold_z': '2507.084962158', 'outward_x': '-0.267070186', 'outward_z': '-0.963677081', 'shell_width': '17.943467020', 'shell_depth': '12.711724465', 'ground_storey_height': '4.063261716', 'upper_storey_height': '3.381520989', 'storeys': '3', 'door_width': '2.437033381', 'door_height': '2.981392460', 'door_local_x': '0.000000000', 'door_local_z': '6.355862232', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=92
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
