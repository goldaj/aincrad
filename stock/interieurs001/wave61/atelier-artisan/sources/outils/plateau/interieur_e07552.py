"""E07552 — Maison-atelier de paquets à corde croisée et cachet double ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E07552', 'entrance_id': '107552', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+04_+10', 'plan_x': '-1625.240000000', 'plan_z': '2957.480000000', 'game_x': '1208.760009766', 'game_y': '0.419999987', 'game_z': '2739.479980469', 'angle_rad': '0.671428135', 'sx': '1.249444453', 'sy': '1.041606426', 'sz': '1.225862064', 'threshold_x': '1204.855422668', 'threshold_z': '2744.393998108', 'outward_x': '-0.622104756', 'outward_z': '0.782934015', 'shell_width': '20.790755705', 'shell_depth': '12.552827531', 'ground_storey_height': '3.892483215', 'upper_storey_height': '3.239395986', 'storeys': '3', 'door_width': '2.823744465', 'door_height': '2.856084821', 'door_local_x': '0.000000000', 'door_local_z': '6.276413766', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=226
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
