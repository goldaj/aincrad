"""E09505 — Atelier des supports de tasses à crochet ; invention non canonique, recette métier v12."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v12 import construire_candidat,run
ROW={'origin': 'E09505', 'entrance_id': '109505', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+11', 'plan_x': '-2300.050000000', 'plan_z': '3279.650000000', 'game_x': '533.950012207', 'game_y': '0.020000000', 'game_z': '3061.649902344', 'angle_rad': '-2.750638915', 'sx': '0.770000024', 'sy': '1.153516531', 'sz': '0.886206919', 'threshold_x': '535.679073029', 'threshold_z': '3057.454886169', 'outward_x': '0.381070363', 'outward_z': '-0.924546039', 'shell_width': '12.812800407', 'shell_depth': '9.074758846', 'ground_storey_height': '4.142277863', 'upper_storey_height': '3.587436411', 'storeys': '3', 'door_width': '1.740200055', 'door_height': '3.162942328', 'door_local_x': '0.000000000', 'door_local_z': '4.537379423', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=393
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
