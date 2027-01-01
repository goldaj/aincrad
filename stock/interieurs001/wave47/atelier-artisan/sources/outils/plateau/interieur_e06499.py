"""E06499 — Maison-atelier de montage de pots à deux anses étroites ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E06499', 'entrance_id': '106499', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+03_+09', 'plan_x': '-1877.910000000', 'plan_z': '2777.870000000', 'game_x': '956.090026855', 'game_y': '0.640519977', 'game_z': '2559.870117188', 'angle_rad': '0.617846592', 'sx': '1.274444426', 'sy': '1.033637047', 'sz': '0.972413815', 'threshold_x': '953.205925598', 'threshold_z': '2563.928441772', 'outward_x': '-0.579281202', 'outward_z': '0.815127774', 'shell_width': '21.206755253', 'shell_depth': '9.957517462', 'ground_storey_height': '3.957796252', 'upper_storey_height': '3.214611216', 'storeys': '2', 'door_width': '2.880244403', 'door_height': '2.834232782', 'door_local_x': '0.000000000', 'door_local_z': '4.978758731', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=77
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
