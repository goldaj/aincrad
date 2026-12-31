"""E06760 — Petites plaques des maisons ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E06760', 'entrance_id': '106760', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+10', 'plan_x': '1307.150000000', 'plan_z': '2820.400000000', 'game_x': '4141.149902344', 'game_y': '0.599999964', 'game_z': '2602.399902344', 'angle_rad': '-0.142069802', 'sx': '0.848333327', 'sy': '1.065730333', 'sz': '0.998275888', 'threshold_x': '4141.873605347', 'threshold_z': '2607.459580078', 'outward_x': '0.141592366', 'outward_z': '0.989925049', 'shell_width': '14.116266567', 'shell_depth': '10.222345095', 'ground_storey_height': '3.982634256', 'upper_storey_height': '3.314421337', 'storeys': '3', 'door_width': '1.917233320', 'door_height': '2.922232574', 'door_local_x': '0.000000000', 'door_local_z': '5.111172548', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=177
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
