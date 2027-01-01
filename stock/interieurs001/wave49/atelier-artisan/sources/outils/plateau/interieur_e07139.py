"""E07139 — Maison-atelier de montage des dévidoirs à cadre de bois double ; invention non canonique, recette métier v49."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v49 import construire_candidat,run
ROW={'origin': 'E07139', 'entrance_id': '107139', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+19_+10', 'plan_x': '2044.160000000', 'plan_z': '2887.870000000', 'game_x': '4878.160156250', 'game_y': '0.509999990', 'game_z': '2669.870117188', 'angle_rad': '-2.853962407', 'sx': '0.978888897', 'sy': '0.992495179', 'sz': '1.091379348', 'threshold_x': '4879.745324554', 'threshold_z': '2664.511810913', 'outward_x': '0.283680622', 'outward_z': '-0.958918821', 'shell_width': '16.288711241', 'shell_depth': '11.175724528', 'ground_storey_height': '3.800264041', 'upper_storey_height': '3.086660007', 'storeys': '2', 'door_width': '2.212288907', 'door_height': '2.721421781', 'door_local_x': '0.000000000', 'door_local_z': '5.587862264', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=168
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
