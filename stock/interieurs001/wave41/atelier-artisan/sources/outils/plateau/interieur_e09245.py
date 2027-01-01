"""E09245 — Maison-atelier de montage des petites broches à deux feuilles ; invention non canonique, recette métier v41."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v41 import construire_candidat,run
ROW={'origin': 'E09245', 'entrance_id': '109245', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+11', 'plan_x': '-1439.660000000', 'plan_z': '3242.410000000', 'game_x': '1394.339965820', 'game_y': '0.070000000', 'game_z': '3024.409912109', 'angle_rad': '2.845410268', 'sx': '0.944999989', 'sy': '0.985723734', 'sz': '0.998275866', 'threshold_x': '1392.848163147', 'threshold_z': '3019.521291809', 'outward_x': '-0.291870956', 'outward_z': '-0.956457707', 'shell_width': '15.724799814', 'shell_depth': '10.222344869', 'ground_storey_height': '3.774336177', 'upper_storey_height': '3.065600812', 'storeys': '2', 'door_width': '2.135699975', 'door_height': '2.702854478', 'door_local_x': '0.000000000', 'door_local_z': '5.111172435', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=294
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
