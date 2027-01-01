"""E08349 — Atelier des supports de petites fleurs en cercle ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E08349', 'entrance_id': '108349', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+01_+11', 'plan_x': '-2336.580000000', 'plan_z': '3105.140000000', 'game_x': '497.420013428', 'game_y': '0.241439998', 'game_z': '2887.139892578', 'angle_rad': '0.385543237', 'sx': '1.192222220', 'sy': '1.098217607', 'sz': '1.018103470', 'threshold_x': '495.459716034', 'threshold_z': '2891.969941101', 'outward_x': '-0.376062553', 'outward_z': '0.926594278', 'shell_width': '19.838577740', 'shell_depth': '10.425379534', 'ground_storey_height': '3.943699425', 'upper_storey_height': '3.415456756', 'storeys': '3', 'door_width': '2.694422217', 'door_height': '3.011312677', 'door_local_x': '0.000000000', 'door_local_z': '5.212689767', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=194
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
