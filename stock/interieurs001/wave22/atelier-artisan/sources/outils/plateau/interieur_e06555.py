"""E06555 — Maison-atelier de tissage de galons à chevrons ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E06555', 'entrance_id': '106555', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+10', 'plan_x': '-1342.140000000', 'plan_z': '2787.220000000', 'game_x': '1491.859985352', 'game_y': '0.629999995', 'game_z': '2569.219970703', 'angle_rad': '0.366170076', 'sx': '1.010555569', 'sy': '1.129525304', 'sz': '1.247413792', 'threshold_x': '1489.573257294', 'threshold_z': '2575.183322144', 'outward_x': '-0.358042046', 'outward_z': '0.933705464', 'shell_width': '16.815644660', 'shell_depth': '12.773517231', 'ground_storey_height': '4.056125366', 'upper_storey_height': '3.512823695', 'storeys': '3', 'door_width': '2.283855585', 'door_height': '3.097158383', 'door_local_x': '0.000000000', 'door_local_z': '6.386758616', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=166
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
