"""E09807 — Maison-atelier de plateaux à bol et une serviette pliée ; invention non canonique, recette métier v63."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v63 import construire_candidat,run
ROW={'origin': 'E09807', 'entrance_id': '109807', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+12', 'plan_x': '2468.090000000', 'plan_z': '3323.560000000', 'game_x': '5302.089843750', 'game_y': '-0.029999999', 'game_z': '3105.560058594', 'angle_rad': '-2.561794289', 'sx': '0.888888902', 'sy': '1.071091175', 'sz': '1.010344864', 'threshold_x': '5304.923880310', 'threshold_z': '3101.232494507', 'outward_x': '0.547855265', 'outward_z': '-0.836573134', 'shell_width': '14.791111326', 'shell_depth': '10.345931403', 'ground_storey_height': '3.846288410', 'upper_storey_height': '3.331093554', 'storeys': '3', 'door_width': '2.008888918', 'door_height': '2.936932002', 'door_local_x': '0.000000000', 'door_local_z': '5.172965702', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=318
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
