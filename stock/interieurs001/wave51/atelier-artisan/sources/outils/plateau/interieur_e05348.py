"""E05348 — Maison-atelier de dessous de plat à quatre croisillons ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E05348', 'entrance_id': '105348', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+09', 'plan_x': '-564.190000000', 'plan_z': '2589.230000000', 'game_x': '2269.810058594', 'game_y': '0.879999995', 'game_z': '2371.229980469', 'angle_rad': '-2.513099588', 'sx': '0.722222208', 'sy': '1.017724872', 'sz': '0.880172421', 'threshold_x': '2272.459538879', 'threshold_z': '2367.584621582', 'outward_x': '0.587926445', 'outward_z': '-0.808914393', 'shell_width': '12.017777543', 'shell_depth': '9.012965593', 'ground_storey_height': '3.896868533', 'upper_storey_height': '3.165124351', 'storeys': '2', 'door_width': '1.632222190', 'door_height': '2.790601598', 'door_local_x': '0.000000000', 'door_local_z': '4.506482797', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=57
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
