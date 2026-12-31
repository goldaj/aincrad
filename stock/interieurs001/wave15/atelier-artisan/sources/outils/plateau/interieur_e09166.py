"""E09166 — Atelier des figurines de tortues en bois ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E09166', 'entrance_id': '109166', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+14_+11', 'plan_x': '996.090000000', 'plan_z': '3231.790000000', 'game_x': '3830.090087891', 'game_y': '0.084840000', 'game_z': '3013.790039062', 'angle_rad': '-0.519759067', 'sx': '1.298888909', 'sy': '1.025104165', 'sz': '1.241379279', 'threshold_x': '3833.246860352', 'threshold_z': '3019.306538696', 'outward_x': '0.496671037', 'outward_z': '0.867938869', 'shell_width': '21.613511454', 'shell_depth': '12.711723814', 'ground_storey_height': '3.830814265', 'upper_storey_height': '3.188073953', 'storeys': '3', 'door_width': '2.935488935', 'door_height': '2.810835621', 'door_local_x': '0.000000000', 'door_local_z': '6.355861907', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=312
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
