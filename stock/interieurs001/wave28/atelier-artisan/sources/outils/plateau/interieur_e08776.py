"""E08776 — Maison-atelier de montage des petits porte-souvenirs à sangle ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E08776', 'entrance_id': '108776', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+12_+11', 'plan_x': '292.780000000', 'plan_z': '3173.910000000', 'game_x': '3126.780029297', 'game_y': '0.156360000', 'game_z': '2955.909912109', 'angle_rad': '0.005061455', 'sx': '1.244999978', 'sy': '0.979353070', 'sz': '0.920689634', 'threshold_x': '3126.756170049', 'threshold_z': '2960.623782654', 'outward_x': '-0.005061433', 'outward_z': '0.999987191', 'shell_width': '20.716799636', 'shell_depth': '9.427861852', 'ground_storey_height': '3.947772226', 'upper_storey_height': '3.045788049', 'storeys': '2', 'door_width': '2.813699951', 'door_height': '2.685386119', 'door_local_x': '0.000000000', 'door_local_z': '4.713930926', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=299
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
