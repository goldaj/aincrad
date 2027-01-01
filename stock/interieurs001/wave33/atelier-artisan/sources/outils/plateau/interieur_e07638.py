"""E07638 — Maison-atelier de montage des supports de trois fiches ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E07638', 'entrance_id': '107638', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+10', 'plan_x': '-1685.720000000', 'plan_z': '2973.780000000', 'game_x': '1148.280029297', 'game_y': '0.406879991', 'game_z': '2755.780029297', 'angle_rad': '0.671253652', 'sx': '0.823888883', 'sy': '0.963784099', 'sz': '0.934482744', 'threshold_x': '1145.304190674', 'threshold_z': '2759.526536865', 'outward_x': '-0.621968138', 'outward_z': '0.783042550', 'shell_width': '13.709511015', 'shell_depth': '9.569103296', 'ground_storey_height': '3.885013702', 'upper_storey_height': '2.997368547', 'storeys': '2', 'door_width': '1.861988876', 'door_height': '2.642695998', 'door_local_x': '0.000000000', 'door_local_z': '4.784551648', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=226
ROLE_INDEX=14
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
