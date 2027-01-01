"""E06281 — Maison-atelier de pots à lèvre carrée et deux filets de glaçure ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E06281', 'entrance_id': '106281', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+09', 'plan_x': '546.230000000', 'plan_z': '2741.580000000', 'game_x': '3380.229980469', 'game_y': '0.689999998', 'game_z': '2523.580078125', 'angle_rad': '0.638616005', 'sx': '1.127222219', 'sy': '1.069297075', 'sz': '0.961206902', 'threshold_x': '3377.296421204', 'threshold_z': '2527.531559448', 'outward_x': '-0.596084774', 'outward_z': '0.802921505', 'shell_width': '18.756977732', 'shell_depth': '9.842758680', 'ground_storey_height': '3.839845797', 'upper_storey_height': '3.325513904', 'storeys': '3', 'door_width': '2.547522216', 'door_height': '2.932012580', 'door_local_x': '0.000000000', 'door_local_z': '4.921379340', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=139
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
