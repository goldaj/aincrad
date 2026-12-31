"""E09605 — Atelier des boîtes à bâtonnets de parfum ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E09605', 'entrance_id': '109605', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+03_+12', 'plan_x': '-1973.040000000', 'plan_z': '3293.940000000', 'game_x': '860.960021973', 'game_y': '0.006240000', 'game_z': '3075.939941406', 'angle_rad': '2.676811452', 'sx': '1.250555560', 'sy': '1.034526348', 'sz': '0.869827600', 'threshold_x': '858.963834381', 'threshold_z': '3071.958854675', 'outward_x': '-0.448227224', 'outward_z': '-0.893919659', 'shell_width': '20.809244519', 'shell_depth': '8.907034627', 'ground_storey_height': '3.714984116', 'upper_storey_height': '3.217376943', 'storeys': '3', 'door_width': '2.826255566', 'door_height': '2.836671247', 'door_local_x': '0.000000000', 'door_local_z': '4.453517313', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=299
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
