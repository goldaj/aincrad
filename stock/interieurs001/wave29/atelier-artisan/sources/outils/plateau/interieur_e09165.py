"""E09165 — Maison-atelier de montage des petites trousses de toilette à anneau ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E09165', 'entrance_id': '109165', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+11', 'plan_x': '-1474.530000000', 'plan_z': '3231.740000000', 'game_x': '1359.469970703', 'game_y': '0.085039996', 'game_z': '3013.739990234', 'angle_rad': '-0.237539324', 'sx': '1.081666634', 'sy': '1.036827326', 'sz': '1.055172395', 'threshold_x': '1360.741238403', 'threshold_z': '3018.990770874', 'outward_x': '0.235311761', 'outward_z': '0.971919943', 'shell_width': '17.998932790', 'shell_depth': '10.804965320', 'ground_storey_height': '4.179450950', 'upper_storey_height': '3.224532983', 'storeys': '2', 'door_width': '2.444566593', 'door_height': '2.842980527', 'door_local_x': '0.000000000', 'door_local_z': '5.402482660', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=300
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
