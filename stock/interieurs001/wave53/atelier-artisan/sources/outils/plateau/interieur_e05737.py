"""E05737 — Maison-atelier de porte-serviettes à anneau oblong ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E05737', 'entrance_id': '105737', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+09', 'plan_x': '2212.580000000', 'plan_z': '2651.660000000', 'game_x': '5046.580078125', 'game_y': '0.805359960', 'game_z': '2433.659912109', 'angle_rad': '-2.863736241', 'sx': '0.843888900', 'sy': '1.068168640', 'sz': '0.971551702', 'threshold_x': '5047.944515533', 'threshold_z': '2428.876355286', 'outward_x': '0.274294909', 'outward_z': '-0.961645622', 'shell_width': '14.042311301', 'shell_depth': '9.948689427', 'ground_storey_height': '4.090017723', 'upper_storey_height': '3.322004471', 'storeys': '2', 'door_width': '1.907188915', 'door_height': '2.928918411', 'door_local_x': '0.000000000', 'door_local_z': '4.974344713', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=58
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
