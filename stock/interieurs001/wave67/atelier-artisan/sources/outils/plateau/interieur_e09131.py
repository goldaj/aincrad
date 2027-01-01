"""E09131 — Maison-atelier de pochettes à insert en triangle ; invention non canonique, recette métier v67."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v67 import construire_candidat,run
ROW={'origin': 'E09131', 'entrance_id': '109131', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+11', 'plan_x': '-1582.220000000', 'plan_z': '3226.620000000', 'game_x': '1251.780029297', 'game_y': '0.089999996', 'game_z': '3008.620117188', 'angle_rad': '0.160570285', 'sx': '1.325555580', 'sy': '1.005362511', 'sz': '1.019827534', 'threshold_x': '1250.945206909', 'threshold_z': '3013.774465942', 'outward_x': '-0.159881182', 'outward_z': '0.987136266', 'shell_width': '22.057244847', 'shell_depth': '10.443033947', 'ground_storey_height': '3.757039702', 'upper_storey_height': '3.126677408', 'storeys': '3', 'door_width': '2.995755610', 'door_height': '2.756704004', 'door_local_x': '0.000000000', 'door_local_z': '5.221516974', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=255
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
