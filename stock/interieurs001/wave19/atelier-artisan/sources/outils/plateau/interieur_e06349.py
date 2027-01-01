"""E06349 — Atelier des soucoupes à pied torsadé ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E06349', 'entrance_id': '106349', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+09', 'plan_x': '1607.780000000', 'plan_z': '2751.940000000', 'game_x': '4441.779785156', 'game_y': '0.680000007', 'game_z': '2533.939941406', 'angle_rad': '-2.846108406', 'sx': '1.421111057', 'sy': '1.103911996', 'sz': '1.074137906', 'threshold_x': '4443.381281891', 'threshold_z': '2528.678700562', 'outward_x': '0.291203145', 'outward_z': '-0.956661240', 'shell_width': '23.647287982', 'shell_depth': '10.999172154', 'ground_storey_height': '4.125319129', 'upper_storey_height': '3.433166307', 'storeys': '3', 'door_width': '3.211710988', 'door_height': '3.026926693', 'door_local_x': '0.000000000', 'door_local_z': '5.499586077', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=110
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
