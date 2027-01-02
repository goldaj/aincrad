"""E06308 — Maison-atelier de pots à col fermé et trois liserés ; invention non canonique, recette métier v75."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v75 import construire_candidat,run
ROW={'origin': 'E06308', 'entrance_id': '106308', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+09', 'plan_x': '-805.760000000', 'plan_z': '2745.400000000', 'game_x': '2028.239990234', 'game_y': '0.680400014', 'game_z': '2527.399902344', 'angle_rad': '-2.782927493', 'sx': '1.123888922', 'sy': '1.062129736', 'sz': '0.969827575', 'threshold_x': '2029.983009186', 'threshold_z': '2522.750359802', 'outward_x': '0.351024648', 'outward_z': '-0.936366219', 'shell_width': '18.701511667', 'shell_depth': '9.931034369', 'ground_storey_height': '3.814107882', 'upper_storey_height': '3.303223479', 'storeys': '3', 'door_width': '2.539988964', 'door_height': '2.912359736', 'door_local_x': '0.000000000', 'door_local_z': '4.965517185', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=69
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
