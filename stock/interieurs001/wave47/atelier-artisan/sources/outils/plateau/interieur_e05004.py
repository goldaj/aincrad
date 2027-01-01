"""E05004 — Maison-atelier de montage de petits dévidoirs à pieds inclinés ; invention non canonique, recette métier v47."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v47 import construire_candidat,run
ROW={'origin': 'E05004', 'entrance_id': '105004', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+09', 'plan_x': '1944.200000000', 'plan_z': '2535.270000000', 'game_x': '4778.200195312', 'game_y': '0.940919995', 'game_z': '2317.270019531', 'angle_rad': '2.568601056', 'sx': '0.846111126', 'sy': '1.116789103', 'sz': '1.136206898', 'threshold_x': '4775.046313171', 'threshold_z': '2312.381775513', 'outward_x': '-0.542148259', 'outward_z': '-0.840282848', 'shell_width': '14.079289134', 'shell_depth': '11.634758639', 'ground_storey_height': '4.173440876', 'upper_storey_height': '3.473214109', 'storeys': '3', 'door_width': '1.912211144', 'door_height': '3.062235719', 'door_local_x': '0.000000000', 'door_local_z': '5.817379319', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=57
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
