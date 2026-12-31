"""E07143 — Atelier des dessinateurs de billets pliables ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E07143', 'entrance_id': '107143', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+10', 'plan_x': '-1252.750000000', 'plan_z': '2888.430000000', 'game_x': '1581.250000000', 'game_y': '0.509999990', 'game_z': '2670.429931641', 'angle_rad': '2.746799187', 'sx': '1.086111108', 'sy': '1.116900444', 'sz': '0.968965530', 'threshold_x': '1579.341872559', 'threshold_z': '2665.850455933', 'outward_x': '-0.384617551', 'outward_z': '-0.923076020', 'shell_width': '18.072888832', 'shell_depth': '9.922207031', 'ground_storey_height': '4.173856959', 'upper_storey_height': '3.473560381', 'storeys': '3', 'door_width': '2.454611103', 'door_height': '3.062541018', 'door_local_x': '0.000000000', 'door_local_z': '4.961103516', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=205
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
