"""E06619 — Maison-atelier de montage des petits métiers à deux peignes ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E06619', 'entrance_id': '106619', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+08_+10', 'plan_x': '-694.460000000', 'plan_z': '2796.980000000', 'game_x': '2139.540039062', 'game_y': '0.620000005', 'game_z': '2578.979980469', 'angle_rad': '0.456752653', 'sx': '1.093333345', 'sy': '0.992568493', 'sz': '0.981896523', 'threshold_x': '2137.322814331', 'threshold_z': '2583.491938171', 'outward_x': '-0.441035978', 'outward_z': '0.897489424', 'shell_width': '18.193066862', 'shell_depth': '10.054620395', 'ground_storey_height': '3.709228458', 'upper_storey_height': '3.086888013', 'storeys': '3', 'door_width': '2.470933360', 'door_height': '2.721622808', 'door_local_x': '0.000000000', 'door_local_z': '5.027310197', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=133
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
