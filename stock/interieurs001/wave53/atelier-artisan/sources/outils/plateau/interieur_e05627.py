"""E05627 — Maison-atelier de tournage de coquetiers à double bourrelet ; invention non canonique, recette métier v53."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v53 import construire_candidat,run
ROW={'origin': 'E05627', 'entrance_id': '105627', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+08_+09', 'plan_x': '-568.780000000', 'plan_z': '2633.940000000', 'game_x': '2265.219970703', 'game_y': '0.826240003', 'game_z': '2415.939941406', 'angle_rad': '0.601964062', 'sx': '1.382777809', 'sy': '0.976214528', 'sz': '0.974999989', 'threshold_x': '2262.393188782', 'threshold_z': '2420.054472656', 'outward_x': '-0.566262394', 'outward_z': '0.824225031', 'shell_width': '23.009422744', 'shell_depth': '9.983999887', 'ground_storey_height': '3.648113691', 'upper_storey_height': '3.036027182', 'storeys': '3', 'door_width': '3.125077849', 'door_height': '2.676780236', 'door_local_x': '0.000000000', 'door_local_z': '4.991999944', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=23
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
