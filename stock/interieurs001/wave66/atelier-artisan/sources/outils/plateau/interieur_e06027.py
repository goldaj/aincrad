"""E06027 — Maison-atelier de chandeliers à trois hauteurs en escalier ; invention non canonique, recette métier v66."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v66 import construire_candidat,run
ROW={'origin': 'E06027', 'entrance_id': '106027', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+05_+09', 'plan_x': '-1342.630000000', 'plan_z': '2699.470000000', 'game_x': '1491.369995117', 'game_y': '0.740000010', 'game_z': '2481.469970703', 'angle_rad': '0.417482780', 'sx': '0.789999984', 'sy': '1.063257575', 'sz': '0.843965536', 'threshold_x': '1489.617957458', 'threshold_z': '2485.419945374', 'outward_x': '-0.405460718', 'outward_z': '0.914112469', 'shell_width': '13.145599726', 'shell_depth': '8.642207092', 'ground_storey_height': '3.973393558', 'upper_storey_height': '3.306731058', 'storeys': '3', 'door_width': '1.785399963', 'door_height': '2.915452271', 'door_local_x': '0.000000000', 'door_local_z': '4.321103546', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=68
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
