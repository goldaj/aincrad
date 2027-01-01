"""E09549 — Maison-atelier de sculpture de petits lapins aux oreilles inclinées ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E09549', 'entrance_id': '109549', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+08_+11', 'plan_x': '-622.740000000', 'plan_z': '3284.290000000', 'game_x': '2211.260009766', 'game_y': '0.014839999', 'game_z': '3066.290039062', 'angle_rad': '-2.782752967', 'sx': '0.726666672', 'sy': '1.023202300', 'sz': '1.068103488', 'threshold_x': '2213.180548401', 'threshold_z': '3061.169677734', 'outward_x': '0.351188063', 'outward_z': '-0.936304942', 'shell_width': '12.091733419', 'shell_depth': '10.937379719', 'ground_storey_height': '3.674319460', 'upper_storey_height': '3.182159153', 'storeys': '3', 'door_width': '1.642266678', 'door_height': '2.805620707', 'door_local_x': '0.000000000', 'door_local_z': '5.468689860', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=307
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)
