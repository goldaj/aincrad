"""E05324 — Atelier des menuisiers de petits rangements de pinceaux ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E05324', 'entrance_id': '105324', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+09', 'plan_x': '-900.360000000', 'plan_z': '2585.760000000', 'game_x': '1933.640014648', 'game_y': '0.879999995', 'game_z': '2367.760009766', 'angle_rad': '2.421644321', 'sx': '1.165555571', 'sy': '1.101306558', 'sz': '1.103448311', 'threshold_x': '1929.914938049', 'threshold_z': '2363.512373962', 'outward_x': '-0.659345827', 'outward_z': '-0.751839797', 'shell_width': '19.394844705', 'shell_depth': '11.299310702', 'ground_storey_height': '4.115582606', 'upper_storey_height': '3.425063394', 'storeys': '3', 'door_width': '2.634155591', 'door_height': '3.019782581', 'door_local_x': '0.000000000', 'door_local_z': '5.649655351', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=86
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
