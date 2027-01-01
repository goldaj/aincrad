"""E06178 — Maison-atelier de pots à deux gorges et col étroit ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E06178', 'entrance_id': '106178', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+09', 'plan_x': '-974.700000000', 'plan_z': '2724.980000000', 'game_x': '1859.300048828', 'game_y': '0.712080002', 'game_z': '2506.979980469', 'angle_rad': '0.065973447', 'sx': '0.806666662', 'sy': '1.115299821', 'sz': '1.231034426', 'threshold_x': '1858.884526596', 'threshold_z': '2513.269165039', 'outward_x': '-0.065925599', 'outward_z': '0.997824541', 'shell_width': '13.422933259', 'shell_depth': '12.605792523', 'ground_storey_height': '4.167875431', 'upper_storey_height': '3.468582443', 'storeys': '3', 'door_width': '1.823066657', 'door_height': '3.058152109', 'door_local_x': '0.000000000', 'door_local_z': '6.302896262', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=133
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
