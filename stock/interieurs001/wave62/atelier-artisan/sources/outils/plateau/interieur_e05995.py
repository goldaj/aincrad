"""E05995 — Maison-atelier de pots à lèvre à trois bourrelets ; invention non canonique, recette métier v62."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v62 import construire_candidat,run
ROW={'origin': 'E05995', 'entrance_id': '105995', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+09', 'plan_x': '-673.780000000', 'plan_z': '2693.980000000', 'game_x': '2160.219970703', 'game_y': '0.750000000', 'game_z': '2475.979980469', 'angle_rad': '0.463384904', 'sx': '1.153888864', 'sy': '1.116229177', 'sz': '0.822413776', 'threshold_x': '2158.337851562', 'threshold_z': '2479.746691895', 'outward_x': '-0.446978610', 'outward_z': '0.894544645', 'shell_width': '19.200710702', 'shell_depth': '8.421517066', 'ground_storey_height': '4.171348433', 'upper_storey_height': '3.471472739', 'storeys': '3', 'door_width': '2.607788833', 'door_height': '3.060700402', 'door_local_x': '0.000000000', 'door_local_z': '4.210758533', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=144
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
