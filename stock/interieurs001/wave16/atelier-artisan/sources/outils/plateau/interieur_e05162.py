"""E05162 — Atelier des réparateurs de brocs domestiques ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E05162', 'entrance_id': '105162', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+09', 'plan_x': '2211.220000000', 'plan_z': '2559.640000000', 'game_x': '5045.220214844', 'game_y': '0.919999957', 'game_z': '2341.639892578', 'angle_rad': '-2.862339973', 'sx': '1.165555530', 'sy': '1.006894112', 'sz': '1.096551769', 'threshold_x': '5046.767738037', 'threshold_z': '2336.243037720', 'outward_x': '0.275637356', 'outward_z': '-0.961261696', 'shell_width': '19.394844026', 'shell_depth': '11.228690110', 'ground_storey_height': '3.615756755', 'upper_storey_height': '3.131440687', 'storeys': '3', 'door_width': '2.634155499', 'door_height': '2.760903654', 'door_local_x': '0.000000000', 'door_local_z': '5.614345055', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=54
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
