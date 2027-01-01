"""E06531 — Maison-atelier des réparateurs de housses de coussin ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E06531', 'entrance_id': '106531', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+10', 'plan_x': '-2079.540000000', 'plan_z': '2782.950000000', 'game_x': '754.460021973', 'game_y': '0.639999986', 'game_z': '2564.949951172', 'angle_rad': '-0.163711888', 'sx': '1.402777786', 'sy': '1.042578459', 'sz': '0.983620699', 'threshold_x': '755.280819626', 'threshold_z': '2569.918751526', 'outward_x': '0.162981578', 'outward_z': '0.986629112', 'shell_width': '23.342222352', 'shell_depth': '10.072275958', 'ground_storey_height': '3.992032919', 'upper_storey_height': '3.242419007', 'storeys': '2', 'door_width': '3.170277795', 'door_height': '2.858750134', 'door_local_x': '0.000000000', 'door_local_z': '5.036137979', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=131
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
