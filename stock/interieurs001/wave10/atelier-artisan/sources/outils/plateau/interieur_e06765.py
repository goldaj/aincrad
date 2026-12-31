"""E06765 — Atelier des napperons sur table ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E06765', 'entrance_id': '106765', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+13_+10', 'plan_x': '565.160000000', 'plan_z': '2821.000000000', 'game_x': '3399.159912109', 'game_y': '0.597999990', 'game_z': '2603.000000000', 'angle_rad': '-2.406809018', 'sx': '1.109444463', 'sy': '1.059759259', 'sz': '0.876724137', 'threshold_x': '3402.169341736', 'threshold_z': '2599.669398499', 'outward_x': '0.670426634', 'outward_z': '-0.741975827', 'shell_width': '18.461155866', 'shell_depth': '8.977655159', 'ground_storey_height': '3.805595500', 'upper_storey_height': '3.295851296', 'storeys': '3', 'door_width': '2.507344487', 'door_height': '2.905859889', 'door_local_x': '0.000000000', 'door_local_z': '4.488827579', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=193
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
