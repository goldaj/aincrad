"""E08798 — Maison-atelier de montage des sacoches à pochette oblique ; invention non canonique, recette métier v48."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v48 import construire_candidat,run
ROW={'origin': 'E08798', 'entrance_id': '108798', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+11', 'plan_x': '1009.640000000', 'plan_z': '3176.830000000', 'game_x': '3843.639892578', 'game_y': '0.149999991', 'game_z': '2958.830078125', 'angle_rad': '2.537883259', 'sx': '1.019444444', 'sy': '1.069277167', 'sz': '0.995689628', 'threshold_x': '3840.745796814', 'threshold_z': '2954.633280640', 'outward_x': '-0.567700077', 'outward_z': '-0.823235460', 'shell_width': '16.963555551', 'shell_depth': '10.195861793', 'ground_storey_height': '4.094262274', 'upper_storey_height': '3.325451990', 'storeys': '2', 'door_width': '2.303944444', 'door_height': '2.931957993', 'door_local_x': '0.000000000', 'door_local_z': '5.097930896', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=310
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
