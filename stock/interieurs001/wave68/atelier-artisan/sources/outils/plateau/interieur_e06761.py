"""E06761 — Maison-atelier de bourses à cordon ondulé et deux pièces ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E06761', 'entrance_id': '106761', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+12_+10', 'plan_x': '400.680000000', 'plan_z': '2820.650000000', 'game_x': '3234.679931641', 'game_y': '0.599399984', 'game_z': '2602.649902344', 'angle_rad': '0.666890296', 'sx': '0.797777769', 'sy': '0.997308552', 'sz': '1.174137921', 'threshold_x': '3230.961491699', 'threshold_z': '2607.373499756', 'outward_x': '-0.618545535', 'outward_z': '0.785748955', 'shell_width': '13.275022079', 'shell_depth': '12.023172312', 'ground_storey_height': '3.726942060', 'upper_storey_height': '3.101629598', 'storeys': '3', 'door_width': '1.802977758', 'door_height': '2.734620050', 'door_local_x': '0.000000000', 'door_local_z': '6.011586156', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=167
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
