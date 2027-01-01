"""E07066 — Maison-atelier de montage des petits carnets à page cornée ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E07066', 'entrance_id': '107066', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+15_+10', 'plan_x': '1054.000000000', 'plan_z': '2873.630000000', 'game_x': '3888.000000000', 'game_y': '0.527479947', 'game_z': '2655.629882812', 'angle_rad': '-0.116762525', 'sx': '1.121666720', 'sy': '0.954921663', 'sz': '0.987931037', 'threshold_x': '3888.589267921', 'threshold_z': '2660.653648376', 'outward_x': '0.116497392', 'outward_z': '0.993190998', 'shell_width': '18.664534217', 'shell_depth': '10.116413816', 'ground_storey_height': '3.849289223', 'upper_storey_height': '2.969806371', 'storeys': '2', 'door_width': '2.534966787', 'door_height': '2.618395199', 'door_local_x': '0.000000000', 'door_local_z': '5.058206908', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=214
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
