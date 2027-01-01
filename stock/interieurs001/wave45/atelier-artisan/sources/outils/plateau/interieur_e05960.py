"""E05960 — Maison-atelier de montage de bougeoirs à piètement arqué ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E05960', 'entrance_id': '105960', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+17_+09', 'plan_x': '1599.340000000', 'plan_z': '2688.590000000', 'game_x': '4433.339843750', 'game_y': '0.759999990', 'game_z': '2470.590087891', 'angle_rad': '0.266860853', 'sx': '1.370555514', 'sy': '1.043214083', 'sz': '0.885344852', 'threshold_x': '4432.144479446', 'threshold_z': '2474.962602234', 'outward_x': '-0.263704709', 'outward_z': '0.964603456', 'shell_width': '22.806043745', 'shell_depth': '9.065931282', 'ground_storey_height': '3.898491027', 'upper_storey_height': '3.244395797', 'storeys': '3', 'door_width': '3.097455461', 'door_height': '2.860493015', 'door_local_x': '0.000000000', 'door_local_z': '4.532965641', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=98
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
